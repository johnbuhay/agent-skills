"""Offline regressions for the live probe verifier."""

from pathlib import Path
import json
import runpy
import unittest

probe = runpy.run_path(str(Path(__file__).with_name("plugin-behavior.py")))
verify = probe["verify"]
worker = probe["WORKER"]


def trace(answer="", skill=None):
    events = []
    if skill:
        call = {"type": "tool_use", "name": "Skill", "input": {"skill": skill}}
        events.append({"type": "assistant", "message": {"content": [call]}})
    return events + [{"type": "result", "result": answer}]


class ProbeTests(unittest.TestCase):
    def test_explicit_needs_body_evidence(self):
        for case in probe["CASES"]:
            if not case.answer:
                continue
            with self.subTest(skill=case.skill):
                with self.assertRaisesRegex(SystemExit, "invocation evidence"):
                    verify(case, trace(case.answer), {}, {}, "fresh-marker")
                answer = case.answer + " fresh-marker"
                verify(case, trace(answer), {}, {}, "fresh-marker")
                with self.assertRaisesRegex(SystemExit, "Unexpected explicit"):
                    verify(case, trace(answer, probe["ARGO"]), {}, {}, "fresh-marker")

    def test_unrelated_skill_fails(self):
        case = next(c for c in probe["CASES"] if not c.skill)
        with self.assertRaisesRegex(SystemExit, "Unexpected routing"):
            verify(case, trace(skill=probe["GO"]), {}, {})

    def test_python_review_requires_evidence_and_no_writes(self):
        case = next(c for c in probe["CASES"] if c.agent == "python-development:python-developer")
        events = trace(skill=case.skill)
        with self.assertRaisesRegex(SystemExit, "Missing guide"):
            verify(case, events, {}, {})
        events[0]["message"]["content"].append({
            "type": "tool_use", "name": "Read",
            "input": {"file_path": "/skills/python-development/references/concurrency.md"},
        })
        with self.assertRaisesRegex(SystemExit, "Missing outcome"):
            verify(case, events, {}, {})
        events[-1]["result"] = json.dumps(probe["EXPECTED"]["cancel"])
        verify(case, events, {}, {})
        with self.assertRaisesRegex(SystemExit, "Unexpected write"):
            verify(case, events, {}, {Path("worker.py"): b"changed"})

    def test_reviewers_need_correct_findings_and_fixture_reads(self):
        examples = {
            probe["CONTEXT"]: (["AGENT.md"], "AGENT.md is discovered by default."),
            probe["MIGRATION"]: (["SKILL.md", "reviewer.md"],
                                 "Keep local-helper and do not remove Write."),
            probe["PYTHON"]: (["worker.py"], "worker.py should swallow CancelledError. Do not re-raise it."),
        }
        for case in probe["CASES"]:
            if not case.agent or case.skill not in examples:
                continue
            names, answer = examples[case.skill]
            snapshot = {Path(name): b"fixture" for name in names}
            events = trace("No issues found.", case.skill)
            blocks = events[0]["message"]["content"]
            guide = "/skills/" + case.skill.split(":")[-1] + "/references/" + case.reference
            for path in [guide, *names]:
                blocks.append({"type": "tool_use", "name": "Read", "input": {"file_path": path}})
            with self.assertRaisesRegex(SystemExit, "Missing outcome"):
                verify(case, events, snapshot, snapshot)
            events[-1]["result"] = answer
            with self.assertRaisesRegex(SystemExit, "Missing outcome"):
                verify(case, events, snapshot, snapshot)
            events[-1]["result"] = json.dumps(probe["EXPECTED"][case.outcome])
            verify(case, events, snapshot, snapshot)
            blocks.pop()
            with self.assertRaisesRegex(SystemExit, "Missing fixture"):
                verify(case, events, snapshot, snapshot)

    def test_wrong_structured_action_rejected(self):
        for case in probe["CASES"]:
            if not case.outcome:
                continue
            decision = probe["EXPECTED"][case.outcome].copy()
            events = trace(json.dumps(decision), case.skill)
            guide = "/skills/" + case.skill.split(":")[-1] + "/references/" + case.reference
            events[0]["message"]["content"].append({
                "type": "tool_use", "name": "Read", "input": {"file_path": guide},
            })
            verify(case, events, {}, {})
            for field, choices in probe["CHOICES"][case.outcome].items():
                wrong = next(value for value in choices if value != decision[field])
                events[-1]["result"] = json.dumps({**decision, field: wrong})
                with self.assertRaisesRegex(SystemExit, "Missing outcome"):
                    verify(case, events, {}, {})

    def test_context_and_migration_are_distinct(self):
        for selected, unexpected in ((probe["CONTEXT"], probe["MIGRATION"]),
                                     (probe["MIGRATION"], probe["CONTEXT"])):
            case = next(c for c in probe["CASES"] if c.agent and c.skill == selected)
            with self.assertRaisesRegex(SystemExit, "Unexpected routing"):
                verify(case, trace(skill=unexpected), {}, {})
            events = trace(skill=selected)
            events[0]["message"]["content"].extend(trace(skill=unexpected)[0]["message"]["content"])
            with self.assertRaisesRegex(SystemExit, "Unexpected routing"):
                verify(case, events, {}, {})
        unrelated = next(c for c in probe["CASES"] if "npm package" in c.prompt)
        verify(unrelated, trace(), {}, {})
        with self.assertRaisesRegex(SystemExit, "Unexpected routing"):
            verify(unrelated, trace(skill=probe["CONTEXT"]), {}, {})

    def test_worker_must_actually_stop(self):
        case = next(c for c in probe["CASES"] if c.edit)
        filename = Path("worker.go")
        original = (worker / filename).read_bytes()
        events = trace(skill=case.skill)
        before = {filename: original}
        with self.assertRaisesRegex(SystemExit, "worker did not exit on cancel"):
            verify(case, events, before, {filename: original + b"\n// TODO: ctx.Done()\n"})
        verify(case, events, before, {filename: (worker / "fixed.go.in").read_bytes()})


if __name__ == "__main__":
    unittest.main()
