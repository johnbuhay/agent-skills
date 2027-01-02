#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml"]
# ///
"""Static checks for Argo manifests. Reads files only; never contacts a cluster.

Lints .yaml/.yml files (directories are searched), one finding per line:
  <file>: <Kind>/<name>: <error|warn> <rule>: <message>
Documents that are not argoproj.io objects are ignored. Helm templates must be
rendered first. Heuristic: judge each finding. Exit code: 0 no errors, 1 errors
(or warnings with --strict), 2 a file could not be read or parsed.
"""

import argparse
import re
import sys
from pathlib import Path

import yaml

ERROR, WARN = "error", "warn"
INTERPOLATED = re.compile(r"\{\{\s*=?\s*(workflow|inputs)\.parameters")


def dig(obj, *keys, default=None):
    for key in keys:
        if not isinstance(obj, dict) or key not in obj:
            return default
        obj = obj[key]
    return default if obj is None else obj


def application_spec(spec):
    destination = dig(spec, "destination", default={})
    if bool(destination.get("server")) == bool(destination.get("name")):
        yield ERROR, "cd-destination", "set exactly one of destination.server and destination.name"
    if spec.get("project") == "default":
        yield WARN, "cd-default-project", "use a dedicated AppProject, not 'default'"
    for source in spec.get("sources") or [spec.get("source") or {}]:
        if not source.get("ref") and str(source.get("targetRevision", "")) in ("", "HEAD", "*"):
            yield WARN, "cd-floating-revision", "targetRevision is empty, HEAD or '*'; pin it for production"
    automated = dig(spec, "syncPolicy", "automated")
    options = dig(spec, "syncPolicy", "syncOptions", default=[])
    if automated and automated.get("allowEmpty"):
        yield WARN, "cd-allow-empty", "automated.allowEmpty lets an empty render prune everything"
    if {"Replace=true", "Force=true"} & set(options):
        yield WARN, "cd-replace-force", "Replace/Force as an app-wide sync option recreates resources"
    enabled = automated is not None and automated.get("enabled", True)
    if enabled and spec.get("ignoreDifferences") and "RespectIgnoreDifferences=true" not in options:
        yield WARN, "cd-ignore-differences", "sync overwrites ignored fields without RespectIgnoreDifferences=true"


def application(doc):
    yield from application_spec(doc.get("spec") or {})


def appproject(doc):
    spec = doc.get("spec") or {}
    if any(repo == "*" or re.search(r"[\w-]\*/", str(repo)) for repo in spec.get("sourceRepos") or []):
        yield WARN, "cd-wildcard-repos", "sourceRepos wildcard admits repositories you may not control"
    if any(d.get("server") == "*" or d.get("name") == "*" or d.get("namespace") == "*"
           for d in spec.get("destinations") or []):
        yield WARN, "cd-wildcard-destination", "destinations contain a wildcard"


def applicationset(doc):
    spec = doc.get("spec") or {}
    if not spec.get("goTemplate"):
        yield WARN, "appset-go-template", "set goTemplate: true (fasttemplate is legacy)"
    elif "missingkey=error" not in (spec.get("goTemplateOptions") or []):
        yield WARN, "appset-missingkey", "add goTemplateOptions: [missingkey=error]"
    if "{{" in str(dig(spec, "template", "spec", "project", default="")):
        yield ERROR, "appset-templated-project", "a templated project lets generator input choose its permissions"
    generators = str(spec.get("generators"))
    guarded = dig(spec, "syncPolicy", "preserveResourcesOnDeletion") or dig(spec, "syncPolicy", "applicationsSync")
    if re.search(r"'(git|clusters)'", generators) and not guarded:
        yield WARN, "appset-deletion", "a generator mistake deletes apps; consider preserveResourcesOnDeletion or applicationsSync"
    if dig(spec, "strategy", "type") == "RollingSync" and dig(spec, "template", "spec", "syncPolicy", "automated") is not None:
        yield WARN, "appset-rolling-automated", "RollingSync disables automated sync on the generated apps"


def walk_templates(spec):
    for template in spec.get("templates") or []:
        yield template
    if spec.get("templateDefaults"):
        yield spec["templateDefaults"]


