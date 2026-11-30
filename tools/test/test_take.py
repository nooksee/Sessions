"""Self-test of take.py on invented files only. No real set, body or record is read."""

from __future__ import annotations

import datetime
import fcntl
import hashlib
import importlib.util
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
SCRATCH = HERE.parents[1] / "var/tmp"
spec = importlib.util.spec_from_file_location("take", HERE.parents[1] / "ops/lib/scripts/take.py")
take = importlib.util.module_from_spec(spec)
spec.loader.exec_module(take)
pack = take.pack

NOW = datetime.datetime(2026, 1, 2, 3, 4, 5, tzinfo=datetime.timezone.utc)
OLD_PRIVATE_LINE = (
    "- Private: held private by the Session Continuity Manager's default, pending the operator's designation "
    "(PoT 5.1.4); its counts are not recorded here or in the index\n"
)


def tree(root: Path) -> dict[str, tuple]:
    """{relative path: (kind, bytes or target, mode, whole-second mtime)} of everything under root."""
    out: dict[str, tuple] = {}
    for folder, subfolders, names in os.walk(root):
        for name in subfolders + names:
            path = Path(folder) / name
            rel = path.relative_to(root).as_posix()
            info = os.lstat(path)
            if path.is_symlink():
                out[rel] = ("link", os.readlink(path))
            elif path.is_dir():
                out[rel] = ("dir", info.st_mode & 0o777, int(info.st_mtime))
            else:
                out[rel] = ("file", path.read_bytes(), info.st_mode & 0o777, int(info.st_mtime))
    return out


