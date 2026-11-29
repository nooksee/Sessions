"""Self-test of pack.py on invented files only. No real case, body or record is read."""

from __future__ import annotations

import datetime
import fcntl
import hashlib
import importlib.util
import io
import json
import os
import sys
import subprocess
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
SCRATCH = HERE.parents[1] / "var/tmp"
spec = importlib.util.spec_from_file_location("pack", HERE.parents[1] / "ops/lib/scripts/pack.py")
pack = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pack)

NOW = datetime.datetime(2026, 1, 2, 3, 4, 5, tzinfo=datetime.timezone.utc)


def tree(root: Path) -> dict[str, bytes]:
    """{relative path: bytes} of every file under root, links as their target text."""
    out: dict[str, bytes] = {}
    for folder, _, names in os.walk(root):
        for name in names:
            path = Path(folder) / name
            rel = path.relative_to(root).as_posix()
            out[rel] = os.readlink(path).encode() if path.is_symlink() else path.read_bytes()
    return out


class PackTest(unittest.TestCase):
    def setUp(self) -> None:
        SCRATCH.mkdir(mode=0o700, parents=True, exist_ok=True)
        self.tmp = tempfile.TemporaryDirectory(prefix="pack-test-", dir=SCRATCH)
        self.room = Path(self.tmp.name) / "room"
        (self.room / "storage/active").mkdir(parents=True)
        (self.room / "archives").mkdir()
        self.proc = Path(self.tmp.name) / "proc"
        self.proc.mkdir()
        # The corrected and audited baselines did not yet inspect the process table.
        if hasattr(pack, "PROC"):
            proc = patch.object(pack, "PROC", self.proc)
            proc.start()
            self.addCleanup(proc.stop)
        (self.room / "storage/active/.gitkeep").write_bytes(b"")
        (self.room / "ops/etc").mkdir(parents=True)
        self.registry = self.room / "ops/etc/resident-identities.json"
        self.registry.write_text(json.dumps({"identities": [{"key": "zebra-keeper"}, {"key": "yak-keeper"}, "not a row"]}))
        case = self.room / "storage/active/zebra-20260101"
        (case / "deep/er").mkdir(parents=True)
        (case / "empty").mkdir()
        (case / "a.txt").write_bytes(b"alpha\n")
        (case / "deep/er/b.bin").write_bytes(bytes(range(256)) * 40)
        (case / "deep/c.md").write_bytes(b"")
        os.symlink("a.txt", case / "link-to-a")
        os.symlink("/nonexistent/elsewhere", case / "deep/dangling")
        os.chmod(case / "a.txt", 0o640)
        os.utime(case / "a.txt", (1_700_000_000, 1_700_000_000))
        for name, data in (("one.md", b"one\n"), ("two.json", b"{}\n")):
            (self.room / "storage/active" / name).write_bytes(data)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def do_pack(self, *sources, **kw):
        return pack.pack(self.room, list(sources), kw.get("owner", "zebra-keeper"), kw.get("operation", "an invented case"),
                         kw.get("title"), kw.get("set_name"), NOW)

    def test_pack_moves_the_case_whole_and_names_it_by_its_manifest(self) -> None:
        case = self.room / "storage/active/zebra-20260101"
        before = tree(case)
        final = self.do_pack("zebra-20260101")
        self.assertFalse(case.exists())
        self.assertEqual(tree(final / "payload"), before)
        manifest = (final / "MANIFEST").read_bytes()
        self.assertEqual(final.name, "zebra-20260101-" + hashlib.sha256(manifest).hexdigest()[:8])
        self.assertEqual(sorted(e.name for e in final.iterdir()), ["MANIFEST", "SET.md", "payload"])
        lines = manifest.decode().splitlines()
        self.assertIn(f"{hashlib.sha256(b'alpha' + bytes([10])).hexdigest()}  6  a.txt", lines)
        self.assertIn("link  0  link-to-a -> a.txt", lines)
        self.assertIn("link  0  deep/dangling -> /nonexistent/elsewhere", lines)
        self.assertIn("dir  0  empty/", lines)
        self.assertEqual(lines, sorted(lines, key=lambda l: l.split("  ", 2)[2].split(" -> ")[0].rstrip("/")))
        self.assertEqual(os.stat(final / "payload/a.txt").st_mode & 0o777, 0o640)      # metadata rides the rename
        self.assertEqual(int(os.stat(final / "payload/a.txt").st_mtime), 1_700_000_000)

    def test_head_and_set_record(self) -> None:
        final = self.do_pack("zebra-20260101", title="an invented title")
        head = self.room / "SESSIONS.md"
        self.assertEqual(head.read_bytes(), f"archives/sessions/{final.name}/SET.md\n".encode())   # one line and nothing else
        self.assertEqual(os.stat(head).st_mode & 0o777, 0o600)
        self.assertEqual(pack.check_head(self.room), [])
        self.assertEqual(pack.listing(self.room), [f"2026-01-02 03:04:05  {final.name}  zebra-keeper  an invented title; "
                                                   "from storage/active/zebra-20260101/; 3 files, 10246 bytes"])
        record = (final / "SET.md").read_text(encoding="utf-8")
        for needle in ("- Title: an invented title", "- Owner: zebra-keeper", "- Operation: an invented case", "- Source: storage/active/zebra-20260101/",
                       "- Files: 3", "- Bytes: 10246", "- Packed: 2026-01-02 03:04:05 UTC"):
            self.assertIn(needle, record)
        self.assertIn(hashlib.sha256((final / "MANIFEST").read_bytes()).hexdigest(), record)

    def test_verify_passes_then_catches_each_kind_of_change(self) -> None:
        final = self.do_pack("zebra-20260101")
        self.assertEqual(pack.verify(self.room, final), [])
        (final / "payload/a.txt").write_bytes(b"alphb\n")
        self.assertEqual(len(pack.verify(self.room, final)), 1)
        (final / "payload/a.txt").write_bytes(b"alpha\n")
        self.assertEqual(pack.verify(self.room, final), [])
        (final / "payload/new.txt").write_bytes(b"x")
        self.assertIn("1 line(s) of the payload unlisted", pack.verify(self.room, final)[0])
        os.unlink(final / "payload/new.txt")
        os.unlink(final / "payload/deep/c.md")
        self.assertIn("1 line(s) of the manifest unmatched", pack.verify(self.room, final)[0])
        (final / "payload/deep/c.md").write_bytes(b"")
        (final / "stray").write_bytes(b"")
        self.assertIn("entries beside", pack.verify(self.room, final)[0])
        os.unlink(final / "stray")
        self.assertEqual(pack.check_head(self.room), [])
        (self.room / "SESSIONS.md").write_text("archives/sessions/elsewhere-00000000/SET.md\n", encoding="utf-8")
        self.assertIn("not the one line", pack.check_head(self.room)[0])
        (self.room / "SESSIONS.md").write_text(pack.head_line(final) + pack.head_line(final), encoding="utf-8")
        self.assertIn("not the one line", pack.check_head(self.room)[0])            # two lines are not a head
        os.unlink(self.room / "SESSIONS.md")
        self.assertIn("absent", pack.check_head(self.room)[0])
        self.assertEqual(pack.verify(self.room, final), [])                         # the head is no part of one set's own check

    def test_a_manifest_that_was_edited_no_longer_matches_the_folder_name(self) -> None:
        final = self.do_pack("zebra-20260101")
        (final / "MANIFEST").write_bytes((final / "MANIFEST").read_bytes() + b"extra\n")
        self.assertTrue(any("does not hash to the id" in f for f in pack.verify(self.room, final)))

    def test_denied_directory_refuses_pack_and_verify(self) -> None:
        case = self.room / "storage/active/zebra-20260101"
        before = tree(case)
        scandir = os.scandir
        denied = case / "deep"

        def denied_scan(path):
            if isinstance(path, (str, Path)) and Path(path) == denied:
                raise PermissionError("invented directory denial")
            return scandir(path)

        with patch.object(os, "scandir", side_effect=denied_scan):
            with self.assertRaisesRegex(pack.Refused, "cannot scan a directory"):
                self.do_pack(case.name)
        self.assertEqual(tree(case), before)
        self.assertEqual(pack.sets_in(self.room), {})
        final = self.do_pack(case.name)
        denied = final / "payload/deep"
        with patch.object(os, "scandir", side_effect=denied_scan):
            with self.assertRaisesRegex(pack.Refused, "cannot scan a directory"):
                pack.verify(self.room, final)
        self.assertEqual(pack.verify(self.room, final), [])

    def test_loose_files_pack_as_one_set_and_come_back(self) -> None:
        with self.assertRaises(pack.Refused):
            self.do_pack("one.md", "two.json")                                      # loose files need a set name
        final = self.do_pack("one.md", "two.json", set_name="loose-files-20260102")
        self.assertEqual(tree(final / "payload"), {"one.md": b"one\n", "two.json": b"{}\n"})
        self.assertIn("- Source: storage/active/one.md, storage/active/two.json", (final / "SET.md").read_text())
        self.assertEqual(pack.verify(self.room, final), [])
        self.assertTrue(pack.listing(self.room)[0].endswith("; from storage/active/one.md, storage/active/two.json; 2 files, 7 bytes"))
        self.assertEqual(sorted(pack.unpack(self.room, final)), ["one.md", "two.json"])
        self.assertEqual((self.room / "storage/active/one.md").read_bytes(), b"one\n")
        self.assertFalse(final.exists())
        self.assertFalse((self.room / "SESSIONS.md").exists())                      # no set, no head
        self.assertEqual(pack.check_head(self.room), [])

    def test_the_head_names_the_newest_set_and_moves_back_when_it_is_put_back(self) -> None:
        head = self.room / "SESSIONS.md"
        first = pack.pack(self.room, ["one.md"], "zebra-keeper", "an invented case", None, "first", NOW)
        second = pack.pack(self.room, ["zebra-20260101"], "zebra-keeper", "an invented case", None, None,
                           NOW + datetime.timedelta(hours=1))
        self.assertEqual(head.read_text(encoding="utf-8"), f"archives/sessions/{second.name}/SET.md\n")
        third = pack.pack(self.room, ["two.json"], "zebra-keeper", "an invented case", None, "third",
                          NOW - datetime.timedelta(hours=1))                         # the clock does not determine the new head
        self.assertEqual(head.read_text(encoding="utf-8"), pack.head_line(third))
        self.assertEqual(len(head.read_text(encoding="utf-8").splitlines()), 1)
        self.assertEqual(pack.check_head(self.room), [])
        self.assertEqual([line.split("  ")[1] for line in pack.listing(self.room)], [third.name, second.name, first.name])
        self.assertEqual(pack.record_field(third, "Previous") + "\n", pack.head_line(second))
        self.assertEqual(pack.record_field(second, "Previous") + "\n", pack.head_line(first))
        with self.assertRaises(pack.Refused):
            pack.unpack(self.room, second)                                             # do not break a kept link
        pack.unpack(self.room, third)
        self.assertEqual(head.read_text(encoding="utf-8"), pack.head_line(second))
        pack.unpack(self.room, second)
        self.assertEqual(head.read_text(encoding="utf-8"), f"archives/sessions/{first.name}/SET.md\n")
        self.assertEqual(pack.check_head(self.room), [])

    def test_new_chain_preserves_and_orders_legacy_records(self) -> None:
        lane = self.room / "archives/sessions"
        lane.mkdir()
        legacy = [(lane / "zebra-11111111", b"- Packed: 2026-01-01 12:00:00 UTC\n"),
                  (lane / "yak-22222222", b"- Packed: 2026-01-01 11:00:00 UTC\n")]
        for folder, record in legacy:
            folder.mkdir()
            (folder / "SET.md").write_bytes(record)
        head = self.room / "SESSIONS.md"
        head.write_text(pack.head_line(legacy[0][0]))
        final = pack.pack(self.room, ["one.md"], "zebra-keeper", "invented", None, "new",
                          NOW - datetime.timedelta(days=5))
        self.assertEqual(head.read_text(), pack.head_line(final))
        self.assertEqual(pack.record_field(final, "Previous") + "\n", pack.head_line(legacy[0][0]))
        self.assertEqual([line.split("  ")[1] for line in pack.listing(self.room)],
                         [final.name, *(folder.name for folder, _ in legacy)])
        for folder, record in legacy:
            self.assertEqual((folder / "SET.md").read_bytes(), record)
        pack.unpack(self.room, final)
        self.assertEqual(head.read_text(), pack.head_line(legacy[0][0]))

    def test_pack_refuses_working_open_and_mapped_holders_before_staging(self) -> None:
        active = self.room / "storage/active"
        pid = self.proc / "123"
        (pid / "fd").mkdir(parents=True)
        maps = pid / "maps"
        maps.write_text("")
        for index, field in enumerate(("working folder", "open file", "memory map")):
            with self.subTest(field=field):
                case = active / f"held-{index}"
                case.mkdir()
                path = case if field == "working folder" else case / "payload.txt"
                (case / "payload.txt").write_text(field)
                before = tree(case)
                if field == "memory map":
                    maps.write_text(f"1000-2000 r--p 00000000 00:00 1 {path} (deleted)\n")
                else:
                    link = pid / ("cwd" if field == "working folder" else "fd/4")
                    link.symlink_to(path)
                try:
                    with self.assertRaisesRegex(pack.Refused, field):
                        self.do_pack(case.name)
                    self.assertEqual(tree(case), before)
                    self.assertFalse((self.room / "archives/sessions").exists())
                finally:
                    if field == "memory map":
                        maps.write_text("")
                    else:
                        link.unlink()
        case = active / "zebra-20260101"
        if not (self.room / "SESSIONS.md").exists():
            maps.write_text(f"1000-2000 r--p 00000000 00:00 1 {case}-other/file\n")
            self.assertEqual(pack.verify(self.room, self.do_pack(case.name)), [])

    def test_denied_foreign_process_view_is_unknown_but_readable_views_are_checked(self) -> None:
        pid = self.proc / "123"
        (pid / "fd").mkdir(parents=True)
        foreign = max(os.getuid(), os.geteuid()) + 1
        (pid / "status").write_text(f"Uid:\t{foreign}\t{foreign}\t{foreign}\t{foreign}\n")
        maps = pid / "maps"
        maps.write_text("")
        case = self.room / "storage/active/zebra-20260101"
        readlink = os.readlink

        def deny_cwd(path):
            if Path(os.fsdecode(path)) == pid / "cwd":
                raise PermissionError("invented access denial")
            return readlink(path)

        with patch.object(pack.os, "readlink", side_effect=deny_cwd):
            stderr = io.StringIO()
            with redirect_stderr(stderr):
                pack.refuse_holders([case])
            self.assertIn("holder status unknown for 1 process(es) of another user", stderr.getvalue())
            maps.write_text(f"1000-2000 r--p 00000000 00:00 1 {case / 'a.txt'}\n")
            with self.assertRaisesRegex(pack.Refused, "memory map"):
                pack.refuse_holders([case])

    def test_denied_caller_view_is_unknown_and_unclassified_view_refuses(self) -> None:
        pid = self.proc / "123"
        (pid / "fd").mkdir(parents=True)
        (pid / "maps").write_text("")
        uid = os.getuid()
        case = self.room / "storage/active/zebra-20260101"
        with patch.object(pack.os, "readlink", side_effect=PermissionError("invented access denial")):
            status = pid / "status"
            status.write_text(f"Uid:\t{uid}\t{uid}\t{uid}\t{uid}\n")
            stderr = io.StringIO()
            with redirect_stderr(stderr):
                pack.refuse_holders([case])
            self.assertIn("holder status unknown for 1 caller-UID process(es)", stderr.getvalue())
            status.write_text("Uid:\tunknown\n")
            with self.assertRaisesRegex(pack.Refused, "cannot establish whose process has an unreadable holder view"):
                pack.refuse_holders([case])

    def test_unpack_puts_a_case_back_exactly(self) -> None:
        case = self.room / "storage/active/zebra-20260101"
        before = tree(case)
        final = self.do_pack("zebra-20260101")
        self.assertEqual(pack.unpack(self.room, final), ["zebra-20260101"])
        self.assertEqual(tree(case), before)
        self.assertTrue((case / "empty").is_dir())
        self.assertEqual(list((self.room / "archives/sessions").iterdir()), [])
        final = self.do_pack("zebra-20260101")                                      # and it packs again to the same id
        self.assertEqual(pack.verify(self.room, final), [])

    def test_unpack_reverses_an_earlier_loose_move_when_a_later_move_fails(self) -> None:
        final = self.do_pack("one.md", "two.json", set_name="loose")
        before = tree(self.room)
        rename = os.rename

        def fail_second(source, dest):
            if Path(source) == final / "payload/two.json":
                self.assertTrue((self.room / "storage/active/one.md").is_file())
                raise OSError("invented second move failure")
            return rename(source, dest)

        with patch.object(os, "rename", side_effect=fail_second):
            with self.assertRaisesRegex(OSError, "invented second move failure"):
                pack.unpack(self.room, final)
        self.assertEqual(tree(self.room), before)
        self.assertEqual(pack.verify(self.room, final), [])
        self.assertEqual(pack.unpack(self.room, final), ["one.md", "two.json"])

    def test_unpack_keeps_metadata_through_the_head_write_and_restores_a_changed_head(self) -> None:
        self.do_pack("one.md", set_name="earlier")
        final = self.do_pack("zebra-20260101")
        before = tree(self.room)
        head_before = (self.room / "SESSIONS.md").read_bytes()
        update = pack.replace_head
        saw_metadata = []

        def fail_after_write(room, data):
            if data == head_before:
                return update(room, data)
            saw_metadata.append(all((final / name).is_file() for name in ("SET.md", "MANIFEST")))
            update(room, data)
            raise OSError("invented failure after head update")

        with patch.object(pack, "replace_head", side_effect=fail_after_write):
            with self.assertRaisesRegex(OSError, "invented failure after head update"):
                pack.unpack(self.room, final)
        self.assertEqual(saw_metadata, [True])
        self.assertEqual(tree(self.room), before)
        self.assertEqual(pack.verify(self.room, final), [])
        self.assertEqual(pack.unpack(self.room, final), ["zebra-20260101"])

    def test_unpack_rolls_back_a_failure_during_metadata_cleanup(self) -> None:
        final = self.do_pack("one.md", "two.json", set_name="loose")
        before = tree(self.room)
        unlink = os.unlink

        def fail_record(path, *args, **kwargs):
            if path == final / "SET.md":
                self.assertFalse((final / "MANIFEST").exists())
                raise OSError("invented cleanup failure")
            return unlink(path, *args, **kwargs)

        with patch.object(os, "unlink", side_effect=fail_record):
            with self.assertRaisesRegex(OSError, "invented cleanup failure"):
                pack.unpack(self.room, final)
        self.assertEqual(tree(self.room), before)
        self.assertEqual(pack.verify(self.room, final), [])
        self.assertEqual(pack.unpack(self.room, final), ["one.md", "two.json"])

    def test_unpack_refuses_a_changed_set_and_an_occupied_place(self) -> None:
        final = self.do_pack("zebra-20260101")
        (self.room / "storage/active/zebra-20260101").mkdir()
        with self.assertRaises(pack.Refused):
            pack.unpack(self.room, final)
        (self.room / "storage/active/zebra-20260101").rmdir()
        (final / "payload/a.txt").write_bytes(b"changed")
        with self.assertRaises(pack.Refused):
            pack.unpack(self.room, final)
        self.assertTrue(final.is_dir())

    def test_refusals_change_nothing(self) -> None:
        active = self.room / "storage/active"
        before = tree(active)
        for sources, kw in (
            ((), {}),
            (("absent",), {}),
            (("../archives",), {}),
            (("zebra-20260101/a.txt",), {}),
            ((".gitkeep",), {}),
            (("zebra-20260101", "one.md"), {"set_name": "mix"}),
            (("zebra-20260101", "zebra-20260101"), {}),
            (("zebra-20260101",), {"owner": "Not A Key"}),
            (("zebra-20260101",), {"owner": "nobody-at-all"}),          # well formed, and in no registry row
            (("zebra-20260101",), {"operation": " "}),
            (("zebra-20260101",), {"operation": "two\nlines"}),
            (("zebra-20260101",), {"set_name": "bad name"}),
        ):
            with self.assertRaises(pack.Refused, msg=repr((sources, kw))):
                self.do_pack(*sources, **kw)
        self.assertEqual(tree(active), before)
        lane = self.room / "archives/sessions"
        self.assertEqual([e.name for e in lane.iterdir()] if lane.exists() else [], [])
        self.assertFalse((self.room / "SESSIONS.md").exists())

    def test_a_link_at_the_root_of_active_is_refused(self) -> None:
        os.symlink("zebra-20260101", self.room / "storage/active/alias")
        with self.assertRaises(pack.Refused):
            self.do_pack("alias")

    def test_the_same_bytes_are_not_packed_twice(self) -> None:
        self.do_pack("one.md", set_name="first")
        (self.room / "storage/active/one.md").write_bytes(b"one\n")
        with self.assertRaises(pack.Refused):
            self.do_pack("one.md", set_name="second")
        self.assertEqual((self.room / "storage/active/one.md").read_bytes(), b"one\n")   # put back
        self.assertEqual(len(list((self.room / "archives/sessions").iterdir())), 1)       # no staging left behind

    def test_a_failure_after_the_move_puts_the_case_back(self) -> None:
        case = self.room / "storage/active/zebra-20260101"
        before = tree(case)
        real = pack.write_new

        def broken(path, data, mode=0o600):
            if path.name == "SET.md":
                raise OSError("invented failure")
            return real(path, data, mode)

        pack.write_new = broken
        try:
            with self.assertRaises(OSError):
                self.do_pack("zebra-20260101")
        finally:
            pack.write_new = real
        self.assertEqual(tree(case), before)
        self.assertEqual(list((self.room / "archives/sessions").iterdir()), [])
        self.assertFalse((self.room / "SESSIONS.md").exists())

    def test_an_owner_is_checked_against_the_registry_and_an_unreadable_registry_refuses(self) -> None:
        active = self.room / "storage/active"
        before = tree(active)
        for broken in (None, "not json", json.dumps({"identities": []}), json.dumps([1, 2])):
            if broken is None:
                self.registry.unlink()
            else:
                self.registry.write_text(broken)
            with self.assertRaises(pack.Refused, msg=repr(broken)):
                self.do_pack("zebra-20260101")
        self.assertEqual(tree(active), before)
        self.registry.write_text(json.dumps({"identities": [{"key": "yak-keeper"}]}))
        final = self.do_pack("zebra-20260101", owner="yak-keeper")
        self.assertIn("- Owner: yak-keeper", (final / "SET.md").read_text())

    def test_a_head_that_cannot_be_written_undoes_the_whole_pack(self) -> None:
        self.do_pack("one.md", set_name="earlier")                                  # a head that names an earlier set
        index_before = (self.room / "SESSIONS.md").read_bytes()
        for sources, kw, late in ((("zebra-20260101",), {}, False), (("two.json",), {"set_name": "loose"}, False),
                                  (("zebra-20260101",), {}, True)):
            active_before = tree(self.room / "storage/active")
            real = pack.write_head

            def broken(room, late=late, real=real):
                if late:
                    real(room)                                                      # the head is written, and then it fails
                raise OSError("invented failure of the head write")

            pack.write_head = broken
            try:
                with self.assertRaises(OSError):
                    self.do_pack(*sources, **kw)
            finally:
                pack.write_head = real
            self.assertEqual(tree(self.room / "storage/active"), active_before)      # the case is back, whole
            self.assertTrue((self.room / "storage/active/zebra-20260101/empty").is_dir())
            self.assertEqual(len(list((self.room / "archives/sessions").iterdir())), 1)   # only the earlier set
            self.assertEqual((self.room / "SESSIONS.md").read_bytes(), index_before)
            self.assertEqual(pack.verify(self.room, next(iter(pack.sets_in(self.room).values()))), [])
        self.assertEqual([e.name for e in self.room.iterdir() if e.name.startswith(".SESSIONS")], [])

    def test_a_half_written_head_file_is_not_left_behind(self) -> None:
        real = pack.os.replace

        def broken(src, dst):
            raise OSError("invented failure of the rename")

        pack.os.replace = broken
        try:
            with self.assertRaises(OSError):
                self.do_pack("zebra-20260101")
        finally:
            pack.os.replace = real
        self.assertEqual([e.name for e in self.room.iterdir() if e.name.startswith(".SESSIONS")], [])
        self.assertTrue((self.room / "storage/active/zebra-20260101/a.txt").is_file())
        self.assertFalse((self.room / "SESSIONS.md").exists())

    def test_unpack_reverses_a_pack_that_was_cut_off_before_its_head(self) -> None:
        case = self.room / "storage/active/zebra-20260101"
        before = tree(case)
        final = self.do_pack("zebra-20260101")
        os.unlink(self.room / "SESSIONS.md")                                        # as after a pack cut off before its head
        self.assertEqual(pack.verify(self.room, final), [])
        self.assertIn("absent", pack.check_head(self.room)[0])
        self.assertEqual(pack.unpack(self.room, final), ["zebra-20260101"])
        self.assertEqual(tree(case), before)
        self.assertFalse((self.room / "SESSIONS.md").exists())
        final = self.do_pack("zebra-20260101")
        os.unlink(self.room / "SESSIONS.md")
        (final / "payload/a.txt").write_bytes(b"changed")                           # a fault in the bytes still refuses
        with self.assertRaises(pack.Refused):
            pack.unpack(self.room, final)

    def test_the_set_record_says_when_putting_back_takes_the_operators_word(self) -> None:
        final = self.do_pack("zebra-20260101")
        self.assertIn("takes the operator's word", (final / "SET.md").read_text())

    def test_report_names_each_entry_and_changes_nothing(self) -> None:
        (self.room / "storage/active/zebra-20260101/CASE.md").write_bytes(b"owner\n")
        (self.room / "storage/active/yak").mkdir()
        before = tree(self.room)
        lines = pack.report(self.room, datetime.date(2026, 1, 2))
        self.assertEqual(tree(self.room), before)
        self.assertEqual(len(lines), 4)
        self.assertTrue(any(l.startswith("case") and l.endswith("zebra-20260101") for l in lines))
        self.assertTrue(any(l.startswith("no-index") and l.endswith("yak") for l in lines))
        self.assertEqual(sum(l.startswith("loose") for l in lines), 2)

    def test_report_refuses_a_denied_folder_without_printing_partial_totals(self) -> None:
        denied = self.room / "storage/active/zebra-20260101/deep"
        before = tree(self.room)
        scandir = os.scandir

        def scan(path):
            if isinstance(path, (str, Path)) and Path(path) == denied:
                raise PermissionError("invented report scan denial")
            return scandir(path)

        out, err = io.StringIO(), io.StringIO()
        with patch.object(os, "scandir", side_effect=scan), redirect_stdout(out), redirect_stderr(err):
            self.assertEqual(pack.main(["--room", str(self.room), "report"]), 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue().splitlines(), ["refused: cannot scan a directory (PermissionError)"])
        self.assertEqual(tree(self.room), before)

    def test_pack_reports_child_lookup_and_file_read_denials_on_one_line(self) -> None:
        case = self.room / "storage/active/zebra-20260101"
        with pack.writer_lock(self.room):
            pass
        before = tree(self.room)
        args = ["--room", str(self.room), "pack", case.name, "--owner", "zebra-keeper", "--operation", "invented"]

        for name, target in (("lstat", case / "deep/c.md"), ("open", case / "a.txt")):
            real = getattr(os, name)

            def deny(path, *args, **kwargs):
                if isinstance(path, (str, Path)) and Path(path) == target:
                    raise PermissionError("invented permission denial")
                return real(path, *args, **kwargs)

            out, err = io.StringIO(), io.StringIO()
            with self.subTest(call=name), patch.object(os, name, side_effect=deny), redirect_stdout(out), redirect_stderr(err):
                self.assertEqual(pack.main(args), 2)
                self.assertEqual(out.getvalue(), "")
                self.assertEqual(err.getvalue().splitlines(), ["refused: permission denied"])
            self.assertEqual(tree(self.room), before)

    def test_verify_does_not_treat_an_unreadable_record_as_nonprivate(self) -> None:
        final = self.do_pack("zebra-20260101")
        (final / "payload/a.txt").write_bytes(b"changed")
        open_file = os.open

        def deny(path, *args, **kwargs):
            if isinstance(path, (str, Path)) and Path(path) == final / "SET.md":
                raise PermissionError("invented record denial")
            return open_file(path, *args, **kwargs)

        out, err = io.StringIO(), io.StringIO()
        with patch.object(os, "open", side_effect=deny), redirect_stdout(out), redirect_stderr(err):
            self.assertEqual(pack.main(["--room", str(self.room), "verify", final.name]), 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue().splitlines(), ["refused: permission denied"])

    def test_head_rewrite_preserves_a_preexisting_part_file(self) -> None:
        self.do_pack("zebra-20260101")
        head_before = (self.room / "SESSIONS.md").read_bytes()
        part = self.room / f".SESSIONS.md.part-{os.getpid()}"
        part.write_bytes(b"another run owns these bytes")
        with self.assertRaises(FileExistsError):
            pack.write_head(self.room)
        self.assertEqual(part.read_bytes(), b"another run owns these bytes")
        self.assertEqual((self.room / "SESSIONS.md").read_bytes(), head_before)

    def test_every_pack_writer_refuses_a_held_room_lock(self) -> None:
        final = self.do_pack("zebra-20260101")
        logs = self.room / "logs"
        logs.mkdir(mode=0o700, exist_ok=True)
        lock = logs / "pack.lock"
        fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o600)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            for operation in (
                lambda: pack.write_head(self.room),
                lambda: pack.restore_head(self.room, None),
                lambda: self.do_pack("one.md", set_name="blocked"),
                lambda: pack.unpack(self.room, final),
            ):
                with self.subTest(operation=operation):
                    before = tree(self.room)
                    with self.assertRaises(pack.Refused):
                        operation()
                    self.assertEqual(tree(self.room), before)
        finally:
            os.close(fd)

    def test_set_payload_root_link_is_refused_without_reading_its_target(self) -> None:
        final = self.do_pack("zebra-20260101")
        held = final / "payload-held"
        (final / "payload").rename(held)
        (final / "payload").symlink_to(held, target_is_directory=True)
        real = pack.sha256_file
        reads = []

        def forbidden(path):
            reads.append(path)
            raise AssertionError("a linked payload was read")

        pack.sha256_file = forbidden
        try:
            with self.assertRaises(pack.Refused):
                pack.verify(self.room, final)
        finally:
            pack.sha256_file = real
        self.assertEqual(reads, [])

    def test_set_record_link_is_refused_by_listing(self) -> None:
        final = self.do_pack("zebra-20260101")
        record = final / "SET.md"
        kept = final / "record-held"
        record.rename(kept)
        record.symlink_to(kept)
        with self.assertRaises(pack.Refused):
            pack.listing(self.room)

    def test_internal_directory_link_is_recorded_without_entering_it(self) -> None:
        outside = Path(self.tmp.name) / "outside"
        outside.mkdir()
        (outside / "not-in-the-set.txt").write_bytes(b"not part of the set")
        case = self.room / "storage/active/zebra-20260101"
        (case / "folder-link").symlink_to(outside)
        final = self.do_pack(case.name)
        manifest = (final / "MANIFEST").read_bytes()
        self.assertIn(b"link  0  folder-link -> ", manifest)
        self.assertNotIn(b"not-in-the-set.txt", manifest)
        self.assertEqual(pack.verify(self.room, final), [])
        self.assertEqual(pack.unpack(self.room, final), [case.name])
        self.assertTrue((case / "folder-link").is_symlink())
        self.assertEqual((outside / "not-in-the-set.txt").read_bytes(), b"not part of the set")

    def test_manifest_rejects_an_ambiguous_separator_on_either_side(self) -> None:
        case = self.room / "storage/active/zebra-20260101"
        parent = case / "folder -> name"
        parent.mkdir()
        for name, target in (("link -> name", "target"), ("link", "target -> name"),
                             ("link ->", "target"), ("link", "-> target"),
                             ("folder -> name/nested", "target")):
            link = case / name
            link.symlink_to(target)
            try:
                with self.subTest(name=name, target=target), self.assertRaisesRegex(pack.Refused, "ambiguous separator"):
                    pack.manifest_of(case)
            finally:
                link.unlink()

    def test_manifest_rejects_controls_in_file_folder_and_link_fields(self) -> None:
        case = self.room / "storage/active/zebra-20260101"
        for byte in (*range(1, 32), 127):
            tag = "test" + chr(byte)
            for kind in ("file", "folder", "link name", "link target"):
                path = case / ("bad-link" if kind == "link target" else tag)
                if kind == "file":
                    path.touch()
                elif kind == "folder":
                    path.mkdir()
                else:
                    path.symlink_to(tag if kind == "link target" else "target")
                try:
                    with self.subTest(byte=byte, kind=kind), self.assertRaisesRegex(pack.Refused, "control byte"):
                        pack.manifest_of(case)
                finally:
                    path.rmdir() if kind == "folder" else path.unlink()

    def test_pack_and_verify_refuse_bad_link_fields_on_one_line(self) -> None:
        case = self.room / "storage/active/zebra-20260101"
        args = ["--room", str(self.room)]
        link = case / "test-link"
        link.symlink_to("target\rname")
        before = tree(case)
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            self.assertEqual(pack.main(args + ["pack", case.name, "--owner", "zebra-keeper", "--operation", "invented"]), 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue().splitlines(), ["refused: a manifest link target contains a control byte"])
        self.assertEqual(tree(case), before)
        self.assertFalse((self.room / "SESSIONS.md").exists())
        self.assertEqual(list((self.room / "archives/sessions").iterdir()), [])
        link.unlink()
        final = self.do_pack(case.name)
        (final / "payload/test-link").symlink_to("target -> name")
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            self.assertEqual(pack.main(args + ["verify", final.name]), 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue().splitlines(), ["refused: a manifest link path or target has an ambiguous separator"])

    def test_manifest_preserves_ordinary_non_ascii_bytes_and_nonlink_separators(self) -> None:
        case = self.room / "storage/active/zebra-20260101"
        name = "file -> \u00dc"
        contents = b"invented contents"
        (case / name).write_bytes(contents)
        (case / "dir -> name").mkdir()
        (case / "test-link").symlink_to("target\u00dc")
        manifest, _, _ = pack.manifest_of(case)
        row = f"{hashlib.sha256(contents).hexdigest()}  {len(contents)}  ".encode() + os.fsencode(name)
        self.assertIn(row + b"\n", manifest)
        self.assertIn(b"dir  0  dir -> name/\n", manifest)
        self.assertIn(b"link  0  test-link -> " + os.fsencode("target\u00dc") + b"\n", manifest)

    def test_binary_routes_readers_and_preserves_fault_status(self) -> None:
        final = self.do_pack("zebra-20260101")
        argv = [sys.executable, "-I", "-B", str(HERE.parents[1] / "ops/bin/pack"), "--room", str(self.room)]
        for args, needle in ((["show", final.name], "# Session set "), (["report"], "one.md"), (["verify"], "0 fault(s)")):
            result = subprocess.run(argv + args, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(needle, result.stdout)
        (final / "payload/a.txt").write_bytes(b"changed")
        result = subprocess.run(argv + ["verify", final.name], capture_output=True, text=True)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("payload differs", result.stdout)

    def test_room_ignore_rules_keep_head_and_sets_private(self) -> None:
        # Read only the tracked rules; query invented paths in an invented repository.
        (self.room / ".gitignore").write_bytes((HERE.parents[1] / ".gitignore").read_bytes())
        env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
        subprocess.run(["git", "init", "-q", str(self.room)], check=True, env=env)
        paths = "SESSIONS.md\narchives/sessions/invented-00000000/SET.md\narchives/sessions/invented-00000000/payload/note.txt\n"
        result = subprocess.run(["git", "-c", "core.excludesFile=" + os.devnull,
                                 "check-ignore", "--no-index", "--stdin"],
                                cwd=self.room, input=paths, text=True, capture_output=True, env=env)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, paths)

    def test_command_line(self) -> None:
        room = ["--room", str(self.room)]
        self.assertEqual(pack.main(room + ["pack", "zebra-20260101", "--owner", "zebra-keeper", "--operation", "invented"]), 0)
        self.assertEqual(pack.main(room + ["verify"]), 0)
        self.assertEqual(pack.main(room + ["pack", "absent", "--owner", "zebra-keeper", "--operation", "invented"]), 2)
        ident = next(iter(pack.sets_in(self.room)))
        self.assertEqual(pack.main(room + ["show", ident]), 0)
        self.assertEqual(pack.main(room + ["show"]), 0)
        os.unlink(self.room / "SESSIONS.md")
        self.assertEqual(pack.main(room + ["verify"]), 1)                           # every set and the head: a missing head is a fault
        self.assertEqual(pack.main(room + ["verify", ident]), 0)                    # one set alone: the head is not its matter
        pack.write_head(self.room)
        self.assertEqual(pack.main(room + ["verify"]), 0)
        (pack.find_set(self.room, ident) / "payload/a.txt").write_bytes(b"x")
        self.assertEqual(pack.main(room + ["verify", ident]), 1)
        self.assertEqual(pack.main(room + ["unpack", ident]), 2)


if __name__ == "__main__":
    unittest.main(verbosity=1)
