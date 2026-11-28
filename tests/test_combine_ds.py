import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HARNESS = ROOT / "harness"
BROWSER = ROOT / "browser"
ENV = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1"}


def run(*args, cwd=ROOT, env=None):
    return subprocess.run([sys.executable, *args], cwd=cwd, env=env or ENV,
                          capture_output=True, text=True, encoding="utf-8", timeout=60)


class CombineDSContracts(unittest.TestCase):
    def test_harness_layout_and_stages(self):
        self.assertTrue((HARNESS / "AGENTS.md").is_file())
        self.assertFalse((HARNESS / "agents").exists())
        self.assertFalse((HARNESS / "hooks").exists())
        workflow = (HARNESS / "skills" / "combine-workflow" / "SKILL.md").read_text(encoding="utf-8")
        for stage in ("Evidence and problem analysis", "Architecture analysis/creation",
                      "Minimal skeleton", "Build-up", "Verification"):
            self.assertIn(stage, workflow)
        for name in ("combine-workflow", "combine-verify", "combine-memory", "combine-triz"):
            self.assertTrue((HARNESS / "skills" / name / "SKILL.md").is_file())
        all_text = "\n".join(p.read_text(encoding="utf-8") for p in HARNESS.rglob("*") if p.is_file())
        self.assertNotIn("claude-sonnet", all_text)
        self.assertNotIn("effort:", all_text)
        self.assertIn("proposal, not installed", (HARNESS / "optional" / "INKLING-MCP.md").read_text(encoding="utf-8"))

    def test_browser_blocks_are_staged_and_honest(self):
        for name in ("START.md", "WORKFLOW.md", "TRIZ.md", "VERIFY.md", "STATE.md", "README.md"):
            self.assertTrue((BROWSER / name).is_file())
        self.assertFalse((BROWSER / "install.py").exists())
        self.assertFalse((BROWSER / "AGENTS.md").exists())
        start = (BROWSER / "START.md").read_text(encoding="utf-8")
        self.assertIn("pinned remote or manual", start)
        self.assertIn("failed or partial fetch", start)
        self.assertIn("Do not request or fetch all modules preemptively", start)
        self.assertNotIn("/main/", start)
        for name in ("WORKFLOW.md", "TRIZ.md", "VERIFY.md", "STATE.md"):
            self.assertIn(f"/rekc2004/combine-ds/v0.1.0-rc.1/browser/{name}", start)
        self.assertIn("Combine TRIZ off", start)
        workflow = (BROWSER / "WORKFLOW.md").read_text(encoding="utf-8")
        self.assertIn("Architecture analysis/creation", workflow)
        self.assertIn("Do not pretend to search my repository", workflow)
        verify = (BROWSER / "VERIFY.md").read_text(encoding="utf-8")
        self.assertIn("Never claim you executed them in the browser", verify)
        self.assertIn("Checked by execution", verify)

    def test_harness_global_install_and_triz_off(self):
        with tempfile.TemporaryDirectory() as d:
            home = Path(d) / "home"
            home.mkdir()
            agents = home / "AGENTS.md"
            agents.write_text("# Owner rules\nKeep this.\n", encoding="utf-8")
            installer = str(HARNESS / "install.py")
            env = dict(ENV, DSH_HOME=str(home))

            def install(*extra):
                return run(installer, "--user", *extra, env=env)

            planned = install("--dry-run")
            self.assertEqual(planned.returncode, 0, planned.stdout + planned.stderr)
            self.assertEqual(agents.read_text(encoding="utf-8"), "# Owner rules\nKeep this.\n")
            self.assertFalse((home / "skills" / "combine-workflow").exists())
            installed = install()
            self.assertEqual(installed.returncode, 0, installed.stdout + installed.stderr)
            self.assertIn("Keep this.", agents.read_text(encoding="utf-8"))
            self.assertIn("combine-deepseek:begin", agents.read_text(encoding="utf-8"))
            self.assertEqual(install("--check").returncode, 0)
            for name in ("combine-workflow", "combine-verify", "combine-memory", "combine-triz"):
                text = (home / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
                self.assertNotIn("{{COMBINE_ROOT}}", text)
            disabled = install("--without", "triz")
            self.assertEqual(disabled.returncode, 0, disabled.stdout + disabled.stderr)
            self.assertFalse((home / "skills" / "combine-triz").exists())
            self.assertEqual(install("--without", "triz", "--check").returncode, 0)
            manifest = home / "combine" / "install.json"
            self.assertTrue(manifest.is_file())
            self.assertNotIn("combine-triz", json.loads(manifest.read_text(encoding="utf-8"))["files"])
            manifest.write_text("{broken", encoding="utf-8")
            before = agents.read_bytes()
            rejected = install()
            self.assertNotEqual(rejected.returncode, 0)
            self.assertEqual(agents.read_bytes(), before)

    def test_harness_project_install_preserves_owner_files(self):
        with tempfile.TemporaryDirectory() as d:
            project = Path(d)
            (project / "AGENTS.md").write_text("project owner data\n", encoding="utf-8")
            (project / "PROJECT.md").write_text("private project memory\n", encoding="utf-8")
            installer = str(HARNESS / "install.py")
            result = run(installer, "--target", str(project))
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual((project / "PROJECT.md").read_text(encoding="utf-8"), "private project memory\n")
            self.assertIn("project owner data", (project / "AGENTS.md").read_text(encoding="utf-8"))
            self.assertEqual(run(installer, "--target", str(project), "--check").returncode, 0)
            skill = (project / ".dsh" / "skills" / "combine-memory" / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn(".dsh/combine/tools/registry.py", skill)

    def test_harness_graph_is_on_demand_and_queryable(self):
        with tempfile.TemporaryDirectory() as d:
            project = Path(d)
            (project / "a.py").write_text("def build():\n    return 1\n", encoding="utf-8")
            result = run(str(HARNESS / "graph" / "build.py"), cwd=project)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertTrue((project / ".dsh" / "combine" / "graph.json").is_file())
            self.assertFalse((project / ".claude").exists())
            query = run(str(HARNESS / "graph" / "query.py"), "find", "build", cwd=project)
            self.assertEqual(query.returncode, 0, query.stdout + query.stderr)
            self.assertIn("a.py:1", query.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
