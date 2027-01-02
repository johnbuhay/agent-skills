"""Exercise the registered packages in a clean Claude Code configuration."""

import json
import os
import re
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def run(*args, cwd, env, success=True):
    result = subprocess.run(args, cwd=cwd, env=env, capture_output=True, text=True)
    if (result.returncode == 0) != success:
        raise SystemExit(f"{args} exited {result.returncode}\n{result.stdout}{result.stderr}")
    return result.stdout + (result.stderr if not success else "")


def check_chart(package, env):
    chart = package / "skills/x-helm-style/assets/chart-skeleton"
    missing = run("helm", "template", "test", ".", cwd=chart, env=env, success=False)
    if "image.repository" not in missing:
        raise SystemExit(missing)
    for case in ("default", "ingress"):
        values = f"ci/{case}-values.yaml"
        run("helm", "lint", "--strict", ".", "-f", values, cwd=chart, env=env)
        rendered = run("helm", "template", "test", ".", "-f", values, cwd=chart, env=env)
        if "kind: Deployment" not in rendered or ("kind: Ingress" in rendered) != (case == "ingress"):
            raise SystemExit(f"Unexpected resources for {case}")
    print("Helm required value, default and ingress fixtures passed")


def check_load(paths, cwd, env):
    flags = [arg for path in paths for arg in ("--plugin-dir", str(path))]
    data = run("claude", *flags, "plugin", "list", "--json", cwd=cwd, env=env)
    enabled = {p["id"] for p in json.loads(data) if p["enabled"]}
    for path in paths:
        if path.name + "@inline" not in enabled:
            raise SystemExit(f"Missing plugin {path}")
    print("Loaded", ", ".join(p.name for p in paths))


def check_go(package, env):
    skill = package / "skills/go-development"
    entry = (skill / "SKILL.md").read_text()
    refs = set(re.findall(r"references/[a-z-]+\.md", entry))
    bundled = {str(p.relative_to(skill)) for p in (skill / "references").glob("*.md")}
    if refs != bundled or not refs:
        raise SystemExit(f"Check Go skill references: {refs ^ bundled}")
    if "go-development:go-development" not in (package / "agents/go-developer.md").read_text():
        raise SystemExit("Missing Go skill invocation")
    for script in (skill / "scripts/verify-go.sh", *sorted((package / "tests").glob("*.sh"))):
        run("bash", "-n", script, cwd=package, env=env)
    module_cache = subprocess.check_output(["go", "env", "GOMODCACHE"], text=True).strip()
    go_env = dict(env, GOMODCACHE=module_cache, GOTOOLCHAIN="local", GOWORK="off")
    for script in ("test-examples.sh", "test-verification.sh"):
        subprocess.run(["bash", package / "tests" / script], cwd=package, env=go_env, check=True)


def check_install(work, env, catalog, packages):
    """Use a separate configuration so installed plugins cannot mask inline loading."""
    config = work / "installed"
    isolated = dict(env, CLAUDE_CONFIG_DIR=str(config))
    run("claude", "plugin", "marketplace", "add", ROOT, cwd=work, env=isolated)
    for package in packages:
        name = f"{package.name}@{catalog['name']}"
        run("claude", "plugin", "install", name, cwd=work, env=isolated)
    plugins = json.loads(run("claude", "plugin", "list", "--json", cwd=work, env=isolated))
    enabled = {p["id"]: p for p in plugins if p["enabled"]}
    for package in packages:
        name = f"{package.name}@{catalog['name']}"
        version = json.loads((package / ".claude-plugin/plugin.json").read_text())["version"]
        if enabled.get(name, {}).get("version") != version:
            raise SystemExit(f"Installation failed for {name} {version}")
        installed = Path(enabled[name]["installPath"])
        for path in package.rglob("*"):
            if path.is_file() and "__pycache__" not in path.parts:
                copy = installed / path.relative_to(package)
                if not copy.is_file() or copy.read_bytes() != path.read_bytes():
                    raise SystemExit(f"Missing or changed installed resource: {copy}")
        print(f"Verified installed files for {name} {version}")