def workflow_spec(spec, kind):
    # A Workflow built from workflowTemplateRef inherits these from the template.
    inherited = "workflowTemplateRef" in spec
    if "podPriority" in spec:
        yield ERROR, "wf-removed-field", "spec.podPriority was removed in 4.0"
    if not inherited:
        if spec.get("serviceAccountName", "default") == "default":
            yield WARN, "wf-service-account", "set a dedicated serviceAccountName with least privilege"
        if kind != "WorkflowTemplate" and not spec.get("activeDeadlineSeconds"):
            yield WARN, "wf-deadline", "no activeDeadlineSeconds; a stuck step runs forever"
        if not spec.get("ttlStrategy"):
            yield WARN, "wf-ttl", "no ttlStrategy (unless controller workflowDefaults sets it)"
        if not spec.get("podGC"):
            yield WARN, "wf-pod-gc", "no podGC (unless controller workflowDefaults sets it)"
    for scope in [spec, *walk_templates(spec)]:
        if dig(scope, "synchronization", "mutex") or dig(scope, "synchronization", "semaphore"):
            yield ERROR, "wf-removed-field", "synchronization.mutex/semaphore: use mutexes/semaphores"
        if "priority" in scope and "name" in scope:
            yield ERROR, "wf-removed-field", "template.priority was removed in 4.0"
    for template in walk_templates(spec):
        name = template.get("name", "?")
        tasks = dig(template, "dag", "tasks", default=[])
        if any("depends" in t for t in tasks) and any("dependencies" in t or "continueOn" in t for t in tasks):
            yield ERROR, "wf-dag-mixed", f"{name}: DAG mixes depends with dependencies/continueOn"
        retry = template.get("retryStrategy")
        if retry is not None and "limit" not in retry and "expression" not in retry:
            yield WARN, "wf-retry-limit", f"{name}: retryStrategy without limit"
        if template.get("memoize") and not dig(template, "memoize", "maxAge"):
            yield WARN, "wf-memoize-age", f"{name}: memoize without maxAge"
        for key in ("container", "script"):
            body = template.get(key)
            if not body:
                continue
            image = str(body.get("image", ""))
            if image and "{{" not in image and "@" not in image:
                if ":" not in image.rsplit("/", 1)[-1] or image.endswith(":latest"):
                    yield WARN, "wf-image-tag", f"{name}: image {image} is untagged or latest"
            code = [body.get("source", "")]
            args = [str(a) for a in (body.get("command") or []) + (body.get("args") or [])]
            if "-c" in args:
                code += args
            if any(INTERPOLATED.search(str(c)) for c in code):
                yield ERROR, "wf-injection", f"{name}: parameter interpolated into code; pass it through env"
        for artifact in dig(template, "outputs", "artifacts", default=[]):
            key = dig(artifact, "s3", "key")
            if key and "{{" not in key:
                yield WARN, "wf-artifact-key", f"{name}: fixed artifact key is overwritten by every run"


def workflow(doc):
    yield from workflow_spec(doc.get("spec") or {}, doc.get("kind"))


def cronworkflow(doc):
    spec = doc.get("spec") or {}
    if "schedule" in spec:
        yield ERROR, "wf-removed-field", "spec.schedule was removed in 4.0; use schedules"
    yield from workflow_spec(spec.get("workflowSpec") or {}, "CronWorkflow")


def rollout(doc):
    spec = doc.get("spec") or {}
    canary, blue_green = dig(spec, "strategy", "canary"), dig(spec, "strategy", "blueGreen")
    if (canary is None) == (blue_green is None):
        yield ERROR, "ro-strategy", "set exactly one of strategy.canary and strategy.blueGreen"
    if ("template" in spec) == ("workloadRef" in spec):
        yield ERROR, "ro-template", "set exactly one of template and workloadRef"
    ready, deadline = spec.get("minReadySeconds", 0), spec.get("progressDeadlineSeconds", 600)
    if deadline <= ready:
        yield ERROR, "ro-deadline", "progressDeadlineSeconds must exceed minReadySeconds"
    if blue_green is not None:
        if blue_green.get("activeService") == blue_green.get("previewService"):
            yield ERROR, "ro-services", "activeService and previewService must differ"
    if canary is None:
        return
    stable, preview = canary.get("stableService"), canary.get("canaryService")
    if stable and stable == preview:
        yield ERROR, "ro-services", "canaryService and stableService must differ"
    routing = canary.get("trafficRouting")
    steps = canary.get("steps") or []
    if routing is None:
        needs = {k for step in steps for k in step} & {"setCanaryScale", "setHeaderRoute", "setMirrorRoute"}
        needs |= {"dynamicStableScale"} & set(canary)
        if needs:
            yield ERROR, "ro-needs-routing", f"{', '.join(sorted(needs))} requires trafficRouting"
        return
    if canary.get("dynamicStableScale") and "scaleDownDelaySeconds" in canary:
        yield ERROR, "ro-dynamic-scale", "dynamicStableScale cannot be combined with scaleDownDelaySeconds"
    managed = {r.get("name") for r in routing.get("managedRoutes") or []}
    for step in steps:
        for key in ("setHeaderRoute", "setMirrorRoute"):
            if key in step and step[key].get("name") not in managed:
                yield ERROR, "ro-managed-route", f"{key} name is not listed in trafficRouting.managedRoutes"


