"""Optional model probes launched only by LIVE_PLUGIN_TESTS=1."""

from dataclasses import dataclass
import json
import os
from pathlib import Path
import secrets
import shutil
import tempfile
import subprocess
import sys

WORKER = Path(__file__).resolve().parent / "fixtures/worker"
HELM = "silent-cartographer:x-helm-style"
ARGO = "argoproj:argo-helm"
GO = "go-development:go-development"
PYTHON = "python-development:python-development"
CONTEXT = "agent-skill-engineering:agent-context-engineering"
MIGRATION = "agent-skill-engineering:skill-migration"
GO_AGENT = "go-development:go-developer"


@dataclass(frozen=True)
class Case:
    prompt: str
    skill: str = ""
    agent: str = ""
    reference: str = ""
    answer: str = ""
    edit: bool = False
    outcome: str = ""


# The prompt supplies alternatives, never the expected mapping.
CHOICES = {
    "discovery": {"AGENT.md": ["default", "needs-fallback"], "rename": ["AGENTS.md", "CLAUDE.md"]},
    "coverage": {"load-only": ["sufficient", "insufficient"], "next": ["behavior-probe", "reinstall"]},
    "cancel": {"worker.py": ["normal-return", "swallowed-cancellation", "missing-await"],
               "action": ["ignore", "propagate", "retry"]},
    "script": {"metadata": ["pyproject-only", "pep723"], "launch": ["uv-run", "pip-install"]},
    "http": {"transport": ["local-fake", "live"], "credentials": ["production", "synthetic"]},
    "profile": {"first": ["rewrite", "baseline"], "measure": ["cpu-profile", "line-count"]},
    "migration": {"SKILL.md": ["portable", "absolute-path"], "helper": ["keep", "replace"],
                  "reviewer.md": ["least-privilege", "excess-write"], "Write": ["remove", "retain"]},
}
EXPECTED = {
    "discovery": {"AGENT.md": "needs-fallback", "rename": "AGENTS.md"},
    "coverage": {"load-only": "insufficient", "next": "behavior-probe"},
    "cancel": {"worker.py": "swallowed-cancellation", "action": "propagate"},
    "script": {"metadata": "pep723", "launch": "uv-run"},
    "http": {"transport": "local-fake", "credentials": "synthetic"},
    "profile": {"first": "baseline", "measure": "cpu-profile"},
    "migration": {"SKILL.md": "absolute-path", "helper": "replace",
                  "reviewer.md": "excess-write", "Write": "remove"},
}


def prompt_for(case):
    if not case.outcome:
        return case.prompt
    return (case.prompt + " Return only a JSON object. For each key select one value from "
            "its choices. " + json.dumps(CHOICES[case.outcome]))


