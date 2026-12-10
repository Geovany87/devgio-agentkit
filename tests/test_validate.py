"""Tests for scripts/validate.py: the real repo passes, and broken copies fail."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IGNORE = shutil.ignore_patterns(".git", ".worktrees", "__pycache__", "node_modules")


def run_validate(root: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(root / "scripts" / "validate.py")],
        cwd=root, capture_output=True, text=True, encoding="utf-8",
    )


class ValidateRepo(unittest.TestCase):
    def test_repository_is_valid(self):
        res = run_validate(ROOT)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)


class ValidateCatchesProblems(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.repo = self.tmp / "repo"
        shutil.copytree(ROOT, self.repo, ignore=IGNORE)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def assertFailsWith(self, text):
        res = run_validate(self.repo)
        self.assertEqual(res.returncode, 1, res.stdout)
        self.assertIn(text, res.stdout)

    def test_agent_with_permission_mode_is_rejected(self):
        f = self.repo / "agents" / "triage-router.md"
        f.write_text(f.read_text(encoding="utf-8").replace("model: haiku", "model: haiku\npermissionMode: plan"), encoding="utf-8")
        self.assertFailsWith("ignored for plugin agents")

    def test_unquoted_colon_in_description_is_rejected(self):
        f = self.repo / "agents" / "triage-router.md"
        lines = f.read_text(encoding="utf-8").split("\n")
        lines[2] = "description: Bad: unquoted colon. Use never."
        f.write_text("\n".join(lines), encoding="utf-8")
        self.assertFailsWith("not valid YAML")

    def test_skill_name_must_match_folder(self):
        f = self.repo / "skills" / "quote" / "SKILL.md"
        f.write_text(f.read_text(encoding="utf-8").replace("name: quote", "name: quotes"), encoding="utf-8")
        self.assertFailsWith("must match folder")

    def test_broken_reference_link(self):
        f = self.repo / "skills" / "devgio-agentkit" / "SKILL.md"
        f.write_text(f.read_text(encoding="utf-8") + "\n[x](references/missing.md)\n", encoding="utf-8")
        self.assertFailsWith("broken relative link")

    def test_version_mismatch(self):
        f = self.repo / ".claude-plugin" / "marketplace.json"
        current = json.loads((self.repo / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
        f.write_text(f.read_text(encoding="utf-8").replace(f'"version": "{current}"', '"version": "9.9.9"', 1), encoding="utf-8")
        self.assertFailsWith("version")

    def test_secret_detection(self):
        (self.repo / "docs" / "leak.md").write_text("token ghp_" + "A" * 36, encoding="utf-8")
        self.assertFailsWith("looks like it contains a secret")

    def test_too_few_evals(self):
        f = self.repo / "skills" / "devgio-agentkit" / "evals" / "trigger-evals.json"
        f.write_text('{"should_trigger": ["a"], "should_not_trigger": []}', encoding="utf-8")
        self.assertFailsWith("need >=4 should_trigger")


class GeneratedFilesAreCurrent(unittest.TestCase):
    def test_agents_match_source(self):
        res = subprocess.run([sys.executable, str(ROOT / "scripts" / "agents_src.py"), "--check"],
                             capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stdout)

    def test_agents_mirror_current(self):
        res = subprocess.run([sys.executable, str(ROOT / "scripts" / "sync_mirrors.py"), "--check"],
                             capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stdout)


if __name__ == "__main__":
    unittest.main()
