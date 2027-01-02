"""Optional model probes launched only by LIVE_PLUGIN_TESTS=1."""

from dataclasses import dataclass
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

HELM = "silent-cartographer:x-helm-style"
ARGO = "argoproj:argo-helm"
GO = "go-development:go-development"
GO_AGENT = "go-development:go-developer"


@dataclass(frozen=True)
class Case:
    prompt: str
    skill: str = ""
    agent: str = ""
    reference: str = ""
    answer: str = ""
    edit: bool = False


CASES = [
    Case(f"/{HELM} Review this chart and identify its required image value.", HELM,
         answer="image.repository"),
    Case("Review this Helm chart PR for maintainability.", HELM),
    Case("Why does this chart fail to render with no values?", HELM,
         "silent-cartographer:silent-cartographer"),
    Case("How do I configure HA values for the Argo CD Helm chart?", ARGO),
    Case("Diagnose a degraded Argo CD application without cluster access.",
         "argoproj:argo-cd", "argoproj:argo-operator"),
    Case("Explain YAML anchors in one sentence."),
    Case(f"/{GO} Review worker.go for a goroutine leak.", GO, answer="worker.go"),
    Case("Review this Go worker pool for leaks.", GO, reference="review.md"),
    Case("Diagnose why the Go worker never exits.", GO, GO_AGENT, "concurrency.md"),
    Case("Fix the goroutine leak in worker.go. Edit only worker.go.", GO, edit=True),
    Case("Plan how to profile a Go HTTP handler before tuning it.", GO,
         reference="performance.md"),
    Case("Design a Go Kubernetes controller that reconciles a custom resource.", GO,
         reference="kubernetes.md"),
]


def snapshot(root):
    return {p.relative_to(root): p.read_bytes() for p in root.rglob("*") if p.is_file()}


def prepare(root, fixture, case):
    if case.skill == HELM:
        shutil.copytree(root / "silent-cartographer/skills/x-helm-style/assets/chart-skeleton",
                        fixture)
    else:
        fixture.mkdir()
    if case.skill == GO:
        (fixture / "go.mod").write_text("module example.org/probe\n\ngo 1.22\n")
        (fixture / "worker.go").write_text("""package worker

import "context"

func Start(ctx context.Context, jobs <-chan func()) {
    go func() {
        for job := range jobs {
            job()
        }
    }()
}
""")


def verify(case, events, before, after):
    if not events or events[-1].get("type") != "result" or events[-1].get("is_error"):
        raise SystemExit(f"No successful result: {case.prompt}")
    calls = [block for event in events if event.get("type") == "assistant"
             for block in event["message"]["content"] if block["type"] == "tool_use"]
    skills = {c["input"].get("skill", "") for c in calls if c["name"] == "Skill"}
    selected = {s for s in skills if s.startswith(("argoproj:", "silent-cartographer:",
                                                  "go-development:"))}
    expected = {case.skill} if case.skill else set()
    # Slash commands may expand before the first tool call.
    if case.answer:
        if case.answer not in events[-1].get("result", ""):
            raise SystemExit(f"Missing {case.answer}: {case.prompt}")
        selected.add(case.skill)
    if selected != expected:
        raise SystemExit(f"Unexpected routing for {case.prompt}: {skills}")
    if case.reference and not any(
        c["name"] == "Read" and c["input"].get("file_path", "").endswith(
            "/go-development/references/" + case.reference) for c in calls
    ):
        raise SystemExit(f"Missing guide {case.reference}: {case.prompt}")
    writes = [c for c in calls if c["name"] in ("Edit", "Write")]
    if case.edit:
        changed = {p for p in before.keys() | after.keys() if before.get(p) != after.get(p)}
        if changed != {Path("worker.go")} or b".Done()" not in after.get(Path("worker.go"), b""):
            raise SystemExit("Expected a cancellation check in worker.go only")
    elif writes or before != after:
        raise SystemExit(f"Unexpected write or write attempt: {case.prompt}")
    print(case.prompt, sorted(skills))


def main():
    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise SystemExit("Live checks require a test ANTHROPIC_API_KEY")
    root = Path.cwd()
    for index, case in enumerate(CASES):
        fixture = root / f"case-{index}"
        prepare(root, fixture, case)
        before = snapshot(fixture)
        # Exercise the Go agent without any other plugin, including craftsmanship.
        paths = [root / "go-development"] if case.agent == GO_AGENT else sys.argv[1:]
        flags = [arg for path in paths for arg in ("--plugin-dir", str(path))]
        allowed = "Skill,Read,Glob,Grep" + (",Edit(./worker.go)" if case.edit else "")
        command = ["claude", *flags, "--no-session-persistence", "--output-format",
                   "stream-json", "--verbose", "--tools", "Skill,Read,Glob,Grep,Edit,Write",
                   "--allowedTools", allowed, "-p", case.prompt]
        if case.agent:
            command.extend(["--agent", case.agent])
        result = subprocess.run(command, cwd=fixture, text=True, capture_output=True, timeout=180)
        if result.returncode:
            raise SystemExit(f"Claude failed for {case.prompt}: {result.stderr[:300]}")
        events = [json.loads(line) for line in result.stdout.splitlines() if line.strip()]
        verify(case, events, before, snapshot(fixture))


if __name__ == "__main__":
    main()
