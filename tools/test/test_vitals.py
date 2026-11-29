#!/usr/bin/env python3
"""Claude clinic checks on invented bodies and registry rows only."""
import datetime as dt
import importlib.util
import io
import json
import os
import py_compile
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

ROOM = Path(__file__).resolve().parents[2]
TOOL = ROOM / "ops/lib/scripts/vitals.py"
SCRATCH = ROOM / "var/tmp"
SPEC = importlib.util.spec_from_file_location("test_vitals_tool", TOOL)
vitals = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(vitals)
MODEL = "claude-fable-5-2"
NATIVE = "0000aaaa-0000-4000-8000-00000000aaaa"


class SmokeTest(unittest.TestCase):
    def test_tool_exists(self):
        self.assertTrue(TOOL.is_file(), TOOL)

    def test_tool_compiles(self):
        SCRATCH.mkdir(mode=0o700, parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=SCRATCH) as tmp:
            py_compile.compile(str(TOOL), cfile=str(Path(tmp) / "compiled.pyc"), doraise=True)


class VitalsTests(unittest.TestCase):
    def setUp(self):
        SCRATCH.mkdir(mode=0o700, parents=True, exist_ok=True)
        tmp = tempfile.TemporaryDirectory(prefix="vitals-test-", dir=SCRATCH)
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "projects"
        self.body = self.root / "synthetic-store" / f"{NATIVE}.jsonl"
        self.body.parent.mkdir(parents=True)
        self.registry = self.root.parent / "registry.json"

    def append(self, row, body=None):
        with (body or self.body).open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(row) + "\n")

    def usage(self, tokens=100_000, model=MODEL, body=None):
        self.append({"type": "assistant", "message": {"model": model, "usage": {
            "input_tokens": tokens - 20, "cache_read_input_tokens": 10,
            "cache_creation_input_tokens": 10}}}, body)

    def compact(self, days=1, post=50):
        stamp = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)
        self.append({"type": "system", "subtype": "compact_boundary", "timestamp": stamp.isoformat(),
                     "compactMetadata": {"preTokens": 100, "postTokens": post}})

    def report(self, flags=()):
        args = [str(TOOL), "--root", str(self.root), "--registry", str(self.registry), *flags]
        out = io.StringIO()
        with patch.object(sys, "argv", args), redirect_stdout(out):
            code = vitals.main()
        return code, out.getvalue()

    def test_many_bytes_at_low_fullness_is_healthy(self):
        # A 60 MB logical body without writing 60 MB to the test volume.
        with self.body.open("wb") as stream:
            stream.seek(60_000_000, os.SEEK_SET)
            stream.write(b"\n")
        self.usage()
        row = vitals.measure(self.body)
        self.assertGreater(row["size"], 60_000_000)
        self.assertEqual(row["verdict"], "healthy")
        self.assertAlmostEqual(row["fullness"], 0.10)

    def test_rotation_threshold_uses_the_unrounded_reading(self):
        windows = vitals.gauge.window_table(vitals.gauge.SPEC)
        due = int(windows[MODEL]["window"] * vitals.closeout.DUE)
        self.usage(due - 1)
        self.assertEqual(vitals.measure(self.body)["verdict"], "healthy")
        self.usage(due)
        self.assertEqual(vitals.measure(self.body)["verdict"], "CRITICAL")
        self.assertEqual(self.report()[0], 2)
        with patch.object(vitals.closeout, "DUE", vitals.closeout.DUE + 0.01):
            self.assertEqual(vitals.measure(self.body)["verdict"], "healthy")

    def test_unlisted_model_is_unknown_and_explains_why(self):
        self.usage(model="invented-unlisted-model")
        row = vitals.measure(self.body)
        self.assertEqual((row["verdict"], row["fullness"], row["capacity_reason"]),
                         ("capacity-unknown", None, "window-unknown"))
        code, out = self.report(("--only-flagged",))
        self.assertEqual(code, 0)
        self.assertIn("-(window-unknown)", out)
        self.assertIn("worst verdict: capacity-unknown", out)

    def test_missing_and_superseded_usage_do_not_become_zero_or_critical(self):
        self.append({"type": "user"})
        self.assertEqual(vitals.measure(self.body)["capacity_reason"], "usage-unavailable")
        self.usage(900_000)
        self.compact()
        row = vitals.measure(self.body)
        self.assertEqual((row["verdict"], row["fullness"], row["capacity_reason"]),
                         ("capacity-unknown", None, "awaiting-post-compaction-usage"))
        self.usage()
        self.assertEqual(vitals.measure(self.body)["verdict"], "healthy")

    def test_out_of_window_usage_is_unknown(self):
        self.usage(1_000_001)
        row = vitals.measure(self.body)
        self.assertEqual((row["verdict"], row["capacity_reason"]), ("capacity-unknown", "usage-exceeds-window"))

    def test_recent_treadmill_stands_and_old_compactions_are_excluded(self):
        self.append({"type": "user"})
        self.compact(days=15, post=1)
        self.usage()
        self.assertEqual(vitals.measure(self.body)["verdict"], "healthy")
        for _ in range(vitals.WARN_COMPACTS):
            self.compact()
        self.usage()
        row = vitals.measure(self.body)
        self.assertEqual((row["recent"], row["verdict"]), (vitals.WARN_COMPACTS, "compact-treadmill"))
        self.compact(post=1)
        row = vitals.measure(self.body)
        self.assertEqual(row["verdict"], "CRITICAL-compact-treadmill")
        self.assertEqual(row["capacity_reason"], "awaiting-post-compaction-usage")

    def test_large_image_load_is_advisory_at_low_fullness(self):
        self.append({"type": "user", "message": {"content": [
            {"type": "image", "source": {"data": "x" * 26_000_000}}]}})
        self.usage()
        row = vitals.measure(self.body)
        self.assertEqual((row["img_count"], row["img_mb"], row["verdict"]), (1, 26.0, "treat-images"))

    def test_registry_label_and_unregistered_store_label(self):
        row = {"provider": "claude", "session_id": NATIVE, "role": "Reviewer", "person": "Zebra"}
        self.registry.write_text(json.dumps({"identities": [row]}))
        self.usage()
        other = self.body.parent / "unregistered.jsonl"
        self.usage(body=other)
        before = self.body.read_bytes(), other.read_bytes()
        code, out = self.report()
        self.assertEqual(code, 0)
        self.assertRegex(out, rf"Reviewer \(Zebra\) \[[0-9a-f]{{16}}\] / {NATIVE[:20]}")
        self.assertRegex(out, r"synthetic-store \[[0-9a-f]{16}\] / unregistered\.jsonl")
        self.assertEqual((self.body.read_bytes(), other.read_bytes()), before)
        self.assertEqual(vitals.claude_names([row, dict(row)]), {})

    def test_patient_labels_separate_equal_display_names_and_prefixes(self):
        second_native = NATIVE[:-1] + "b"
        names = {native: "Reviewer (Zebra)" for native in (NATIVE, second_native)}
        bodies = [self.body, self.root / "second-store" / self.body.name,
                  self.body.with_name(f"{second_native}.jsonl")]
        labels = [vitals.patient_label(body, names) for body in bodies]
        self.assertEqual(len(set(labels)), len(bodies))
        self.assertTrue(all(label.endswith(f" / {NATIVE[:20]}") for label in labels))

    def test_unreadable_body_has_no_invented_counts(self):
        self.usage()
        with patch.object(vitals, "measure", side_effect=PermissionError):
            code, out = self.report()
        self.assertEqual(code, 0)
        self.assertIn("?MB      -      -", out)
        self.assertIn("-(body-unreadable)", out)

    def test_unreadable_store_refuses_before_any_ward_rows(self):
        self.usage(800_000)
        self.assertEqual(self.report()[0], 2)
        list_entries = Path.iterdir

        def deny(path):
            if path == self.body.parent:
                raise PermissionError("invented store denial")
            return list_entries(path)

        err = io.StringIO()
        with patch.object(Path, "iterdir", deny), redirect_stderr(err):
            code, out = self.report()
        self.assertEqual((code, out), (1, ""))
        self.assertEqual(err.getvalue().splitlines(),
                         ["vitals: cannot scan Claude store folder or body metadata (PermissionError)"])

    def test_direct_invocation_does_not_cache_sibling_readers(self):
        self.usage()
        before = self.body.read_bytes()
        self.registry.write_text('{"identities": []}\n')
        scripts = self.root.parent / "room/ops/lib/scripts"
        scripts.mkdir(parents=True)
        for name in ("vitals.py", "closeout.py", "gauge.py"):
            shutil.copyfile(TOOL.with_name(name), scripts / name)
        args = [sys.executable, "-I", str(scripts / "vitals.py"), "--root", str(self.root),
                "--registry", str(self.registry)]
        result = subprocess.run(args, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("__pycache__", {p.name for p in scripts.iterdir()})
        self.assertEqual(self.body.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
