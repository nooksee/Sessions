#!/usr/bin/env python3
"""Smoke test for ops/lib/scripts/prime.py, ported from Scripts/build_prime_session_candidate_packet.py on 2026-11-01.

This suite checks that the tool is present and compiles, and that its root
and rescue marker name the room. It does not build candidate packets. Run:

    python3 -I -B tools/test/test_prime.py
"""
import importlib.util
import py_compile
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOM = Path(__file__).resolve().parents[2]
TOOL = ROOM / "ops/lib/scripts/prime.py"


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
        scratch = ROOM / "var/tmp"
        scratch.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch) as tmp:
            py_compile.compile(str(TOOL), cfile=str(Path(tmp) / "compiled.pyc"), doraise=True)


class TheHostNames(unittest.TestCase):
    def test_the_live_usb_marker_names_the_tools_own_place(self):
        module = load("prime_under_test", TOOL)
        self.assertEqual(module.ROOT, ROOM)
        self.assertEqual(module.INVENTORY, ROOM / "logs")
        self.assertIn(f"Mount and verify `{ROOM}` before acting.", module.LIVE_USB_MARKER)

    def test_packet_output_refuses_a_root_or_stamp_outside_owned_scratch(self):
        module = load("prime_under_test", TOOL)
        scratch = ROOM / "var/tmp"
        scratch.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch) as tmp:
            room = Path(tmp)
            owned = room / "var/tmp/owned"
            cases = (
                (["--packet-root", str(room / "outside")], "--packet-root must be"),
                (["--packet-root", str(owned), "--stamp", "../../../outside"], "--stamp must be"),
            )
            for args, reason in cases:
                with self.subTest(reason=reason), mock.patch.object(module, "ROOT", room), \
                        mock.patch.object(sys, "argv", ["prime.py", *args]):
                    with self.assertRaisesRegex(SystemExit, reason):
                        module.main()
                    self.assertEqual(list(room.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
