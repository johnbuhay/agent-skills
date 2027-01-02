#!/usr/bin/env python3
"""PreToolUse hook: ask before a Bash command that changes or destroys Argo state.

Reads the hook event on stdin. Prints a permissionDecision of "ask" for a match and
nothing otherwise. It never allows or denies on its own, and it never runs the command.
This is a seatbelt against accidents, not a security boundary: aliases, variables,
scripts and `sh -c` strings are not expanded. RBAC is the real control.
"""

import json
import os
import re
import shlex
import sys

ARGO_NAME = re.compile(r"(?<![a-z0-9])argo(?:cd|proj|rollouts|workflows|events)?[0-9]*(?![a-z0-9])", re.I)
ARGO_WORD = re.compile(r"^(applications?|apps?|appsets?|applicationsets?|appprojects?|appprojs?|"
                       r"rollouts?|ro|workflows?|wf|workflowtemplates?|wftmpl|cronworkflows?|cwf|cronwf|cwft|"
                       r"clusterworkflowtemplates?|eventsources?|sensors?|eventbus|analysis(run|template)s?)"
                       r"(\.argoproj\.io)?(/.*)?$", re.I)
SEPARATORS = {";", "&&", "||", "|", "&", "|&", "(", ")", ";;"}


def segments(command):
    """Split a shell command line into token lists, one per simple command."""
    command = command.replace("\\\n", " ").replace("\n", " ; ")
    lexer = shlex.shlex(command, posix=True, punctuation_chars=True)
    lexer.whitespace_split = True
    try:
        tokens = list(lexer)
    except ValueError:  # unbalanced quotes, for example a heredoc body
        tokens = command.split()
    current = []
    for token in tokens:
        if token in SEPARATORS:
            if current:
                yield current
            current = []
        else:
            current.append(token)
    if current:
        yield current


def has(words, *sequence):
    """True when `sequence` appears in `words` in order (flag values may sit between)."""
    remaining = iter(words)
    return all(any(word in alternatives.split("|") for word in remaining) for alternatives in sequence)


def check(tokens):
    """Return why this simple command needs confirmation, or None."""
    for index, token in enumerate(tokens):
        program = os.path.basename(token)
        if program in ("argocd", "argo", "kubectl", "helm", "kubectl-argo-rollouts", "nats"):
            args = tokens[index + 1:]
            break
    else:
        return None
    flags = {a.split("=", 1)[0] for a in args if a.startswith("-")}
    words = [a for a in args if not a.startswith("-")]
    if flags & {"--help", "-h"} or any(a in ("--dry-run", "--dry-run=client", "--dry-run=server") for a in args):
        return None

    if program == "argocd":
        if has(words, "app|appset", "delete"):
            return "deletes an Argo CD Application or ApplicationSet (the default cascade can delete live resources)"
        if has(words, "app", "actions", "run"):
            return "runs a resource action against live resources"
        if has(words, "app", "delete-resource"):
            return "deletes live resources of an Argo CD Application"
        if has(words, "app", "sync") and flags & {"--prune", "--force", "--replace"}:
            return "syncs with prune, force or replace, which can delete or recreate live resources"
        if has(words, "app", "rollback|terminate-op|set|unset|patch|patch-resource"):
            return "changes an Argo CD Application outside Git"
        if has(words, "proj|cluster|repo|repocreds|account|cert|gpg", "delete|rm|remove"):
            return "removes Argo CD configuration (project, cluster, repository, account or key)"
        if has(words, "admin", "import"):
            return "imports state into Argo CD; with --prune it deletes resources absent from the backup"
    elif program == "argo":
        if has(words, "delete"):
            return "deletes Argo Workflows resources or archived records"
        if has(words, "stop|terminate"):
            return "stops running workflows (terminate also skips exit handlers)"
        if has(words, "retry|resubmit"):
            return "re-runs workflow steps, repeating their side effects"
        if has(words, "suspend|resume") or has(words, "node", "set"):
            return "suspends or resumes workflows (resume releases approval gates)"
    elif program == "kubectl-argo-rollouts" or (program == "kubectl" and has(words, "argo", "rollouts")):
        if has(words, "abort|undo|restart|retry|terminate|delete"):
            return "changes what a Rollout is serving"
        if has(words, "promote"):
            return ("fully promotes a Rollout, skipping the remaining steps and analysis"
                    if "--full" in flags or "-f" in flags else "promotes a Rollout to its next step")
        if has(words, "set|pause"):
            return "changes a Rollout outside Git"
    elif program == "nats":
        if has(words, "stream|consumer", "rm|delete|purge"):
            return "removes or purges a NATS stream or consumer (an EventBus loses undelivered events)"
    elif program == "kubectl":
        if has(words, "delete") and any(re.search(r"eventbus-.*-(js|stan)", w) for w in words):
            return "deletes EventBus storage or credentials"
        argo_target = any(ARGO_NAME.search(part) or ARGO_WORD.match(part)
                          for w in args for part in w.split(","))
        if has(words, "delete") and argo_target:
            return "deletes Argo resources, CRDs or namespaces (deleting a CRD deletes every object of that kind)"
        manifest = flags & {"--filename", "--kustomize"} or any(
            arg.startswith(("-f", "-k")) for arg in args)
        if has(words, "delete") and manifest:
            return "deletes whatever the manifest contains"
        if has(words, "patch|edit|replace") and argo_target:
            return "edits an Argo resource in place (removing a finalizer can orphan live resources)"
    elif program == "helm":
        if has(words, "uninstall|delete|upgrade|rollback") and any(ARGO_NAME.search(w) for w in words):
            return "changes an installed Argo Helm release (check the diff and the CRD settings first)"
    return None


def main():
    try:
        event = json.load(sys.stdin)
        command = event["tool_input"]["command"]
    except (ValueError, KeyError, TypeError):
        return
    reasons = [r for r in (check(s) for s in segments(command)) if r]
    if reasons:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": "argoproj guard: this " + "; also ".join(dict.fromkeys(reasons))
                                        + ". Confirm the context, namespace and target.",
        }}))


if __name__ == "__main__":
    main()