def analysis(doc):
    for metric in dig(doc, "spec", "metrics", default=[]):
        name = metric.get("name", "?")
        if "interval" in metric and "count" not in metric:
            yield WARN, "ar-unbounded", f"{name}: interval without count never completes (only valid as background analysis)"
        condition = str(metric.get("successCondition", "")) + str(metric.get("failureCondition", ""))
        if "result[0]" in condition and not re.search(r"len\(|isNaN", condition):
            yield WARN, "ar-empty-result", f"{name}: result[0] without a len()/isNaN guard"


def sensor(doc):
    spec = doc.get("spec") or {}
    for item in spec.get("triggers") or []:
        template = item.get("template") or {}
        name = template.get("name", "?")
        if "retryStrategy" in item and not item.get("atLeastOnce"):
            yield WARN, "ev-retry-ignored", f"{name}: retryStrategy does nothing without atLeastOnce: true"
        if "http" in template and not dig(item, "policy", "status", "allow"):
            yield WARN, "ev-http-policy", f"{name}: http trigger without policy.status.allow treats any response as success"
        if {"k8s", "argoWorkflow"} & set(template) and not dig(spec, "template", "serviceAccountName"):
            yield ERROR, "ev-service-account", f"{name}: set spec.template.serviceAccountName"
    for dependency in spec.get("dependencies") or []:
        for data in dig(dependency, "filters", "data", default=[]):
            values = [str(v) for v in data.get("value") or []]
            if data.get("type") == "string" and data.get("comparator", "=") in ("=", "") \
                    and any(not (v.startswith("^") and v.endswith("$")) for v in values):
                yield WARN, "ev-unanchored-filter", f"{dependency.get('name', '?')}: string filters are regular expressions; anchor with ^...$"


def eventsource(doc):
    spec = doc.get("spec") or {}
    for name, entry in (spec.get("webhook") or {}).items():
        if not {"authSecret", "basicAuth", "serverCertSecret"} & set(entry or {}):
            yield WARN, "ev-webhook-auth", f"{name}: webhook without authentication or TLS"
    for name, entry in (spec.get("sns") or {}).items():
        if not (entry or {}).get("validateSignature"):
            yield ERROR, "ev-sns-signature", f"{name}: set validateSignature: true"
    for kind, keys in (("github", ("webhookSecret",)), ("gitlab", ("secretToken",)),
                       ("slack", ("signingSecret",)), ("bitbucketserver", ("webhookSecret",))):
        for name, entry in (spec.get(kind) or {}).items():
            if (entry or {}).get("webhook") and not any(k in entry for k in keys):
                yield WARN, "ev-webhook-auth", f"{kind}/{name}: no {keys[0]}; requests are not verified"


def eventbus(doc):
    spec = doc.get("spec") or {}
    if "nats" in spec:
        yield WARN, "ev-stan", "spec.nats is STAN, which is deprecated; use jetstream or kafka"
    jetstream = spec.get("jetstream")
    if jetstream is None:
        return
    if str(jetstream.get("version", "")) in ("", "latest"):
        yield WARN, "ev-bus-version", "pin jetstream.version"
    if jetstream.get("replicas", 3) == 2:
        yield WARN, "ev-bus-replicas", "2 replicas has no quorum tolerance; use 3 or more"
    if not jetstream.get("persistence"):
        yield WARN, "ev-bus-persistence", "no persistence; events are lost when pods are replaced"


CHECKS = {
    "Sensor": sensor, "EventSource": eventsource, "EventBus": eventbus,
    "Application": application, "AppProject": appproject, "ApplicationSet": applicationset,
    "Workflow": workflow, "WorkflowTemplate": workflow, "ClusterWorkflowTemplate": workflow,
    "CronWorkflow": cronworkflow, "Rollout": rollout,
    "AnalysisTemplate": analysis, "ClusterAnalysisTemplate": analysis,
}


