"""Exercise both copies of the Python helpers in disposable projects."""

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def exercise(skill, work):
    def run(name, *args, status=0):
        result = subprocess.run(
            [sys.executable, "-I", "-B", skill / "scripts" / name, *args],
            capture_output=True, text=True, cwd=work, timeout=30, check=False,
        )
        if "SYNTHETIC_SECRET" in result.stdout + result.stderr:
            raise AssertionError("Source content leaked")
        if result.returncode != status:
            raise AssertionError((args, result.returncode, result.stdout, result.stderr))
        return result

    sample = work / "example.py"
    for content in (
        b'x = 1 is 2  # SYNTHETIC_SECRET\n',
        b'# coding: SYNTHETIC_SECRET\n',
        b'def SYNTHETIC_SECRET(:\n',
        b'\xff\xff',
        b' ' * (2 * 1024 * 1024 + 1),
    ):
        sample.write_bytes(content)
        run("check-syntax.py", sample, status=1)
    sample.write_text("raise RuntimeError('never execute')\n")
    run("check-syntax.py", sample)
    link = work / "link.py"
    link.symlink_to(sample)
    run("check-syntax.py", link, status=1)
    run("check-syntax.py", work, status=1)
    run("check-syntax.py", status=2)
    verify = "verify-python.py"
    run(verify, "--check", status=2)
    run(verify, "--test", status=2)
    (work / "src").mkdir()
    (work / ".python-version").write_text("3.12\n")
    (work / "uv.lock").touch()
    project = work / "pyproject.toml"
    project.write_text(
        '[project]\nrequires-python = ">=3.11"\n[build-system]\nbuild-backend = "hatchling.build"\n'
        '[tool.ruff]\n[tool.mypy]\n[tool.pytest.ini_options]\n'
    )
    (work / "conftest.py").write_text("raise RuntimeError('SYNTHETIC_SECRET')\n")

    def snapshot():
        return {p: p.read_bytes() for p in work.rglob("*") if p.is_file()}

    before = snapshot()
    plan = json.loads(run(verify).stdout)
    assert json.loads(run(verify, "--plan").stdout) == plan
    assert before == snapshot()
    assert plan["dependencies"] == ["uv.lock"] and plan["layout"] == "src"
    assert plan["requires_python"] == ">=3.11" and plan["python_version"] == "3.12"
    assert plan["backend"] == "hatchling.build" and len(plan["check"]) == 3
    assert "pytest" in plan["test"][0]
    project.write_text("[tool.invalid")
    run(verify, status=2)
    project.unlink()
    tests = work / "tests"
    tests.mkdir()
    target = tests / "test_worker.py"
    shutil.copyfile(ROOT / "fixtures/python/test_worker.py", target)
    result = run(verify, "--test")
    assert "Ran 2 tests" in result.stderr
    target.write_text("def test_wrong():\n    assert False\n")
    run(verify, "--test", status=2)
    run(verify, "--test", "--runner", "unittest", status=1)
    target.write_text(target.read_text() + "import unittest\nclass Smoke(unittest.TestCase):\n"
                      "    def test_ok(self): pass\n")
    run(verify, "--test", status=2)
    for name, config in (
        ("requirements-dev.txt", "pytest>=8"),
        ("setup.cfg", "[tool:pytest]"),
        ("pyproject.toml", '[project.optional-dependencies]\ntest = ["pytest>=8"]'),
        ("pyproject.toml", '[dependency-groups]\nci = ["pytest"]'),
    ):
        path = work / name
        path.write_text(config)
        assert json.loads(run(verify).stdout)["runner"] == "pytest"
        path.unlink()
    assert json.loads(run(verify, "--runner", "pytest").stdout)["runner"] == "pytest"
    target.write_text("raise RuntimeError('failed fixture')\n")
    run(verify, "--test", "--runner", "unittest", status=1)


if __name__ == "__main__":
    for path in sys.argv[1:]:
        with tempfile.TemporaryDirectory() as temp:
            exercise(Path(path).resolve(), Path(temp))
            print("Python helper and worker fixtures passed for", path)
