"""Tests for the guard hook and triage checks. Run: python3 -m unittest discover -s tests"""

import importlib.util
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem.replace("-", "_"), path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


guard = load(ROOT / "hooks" / "guard.py")
triage = load(ROOT / "scripts" / "argo-triage.py")


def asks(command):
    return any(guard.check(s) for s in guard.segments(command))


class GuardTest(unittest.TestCase):
    def test_asks(self):
        for command in [
            "argocd app delete web",
            "argocd --grpc-web app delete web --cascade=false",
            "argocd appset delete fleet",
            "argocd app sync web --prune",
            "argocd app rollback web 3",
            "argocd cluster rm https://example.invalid",
            "argocd admin import - < backup.yaml",
            "argo delete -n ci --all",
            "argo -n ci terminate build-abc",
            "argo archive delete 1234",
            "argo retry build-abc",
            "argo resume build-abc",
            "argo node set build-abc --phase Succeeded",
            "argocd app actions run web restart --kind Deployment",
            "kubectl delete deploy,rollouts --all",
            "kubectl delete pvc data-eventbus-default-js-0 -n ci",
            "nats stream purge default",
            "kubectl argo rollouts terminate analysisrun web-1",
            "kubectl argo rollouts promote web --full",
            "kubectl argo rollouts abort web -n shop",
            "kubectl-argo-rollouts undo web",
            "kubectl -n argocd delete application web",
            "kubectl delete crd applications.argoproj.io",
            "kubectl delete ns argo-events",
            "kubectl delete -f install.yaml",
            "kubectl delete -fmanifest.yaml",
            "kubectl delete -koverlays/prod",
            "helm rollback prod-argocd 1",
            "kubectl delete ns argo",
            "kubectl delete namespace argocd2",
            "helm uninstall argocd2",
            "helm rollback prod-argocd12-previous 1",
            "kubectl delete ns argo42",
            "kubectl -n argocd patch app web --type merge -p '{\"metadata\":{\"finalizers\":null}}'",
            "helm upgrade argo-cd argo/argo-cd -n argocd",
            "helm -n argo uninstall argo-workflows",
            "cd /tmp && argocd app delete web",
            "echo ok; kubectl delete rollout web",
            "KUBECONFIG=x /usr/local/bin/kubectl delete workflows --all",
            "kubectl get app -o name | xargs kubectl delete -n argocd application",
        ]:
            with self.subTest(command):
                self.assertTrue(asks(command))

    def test_silent(self):
        for command in [
            "argocd app list",
            "argocd app sync web",
            "argocd app get web -o yaml",
            "argo list -A",
            "argo lint workflow.yaml",
            "kubectl argo rollouts get rollout web --watch",
            "kubectl get applications -A",
            "kubectl delete pod nginx",
            "kubectl delete pod cargo-worker",
            "helm upgrade cargo ./chart",
            "helm uninstall cargo2",
            "kubectl delete namespace embargo2",
            "kubectl delete rollout web --dry-run=server",
            "argocd app delete --help",
            "helm template argo-cd argo/argo-cd",
            "git commit -m 'argocd app delete docs'",
            "grep -r 'kubectl delete app' docs/",
        ]:
            with self.subTest(command):
                self.assertFalse(asks(command))

    def test_hook_output(self):
        run = subprocess.run([sys.executable, str(ROOT / "hooks" / "guard.py")], capture_output=True, text=True,
                             input=json.dumps({"tool_input": {"command": "argocd app delete web"}}), check=True)
        self.assertEqual(json.loads(run.stdout)["hookSpecificOutput"]["permissionDecision"], "ask")

    def test_bad_input_is_ignored(self):
        run = subprocess.run([sys.executable, str(ROOT / "hooks" / "guard.py")], capture_output=True, text=True,
                             input="not json", check=True)
        self.assertEqual(run.stdout, "")


@unittest.skipUnless(shutil.which("uv"), "uv is not installed")
class LintTest(unittest.TestCase):
    EXAMPLES = Path(__file__).parent / "examples"

    def run_lint(self, name):
        return subprocess.run(["uv", "run", "--script", str(ROOT / "scripts" / "argo-lint.py"), "--strict",
                               str(self.EXAMPLES / name)], capture_output=True, text=True)

    def test_bad_manifests_are_reported(self):
        run = self.run_lint("bad.yaml")
        self.assertEqual(run.returncode, 1, run.stderr)
        for rule in ["cd-destination", "appset-templated-project", "wf-removed-field", "wf-injection",
                     "ro-strategy", "ar-unbounded", "ev-sns-signature", "ev-retry-ignored"]:
            self.assertIn(rule, run.stdout)

    def test_malformed_objects_do_not_stop_the_batch(self):
        run = self.run_lint("malformed.yaml")
        self.assertEqual(run.returncode, 1, run.stderr)
        self.assertEqual(run.stdout.count("error invalid-shape"), 6, run.stdout)
        self.assertIn("Application/after-errors: error cd-destination", run.stdout)
        self.assertNotIn("Traceback", run.stderr)

    def test_nested_errors_identify_the_field_and_continue(self):
        run = self.run_lint("nested.yaml")
        self.assertEqual(run.returncode, 1, run.stderr)
        for field in ("syncPolicy.syncOptions[0]", "templates[0].dag.tasks[1]",
                      "strategy.canary.steps[0].setHeaderRoute.name",
                      "webhook.orders", "dependencies[0].filters.data[0].value"):
            self.assertIn("spec." + field, run.stdout)
        self.assertIn("Application/after-nested: error cd-destination", run.stdout)

    def test_good_manifests_are_clean(self):
        run = self.run_lint("good.yaml")
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)


class TriageTest(unittest.TestCase):
    def test_application(self):
        ok = {"status": {"sync": {"status": "Synced"}, "health": {"status": "Healthy"}}}
        self.assertIsNone(triage.application(ok))
        ok["status"]["conditions"] = [{"type": "ComparisonError", "message": "boom"}]
        self.assertIn("boom", triage.application(ok))

    def test_rollout_and_workflow(self):
        self.assertIsNone(triage.rollout({"status": {"phase": "Healthy"}}))
        self.assertIn("aborted", triage.rollout({"status": {"phase": "Degraded", "abort": True}}))
        self.assertIsNone(triage.workflow({"status": {"phase": "Succeeded"}}))
        self.assertIn("Failed", triage.workflow({"status": {"phase": "Failed"}}))

    def test_conditions_and_pod(self):
        self.assertIsNone(triage.conditions({"status": {"conditions": [{"type": "Deployed", "status": "True"}]}}))
        self.assertIn("Deployed", triage.conditions({"status": {"conditions": [{"type": "Deployed", "status": "False"}]}}))
        self.assertIsNone(triage.pod({"status": {"phase": "Running", "containerStatuses": [{"ready": True}]}}))
        self.assertIsNotNone(triage.pod({"status": {"phase": "Pending"}}))


if __name__ == "__main__":
    unittest.main()