# Validate only the structures traversed by the rules. Lists describe an
# element type and "*" matches a named entry such as spec.webhook.orders.
CONTAINER = {"command": [str], "args": [str]}
TEMPLATE = {
    "dag": {"tasks": [dict]}, "retryStrategy": dict,
    "container": CONTAINER, "script": CONTAINER,
    "outputs": {"artifacts": [{"s3": {"key": str}}]},
}
WORKFLOW = {"templates": [TEMPLATE], "templateDefaults": TEMPLATE}
ANALYSIS = {"metrics": [dict]}
SPEC_FIELDS = {
    "Application": {
        "source": dict, "destination": dict, "sources": [dict],
        "syncPolicy": {"automated": dict, "syncOptions": [str]},
    },
    "AppProject": {"sourceRepos": [str], "destinations": [dict]},
    "ApplicationSet": {"goTemplateOptions": [str]},
    "Workflow": WORKFLOW, "WorkflowTemplate": WORKFLOW, "ClusterWorkflowTemplate": WORKFLOW,
    "CronWorkflow": {"workflowSpec": WORKFLOW},
    "Rollout": {
        "minReadySeconds": int, "progressDeadlineSeconds": int,
        "strategy": {"blueGreen": dict, "canary": {
            "steps": [{"setHeaderRoute": {"name": str}, "setMirrorRoute": {"name": str}}],
            "trafficRouting": {"managedRoutes": [{"name": str}]},
        }},
    },
    "AnalysisTemplate": ANALYSIS, "ClusterAnalysisTemplate": ANALYSIS,
    "Sensor": {
        "triggers": [{"template": dict}],
        "dependencies": [{"filters": {"data": [{"value": [str]}]}}],
    },
    "EventSource": {key: {"*": dict} for key in
                    ("webhook", "sns", "github", "gitlab", "slack", "bitbucketserver")},
    "EventBus": {"jetstream": dict},
}


def shape_errors(value, schema, path):
    expected = schema if isinstance(schema, type) else type(schema)
    if type(value) is not expected:
        label = {dict: "a mapping", list: "a list", int: "an integer", str: "a string"}
        yield ERROR, "invalid-shape", f"{path} must be {label[expected]}"
    elif isinstance(schema, list):
        for index, item in enumerate(value):
            yield from shape_errors(item, schema[0], f"{path}[{index}]")
    elif isinstance(schema, dict):
        for key, item in value.items():
            child = schema.get(key, schema.get("*"))
            if child is not None:
                yield from shape_errors(item, child, f"{path}.{key}")


def lint(doc):
    """Return findings for one parsed document."""
    if not isinstance(doc, dict) or not str(doc.get("apiVersion", "")).startswith("argoproj.io/"):
        return []
    kind = doc.get("kind")
    if not isinstance(kind, str):
        return [(ERROR, "invalid-shape", "kind must be a string")]
    for key in ("metadata", "spec"):
        if key in doc and not isinstance(doc[key], dict):
            return [(ERROR, "invalid-shape", f"{key} must be a mapping")]
    spec = doc.get("spec", {})
    problems = list(shape_errors(spec, SPEC_FIELDS.get(kind, {}), "spec"))
    if problems:
        return problems
    check = CHECKS.get(kind)
    return list(dict.fromkeys(check(doc))) if check else []


def objects(docs):
    """Yield each object or a diagnostic for an invalid Kubernetes List."""
    for number, doc in enumerate(docs, 1):
        if not isinstance(doc, dict) or doc.get("kind") != "List":
            yield doc, None
            continue
        items = doc.get("items")
        if not isinstance(items, list):
            yield None, f"document {number}: items must be a list"
            continue
        for index, item in enumerate(items):
            if not isinstance(item, dict):
                yield None, f"document {number}: items[{index}] must be a mapping"
            else:
                yield item, None


def files(paths):
    for path in map(Path, paths):
        if path.is_dir():
            yield from sorted(p for p in path.rglob("*") if p.suffix in (".yaml", ".yml"))
        else:
            yield path


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paths", nargs="+", help="files or directories")
    parser.add_argument("--strict", action="store_true", help="exit 1 on warnings too")
    args = parser.parse_args()

    counts = {ERROR: 0, WARN: 0}
    seen = unreadable = 0
    for path in files(args.paths):
        try:
            text = path.read_text()
            if "argoproj.io/" not in text:
                continue
            docs = list(yaml.safe_load_all(text))
        except (OSError, UnicodeDecodeError, yaml.YAMLError) as error:
            unreadable += 1
            print(f"{path}: cannot lint: {' '.join(str(error).split())[:200]}", file=sys.stderr)
            continue
        for doc, problem in objects(docs):
            if problem:
                counts[ERROR] += 1
                print(f"{path}: List/?: error invalid-shape: {problem}")
                continue
            if isinstance(doc, dict) and str(doc.get("apiVersion", "")).startswith("argoproj.io/"):
                seen += 1
            for level, rule, message in lint(doc):
                meta = doc["metadata"] if isinstance(doc.get("metadata"), dict) else {}
                counts[level] += 1
                print(f"{path}: {doc.get('kind')}/{meta.get('name') or meta.get('generateName', '?')}: {level} {rule}: {message}")
    print(f"{seen} Argo objects, {counts[ERROR]} errors, {counts[WARN]} warnings")
    sys.exit(2 if unreadable else 1 if counts[ERROR] or (args.strict and counts[WARN]) else 0)


if __name__ == "__main__":
    main()
