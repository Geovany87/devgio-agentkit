#!/usr/bin/env python3
"""Copy skills/devgio-agentkit to .agents/skills/devgio-agentkit so agents that scan
.agents/skills (Codex, Cursor, Gemini CLI and others) find it when working inside
this repository. Run with --check to verify the mirror (used by CI).
"""

from __future__ import annotations

import filecmp
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "skills" / "devgio-agentkit"
MIRROR = ROOT / ".agents" / "skills" / "devgio-agentkit"


def differences() -> list[str]:
    if not MIRROR.exists():
        return ["mirror missing"]
    diffs: list[str] = []

    def walk(cmp: filecmp.dircmp, prefix: str) -> None:
        diffs.extend(f"only in source: {prefix}{n}" for n in cmp.left_only)
        diffs.extend(f"only in mirror: {prefix}{n}" for n in cmp.right_only)
        _, mismatch, errors = filecmp.cmpfiles(cmp.left, cmp.right, cmp.common_files, shallow=False)
        diffs.extend(f"differs: {prefix}{n}" for n in mismatch + errors)
        for name, sub in cmp.subdirs.items():
            walk(sub, f"{prefix}{name}/")

    walk(filecmp.dircmp(SOURCE, MIRROR, ignore=["__pycache__"]), "")
    return diffs


def main(argv: list[str]) -> int:
    if "--check" in argv:
        diffs = differences()
        for d in diffs:
            print(d)
        print("mirror OK" if not diffs else f"mirror out of date ({len(diffs)} difference(s)); run python scripts/sync_mirrors.py")
        return 0 if not diffs else 1
    if MIRROR.exists():
        shutil.rmtree(MIRROR)
    shutil.copytree(SOURCE, MIRROR, ignore=shutil.ignore_patterns("__pycache__"))
    print(f"mirrored {SOURCE.relative_to(ROOT)} -> {MIRROR.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
