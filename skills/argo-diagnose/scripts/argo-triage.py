#!/usr/bin/env python3
"""Read-only snapshot of unhealthy Argo objects in one cluster.

Runs only `kubectl get`. Prints one line per problem, grouped by project, for Argo CD,
Workflows, Rollouts and Events, plus unready controller pods. A CRD that is not installed
is reported as such.
Exit code: 0 no problems, 1 problems found, 2 a query failed and no problem was seen.
"""

import argparse
import json
import subprocess
import sys

CONDITION_BAD = "False"


def kubectl(args, extra):
    """Run a kubectl get and return (items, error)."""
    command = ["kubectl", "--request-timeout=30s"]
    if args.context:
        command += ["--context", args.context]
    command += ["get", *extra, "-o", "json"]
    command += ["-n", args.namespace] if args.namespace else ["-A"]
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.TimeoutExpired) as error:
        return [], str(error)
    if result.returncode:
        lines = result.stderr.strip().splitlines()
        return [], lines[-1] if lines else "kubectl failed"
    return json.loads(result.stdout).get("items", []), None


def status(obj):
    return obj.get("status") or {}


def application(obj):
    sync = status(obj).get("sync", {}).get("status", "Unknown")
    health = status(obj).get("health", {}).get("status", "Unknown")
    phase = status(obj).get("operationState", {}).get("phase")
    errors = [c for c in status(obj).get("conditions", []) if c.get("type", "").endswith("Error")]
    if sync == "Synced" and health == "Healthy" and phase not in ("Failed", "Error") and not errors:
        return None
    detail = errors[0].get("message", "") if errors else status(obj).get("operationState", {}).get("message", "")
    return f"sync={sync} health={health} op={phase or '-'} {detail}"


def applicationset(obj):
    bad = [c for c in status(obj).get("conditions", []) if c.get("type") == "ErrorOccurred" and c.get("status") == "True"]
    return f"ErrorOccurred: {bad[0].get('message', '')}" if bad else None


def workflow(obj):
    phase = status(obj).get("phase", "")
    if phase in ("Failed", "Error") or (phase in ("", "Pending") and status(obj).get("message")):
        return f"phase={phase or 'unset'} finished={status(obj).get('finishedAt') or '-'} {status(obj).get('message', '')}"
    return None


def rollout(obj):
    phase = status(obj).get("phase", "Unknown")
    if phase == "Healthy":
        return None
    abort = " aborted" if status(obj).get("abort") else ""
    step = status(obj).get("currentStepIndex")
    return f"phase={phase}{abort} step={'-' if step is None else step} {status(obj).get('message', '')}"


def analysisrun(obj):
    phase = status(obj).get("phase", "")
    return f"phase={phase} {status(obj).get('message', '')}" if phase in ("Failed", "Error", "Inconclusive") else None


def conditions(obj):
    found = status(obj).get("conditions", [])
    if not found:
        return "no status conditions (is its controller running?)"
    bad = [c for c in found if c.get("status") == CONDITION_BAD]
    return "; ".join(f"{c.get('type')}: {c.get('reason', '')} {c.get('message', '')}" for c in bad) or None


def pod(obj):
    if status(obj).get("phase") == "Succeeded":
        return None
    containers = status(obj).get("containerStatuses", [])
    if containers and all(c.get("ready") for c in containers):
        return None
    reasons = [s.get("reason") for c in containers for s in c.get("state", {}).values() if s.get("reason")]
    return f"phase={status(obj).get('phase')} {','.join(reasons)}"


PODS = "app.kubernetes.io/part-of in (argocd,argo-rollouts,argo-workflows,argo-events)"
CHECKS = {
    "cd": [("applications.argoproj.io", application), ("applicationsets.argoproj.io", applicationset)],
    "workflows": [("workflows.argoproj.io", workflow)],
    "rollouts": [("rollouts.argoproj.io", rollout), ("analysisruns.argoproj.io", analysisrun)],
    "events": [("eventbus.argoproj.io", conditions), ("eventsources.argoproj.io", conditions),
               ("sensors.argoproj.io", conditions)],
}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--context", help="kubectl context (default: current context)")
    parser.add_argument("-n", "--namespace", help="one namespace (default: all)")
    parser.add_argument("--only", choices=[*CHECKS, "pods"], action="append", help="repeatable")
    parser.add_argument("--limit", type=int, default=20, help="lines per resource kind (default: 20)")
    args = parser.parse_args()

    try:
        current = subprocess.run(["kubectl", "config", "current-context"], capture_output=True, text=True)
    except OSError as error:
        print(f"cannot run kubectl: {error}", file=sys.stderr)
        sys.exit(2)
    print(f"context={args.context or current.stdout.strip() or '?'} namespace={args.namespace or '(all)'}")
    wanted = args.only or [*CHECKS, "pods"]
    checks = [(resource, [resource], test) for name in wanted if name in CHECKS for resource, test in CHECKS[name]]
    if "pods" in wanted:
        checks.append(("controller pods", ["pods", "-l", PODS], pod))

    problems = failed = 0
    for label, query, test in checks:
        items, error = kubectl(args, query)
        if error:
            missing = "doesn't have a resource type" in error
            print(f"{label}: {'not installed' if missing else 'ERROR ' + error}")
            failed += not missing
            continue
        found = [(o, text) for o in items if (text := test(o))]
        problems += len(found)
        print(f"{label}: {len(found)} of {len(items)} need attention")
        for obj, text in found[:args.limit]:
            meta = obj["metadata"]
            print(f"  {meta.get('namespace', '-')}/{meta['name']}: {' '.join(text.split())[:200]}")
        if len(found) > args.limit:
            print(f"  ... {len(found) - args.limit} more (raise --limit)")
    sys.exit(1 if problems else 2 if failed else 0)


if __name__ == "__main__":
    main()