class TakeTest(unittest.TestCase):
    def setUp(self) -> None:
        SCRATCH.mkdir(mode=0o700, parents=True, exist_ok=True)
        self.tmp = tempfile.TemporaryDirectory(prefix="take-test-", dir=SCRATCH)
        base = Path(self.tmp.name)
        proc = base / "proc"
        proc.mkdir()
        if hasattr(pack, "PROC"):
            mock_proc = patch.object(pack, "PROC", proc)
            mock_proc.start()
            self.addCleanup(mock_proc.stop)
        self.room = base / "room"
        (self.room / "storage/active").mkdir(parents=True)
        (self.room / "archives").mkdir()
        (self.room / "ops/etc").mkdir(parents=True)
        (self.room / "ops/etc/resident-identities.json").write_text(json.dumps({"identities": [{"key": "zebra-keeper"}]}))
        self.out = base / "disk-one/kept"
        s = self.out / "yak-set"
        (s / "deep/er").mkdir(parents=True)
        (s / "empty").mkdir()
        (s / "a.txt").write_bytes(b"alpha\n")
        (s / "deep/er/b.bin").write_bytes(bytes(range(256)) * 5000)        # more than one read block
        (s / "deep/c.md").write_bytes(b"")
        os.symlink("a.txt", s / "link-to-a")
        os.symlink("deep", s / "link-to-folder")
        os.chmod(s / "a.txt", 0o640)
        os.utime(s / "a.txt", (1_700_000_000, 1_700_000_000))
        os.utime(s / "deep/er", (1_600_000_000, 1_600_000_000))
        os.chmod(s / "empty", 0o500)
        (self.out / "one.md").write_bytes(b"one\n")
        (self.out / "two.json").write_bytes(b"{}\n")
        self.set = s

    def tearDown(self) -> None:
        for folder, subfolders, _ in os.walk(self.tmp.name):
            for sub in subfolders:
                if not (Path(folder) / sub).is_symlink():
                    os.chmod(Path(folder) / sub, 0o700)
        self.tmp.cleanup()

    def do_take(self, *sources, **kw):
        return take.take(self.room, [str(s) for s in sources], kw.get("owner", "zebra-keeper"), kw.get("operation", "an invented set"),
                         kw.get("title"), kw.get("set_name"), kw.get("expect_id"), NOW)

    def do_private_take(self):
        return take.take(self.room, [str(self.set)], "zebra-keeper", "an invented set", None, None, None, NOW, private=True)

    def pack_command(self, *args):
        binary = HERE.parents[1] / "ops/bin/pack"
        return subprocess.run([sys.executable, "-I", "-B", str(binary), *args], capture_output=True, text=True)

    def test_take_copies_the_set_whole_and_leaves_the_source_as_it_was(self) -> None:
        before = tree(self.set)
        final = self.do_take(self.set)
        self.assertEqual(tree(self.set), before)                                   # the source: untouched
        self.assertEqual(tree(final / "payload"), before)                          # the copy: bytes, links, modes, times
        manifest = (final / "MANIFEST").read_bytes()
        self.assertEqual(manifest, pack.manifest_of(self.set)[0])                  # the same manifest as the source's own
        self.assertEqual(final.name, "yak-set-" + hashlib.sha256(manifest).hexdigest()[:8])
        self.assertEqual(sorted(e.name for e in final.iterdir()), ["MANIFEST", "SET.md", "payload"])
        self.assertEqual(pack.verify(self.room, final), [])
        self.assertIn(b"link  0  link-to-folder -> deep\n", manifest)
        self.assertIn(b"dir  0  empty/\n", manifest)

    def test_record_and_listing_name_the_place_it_came_from(self) -> None:
        final = self.do_take(self.set, title="an invented title")
        record = (final / "SET.md").read_text(encoding="utf-8")
        for needle in ("- Owner: zebra-keeper", f"- Taken from: {self.set.resolve()}/", "- Files: 3", "- Bytes: 1280006",
                       "that place was left as it was", "`pack.py unpack` does not apply"):
            self.assertIn(needle, record)
        self.assertNotIn("- Source:", record)
        self.assertEqual((self.room / "SESSIONS.md").read_bytes(), f"archives/sessions/{final.name}/SET.md\n".encode())
        self.assertEqual(pack.check_head(self.room), [])
        lines = pack.listing(self.room)
        self.assertEqual(len(lines), 1)
        self.assertIn(f"  {final.name}  zebra-keeper  an invented title; from {self.set.resolve()}/; 3 files, 1280006 bytes", lines[0])

    def test_unpack_refuses_a_taken_set(self) -> None:
        final = self.do_take(self.set)
        with self.assertRaises(pack.Refused):
            pack.unpack(self.room, final)
        self.assertEqual(pack.verify(self.room, final), [])
        self.assertEqual(list((self.room / "storage/active").iterdir()), [])

    def test_the_same_bytes_from_a_second_place_are_refused_as_held(self) -> None:
        self.do_take(self.set)
        twin = Path(self.tmp.name) / "disk-two/kept/yak-set"
        twin.parent.mkdir(parents=True)
        os.chmod(self.set / "empty", 0o700)
        import shutil
        shutil.copytree(self.set, twin, symlinks=True)
        with self.assertRaises(pack.Refused) as caught:
            self.do_take(twin)                                                        # same name, same bytes
        self.assertIn("exists already", str(caught.exception))
        with self.assertRaises(pack.Refused) as caught:
            self.do_take(twin, set_name="yak-under-another-name")                    # other name, same bytes
        self.assertIn("held already", str(caught.exception))
        self.assertEqual(len(list((self.room / "archives/sessions").iterdir())), 1)      # no staging left behind
        (twin / "a.txt").write_bytes(b"alphb\n")                                      # a variant: same name, other bytes
        second = self.do_take(twin)
        self.assertEqual(len(pack.sets_in(self.room)), 2)
        self.assertTrue(second.name.startswith("yak-set-"))
        self.assertEqual(pack.verify(self.room, second), [])

    def test_expect_id(self) -> None:
        ident = hashlib.sha256(pack.manifest_of(self.set)[0]).hexdigest()[:8]
        with self.assertRaises(pack.Refused):
            self.do_take(self.set, expect_id="00000000")
        self.assertEqual(list((self.room / "archives/sessions").iterdir()), [])
        self.assertFalse((self.room / "SESSIONS.md").exists())
        final = self.do_take(self.set, expect_id=ident)
        self.assertTrue(final.name.endswith(ident))
        with self.assertRaises(pack.Refused):
            self.do_take(self.set, expect_id="not-hex!")

    def test_loose_files_as_one_set(self) -> None:
        with self.assertRaises(pack.Refused):
            self.do_take(self.out / "one.md", self.out / "two.json")                  # loose files need a set name
        final = self.do_take(self.out / "one.md", self.out / "two.json", set_name="loose-kept")
        self.assertEqual({k: v[1] for k, v in tree(final / "payload").items()}, {"one.md": b"one\n", "two.json": b"{}\n"})
        self.assertEqual((self.out / "one.md").read_bytes(), b"one\n")
        self.assertEqual(pack.verify(self.room, final), [])
        self.assertIn(f"- Taken from: {(self.out / 'one.md').resolve()}, {(self.out / 'two.json').resolve()}\n",
                      (final / "SET.md").read_text(encoding="utf-8"))
        self.assertTrue(pack.listing(self.room)[0].endswith("; 2 files, 7 bytes"))
        self.assertEqual((self.room / "SESSIONS.md").read_bytes(), f"archives/sessions/{final.name}/SET.md\n".encode())

    def test_refusals_leave_nothing(self) -> None:
        before = tree(self.out)
        inside = self.room / "storage/active/case"
        inside.mkdir()
        (inside / "f").write_bytes(b"x")
        alias = Path(self.tmp.name) / "alias"
        os.symlink(self.set, alias)
        empty = Path(self.tmp.name) / "void"
        empty.mkdir()
        for sources, kw in (
            ((), {}),
            (("relative/path",), {}),
            ((self.out / "absent",), {}),
            ((alias,), {}),
            ((inside,), {}),
            ((self.room,), {}),
            ((empty,), {}),
            ((self.set, self.out / "one.md"), {"set_name": "mix"}),
            ((self.set, self.set), {}),
            ((self.set,), {"owner": "nobody-at-all"}),
            ((self.set,), {"operation": " "}),
            ((self.set,), {"operation": "two\nlines"}),
            ((self.set,), {"set_name": "bad name"}),
        ):
            with self.assertRaises(pack.Refused, msg=repr((sources, kw))):
                self.do_take(*sources, **kw)
        self.assertEqual(tree(self.out), before)
        lane = self.room / "archives/sessions"
        self.assertEqual([e.name for e in lane.iterdir()] if lane.exists() else [], [])
        self.assertFalse((self.room / "SESSIONS.md").exists())

    def test_a_copy_that_reads_back_differently_is_dropped(self) -> None:
        real = pack.manifest_of

        def lying(root):
            manifest, files, total = real(root)
            return manifest.replace(b"a.txt", b"a.tx_", 1), files, total

        pack.manifest_of = lying
        try:
            with self.assertRaises(pack.Refused):
                self.do_take(self.set)
        finally:
            pack.manifest_of = real
        self.assertEqual(list((self.room / "archives/sessions").iterdir()), [])
        self.assertFalse((self.room / "SESSIONS.md").exists())
        self.assertEqual(tree(self.set)["a.txt"][1], b"alpha\n")

    def test_take_refuses_ambiguous_link_paths_and_targets_before_readback(self) -> None:
        for name, target in (("link -> name", "target"), ("link", "target -> name"),
                             ("link ->", "target"), ("link", "-> target")):
            link = self.set / name
            link.symlink_to(target)
            before = tree(self.set)
            try:
                with self.subTest(name=name, target=target), patch.object(pack, "manifest_of") as readback:
                    with self.assertRaisesRegex(pack.Refused, "ambiguous separator"):
                        self.do_take(self.set)
                    readback.assert_not_called()
                    self.assertEqual(tree(self.set), before)
                    self.assertEqual(list((self.room / "archives/sessions").iterdir()), [])
                    self.assertFalse((self.room / "SESSIONS.md").exists())
            finally:
                link.unlink()

    def test_take_refuses_control_bytes_in_all_payload_fields_and_source_names(self) -> None:
        for char in ("\n", "\r", "\t", "\x1b", "\x7f"):
            tag = "bad" + char
            for kind in ("file", "folder", "link name", "link target", "loose source", "folder source"):
                base = self.out if kind.endswith("source") else self.set
                path = base / ("bad-link" if kind == "link target" else tag)
                if kind in ("file", "loose source"):
                    path.touch()
                elif kind in ("folder", "folder source"):
                    path.mkdir()
                else:
                    path.symlink_to(tag if kind == "link target" else "target")
                try:
                    source = path if kind.endswith("source") else self.set
                    with self.subTest(char=char, kind=kind), patch.object(pack, "manifest_of") as readback:
                        with self.assertRaisesRegex(pack.Refused, "control byte"):
                            self.do_take(source, set_name="invented-take")
                        readback.assert_not_called()
                        lane = self.room / "archives/sessions"
                        self.assertEqual(list(lane.iterdir()) if lane.exists() else [], [])
                        self.assertFalse((self.room / "SESSIONS.md").exists())
                finally:
                    path.rmdir() if kind in ("folder", "folder source") else path.unlink()

    def test_take_readback_refuses_an_invalid_link_and_keeps_the_prior_head(self) -> None:
        self.do_take(self.out / "one.md", set_name="earlier")
        head = self.room / "SESSIONS.md"
        head_before = head.read_bytes()
        before = tree(self.set)
        copy_tree = take.copy_tree
        for link_target, reason in (("target -> name", "ambiguous separator"), ("target\nname", "control byte")):
            def changed(source, dest):
                result = copy_tree(source, dest)
                (dest / "test-link").symlink_to(link_target)
                return result

            args = ["--room", str(self.room), str(self.set), "--owner", "zebra-keeper", "--operation", "invented"]
            out, err = io.StringIO(), io.StringIO()
            with self.subTest(reason=reason), patch.object(take, "copy_tree", side_effect=changed), \
                    redirect_stdout(out), redirect_stderr(err):
                self.assertEqual(take.main(args), 2)
            self.assertEqual(out.getvalue(), "")
            self.assertEqual(len(err.getvalue().splitlines()), 1)
            self.assertIn(reason, err.getvalue())
            self.assertEqual(head.read_bytes(), head_before)
            self.assertEqual(len(list((self.room / "archives/sessions").iterdir())), 1)
            self.assertEqual(tree(self.set), before)

    def test_take_refuses_ancestors_before_scanning_or_creating_a_set(self) -> None:
        with pack.writer_lock(self.room):
            pass
        before = tree(self.room)
        with patch.object(take, "size_of", side_effect=AssertionError("overlap reached the source scan")):
            with self.assertRaisesRegex(pack.Refused, "contains the room"):
                self.do_take(self.room.parent)
        self.assertEqual(tree(self.room), before)
        self.assertFalse((self.room / "archives/sessions").exists())

    def test_denied_scan_refuses_in_size_preflight_and_discards_an_incomplete_copy(self) -> None:
        before = tree(self.set)
        lane = self.room / "archives/sessions"
        staging = lane / f".staging-{os.getpid()}"
        scandir = os.scandir
        denied = self.set / "deep"

        def deny_preflight(path):
            if isinstance(path, (str, Path)) and Path(path) == denied:
                raise PermissionError("invented size scan denial")
            return scandir(path)

        with self.subTest(phase="preflight"):
            with patch.object(os, "scandir", side_effect=deny_preflight):
                with self.assertRaisesRegex(pack.Refused, "cannot scan a directory"):
                    take.size_of([self.set])

        def deny_during_copy(path):
            if isinstance(path, (str, Path)) and Path(path) == self.set and staging.is_dir():
                raise PermissionError("invented copy scan denial")
            return scandir(path)

        with patch.object(os, "scandir", side_effect=deny_during_copy):
            with self.assertRaisesRegex(pack.Refused, "cannot scan a directory"):
                self.do_take(self.set)
        self.assertEqual(tree(self.set), before)
        self.assertEqual(list(lane.iterdir()), [])
        self.assertFalse((self.room / "SESSIONS.md").exists())

    def test_drop_opens_the_owned_root_before_walking_closed_folders(self) -> None:
        staging = self.room / "archives/sessions/.staging-invented"
        child = staging / "closed"
        child.mkdir(parents=True)
        (child / "only-a-copy").write_bytes(b"invented")
        child.chmod(0)
        staging.chmod(0)
        scandir = os.scandir
        root_modes = []

        def scan(path):
            if isinstance(path, (str, Path)) and Path(path) == staging:
                root_modes.append(staging.stat().st_mode & 0o777)
            return scandir(path)

        try:
            with patch.object(os, "scandir", side_effect=scan):
                take.drop_own_copy(staging)
            self.assertEqual(root_modes, [0o700])
            self.assertFalse(staging.exists())
        finally:
            if staging.exists():
                staging.chmod(0o700)
            if child.exists():
                child.chmod(0o700)

    def test_denied_cleanup_names_the_copy_and_restores_the_prior_head(self) -> None:
        self.do_take(self.out / "one.md", set_name="earlier")
        head = self.room / "SESSIONS.md"
        head_before = head.read_bytes()
        before = tree(self.set)
        write_head, scandir = pack.write_head, os.scandir
        copied = []

        def fail_after_head(room):
            write_head(room)
            copied.append((room / head.read_text().strip()).parent)
            raise OSError("invented failure after the head was written")

        def deny_cleanup(path):
            if copied and isinstance(path, (str, Path)) and Path(path) == copied[0] / "payload":
                raise PermissionError("invented cleanup scan denial")
            return scandir(path)

        args = ["--room", str(self.room), str(self.set), "--owner", "zebra-keeper", "--operation", "invented"]
        out, err = io.StringIO(), io.StringIO()
        with patch.object(pack, "write_head", side_effect=fail_after_head), patch.object(os, "scandir", side_effect=deny_cleanup), \
                redirect_stdout(out), redirect_stderr(err):
            self.assertEqual(take.main(args), 2)
        self.assertTrue(copied[0].is_dir())
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(len(err.getvalue().splitlines()), 1)
        self.assertIn(f"refused: cannot remove the unfinished copy {copied[0].name!r}", err.getvalue())
        self.assertEqual(head.read_bytes(), head_before)
        self.assertEqual(tree(self.set), before)

    def test_take_refuses_an_unreadable_file_on_one_line_and_drops_its_copy(self) -> None:
        before = tree(self.set)
        open_file = os.open

        def deny(path, *args, **kwargs):
            if isinstance(path, (str, Path)) and Path(path) == self.set / "a.txt":
                raise PermissionError("invented file read denial")
            return open_file(path, *args, **kwargs)

        args = ["--room", str(self.room), str(self.set), "--owner", "zebra-keeper", "--operation", "invented"]
        out, err = io.StringIO(), io.StringIO()
        with patch.object(os, "open", side_effect=deny), redirect_stdout(out), redirect_stderr(err):
            self.assertEqual(take.main(args), 2)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(err.getvalue().splitlines(), ["refused: permission denied"])
        self.assertEqual(list((self.room / "archives/sessions").iterdir()), [])
        self.assertFalse((self.room / "SESSIONS.md").exists())
        self.assertEqual(tree(self.set), before)

    def test_a_failure_at_any_late_step_drops_the_copy_and_keeps_the_source(self) -> None:
        before = tree(self.set)
        for target, attr in ((pack, "write_new"), (pack, "write_head")):
            real = getattr(target, attr)

            def broken(*args, **kwargs):
                raise OSError("invented failure")

            setattr(target, attr, broken)
            try:
                with self.assertRaises(OSError, msg=attr):
                    self.do_take(self.set)
            finally:
                setattr(target, attr, real)
            self.assertEqual(list((self.room / "archives/sessions").iterdir()), [], attr)
            self.assertFalse((self.room / "SESSIONS.md").exists(), attr)
            self.assertEqual(tree(self.set), before, attr)

    def test_a_take_that_fails_after_its_head_was_written_puts_the_head_back(self) -> None:
        self.do_take(self.out / "one.md", set_name="earlier")
        head_before = (self.room / "SESSIONS.md").read_bytes()
        real = pack.write_head

        def broken(room):
            real(room)                                                              # the head names the new set, and then it fails
            raise OSError("invented failure after the head was written")

        pack.write_head = broken
        try:
            with self.assertRaises(OSError):
                take.take(self.room, [str(self.set)], "zebra-keeper", "an invented set", None, None, None,
                          NOW + datetime.timedelta(hours=1))
        finally:
            pack.write_head = real
        self.assertEqual((self.room / "SESSIONS.md").read_bytes(), head_before)
        self.assertEqual(len(pack.sets_in(self.room)), 1)
        self.assertEqual(pack.check_head(self.room), [])

    def test_too_little_free_space_refuses_before_any_copy(self) -> None:
        real = take.MARGIN
        take.MARGIN = 1 << 60
        try:
            with self.assertRaises(pack.Refused):
                self.do_take(self.set)
        finally:
            take.MARGIN = real
        self.assertEqual(list((self.room / "archives/sessions").iterdir()), [])

    def test_a_private_take_records_no_counts(self) -> None:
        final = take.take(self.room, [str(self.set)], "zebra-keeper", "an invented set", None, None, None, NOW, private=True)
        record = (final / "SET.md").read_text(encoding="utf-8")
        self.assertNotIn("- Files:", record)
        self.assertNotIn("- Bytes:", record)
        self.assertNotIn("1280006", record)
        self.assertIn(take.PRIVATE_LINE, record)
        self.assertIn("- Manifest sha256: ", record)
        self.assertEqual((self.room / "SESSIONS.md").read_bytes(), f"archives/sessions/{final.name}/SET.md\n".encode())
        line = pack.listing(self.room)[0]
        self.assertTrue(line.endswith(f"from {self.set.resolve()}/; private, counts not recorded"))
        self.assertNotIn("1280006", line)
        self.assertNotIn(" files, ", line)
        self.assertEqual(pack.verify(self.room, final), [])

    def test_make_private_takes_the_counts_out_and_touches_nothing_else(self) -> None:
        other = self.do_take(self.out / "one.md", set_name="another")           # a neighbour whose record must stay as it is
        final = self.do_take(self.set)
        payload_before = tree(final / "payload")
        manifest_before = (final / "MANIFEST").read_bytes()
        head_before = (self.room / "SESSIONS.md").read_bytes()
        neighbour = (other / "SET.md").read_bytes()
        take.make_private(self.room, final)
        record = (final / "SET.md").read_text(encoding="utf-8")
        self.assertNotIn("- Files:", record)
        self.assertNotIn("- Bytes:", record)
        self.assertIn(take.PRIVATE_LINE, record)
        self.assertIn("- Taken from: ", record)
        self.assertEqual((self.room / "SESSIONS.md").read_bytes(), head_before)      # the head is not touched
        self.assertEqual((other / "SET.md").read_bytes(), neighbour)
        mine = [l for l in pack.listing(self.room) if final.name in l]
        self.assertEqual(len(mine), 1)
        self.assertTrue(mine[0].endswith("; private, counts not recorded"))
        self.assertNotIn("1280006", "\n".join(pack.listing(self.room)))
        self.assertEqual(tree(final / "payload"), payload_before)
        self.assertEqual((final / "MANIFEST").read_bytes(), manifest_before)
        self.assertEqual(sorted(e.name for e in final.iterdir()), ["MANIFEST", "SET.md", "payload"])
        self.assertEqual(pack.verify(self.room, final), [])
        self.assertEqual(pack.verify(self.room, other), [])
        with self.assertRaises(pack.Refused):
            take.make_private(self.room, final)                                 # private already

    def test_make_private_refuses_a_set_packed_out_of_storage(self) -> None:
        case = self.room / "storage/active/zebra-case"
        case.mkdir()
        (case / "f.txt").write_bytes(b"x")
        packed = pack.pack(self.room, ["zebra-case"], "zebra-keeper", "an invented case", None, None, NOW)
        before = (packed / "SET.md").read_bytes(), (self.room / "SESSIONS.md").read_bytes()
        with self.assertRaises(pack.Refused):
            take.make_private(self.room, packed)
        self.assertEqual(((packed / "SET.md").read_bytes(), (self.room / "SESSIONS.md").read_bytes()), before)

    def test_make_private_that_fails_leaves_the_record_as_it_was(self) -> None:
        final = self.do_take(self.set)
        before = (final / "SET.md").read_bytes(), (self.room / "SESSIONS.md").read_bytes()
        real = take.os.replace

        def broken(src, dst):
            raise OSError("invented failure")

        take.os.replace = broken
        try:
            with self.assertRaises(OSError):
                take.make_private(self.room, final)
        finally:
            take.os.replace = real
        self.assertEqual(((final / "SET.md").read_bytes(), (self.room / "SESSIONS.md").read_bytes()), before)
        self.assertEqual(sorted(e.name for e in final.iterdir()), ["MANIFEST", "SET.md", "payload"])   # no part file left

    def test_failed_private_record_rename_preserves_head_and_can_retry(self) -> None:
        final = self.do_take(self.set)
        record = final / "SET.md"
        before = record.read_bytes(), (self.room / "SESSIONS.md").read_bytes()
        real = take.os.replace

        def broken(src, dst):
            if Path(dst) == record:
                raise OSError("invented record rename failure")
            return real(src, dst)

        take.os.replace = broken
        try:
            with self.assertRaises(OSError):
                take.make_private(self.room, final)
        finally:
            take.os.replace = real
        self.assertEqual((record.read_bytes(), (self.room / "SESSIONS.md").read_bytes()), before)
        take.make_private(self.room, final)
        self.assertIn("- Private: ", record.read_text())
        self.assertNotIn("- Files: ", record.read_text())

    def test_a_set_made_private_under_the_older_wording_is_still_seen_as_private(self) -> None:
        final = self.do_take(self.set)
        record = final / "SET.md"
        kept = [l for l in record.read_text(encoding="utf-8").splitlines(keepends=True) if not l.startswith(("- Files: ", "- Bytes: "))]
        at = next(i for i, l in enumerate(kept) if l.startswith("- Packed: ")) + 1
        kept.insert(at, OLD_PRIVATE_LINE)
        record.write_text("".join(kept), encoding="utf-8")
        with self.assertRaises(pack.Refused) as caught:
            take.make_private(self.room, final)
        self.assertIn("private already", str(caught.exception))
        self.assertTrue(pack.listing(self.room)[0].endswith("; private, counts not recorded"))

    def test_private_rewrite_preserves_a_preexisting_part_file(self) -> None:
        final = self.do_take(self.set)
        before = (final / "SET.md").read_bytes()
        part = final / f".SET.md.part-{os.getpid()}"
        part.write_bytes(b"another run owns these bytes")
        with self.assertRaises(FileExistsError):
            take.make_private(self.room, final)
        self.assertEqual(part.read_bytes(), b"another run owns these bytes")
        self.assertEqual((final / "SET.md").read_bytes(), before)

    def test_restore_counts_route_matches_a_plain_take_under_both_wordings(self) -> None:
        final = self.do_take(self.set)
        record = final / "SET.md"
        plain = record.read_bytes()
        manifest = (final / "MANIFEST").read_bytes()
        head = (self.room / "SESSIONS.md").read_bytes()
        payload = tree(final / "payload")
        ident = final.name.rsplit("-", 1)[-1]
        counts = b"".join(line for line in plain.splitlines(keepends=True) if line.startswith((b"- Files: ", b"- Bytes: ")))
        old = OLD_PRIVATE_LINE.encode()
        for reason in (take.PRIVATE_LINE.encode(), old):
            with self.subTest(old_wording=reason == old):
                record.write_bytes(plain)
                take.make_private(self.room, final)
                marked = record.read_bytes().replace(take.PRIVATE_LINE.encode(), reason)
                record.write_bytes(marked)
                result = self.pack_command("take", "--room", str(self.room), "--restore-counts", ident)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(final.name, result.stdout)
                self.assertNotIn("1280006", result.stdout)
                self.assertEqual(record.read_bytes(), marked.replace(reason, counts))
                self.assertEqual(pack.find_set(self.room, ident), final)
                self.assertEqual((final / "MANIFEST").read_bytes(), manifest)
                self.assertEqual(tree(final / "payload"), payload)
                self.assertEqual((self.room / "SESSIONS.md").read_bytes(), head)

    def test_show_and_verify_use_normal_output_after_counts_are_restored(self) -> None:
        final = self.do_private_take()
        ident = final.name.rsplit("-", 1)[-1]
        take.restore_counts(self.room, ident)
        for arguments, expected in ((["show", ident], "- Files: 3\n- Bytes: 1280006\n"),
                                    (["show"], "; 3 files, 1280006 bytes"),
                                    (["verify"], "verify: 1 set(s), 0 fault(s)")):
            result = self.pack_command("--room", str(self.room), *arguments)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(expected, result.stdout)
        (final / "payload/a.txt").write_bytes(b"an invented mismatch")
        result = self.pack_command("--room", str(self.room), "verify", ident)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("1 line(s) of the manifest unmatched, 1 line(s) of the payload unlisted", result.stdout)

    def test_restore_counts_refuses_existing_counts_and_ineligible_marks(self) -> None:
        final = self.do_private_take()
        ident = final.name.rsplit("-", 1)[-1]
        record = final / "SET.md"
        marked = record.read_bytes()
        mark = take.PRIVATE_LINE.encode()
        for replacement, why in ((mark + b"- Files: 1\n", "already holds"),
                                 (mark + b"- Bytes: 1\n", "already holds"),
                                 (mark + OLD_PRIVATE_LINE.encode(), "exactly one Private"),
                                 (b"", "exactly one Private")):
            with self.subTest(why=why):
                record.write_bytes(marked.replace(mark, replacement))
                before = tree(self.room)
                with self.assertRaisesRegex(pack.Refused, why):
                    take.restore_counts(self.room, ident)
                self.assertEqual(tree(self.room), before)

    def test_restore_counts_refuses_a_packed_set_even_with_a_private_mark(self) -> None:
        case = self.room / "storage/active/zebra-case"
        case.mkdir()
        (case / "f.txt").write_bytes(b"x")
        final = pack.pack(self.room, [case.name], "zebra-keeper", "an invented case", None, None, NOW)
        record = final / "SET.md"
        record.write_bytes(record.read_bytes().replace(b"- Files: 1\n- Bytes: 1\n", take.PRIVATE_LINE.encode()))
        before = tree(self.room)
        with self.assertRaisesRegex(pack.Refused, "packed out of storage/active"):
            take.restore_counts(self.room, final.name.rsplit("-", 1)[-1])
        self.assertEqual(tree(self.room), before)

    def test_restore_counts_refuses_unreadable_or_unbound_manifest(self) -> None:
        final = self.do_private_take()
        ident = final.name.rsplit("-", 1)[-1]
        manifest = final / "MANIFEST"
        read = pack.read_regular

        def denied(path):
            if path == manifest:
                raise PermissionError("invented manifest denial")
            return read(path)

        before = tree(self.room)
        with patch.object(pack, "read_regular", denied), self.assertRaisesRegex(pack.Refused, "cannot read .*MANIFEST"):
            take.restore_counts(self.room, ident)
        self.assertEqual(tree(self.room), before)
        manifest.write_bytes(manifest.read_bytes() + b"dir  0  an-extra-row/\n")
        before = tree(self.room)
        with self.assertRaisesRegex(pack.Refused, "does not match its id and recorded hash"):
            take.restore_counts(self.room, ident)
        self.assertEqual(tree(self.room), before)

    def test_restore_counts_requires_one_matching_recorded_manifest_hash(self) -> None:
        final = self.do_private_take()
        ident = final.name.rsplit("-", 1)[-1]
        record = final / "SET.md"
        original = record.read_bytes()
        digest = hashlib.sha256((final / "MANIFEST").read_bytes()).hexdigest()
        self.assertEqual(digest[:8], ident)
        line = f"- Manifest sha256: {digest}\n".encode("ascii")
        self.assertEqual(original.count(line), 1)
        last = "0" if digest.endswith("1") else "1"
        different = f"- Manifest sha256: {digest[:-1]}{last}\n".encode("ascii")
        for replacement in (different, line + line):
            with self.subTest(duplicated=replacement == line + line):
                record.write_bytes(original.replace(line, replacement))
                before = tree(self.room)
                with self.assertRaisesRegex(pack.Refused, "does not match its id and recorded hash"):
                    take.restore_counts(self.room, ident)
                self.assertEqual(tree(self.room), before)

    def test_restore_counts_refuses_private_line_without_line_feed(self) -> None:
        final = self.do_private_take()
        ident = final.name.rsplit("-", 1)[-1]
        record = final / "SET.md"
        original = record.read_bytes()
        mark = take.PRIVATE_LINE.encode("ascii")
        bad_records = (original.replace(mark, mark[:-1] + b"\r"), original.replace(mark, b"") + mark[:-1])
        for bad in bad_records:
            with self.subTest(lone_carriage_return=b"\r" in bad):
                record.write_bytes(bad)
                before = tree(self.room)
                with self.assertRaisesRegex(pack.Refused, "Private line.*line feed"):
                    take.restore_counts(self.room, ident)
                self.assertEqual(tree(self.room), before)

    def test_manifest_counts_refuses_partial_and_ambiguous_rows(self) -> None:
        regular = b"a" * 64 + b"  3  path  with space\n"
        self.assertEqual(take.manifest_counts(regular + b"dir  0  empty/\nlink  0  alias -> path  with space\n"), (1, 3))
        self.assertEqual(take.manifest_counts(b"dir  0  empty/\n"), (0, 0))
        for malformed in (regular[:-1], regular + regular, regular.replace(b"  3  ", b"  -3  "),
                          regular + b"junk\n", b"dir  0  no-trailing-slash\n", b"link  0  a -> b -> c\n",
                          b"link  0  a -> b\r\n", b"link  0  a -> \n", regular.replace(b"path", b"../path")):
            with self.subTest(malformed=malformed), self.assertRaises(pack.Refused):
                take.manifest_counts(malformed)

    def test_failed_count_rename_leaves_prior_record_and_can_retry(self) -> None:
        final = self.do_private_take()
        record = final / "SET.md"
        ident = final.name.rsplit("-", 1)[-1]
        before = tree(self.room)
        with patch.object(take.os, "replace", side_effect=OSError("invented rename failure")) as replace:
            with self.assertRaisesRegex(pack.Refused, "cannot replace the set record"):
                take.restore_counts(self.room, ident)
        replace.assert_called_once_with(final / f".SET.md.part-{os.getpid()}", record)
        parent = final.relative_to(self.room).as_posix()
        failed = tree(self.room)
        self.assertEqual(failed[parent][:2], before[parent][:2])
        # Creating and removing the part may change its parent directory timestamp.
        self.assertEqual({k: v for k, v in failed.items() if k != parent},
                         {k: v for k, v in before.items() if k != parent})
        take.restore_counts(self.room, ident)
        after = tree(self.room)
        changed = {p for p in before.keys() | after.keys() if before.get(p) != after.get(p)}
        self.assertIn(b"- Files: 3\n- Bytes: 1280006\n", record.read_bytes())
        # Replacing a file may change its parent directory timestamp.
        self.assertEqual(changed - {parent}, {record.relative_to(self.room).as_posix()})

    def test_restore_count_route_refuses_any_new_take_arguments(self) -> None:
        final = self.do_private_take()
        ident = final.name.rsplit("-", 1)[-1]
        argv = ("take", "--room", str(self.room), "--restore-counts", ident)
        for extra in ((str(self.set),), ("--owner", "zebra-keeper"), ("--operation", "invented"),
                      ("--title", "invented"), ("--set-name", "invented"), ("--expect-id", ident),
                      ("--private",), ("--restore-counts", ident)):
            with self.subTest(arguments=extra):
                before = tree(self.room)
                result = self.pack_command(*argv, *extra)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertIn("may only be combined with --room", result.stderr)
                self.assertEqual(tree(self.room), before)

    def test_every_take_writer_refuses_the_same_room_lock(self) -> None:
        final = self.do_take(self.set)
        private = take.take(self.room, [str(self.out / "one.md")], "zebra-keeper", "invented", None,
                            "lock-probe", None, NOW, private=True)
        logs = self.room / "logs"
        logs.mkdir(mode=0o700, exist_ok=True)
        fd = os.open(logs / "pack.lock", os.O_RDWR | os.O_CREAT, 0o600)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            for operation in (
                lambda: self.do_take(self.out / "one.md", set_name="blocked"),
                lambda: take.make_private(self.room, final),
                lambda: take.restore_counts(self.room, private.name.rsplit("-", 1)[-1]),
            ):
                with self.subTest(operation=operation):
                    before = tree(self.room)
                    with self.assertRaisesRegex(pack.Refused, "writer lock"):
                        operation()
                    self.assertEqual(tree(self.room), before)
        finally:
            os.close(fd)

    def test_private_loose_set_head_and_listing_have_no_counts(self) -> None:
        final = take.take(self.room, [str(self.out / "one.md"), str(self.out / "two.json")],
                          "zebra-keeper", "invented private set", None, "private-loose", None, NOW, private=True)
        for text in ((final / "SET.md").read_text(), (self.room / "SESSIONS.md").read_text()):
            for count in ("- Files:", "- Bytes:", "2 files", "2 loose files", "7 bytes"):
                self.assertNotIn(count, text)
        if hasattr(pack, "listing"):
            for count in ("2 files", "2 loose files", "7 bytes"):
                self.assertNotIn(count, "\n".join(pack.listing(self.room)))

    def test_private_wording_names_law_or_operator_in_record_and_help(self) -> None:
        final = take.take(self.room, [str(self.set)], "zebra-keeper", "invented", None, None, None, NOW, private=True)
        self.assertIn("- Private: holds material the law protects or the operator designated (PoT 5.1.4); "
                      "its counts are not recorded\n", (final / "SET.md").read_text())
        out = io.StringIO()
        with redirect_stdout(out), self.assertRaises(SystemExit) as caught:
            take.main(["--help"])
        self.assertEqual(caught.exception.code, 0)
        self.assertIn("holds material the law protects or the operator designated", " ".join(out.getvalue().split()))
        self.assertIn("--restore-counts ID", out.getvalue())

    def test_taken_set_extends_the_same_chain_without_touching_its_source(self) -> None:
        first = self.do_take(self.out / "one.md", set_name="first")
        source = tree(self.set)
        final = take.take(self.room, [str(self.set)], "zebra-keeper", "invented", None, None, None,
                          NOW - datetime.timedelta(hours=1))
        self.assertEqual((self.room / "SESSIONS.md").read_text(), pack.head_line(final))
        self.assertEqual(pack.record_field(final, "Previous") + "\n", pack.head_line(first))
        self.assertEqual(tree(self.set), source)

    def test_take_refuses_a_linked_source_ancestor(self) -> None:
        alias = self.out / "alias"
        alias.symlink_to(self.set)
        with self.assertRaisesRegex(pack.Refused, "link"):
            self.do_take(alias / "a.txt", set_name="loose")
        self.assertFalse((self.room / "SESSIONS.md").exists())

    def test_show_withholds_stale_counts_on_a_private_record(self) -> None:
        final = take.take(self.room, [str(self.set)], "zebra-keeper", "invented", None, None, None, NOW, private=True)
        record = final / "SET.md"
        record.write_text(record.read_text().replace("\n- Packed:", "\n- Files: 3\n- Bytes: 1280006\n- Packed:"))
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(pack.main(["--room", str(self.room), "show", final.name]), 0)
        self.assertNotIn("- Files:", out.getvalue())
        self.assertNotIn("- Bytes:", out.getvalue())
        self.assertNotIn("1280006", "\n".join(pack.listing(self.room)))

    def test_binary_routes_take_and_preserves_refusal(self) -> None:
        binary = HERE.parents[1] / "ops/bin/pack"
        argv = [sys.executable, "-I", "-B", str(binary), "take", "--room", str(self.room),
                str(self.set), "--owner", "zebra-keeper", "--operation", "invented"]
        result = subprocess.run(argv, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(result.stdout.startswith("taken: archives/sessions/"))
        refusal = subprocess.run(argv, capture_output=True, text=True)
        self.assertEqual(refusal.returncode, 2, refusal.stderr)
        self.assertIn("exists already", refusal.stderr)

    def test_private_failures_do_not_print_counts(self) -> None:
        real = take.MARGIN
        take.MARGIN = 1 << 60
        try:
            with self.assertRaises(pack.Refused) as caught:
                take.take(self.room, [str(self.out / "one.md"), str(self.out / "two.json")],
                          "zebra-keeper", "invented private set", None, "private-loose", None, NOW, private=True)
            self.assertNotIn("7 bytes", str(caught.exception))
        finally:
            take.MARGIN = real
        final = take.take(self.room, [str(self.set)], "zebra-keeper", "invented private set",
                          None, None, None, NOW, private=True)
        (final / "payload/a.txt").write_bytes(b"changed")
        faults = pack.verify(self.room, final)
        self.assertTrue(faults)
        self.assertNotIn("line(s)", "\n".join(faults))

    def test_command_line(self) -> None:
        room = ["--room", str(self.room)]
        self.assertEqual(take.main(room + [str(self.set), "--owner", "zebra-keeper", "--operation", "invented"]), 0)
        self.assertEqual(take.main(room + [str(self.set), "--owner", "zebra-keeper", "--operation", "invented"]), 2)
        self.assertEqual(pack.main(room + ["verify"]), 0)


if __name__ == "__main__":
    unittest.main(verbosity=1)