def check_migration_and_python(work, env):
    skill = work / "python-development/skills/python-development"
    inspector = work / "agent-skill-engineering/skills/skill-migration/scripts/inspect.mjs"
    report = json.loads(run("node", inspector, skill, cwd=work, env=env))
    refs = {entry["path"] for entry in report["files"] if entry["path"].startswith("references/")}
    if not refs or refs != set(re.findall(r"references/[a-z-]+\.md", (skill / "SKILL.md").read_text())):
        raise SystemExit("Python reference mismatch")
    source = work / "sample.py"
    check = ("python3", "-I", "-B", skill / "scripts/check-syntax.py", source)
    source.write_text("raise RuntimeError('must never execute')\n")
    run(*check, cwd=work, env=env)
    source.write_text("def invalid(:\n")
    error = run(*check, cwd=work, env=env, success=False)
    if "sample.py:1:" not in error:
        raise SystemExit("Missing syntax diagnostic")
    subprocess.run(["python3", "-I", "-B", ROOT / "scripts/test-python-tools.py",
                    ROOT / "skills/python-development", skill], check=True, cwd=work, env=env)
    print("Packaged migration inspector and Python syntax fixtures passed")


def main():
    for tool in ("claude", "helm", "uv", "go", "bash", "node"):
        if not shutil.which(tool):
            raise SystemExit(f"Missing {tool} on PATH")
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        env = dict(PATH=os.environ["PATH"], HOME=tmp, CLAUDE_CONFIG_DIR=str(work / "config"),
                   KUBECONFIG=os.devnull, UV_CACHE_DIR=os.environ.get("UV_CACHE_DIR", str(Path.home() / ".cache/uv")))
        catalog = ROOT / ".claude-plugin/marketplace.json"
        run("claude", "plugin", "validate", ROOT, cwd=work, env=env)
        packages = []
        marketplace = json.loads(catalog.read_text())
        for entry in marketplace["plugins"]:
            package = work / entry["name"]
            shutil.copytree(ROOT / entry["source"], package, symlinks=True)
            manifest = json.loads((package / ".claude-plugin/plugin.json").read_text())
            for key in ("name", "description"):
                if entry[key] != manifest[key]:
                    raise SystemExit(f"{package.name}: inconsistent {key}")
            run("claude", "plugin", "validate", package, cwd=work, env=env)
            check_load([package], work, env)
            packages.append(package)
        check_load(packages, work, env)
        check_install(work, env, marketplace, packages)
        subprocess.run(["python3", ROOT / "scripts/test-plugin-behavior.py"],
                       cwd=work, env=env, check=True)
        subprocess.run(["uv", "run", "--script", ROOT / "scripts/check-skills.py",
                        work / "go-development/skills/go-development/SKILL.md"],
                       cwd=work, env=env, check=True)
        if os.environ.get("WORKSPACE_PLUGINS"):
            extras = sorted(p.parent.parent for p in Path(os.environ["WORKSPACE_PLUGINS"]).resolve()
                            .glob("*/.claude-plugin/plugin.json"))
            if not extras:
                raise SystemExit("No workspace plugins found")
            check_load(packages + extras, work, env)
        if os.environ.get("LIVE_PLUGIN_TESTS") == "1":
            live_env = dict(env, ANTHROPIC_API_KEY=os.environ.get("ANTHROPIC_API_KEY", ""))
            subprocess.run(["python3", ROOT / "scripts/plugin-behavior.py", *packages],
                           cwd=work, env=live_env, check=True)
        check_migration_and_python(work, env)
        check_go(work / "go-development", env)
        check_chart(work / "silent-cartographer", env)
        subprocess.run(["python3", "-B", "tests/test_scripts.py"], cwd=work / "argoproj",
                       env=env, check=True)


if __name__ == "__main__":
    main()