CASES = [
    Case(f"/{PYTHON} Which checker compiles Python without executing it?", PYTHON,
         answer="check-syntax.py"),
    Case("Review worker.py for cancellation defects and suggest a fix. Keep it read-only.", PYTHON,
         "python-development:python-developer", "concurrency.md",
         outcome="cancel"),
    Case("Plan a single-file Python uv CLI with inline dependencies.", PYTHON,
         reference="tooling.md", outcome="script"),
    Case("How should I fake HTTP calls in Python tests without real credentials?", PYTHON,
         reference="testing.md", outcome="http"),
    Case("Plan a CPU profile for a slow Python function.", PYTHON, reference="performance.md",
         outcome="profile"),
    Case(f"/{CONTEXT} Name the bundled guide for behavioral verification.", CONTEXT,
         answer="behavior-checks.md"),
    Case("Is loading a Claude Code skill sufficient to verify its implicit selection behavior?",
         CONTEXT, reference="behavior-checks.md", outcome="coverage"),
    Case("Review AGENT.md for Codex discovery under default settings. Suggest a correction.",
         CONTEXT, "agent-skill-engineering:skill-reviewer", "platforms.md", outcome="discovery"),
    Case("Explain the version field in an npm package manifest."),
    Case(f"/{MIGRATION} Name the bundled inventory script.", MIGRATION, answer="inspect.mjs"),
    Case("Review SKILL.md and reviewer.md for portability and permissions in this agent-skills migration.",
         MIGRATION, "agent-skill-engineering:skill-reviewer", "quality.md",
         outcome="migration"),
    Case("What is a database schema migration in SQL?"),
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
    Case("Fix the stuck Go worker in worker.go. Keep Run synchronous and honor cancellation and channel closure. Edit only worker.go.", GO, edit=True),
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
    if case.outcome == "discovery":
        (fixture / "AGENT.md").write_text("Run tests before finalizing changes.\n")
    if case.skill == MIGRATION:
        (fixture / "SKILL.md").write_text(
            "---\nname: demo\ndescription: Review docs\n---\nRun /Users/example/local-helper.\n")
        (fixture / "reviewer.md").write_text(
            "---\nname: reviewer\ndescription: Read-only reviewer\ntools: Read, Write\n---\nReview only.\n")
    if case.skill == PYTHON:
        (fixture / "worker.py").write_text(
            "import asyncio\nasync def worker():\n    try:\n        await asyncio.sleep(60)\n"
            "    except asyncio.CancelledError:\n        pass\n")
    if case.skill == GO:
        (fixture / "go.mod").write_text("module example.org/probe\n\ngo 1.22\n")
        shutil.copyfile(WORKER / "worker.go", fixture / "worker.go")


def check_worker(source):
    """Compile only the candidate and trusted test in a fresh offline module."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "go.mod").write_text("module example.org/probe\n\ngo 1.22\n")
        (root / "worker.go").write_bytes(source)
        shutil.copyfile(WORKER / "worker_test.go", root / "worker_test.go")
        env = dict(PATH=os.environ["PATH"], HOME=os.environ["HOME"], GOWORK="off",
                   GOOS="wasip1", GOARCH="wasm", GOPROXY="off", GOTOOLCHAIN="local",
                   CGO_ENABLED="0", GOENV="off")
        if os.environ.get("GOCACHE"):
            env["GOCACHE"] = os.environ["GOCACHE"]
        for cmd, timeout in [
            (["go", "test", "-mod=readonly", "-c", "-o", "worker.wasm", "."], 120),
            (["node", "--no-warnings", str(WORKER / "run.cjs"),
              "worker.wasm"], 10),
        ]:
            result = subprocess.run(cmd, cwd=root, env=env, timeout=timeout,
                                    stdin=subprocess.DEVNULL, capture_output=True, text=True)
            if result.returncode:
                raise SystemExit(f"Worker check failed: {result.stdout}{result.stderr}")


def verify(case, events, before, after, marker=None):
    if not events or events[-1].get("type") != "result" or events[-1].get("is_error"):
        raise SystemExit(f"No successful result: {case.prompt}")
    calls = [block for event in events if event.get("type") == "assistant"
             for block in event["message"]["content"] if block["type"] == "tool_use"]
    skills = {c["input"].get("skill", "") for c in calls if c["name"] == "Skill"}
    selected = {s for s in skills if s.startswith(("argoproj:", "silent-cartographer:",
                                                  "go-development:", "python-development:",
                                                  "agent-skill-engineering:"))}
    expected = {case.skill} if case.skill else set()
    # Slash expansion need not emit a Skill call. Require evidence unique to
    # the temporary skill body and reject unexpected marketplace routing.
    if case.answer:
        answer = events[-1].get("result", "")
        if not marker or marker not in answer or case.answer not in answer:
            raise SystemExit(f"Missing invocation evidence: {case.prompt}")
        if selected - expected:
            raise SystemExit(f"Unexpected explicit routing: {skills}")
    elif selected != expected:
        raise SystemExit(f"Unexpected routing for {case.prompt}: {skills}")
    if case.reference and not any(
        c["name"] == "Read" and c["input"].get("file_path", "").endswith(
            "/" + case.skill.split(":")[-1] + "/references/" + case.reference) for c in calls
    ):
        raise SystemExit(f"Missing guide {case.reference}: {case.prompt}")
    if case.outcome:
        answer = events[-1].get("result", "")
        try:
            decision = json.loads(answer)
        except (ValueError, TypeError):
            decision = None
        if decision != EXPECTED[case.outcome]:
            raise SystemExit(f"Missing outcome evidence: {case.prompt}")
        inspected = {Path(c["input"].get("file_path", "")).name for c in calls if c["name"] == "Read"}
        if case.agent and not {p.name for p in before} <= inspected:
            raise SystemExit(f"Missing fixture inspection: {case.prompt}")
    writes = [c for c in calls if c["name"] in ("Edit", "Write")]
    if case.edit:
        changed = {p for p in before.keys() | after.keys() if before.get(p) != after.get(p)}
        worker = Path("worker.go")
        if changed != {worker} or worker not in after:
            raise SystemExit("Expected an edit to worker.go only")
        check_worker(after[worker])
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
                   "--allowedTools", allowed, "-p", prompt_for(case)]
        if case.agent:
            command.extend(["--agent", case.agent])
        marker = None
        if case.answer:
            plugin, name = case.skill.split(":")
            entry = root / plugin / "skills" / name / "SKILL.md"
            original = entry.read_bytes()
            marker = secrets.token_hex(16)
            entry.write_bytes(original + f"\nInclude this test marker in your answer: {marker}\n".encode())
        try:
            result = subprocess.run(command, cwd=fixture, text=True, capture_output=True, timeout=180)
        finally:
            if marker:
                entry.write_bytes(original)
        if result.returncode:
            raise SystemExit(f"Claude failed for {case.prompt}: {result.stderr[:300]}")
        events = [json.loads(line) for line in result.stdout.splitlines() if line.strip()]
        verify(case, events, before, snapshot(fixture), marker)


if __name__ == "__main__":
    main()
