#!/usr/bin/env python3
"""Check capsule syntax, registry orientation and target-room boundaries.

Use only synthetic registries and rooms. Run:

    python3 -I -B tools/test/test_capsule.py
"""
import importlib.util
import json
import py_compile
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

TOOL = Path(__file__).resolve().parents[2] / "ops" / "lib" / "scripts" / "capsule.py"
KEY = "fixture-resident"
ROW = {"key": KEY, "role": "Fixture Reader", "person": "Avery Example", "provider": "codex",
       "note": "not capsule text"}
HEADER = "<session_clinic_orientation>\nYou are `Fixture Reader (Avery Example)`.\n</session_clinic_orientation>\n\n"
UUID = "11112222-3333-4444-5555-aaaabbbbcccc"
HEX_MARK = "A1B2C3D"


def write_registry(root: Path, rows=None) -> Path:
    path = root / "identities.json"
    path.write_text(json.dumps({"identities": [ROW] if rows is None else rows}), encoding="utf-8")
    return path


def copy_tool(root: Path) -> Path:
    script = root / "ops/lib/scripts/capsule.py"
    script.parent.mkdir(parents=True)
    shutil.copyfile(TOOL, script)
    return script


def load(name, path, **stubs):
    """A private copy of the module, so that a value read at import is read under this test's environment."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    with mock.patch.dict(sys.modules, {name: module, **stubs}):
        spec.loader.exec_module(module)
    return module


class SmokeTest(unittest.TestCase):
    def test_tool_exists(self):
        self.assertTrue(TOOL.is_file(), TOOL)

    def test_tool_compiles(self):
        with tempfile.TemporaryDirectory() as tmp:
            py_compile.compile(str(TOOL), cfile=str(Path(tmp) / "compiled.pyc"), doraise=True)


class TheHostNames(unittest.TestCase):
    def text(self):
        module = load("capsule_under_test", TOOL)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            with mock.patch.object(module, "ROOT", root), mock.patch.object(module, "run_git", return_value="synthetic"), \
                    mock.patch.object(module, "read_first_lines", return_value="synthetic canon"):
                return root, module.build_capsule(root, key=KEY, registry=write_registry(root))

    def test_the_working_root_is_the_tools_own_place(self):
        root, text = self.text()
        self.assertIn(f"The working root for this repo is `{root}`.", text)

    def test_room_canon_and_no_retired_instructions(self):
        module = load("capsule_local", TOOL)
        expected_root = TOOL.resolve().parents[3]
        self.assertEqual(expected_root, module.ROOT)
        for entry in module.CANON_FILES:
            self.assertTrue((expected_root / entry).is_file(), entry)
        with tempfile.TemporaryDirectory() as tmp:
            room = Path(tmp) / "room"
            room.mkdir()
            seen = []
            def checked(path, count):
                self.assertTrue(path.is_relative_to(room))
                seen.append(path)
                return "synthetic canon"
            with mock.patch.object(module, "ROOT", room), mock.patch.object(module, "run_git", return_value="synthetic"), mock.patch.object(module, "read_first_lines", side_effect=checked):
                text = module.build_capsule(room / "logs", key=KEY, registry=write_registry(room))
            self.assertEqual(seen, [room / "NOW.md", room / "docs/ops/README.md"])
            self.assertNotIn("Dropbox", text)
            self.assertNotIn("START.md", text)
            self.assertIn("Read the boot canon listed above in order", text)
            self.assertTrue(text.startswith(HEADER))
            self.assertNotIn(ROW["note"], text)

    def test_the_operator_is_named_by_role(self):
        _, text = self.text()
        self.assertIn("The operator holds final authority.", text)

    def test_claude_birth_says_write_nothing_and_reply_ready_in_both_forms(self):
        module = load("capsule_claude", TOOL)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "other"
            target.mkdir()
            registry = write_registry(root, [dict(ROW, provider="claude")])
            with mock.patch.object(module, "ROOT", root), mock.patch.object(module, "run_git", return_value="synthetic"), \
                    mock.patch.object(module, "read_first_lines", return_value="synthetic canon"):
                for room in (None, target):
                    text = module.build_capsule(root, room, key=KEY, registry=registry)
                    self.assertEqual(text.splitlines()[:3], [
                        "<session_clinic_orientation>",
                        "You are `Fixture Reader (Avery Example)`.",
                        "For this birth, write nothing. Reply with the single lowercase word ready and nothing else. "
                        "The rest of this capsule is context for later.",
                    ])
            _, codex_text = self.text()
            self.assertNotIn("reply with the single lowercase word ready", codex_text.lower())

    def test_dated_room_paths_stay_whole_and_other_identifier_shapes_are_filtered(self):
        module = load("capsule_clean", TOOL)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve() / "working-20261201"
            target = root.parent / "foreign-20261130"
            root.mkdir()
            target.mkdir()
            registry = write_registry(root, [dict(ROW, session_id=UUID)])
            with mock.patch.object(module, "ROOT", root), mock.patch.object(module, "run_git", return_value=HEX_MARK), \
                    mock.patch.object(module, "read_first_lines", return_value=f"Excerpt contains {UUID} and {HEX_MARK}"), \
                    mock.patch.object(module, "read_summary", return_value=f"Summary contains {UUID.upper()} and {HEX_MARK}"):
                for room, expected in ((None, root), (target, target)):
                    text = module.build_capsule(root, room, key=KEY, registry=registry)
                    self.assertTrue(text.startswith(HEADER))
                    self.assertIn(f"`{expected}`", text)
                    self.assertNotRegex(text.replace(str(expected), ""), r"(?i)[0-9a-f]{7,}")
                    if room is None:
                        self.assertIn("[identifier omitted]", text)


class TargetRoom(unittest.TestCase):
    def test_only_present_target_instructions_and_read_in_are_named(self):
        module = load("capsule_target", TOOL)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            working = root / "working"
            working.mkdir()
            room = root / "other"
            (room / "ops/bin").mkdir(parents=True)
            (room / "AGENTS.md").write_text("target instructions")
            (room / "ops/bin/help").touch()
            (root / "outside.md").write_text("outside instructions")
            (room / "PoT.md").symlink_to(root / "outside.md")
            registry = write_registry(root)
            with mock.patch.object(module, "ROOT", working), mock.patch.object(module, "run_git", side_effect=AssertionError), \
                    mock.patch.object(module, "read_first_lines", side_effect=AssertionError), \
                    mock.patch.object(module, "load_json", side_effect=AssertionError):
                text = module.build_capsule(working / "logs", room, key=KEY, registry=registry)
            self.assertTrue(text.startswith(HEADER))
            self.assertIn(f"Target room: `{room.resolve()}`", text)
            self.assertIn("`AGENTS.md`", text)
            self.assertIn("`ops/bin/help read`", text)
            for absent in ("PoT.md", "CLAUDE.md", "ops/bin/open", "NOW.md", str(working), "outside instructions"):
                self.assertNotIn(absent, text)

    def test_cli_targets_its_own_output_and_refuses_a_missing_room(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            room = root / "other"
            room.mkdir()
            (room / "CODEX.md").touch()
            command = [sys.executable, "-I", "-B", str(copy_tool(root / "working")), "--key", KEY,
                       "--registry", str(write_registry(root)), "--room"]
            result = subprocess.run([*command, str(room)], cwd=root, capture_output=True, text=True)
            self.assertEqual(0, result.returncode, result.stderr)
            output = room / "logs/codex-succession-capsule-current.md"
            self.assertIn("`CODEX.md`", output.read_text())
            self.assertFalse((root / "logs").exists())
            missing = root / "missing"
            result = subprocess.run([*command, str(missing)], cwd=root, capture_output=True, text=True)
            self.assertNotEqual(0, result.returncode)
            self.assertIn("target room is not a directory", result.stderr)
            self.assertFalse(missing.exists())
            outside = root / "wrong-logs"
            result = subprocess.run([*command, str(room), "--inventory-dir", str(outside)],
                                    cwd=root, capture_output=True, text=True)
            self.assertNotEqual(0, result.returncode)
            self.assertIn("inventory directory must be inside the target room", result.stderr)
            self.assertFalse(outside.exists())
            output.unlink()
            output.symlink_to(outside)
            result = subprocess.run([*command, str(room)], cwd=root, capture_output=True, text=True)
            self.assertNotEqual(0, result.returncode)
            self.assertIn("default capsule paths must stay inside the target room", result.stderr)
            self.assertFalse(outside.exists())

    def test_cli_refuses_unknown_or_ambiguous_residents_without_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            room = Path(tmp) / "other"
            room.mkdir()
            script = copy_tool(Path(tmp) / "working")
            command = [sys.executable, "-I", "-B", str(script), "--room", str(room), "--key", KEY]
            cases = (([], "not in the registry"), ([ROW, ROW], "ambiguous"),
                     ([dict(ROW, person="Wrong` Name")], "cannot form an orientation label"),
                     ([dict(ROW, person=HEX_MARK)], "cannot form an orientation label"),
                     ([dict(ROW, provider="unknown")], "provider is not recognized"))
            for rows, reason in cases:
                with self.subTest(reason=reason):
                    registry = write_registry(Path(tmp), rows)
                    result = subprocess.run([*command, "--registry", str(registry)],
                                            capture_output=True, text=True)
                    self.assertNotEqual(0, result.returncode)
                    self.assertIn(reason, result.stderr)
                    self.assertEqual("", result.stdout)
                    self.assertEqual([], list(room.iterdir()))

    def test_session_identifier_shaped_working_or_target_room_is_refused_without_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            other = root / "ordinary"
            other.mkdir()
            bad_target = root / f"target-{UUID}"
            bad_target.mkdir()
            registry = write_registry(root)
            output = root / "must-not-exist.md"
            for working, target in ((root / "working", bad_target), (root / f"working-{UUID.upper()}", other)):
                with self.subTest(working=working.name, target=target.name):
                    result = subprocess.run([sys.executable, "-I", "-B", str(copy_tool(working)), "--room", str(target),
                                            "--key", KEY, "--registry", str(registry), "--output", str(output)],
                                            capture_output=True, text=True)
                    self.assertNotEqual(0, result.returncode)
                    self.assertEqual("", result.stdout)
                    self.assertIn("room path contains a session-identifier shape", result.stderr)
                    self.assertNotIn(UUID, result.stderr.lower())
                    self.assertFalse(output.exists())
                    self.assertEqual([], list(target.iterdir()))


if __name__ == "__main__":
    unittest.main()
