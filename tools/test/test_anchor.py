#!/usr/bin/env python3
"""Pin room-relative tool paths and the seven retired destination defaults."""

import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOM = Path(__file__).resolve().parents[2]
SCRIPTS = Path("ops/lib/scripts")
ANCHOR = re.compile(r"\.parents\s*\[\s*(?:-\d+|[4-9]|[1-9]\d+)\s*\]|(?:\.\s*parent\b\s*){5,}")
FOLDER = re.compile(r'''(?:/\s*|\.joinpath\(\s*|\bPath\(\s*|\bos\.path\.join\([^,\n]+,\s*)["']Sessions(?:/|["'])|/Sessions(?:/|["'])''')


def script_paths(room):
    """Match a checkout or packet worktree, and an export without Git metadata."""
    if (room / ".git").exists():
        env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        found = subprocess.run(
            ["git", "-C", str(room), "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", str(SCRIPTS)],
            check=True, capture_output=True, stdin=subprocess.DEVNULL, env=env, timeout=30,
        )
        return sorted(room / os.fsdecode(name) for name in set(found.stdout.split(b"\0")) if name)
    return sorted(path for path in (room / SCRIPTS).rglob("*")
                  if "__pycache__" not in path.relative_to(room).parts and (path.is_symlink() or path.is_file()))


class AnchorTest(unittest.TestCase):
    def test_tracked_tools_do_not_anchor_above_the_room_or_name_its_folder(self):
        paths = script_paths(ROOM)
        self.assertTrue(paths, "no tool paths found")
        bad = []
        for path in paths:
            self.assertFalse(path.is_symlink(), path.relative_to(ROOM))
            text = path.read_text(encoding="utf-8")
            for pattern in (ANCHOR, FOLDER):
                for match in pattern.finditer(text):
                    bad.append(f"{path.relative_to(ROOM)}:{text.count(chr(10), 0, match.start()) + 1}")
        self.assertEqual(bad, [], "above-room anchor or room folder name")

    def test_retired_destinations_are_required_before_any_write(self):
        scratch = ROOM / "var/tmp"
        scratch.mkdir(parents=True, exist_ok=True)
        cases = (
            ("archive", "--backup-root", ("--latest",)),
            ("chamber", "--output-root", ("--sandbox-run", "invented-sandbox", "--dry-run")),
            ("condense", "--destination", ("--source", "invented.jsonl")),
            ("images", "--destination", ("--source", "invented.jsonl")),
            ("prime", "--packet-root", ()),
            ("sandbox", "--sandbox-root", ("--source", "invented.jsonl", "--dry-run")),
            ("transcripts", "--destination", ("--source", "invented.jsonl")),
        )
        for name, option, args in cases:
            with self.subTest(tool=name), tempfile.TemporaryDirectory(prefix="anchor-test-", dir=scratch) as tmp:
                base = Path(tmp)
                room = base / "room-on-disk"
                tool = room / SCRIPTS / f"{name}.py"
                tool.parent.mkdir(parents=True)
                shutil.copyfile(ROOM / SCRIPTS / tool.name, tool)
                before = sorted(base.rglob("*"))
                result = subprocess.run(
                    [sys.executable, "-I", "-B", str(tool), *args], cwd=room, text=True, capture_output=True,
                    stdin=subprocess.DEVNULL, timeout=15, env={"CODEX_HOME": str(room / "invented-store"), "PATH": ""},
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")
                self.assertEqual(result.stderr.splitlines(), [f"refused: {option} is required"])
                self.assertEqual(sorted(base.rglob("*")), before)


if __name__ == "__main__":
    unittest.main()
