"""Checks for the v1.1.0 port: agents, references, versions and untouched hooks."""
import hashlib
import importlib.util
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "devgio-agentkit"
NEW_AGENTS = [
    "mobile-app-engineer", "database-server-ops-engineer", "security-operations-defender",
    "authorized-security-tester", "business-writer", "ai-assurance-lead",
]

# SHA-256 of the 1.0.0 hook files at f411bcf, LF-normalized. Update deliberately if hooks change.
HOOK_HASHES = {
    "hooks/hooks.json": "21023cb617855f385475e455d91982124ff48066ddaebe576128df1270cc8568",
    "scripts/hooks/pre-tool-guard.mjs": "698ba16e83dcce86430511eab77d0fdd953d51e1fa49ff03f439b8c01b0f669f",
    "scripts/hooks/session-start.mjs": "14ce5933ba5563663bfdd010f76f09c40c98471b9c560b38318a75bb841058fd",
    "scripts/hooks/stop-verify-gate.mjs": "9a960e2ce836d66596d99e4971e77d164d83ba108ed668bb858c09d415d3f326",
}


def load_agents_src():
    spec = importlib.util.spec_from_file_location("agents_src", ROOT / "scripts" / "agents_src.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    block = text.split("---", 2)[1]
    out = {}
    for line in block.strip().splitlines():
        key, _, value = line.partition(":")
        out[key.strip()] = value.strip()
    return out


def split_tools(value: str) -> list[str]:
    return [t.strip() for t in value.split(",") if t.strip()]


class V11Port(unittest.TestCase):
    def test_agent_count(self):
        files = list((ROOT / "agents").glob("*.md"))
        names = [a["name"] for a in load_agents_src().AGENTS]
        self.assertEqual(len(files), len(names))
        self.assertGreaterEqual(len(files), 32)

    def test_new_agents_exist(self):
        for name in NEW_AGENTS:
            with self.subTest(agent=name):
                self.assertTrue((ROOT / "agents" / f"{name}.md").is_file())

    def test_authorized_tester_has_no_shell(self):
        fm = frontmatter(ROOT / "agents" / "authorized-security-tester.md")
        self.assertNotIn("Bash", split_tools(fm["tools"]))
        self.assertNotIn("PowerShell", split_tools(fm["tools"]))
        self.assertIn("Bash", split_tools(fm["disallowedTools"]))
        self.assertNotIn("Edit", split_tools(fm["tools"]))
        self.assertNotIn("WebFetch", split_tools(fm["tools"]))
        self.assertNotIn("proactively", fm["description"].lower())

    def test_defender_is_not_proactive(self):
        fm = frontmatter(ROOT / "agents" / "security-operations-defender.md")
        self.assertNotIn("proactively", fm["description"].lower())

    def test_references_exist_and_are_linked(self):
        linked = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8") + (SKILL_DIR / "references" / "00-routing.md").read_text(encoding="utf-8")
        for n in range(13, 20):
            files = list((SKILL_DIR / "references").glob(f"{n}-*.md"))
            with self.subTest(reference=n):
                self.assertEqual(len(files), 1)
                self.assertIn(files[0].name, linked)

    def test_templates_folder_mentioned(self):
        self.assertTrue((SKILL_DIR / "assets" / "templates").is_dir())
        self.assertIn("assets/templates", (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8"))

    def test_versions_match(self):
        plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
        skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        m = re.search(r'^\s+version:\s*"([^"]+)"', skill, re.M)
        self.assertIsNotNone(m)
        self.assertEqual(plugin, m.group(1))
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(market["metadata"]["version"], plugin)
        self.assertEqual(market["plugins"][0]["version"], plugin)
        gem = json.loads((ROOT / "gemini-extension.json").read_text(encoding="utf-8"))
        self.assertEqual(gem["version"], plugin)

    def test_hooks_unchanged(self):
        for rel, expected in HOOK_HASHES.items():
            with self.subTest(file=rel):
                data = (ROOT / rel).read_bytes().replace(b"\r\n", b"\n")
                self.assertEqual(hashlib.sha256(data).hexdigest(), expected)

    def test_license_is_mit(self):
        first = (ROOT / "LICENSE").read_text(encoding="utf-8").splitlines()[0]
        self.assertIn("MIT", first)


if __name__ == "__main__":
    unittest.main()
