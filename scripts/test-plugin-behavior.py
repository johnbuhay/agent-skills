"""Offline regressions for the live probe verifier."""

from pathlib import Path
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
