# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml"]
# ///
"""Tests for check_inline_run.py. Run: uv run test_check_inline_run.py"""
import tempfile
import unittest
from pathlib import Path

from check_inline_run import check


def lines_flagged(steps):
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "w.yaml"
        path.write_text("jobs:\n  a:\n    steps:\n" + steps)
        return list(check(path))


class CheckInlineRunTest(unittest.TestCase):
    def test_single_commands_pass(self):
        self.assertEqual(lines_flagged("      - run: make test\n      - run: make x V=${{ a || b }}\n"), [])

    def test_multiline_is_flagged(self):
        self.assertEqual(lines_flagged("      - run: |\n          echo a\n          echo b\n"), [4])

    def test_control_operators_are_flagged(self):
        self.assertEqual(lines_flagged("      - run: make a && make b\n      - run: ls | wc -l\n"), [4, 5])

    def test_marker_above_the_step_or_key_allows(self):
        self.assertEqual(lines_flagged("      # inline-ok: bootstrap\n      - run: a && b\n"), [])
        self.assertEqual(lines_flagged("      - name: x\n        # inline-ok: bootstrap\n        run: a && b\n"), [])

    def test_a_with_input_named_run_is_ignored(self):
        self.assertEqual(lines_flagged("      - uses: x/y@v1\n        with:\n          run: a && b\n"), [])


if __name__ == "__main__":
    unittest.main()
