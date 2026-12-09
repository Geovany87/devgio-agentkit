#!/usr/bin/env python3
"""Validate the DevGio AgentKit plugin: manifests, skills, agents, hooks, evals,
links, version consistency and obvious secrets. Exit 0 when clean, 1 otherwise.

Usage: python scripts/validate.py [--json]
Requires PyYAML.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MODELS = {"opus", "sonnet", "haiku", "inherit", "fable"}
PLUGIN_IGNORED_AGENT_KEYS = {"permissionMode", "hooks", "mcpServers", "initialPrompt"}
KNOWN_AGENT_KEYS = {
    "name", "description", "tools", "disallowedTools", "model", "permissionMode", "maxTurns",
    "autoCompactWindow", "skills", "mcpServers", "hooks", "memory", "background", "omitClaudeMd",
    "effort", "isolation", "color", "initialPrompt", "experimental",
}
KNOWN_SKILL_KEYS = {
    "name", "description", "when_to_use", "argument-hint", "arguments", "disable-model-invocation",
    "user-invocable", "allowed-tools", "disallowed-tools", "model", "effort", "context", "agent",
    "background", "hooks", "paths", "shell", "metadata", "license", "compatibility",
}
SECRET_PATTERNS = [
    re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{40,}"),
    re.compile(r"sk-(ant-|proj-)?[A-Za-z0-9_-]{30,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{20,}"),
]
TEXT_SUFFIXES = {".md", ".json", ".py", ".mjs", ".js", ".ps1", ".sh", ".yml", ".yaml", ".toml", ".svg", ".txt", ".mdc"}
SKIP_DIRS = {".git", ".worktrees", "node_modules", "__pycache__", ".venv"}


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.counts: dict[str, int] = {}

    def err(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)


def rel(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()


def load_json(path: Path, rep: Report) -> dict | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        rep.err(f"{rel(path)}: missing")
    except json.JSONDecodeError as exc:
        rep.err(f"{rel(path)}: invalid JSON ({exc})")
    return None


def split_frontmatter(path: Path, rep: Report) -> tuple[dict, str] | None:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        rep.err(f"{rel(path)}: must start with '---' frontmatter")
        return None
    end = text.find("\n---", 4)
    if end == -1:
        rep.err(f"{rel(path)}: unterminated frontmatter")
        return None
    try:
        meta = yaml.safe_load(text[4:end]) or {}
    except yaml.YAMLError as exc:
        rep.err(f"{rel(path)}: frontmatter is not valid YAML ({exc.__class__.__name__}); quote values containing ': '")
        return None
    if not isinstance(meta, dict):
        rep.err(f"{rel(path)}: frontmatter must be a mapping")
        return None
    return meta, text[end + 4 :].lstrip("\n")


def check_manifests(rep: Report) -> str | None:
    plugin = load_json(ROOT / ".claude-plugin" / "plugin.json", rep)
    market = load_json(ROOT / ".claude-plugin" / "marketplace.json", rep)
    version = None
    if plugin:
        for key in ("name", "version", "description", "license"):
            if not plugin.get(key):
                rep.err(f".claude-plugin/plugin.json: '{key}' required by this project")
        if plugin.get("name") and not NAME_RE.match(plugin["name"]):
            rep.err(".claude-plugin/plugin.json: name must be kebab-case")
        if not isinstance(plugin.get("author"), dict) or not plugin["author"].get("name"):
            rep.err(".claude-plugin/plugin.json: author must be an object with a name")
        version = plugin.get("version")
    if market:
        if not market.get("name") or not isinstance(market.get("owner"), dict) or not market["owner"].get("name"):
            rep.err(".claude-plugin/marketplace.json: needs name and owner.name")
        entries = market.get("plugins") or []
        if not entries:
            rep.err(".claude-plugin/marketplace.json: plugins[] is empty")
        for entry in entries:
            if not entry.get("name") or not entry.get("source"):
                rep.err(".claude-plugin/marketplace.json: each plugin needs name and source")
            if plugin and entry.get("name") == plugin.get("name") and entry.get("version") not in (None, version):
                rep.err(f"marketplace.json version {entry.get('version')} != plugin.json {version}")
        if market.get("metadata", {}).get("version") not in (None, version):
            rep.err("marketplace.json metadata.version != plugin.json version")
    gem = ROOT / "gemini-extension.json"
    if gem.exists():
        g = load_json(gem, rep)
        if g and g.get("version") != version:
            rep.err(f"gemini-extension.json version {g.get('version')} != plugin.json {version}")
    return version


def check_links(path: Path, body: str, rep: Report) -> None:
    for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", body):
        if re.match(r"^[a-z]+:", target):
            continue
        if not (path.parent / target).exists():
            rep.err(f"{rel(path)}: broken relative link '{target}'")


def check_plugin_root_refs(path: Path, body: str, rep: Report) -> None:
    for ref in re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([^`\s\"')]+)", body):
        if "<" in ref:
            continue
        if not (ROOT / ref).exists():
            rep.err(f"{rel(path)}: references missing plugin file '{ref}'")


def check_skills(rep: Report, version: str | None) -> None:
    skills_dir = ROOT / "skills"
    dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir())
    rep.counts["skills"] = len(dirs)
    for d in dirs:
        skill = d / "SKILL.md"
        if not skill.exists():
            rep.err(f"{rel(d)}: missing SKILL.md")
            continue
        parsed = split_frontmatter(skill, rep)
        if not parsed:
            continue
        meta, body = parsed
        unknown = set(meta) - KNOWN_SKILL_KEYS
        if unknown:
            rep.warn(f"{rel(skill)}: unknown frontmatter keys {sorted(unknown)}")
        name = meta.get("name")
        if name != d.name:
            rep.err(f"{rel(skill)}: name '{name}' must match folder '{d.name}'")
        if not name or not NAME_RE.match(str(name)) or len(str(name)) > 64:
            rep.err(f"{rel(skill)}: name must be lowercase-hyphen, max 64 chars")
        desc = meta.get("description")
        if not isinstance(desc, str) or len(desc.strip()) < 40:
            rep.err(f"{rel(skill)}: description missing or too short")
        elif len(desc) > 1024:
            rep.err(f"{rel(skill)}: description is {len(desc)} chars (portable limit 1024)")
        lines = body.count("\n") + 1
        if lines > 500:
            rep.err(f"{rel(skill)}: body is {lines} lines (keep under 500)")
        if not meta.get("license"):
            rep.err(f"{rel(skill)}: license missing")
        mver = (meta.get("metadata") or {}).get("version")
        if mver is not None and mver != version:
            rep.err(f"{rel(skill)}: metadata.version {mver} != plugin {version}")
        check_links(skill, body, rep)
        check_plugin_root_refs(skill, body, rep)
        for ref in (d / "references").glob("*.md") if (d / "references").exists() else []:
            check_links(ref, ref.read_text(encoding="utf-8"), rep)
        evals = d / "evals" / "trigger-evals.json"
        if not meta.get("disable-model-invocation"):
            data = load_json(evals, rep) if evals.exists() else None
            if data is None:
                rep.err(f"{rel(d)}: model-invocable skill needs evals/trigger-evals.json")
            else:
                pos, neg = data.get("should_trigger") or [], data.get("should_not_trigger") or []
                if len(pos) < 4 or len(neg) < 2:
                    rep.err(f"{rel(evals)}: need >=4 should_trigger and >=2 should_not_trigger (have {len(pos)}/{len(neg)})")
                rep.counts["eval_prompts"] = rep.counts.get("eval_prompts", 0) + len(pos) + len(neg)


def check_agents(rep: Report) -> None:
    files = sorted((ROOT / "agents").glob("*.md"))
    rep.counts["agents"] = len(files)
    if not files:
        rep.err("agents/: no agent files")
    for f in files:
        parsed = split_frontmatter(f, rep)
        if not parsed:
            continue
        meta, body = parsed
        if meta.get("name") != f.stem:
            rep.err(f"{rel(f)}: name '{meta.get('name')}' must match file name")
        if not NAME_RE.match(str(meta.get("name", ""))):
            rep.err(f"{rel(f)}: name must be lowercase-hyphen")
        desc = meta.get("description")
        if not isinstance(desc, str) or "Use " not in desc:
            rep.err(f"{rel(f)}: description must say when to use the agent ('Use ...')")
        elif len(desc) > 1024:
            rep.err(f"{rel(f)}: description over 1024 chars")
        if not meta.get("tools"):
            rep.err(f"{rel(f)}: declare tools explicitly (least privilege)")
        if meta.get("model") not in MODELS:
            rep.err(f"{rel(f)}: model must be one of {sorted(MODELS)}")
        ignored = PLUGIN_IGNORED_AGENT_KEYS & set(meta)
        if ignored:
            rep.err(f"{rel(f)}: {sorted(ignored)} are ignored for plugin agents; enforce with tools/disallowedTools or hooks.json")
        unknown = set(meta) - KNOWN_AGENT_KEYS
        if unknown:
            rep.warn(f"{rel(f)}: unknown frontmatter keys {sorted(unknown)}")
        tools = {t.strip() for t in str(meta.get("tools", "")).split(",")}
        disallowed = {t.strip() for t in str(meta.get("disallowedTools", "")).split(",")}
        if "Write" in tools and "Write" in disallowed:
            rep.err(f"{rel(f)}: Write both allowed and disallowed")
        if meta.get("isolation") not in (None, "worktree"):
            rep.err(f"{rel(f)}: isolation must be 'worktree' if set")
        check_plugin_root_refs(f, body, rep)


def check_hooks(rep: Report) -> None:
    data = load_json(ROOT / "hooks" / "hooks.json", rep)
    if not data:
        return
    if "hooks" not in data:
        rep.err("hooks/hooks.json: top-level 'hooks' key required")
        return
    for event, groups in data["hooks"].items():
        for group in groups:
            for h in group.get("hooks", []):
                for arg in h.get("args", []) + [h.get("command", "")]:
                    for ref in re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/(\S+)", arg):
                        if not (ROOT / ref).exists():
                            rep.err(f"hooks/hooks.json ({event}): missing script {ref}")


def check_secrets(rep: Report) -> None:
    for path in ROOT.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts) or not path.is_file():
            continue
        if path.suffix not in TEXT_SUFFIXES:
            continue
        if path.name == "validate.py":
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for pat in SECRET_PATTERNS:
            if pat.search(text):
                rep.err(f"{rel(path)}: looks like it contains a secret ({pat.pattern[:20]}...)")


def main(argv: list[str]) -> int:
    rep = Report()
    version = check_manifests(rep)
    check_skills(rep, version)
    check_agents(rep)
    check_hooks(rep)
    check_secrets(rep)
    if "--json" in argv:
        print(json.dumps({"ok": not rep.errors, "version": version, "counts": rep.counts,
                          "errors": rep.errors, "warnings": rep.warnings}, indent=2))
    else:
        for w in rep.warnings:
            print(f"WARN  {w}")
        for e in rep.errors:
            print(f"ERROR {e}")
        status = "OK" if not rep.errors else "FAILED"
        print(f"{status}: version {version}, {rep.counts}, {len(rep.errors)} error(s), {len(rep.warnings)} warning(s)")
    return 0 if not rep.errors else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
