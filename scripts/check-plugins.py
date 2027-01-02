"""Exercise the registered packages in a clean Claude Code configuration."""

import json
import os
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


def main():
    for tool in ("claude", "helm", "uv"):
        if not shutil.which(tool):
            raise SystemExit(f"Missing {tool} on PATH")
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        env = dict(PATH=os.environ["PATH"], HOME=tmp, CLAUDE_CONFIG_DIR=str(work / "config"),
                   KUBECONFIG=os.devnull, UV_CACHE_DIR=os.environ.get("UV_CACHE_DIR", str(Path.home() / ".cache/uv")))
        catalog = ROOT / ".claude-plugin/marketplace.json"
        run("claude", "plugin", "validate", ROOT, cwd=work, env=env)
        packages = []
        for entry in json.loads(catalog.read_text())["plugins"]:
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
        check_chart(work / "silent-cartographer", env)
        subprocess.run(["python3", "-B", "tests/test_scripts.py"], cwd=work / "argoproj",
                       env=env, check=True)


if __name__ == "__main__":
    main()
