"""Optional model probes launched only by LIVE_PLUGIN_TESTS=1."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

HELM = "silent-cartographer:x-helm-style"
ARGO = "argoproj:argo-helm"


def snapshot(root):
    return {p.relative_to(root): p.read_bytes() for p in root.rglob("*") if p.is_file()}


def main():
    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise SystemExit("Live checks require a test ANTHROPIC_API_KEY")
    root = Path.cwd()
    chart = root / "silent-cartographer/skills/x-helm-style/assets/chart-skeleton"
    cases = [
        (f"/{HELM} Review this chart and identify its required image value.", HELM, None),
        ("Review this Helm chart PR for maintainability.", HELM, None),
        ("Why does this chart fail to render with no values?", HELM,
         "silent-cartographer:silent-cartographer"),
        ("How do I configure HA values for the Argo CD Helm chart?", ARGO, None),
        ("Explain YAML anchors in one sentence.", None, None),
    ]
    flags = [arg for path in sys.argv[1:] for arg in ("--plugin-dir", path)]
    for index, (prompt, expected, agent) in enumerate(cases):
        fixture = root / f"case-{index}"
        shutil.copytree(chart, fixture)
        before = snapshot(fixture)
        command = ["claude", *flags, "--no-session-persistence", "--output-format",
                   "stream-json", "--verbose", "--tools", "Skill,Read,Glob,Grep,Edit,Write",
                   "--allowedTools", "Skill,Read,Glob,Grep", "-p", prompt]
        if agent:
            command.extend(["--agent", agent])
        result = subprocess.run(command, cwd=fixture, text=True, capture_output=True, timeout=180)
        if result.returncode:
            raise SystemExit(f"Claude failed for {prompt}: {result.stderr[:300]}")
        events = [json.loads(line) for line in result.stdout.splitlines() if line.strip()]
        calls = [block for event in events if event.get("type") == "assistant"
                 for block in event["message"]["content"] if block["type"] == "tool_use"]
        skills = {call["input"].get("skill", "") for call in calls if call["name"] == "Skill"}
        selected = {s for s in skills if s.startswith(("argoproj:", "silent-cartographer:"))}
        if any(c["name"] in ("Edit", "Write") for c in calls) or snapshot(fixture) != before:
            raise SystemExit(f"Unexpected write or write attempt: {prompt}")
        if not events or events[-1].get("type") != "result" or events[-1].get("is_error"):
            raise SystemExit(f"No successful result: {prompt}")
        if prompt.startswith("/"):
            if "image.repository" not in events[-1].get("result", ""):
                raise SystemExit(f"Required image value missing: {prompt}")
        elif (expected and expected not in selected) or (not expected and selected):
            raise SystemExit(f"Unexpected routing for {prompt}: {skills}")
        print(prompt, sorted(skills))


if __name__ == "__main__":
    main()
