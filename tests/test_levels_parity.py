#!/usr/bin/env python3
"""Check that test-levels.toml and the hosted workflow run the same commands.

Run me when: you change test-levels.toml, the hosted workflow or scripts/test_docker.sh.
Standard library only.
"""
from __future__ import annotations

import re
import sys
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Known differences between the workflow and the full level. Each one is named.
# 1. The FUSE step of the workflow loads the kernel module with sudo when /dev/fuse is
#    missing. The host level only checks the device, so the workflow text is mapped to it.
# 2. A command in `ci_only` runs only in hosted CI (the range check needs the pull request SHAs).
# 3. Two workflow jobs run the same secret and context commands. Duplicates count once.
FUSE_STEP = "if [[ ! -c /dev/fuse ]]; then sudo modprobe fuse fi test -c /dev/fuse"
FUSE_HOST = "test -c /dev/fuse"


def normal(text: str) -> str:
    return " ".join(text.split())


def workflow_commands(text: str) -> list[str]:
    """Return the `run:` commands of a workflow, in order. Reads inline and `|` block forms."""
    lines = text.splitlines()
    found: list[str] = []
    i = 0
    while i < len(lines):
        m = re.match(r"^(\s*)(?:- )?run:\s*(.*)$", lines[i])
        if not m:
            i += 1
            continue
        indent, rest = len(m.group(1)), m.group(2).strip()
        if rest in ("|", ">", "|-", ">-"):
            block = []
            i += 1
            while i < len(lines) and (not lines[i].strip() or len(lines[i]) - len(lines[i].lstrip()) > indent):
                block.append(lines[i].strip())
                i += 1
            found.append(normal(" ".join(block)))
            continue
        found.append(normal(rest))
        i += 1
    return found


def comparable(commands: list[str]) -> list[str]:
    """Apply the known differences 1 and 3, keep the order of first use."""
    seen: list[str] = []
    for c in commands:
        c = FUSE_HOST if c == FUSE_STEP else c
        if c not in seen:
            seen.append(c)
    return seen


def differences(workflow: list[str], full: dict) -> dict[str, list[str]]:
    """Compare the workflow commands with the full level, after the known differences."""
    ci_only = full.get("ci_only", [])
    hosted = [c for c in comparable(workflow) if not any(c.startswith(p) for p in ci_only)]
    declared = comparable([normal(c) for c in full["commands"]])
    return {
        "changed_or_new": [c for c in hosted if c not in declared],
        "removed": [c for c in declared if c not in hosted],
    }


def load() -> dict:
    return tomllib.loads((ROOT / "test-levels.toml").read_text(encoding="utf-8"))


class Declaration(unittest.TestCase):
    def test_keys_that_this_test_uses(self):
        data = load()
        self.assertEqual(data.get("schema_version"), 1)
        full = data["levels"]["full"]
        self.assertIsInstance(full["commands"], list)
        self.assertTrue(full["commands"])
        self.assertTrue(full["ci_workflow"])
        self.assertIs(full.get("exclusive"), True)
        self.assertNotIn("regression", data["levels"])

    def test_workflow_matches_full_level(self):
        full = load()["levels"]["full"]
        text = (ROOT / full["ci_workflow"]).read_text(encoding="utf-8")
        self.assertEqual(differences(workflow_commands(text), full), {"changed_or_new": [], "removed": []})

    def test_escalate_paths_exist(self):
        for rule in load().get("escalate", []):
            self.assertTrue(rule.get("reason"))
            for path in rule["paths"]:
                base = path.split("*", 1)[0].rstrip("/")
                self.assertTrue((ROOT / base).exists(), f"missing path: {path}")


class Comparison(unittest.TestCase):
    """Test the comparison with changed copies of the workflow commands, in memory."""

    def setUp(self):
        full = load()["levels"]["full"]
        text = (ROOT / full["ci_workflow"]).read_text(encoding="utf-8")
        self.full = full
        self.workflow = workflow_commands(text)

    def test_changed_command(self):
        changed = [c.replace("--tracked", "--all") for c in self.workflow]
        result = differences(changed, self.full)
        self.assertIn("python3 scripts/secret_guard.py --all", result["changed_or_new"])
        self.assertIn("python3 scripts/secret_guard.py --tracked", result["removed"])

    def test_new_command(self):
        result = differences([*self.workflow, "python3 scripts/new_check.py"], self.full)
        self.assertEqual(result["changed_or_new"], ["python3 scripts/new_check.py"])
        self.assertEqual(result["removed"], [])

    def test_removed_command(self):
        result = differences([c for c in self.workflow if "plan_preflight" not in c], self.full)
        self.assertEqual(result["removed"], ["python3 scripts/plan_preflight.py --all"])
        self.assertEqual(result["changed_or_new"], [])


if __name__ == "__main__":
    unittest.main()
