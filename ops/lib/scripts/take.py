#!/usr/bin/env python3
"""take: bring a preserved set that lives outside the room into archives/sessions, by copy.

It is the packer's second way in. `pack.py pack` moves a finished case out of storage/active by
rename; this copies a set from another place, such as a backup disk, and gives it the same kind
of folder, <name>-<id>, the same SET.md, MANIFEST and payload/. SESSIONS.md, the one-line head, then
names it as the newest set.

How the copy is proved:
  * each source file is read once; the bytes are hashed as they are read and written;
  * the copy is then read back whole, and its manifest must equal the manifest of what was read;
  * with --expect-id, that manifest must also hash to the id an earlier survey measured.
Because the id is the hash of the manifest, the same set held in two places has one id, and a
second take of the same bytes is refused as already held.

What this tool will not do:
  * It changes nothing at the source: no file there is written, renamed or removed.
  * It never replaces a file or a folder that exists.
  * It follows no link; a link is copied as a link.
  * It takes nothing from inside the room; a case in storage/active goes through `pack`.

Separately, --restore-counts replaces only the record of one eligible taken set when the
authority for its private mark has ended.

Scratch build of 2026-11-27, written by the Session Continuity Manager (session-doctor) on the
operator's order of that day. It uses pack.py beside it and changes none of it. It reaches main
only by a packet, as one tool with the packer.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import importlib.util
import os
import re
import shutil
import stat
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location("pack", Path(__file__).resolve().with_name("pack.py"))
pack = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pack)
Refused = pack.Refused

MARGIN = 2 << 30          # free space kept on the room's disk beyond the set itself


def copy_file(source: Path, target: Path) -> tuple[str, int]:
    """Copy one regular file to a new place, hashing the bytes as they pass. Times and mode are carried over."""
    digest = hashlib.sha256()
    size = 0
    pack.no_link_path(source)
    source_fd = os.open(source, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(source_fd, "rb") as reader:
        if not stat.S_ISREG(os.fstat(reader.fileno()).st_mode):
            raise Refused("a source file is not a regular file")
        fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "wb") as writer:
            for block in iter(lambda: reader.read(1 << 20), b""):
                digest.update(block)
                writer.write(block)
                size += len(block)
    shutil.copystat(source, target, follow_symlinks=False)
    return digest.hexdigest(), size


def copy_tree(source: Path, dest: Path) -> tuple[bytes, int, int]:
    """Copy source into dest, which must not exist. Returns the manifest of what was read, the files and the bytes.

    The manifest has the packer's form, so it can be compared with `pack.manifest_of` of the copy.
    """
    pack.no_link_path(source)
    lines: list[tuple[bytes, bytes]] = []
    files = total = 0
    folders: list[tuple[Path, Path]] = []
    dest.mkdir(mode=0o700)
    for folder, subfolders, names in os.walk(source, onerror=pack.refuse_scan, followlinks=False):
        base = Path(folder)
        pack.no_link_path(base)
        target = dest / base.relative_to(source)
        for sub in list(subfolders):
            pack.manifest_bytes(sub)
            if (base / sub).is_symlink():            # a link to a folder is an entry, not a folder to enter
                subfolders.remove(sub)
                names.append(sub)
        for sub in subfolders:
            (target / sub).mkdir(mode=0o700)
        if not subfolders and not names and base != source:
            rel = pack.manifest_bytes(base.relative_to(source).as_posix())
            lines.append((rel, b"dir  0  " + rel + b"/"))
        for name in names:
            path = base / name
            rel = pack.manifest_bytes(path.relative_to(source).as_posix())
            mode = os.lstat(path).st_mode
            if stat.S_ISLNK(mode):
                link = os.readlink(path)
                row = pack.manifest_link(rel, link)
                os.symlink(link, target / name)
                lines.append((rel, row))
            elif stat.S_ISREG(mode):
                digest, size = copy_file(path, target / name)
                lines.append((rel, f"{digest}  {size}  ".encode("ascii") + rel))
                files += 1
                total += size
            else:
                raise Refused(f"not a file, a folder or a link: {path}")
        folders.append((base, target))
    for base, target in reversed(folders):           # folder times and modes last, deepest first
        shutil.copystat(base, target, follow_symlinks=False)
    lines.sort()
    return b"".join(line + b"\n" for _, line in lines), files, total


def size_of(paths: list[Path]) -> int:
    total = 0
    for path in paths:
        pack.no_link_path(path)
        if path.is_dir():
            for folder, _, names in os.walk(path, onerror=pack.refuse_scan, followlinks=False):
                pack.no_link_path(Path(folder))
                total += sum(os.lstat(Path(folder) / name).st_size for name in names)
        else:
            total += os.lstat(path).st_size
    return total


def drop_own_copy(path: Path) -> None:
    """Remove a copy this run made and did not finish. The source is elsewhere and is never touched."""
    try:
        pack.no_link_path(path)
        try:
            mode = path.lstat().st_mode
        except FileNotFoundError:
            return
        if not stat.S_ISDIR(mode):
            raise Refused("the copy root is not a directory")
        os.chmod(path, 0o700, follow_symlinks=False)
        for folder, subfolders, _ in os.walk(path, onerror=pack.refuse_scan, followlinks=False):
            for sub in subfolders:
                child = Path(folder) / sub
                if not child.is_symlink():
                    # A copied mode can be closed; open each owned directory before descent.
                    os.chmod(child, 0o700, follow_symlinks=False)
        shutil.rmtree(path)
    except (OSError, Refused) as error:
        detail = str(error) if isinstance(error, Refused) else type(error).__name__
        raise Refused(f"cannot remove the unfinished copy {path.name!r} ({detail}); reconcile it before retrying") from error


PRIVATE_MARK = "- Private: "
PRIVATE_REASON = "holds material the law protects or the operator designated"
PRIVATE_LINE = PRIVATE_MARK + PRIVATE_REASON + " (PoT 5.1.4); its counts are not recorded\n"


def replace_record(record: Path, data: bytes) -> None:
    part = record.with_name(f".SET.md.part-{os.getpid()}")
    created = False
    try:
        pack.write_new(part, data)
        created = True
        os.replace(part, record)
    finally:
        if created and part.exists():
            os.unlink(part)


@pack.writer
def make_private(room: Path, folder: Path) -> None:
    """Take the counts out of a taken set's record. The payload, the manifest and the head are not touched.

    A set packed out of storage/active is a kept record once its receipt is written, and changing it takes
    the operator's word; this refuses every such set.
    """
    record = folder / "SET.md"
    text = pack.read_regular(record).decode("utf-8")
    if "\n- Taken from: " not in text:
        raise Refused(f"{folder.name}: packed out of storage/active; changing its record takes the operator's word")
    if "\n" + PRIVATE_MARK in text:
        raise Refused(f"{folder.name}: private already")
    kept = [line for line in text.splitlines(keepends=True) if not line.startswith(("- Files: ", "- Bytes: "))]
    if len(kept) != text.count("\n") + (not text.endswith("\n")) - 2:
        raise Refused(f"{folder.name}: its record does not hold exactly one Files line and one Bytes line")
    at = next(i for i, line in enumerate(kept) if line.startswith("- Packed: ")) + 1
    kept.insert(at, PRIVATE_LINE)
    replace_record(record, "".join(kept).encode("utf-8"))


def manifest_counts(data: bytes) -> tuple[int, int]:
    """Count regular-file rows only, refusing incomplete or ambiguous manifests."""
    if not data.endswith(b"\n"):
        raise Refused("the set's MANIFEST is empty or has an incomplete last row")
    paths = set()
    files = total = 0
    for row in data[:-1].split(b"\n"):
        fields = row.split(b"  ", 2)
        if len(fields) != 3 or pack.MANIFEST_CONTROL.search(row):
            raise Refused("the set's MANIFEST has an invalid row")
        kind, size, name = fields
        if kind == b"dir" and size == b"0" and name.endswith(b"/"):
            name = name[:-1]
        elif kind == b"link" and size == b"0":
            name, sep, target = name.partition(pack.LINK_SEPARATOR)
            if not sep or not target or pack.manifest_link(name, os.fsdecode(target)) != row:
                raise Refused("the set's MANIFEST has an invalid link row")
        elif re.fullmatch(rb"[0-9a-f]{64}", kind) and re.fullmatch(rb"0|[1-9][0-9]*", size):
            try:
                total += int(size)
            except ValueError as error:
                raise Refused("the set's MANIFEST has an invalid file size") from error
            files += 1
        else:
            raise Refused("the set's MANIFEST has an invalid row")
        if any(part in (b"", b".", b"..") for part in name.split(b"/")) or name in paths:
            raise Refused("the set's MANIFEST has an invalid or repeated path")
        paths.add(name)
    return files, total


@pack.writer
def restore_counts(room: Path, ident: str) -> Path:
    """Replace the private mark with verified manifest totals; touch no other set file."""
    if not re.fullmatch(r"[0-9a-f]{8}", ident):
        raise Refused("--restore-counts needs one eight-digit lowercase hexadecimal set ID")
    folder = pack.find_set(room, ident)
    record = folder / "SET.md"
    try:
        lines = pack.read_regular(record).splitlines(keepends=True)
    except OSError as error:
        raise Refused(f"cannot read the set record ({type(error).__name__})") from error
    if not any(line.startswith(b"- Taken from: ") for line in lines) or any(
        line.startswith(b"- Source:") for line in lines
    ):
        raise Refused("not a taken set; changing a set packed out of storage/active requires separate authority")
    if any(line.startswith((b"- Files:", b"- Bytes:")) for line in lines):
        raise Refused("the set record already holds a Files or Bytes line")
    private = [i for i, line in enumerate(lines) if line.startswith(PRIVATE_MARK.encode("ascii"))]
    if len(private) != 1:
        raise Refused("the set record must hold exactly one Private line")
    at = private[0]
    if not lines[at].endswith(b"\n"):
        raise Refused("the Private line must end in a line feed")
    try:
        data = pack.read_regular(folder / "MANIFEST")
    except OSError as error:
        raise Refused(f"cannot read the set's MANIFEST ({type(error).__name__})") from error
    digest = hashlib.sha256(data).hexdigest()
    mark = b"- Manifest sha256: "
    hashes = [line[len(mark):].rstrip(b"\r\n") for line in lines if line.startswith(mark)]
    if not digest.startswith(ident) or hashes != [digest.encode("ascii")]:
        raise Refused("the set's MANIFEST does not match its id and recorded hash")
    files, total = manifest_counts(data)
    ending = b"\r\n" if lines[at].endswith(b"\r\n") else b"\n"
    lines[at] = f"- Files: {files}".encode("ascii") + ending + f"- Bytes: {total}".encode("ascii") + ending
    try:
        replace_record(record, b"".join(lines))
    except OSError as error:
        raise Refused(f"cannot replace the set record ({type(error).__name__})") from error
    return folder


@pack.writer
def take(room: Path, sources: list[str], owner: str, operation: str, title: str | None,
         set_name: str | None, expect_id: str | None, now: datetime.datetime, private: bool = False) -> Path:
    lane = room / "archives/sessions"
    pack.no_link_path(lane)
    room_path = room.resolve()
    if not sources:
        raise Refused("nothing named to take")
    paths: list[Path] = []
    for source in sources:
        pack.manifest_bytes(source)
        path = Path(source)
        if not path.is_absolute():
            raise Refused(f"{source!r}: give an absolute path")
        pack.no_link_path(path)
        if not path.exists():
            raise Refused(f"{source}: absent, or a link")
        real = path.resolve()
        if real == room_path or room_path in real.parents:
            raise Refused(f"{source}: inside the room; a case in storage/active goes through pack")
        if real in room_path.parents:
            raise Refused(f"{source}: contains the room; a take source must not overlap it")
        paths.append(real)
    if len(set(paths)) != len(paths):
        raise Refused("a source is named twice")
    one_folder = len(paths) == 1 and paths[0].is_dir()
    if not one_folder:
        for path in paths:
            if not stat.S_ISREG(os.lstat(path).st_mode):
                raise Refused(f"{path}: take one folder, or one or more regular files as one set; not a mix")
        if len({path.name for path in paths}) != len(paths):
            raise Refused("two loose files share a name")
    name = set_name or (paths[0].name if one_folder else None)
    if not name:
        raise Refused("loose files need --set-name")
    if not pack.NAME.fullmatch(name):
        raise Refused(f"the set's name {name!r}: letters, digits, dot, dash and underscore only; give --set-name")
    if owner not in pack.registry_keys(room):
        raise Refused(f"--owner {owner!r}: the registry holds no such key")
    for label, value in (("--operation", operation), ("--title", title or "")):
        if "\n" in value or "\r" in value:
            raise Refused(f"{label}: one line")
    if not operation.strip():
        raise Refused("--operation: say what the set is")
    if expect_id is not None and not pack.SET_FOLDER.match(f"x-{expect_id}"):
        raise Refused(f"--expect-id {expect_id!r}: 8 hex digits")
    if one_folder and not any(paths[0].iterdir()):
        raise Refused(f"{paths[0]}: an empty folder; nothing to take")
    head_before = pack.head_bytes(room)
    previous = pack.previous_line(room, head_before)
    lane.mkdir(mode=0o700, exist_ok=True)
    need = size_of(paths)
    free = os.statvfs(lane)
    if free.f_bavail * free.f_frsize < need + MARGIN:
        if private:
            raise Refused("the room disk has too little free space for the private set and its margin")
        raise Refused(f"the room's disk has too little free space for {need} bytes and the margin kept beside them")

    staging = lane / f".staging-{os.getpid()}"
    payload = staging / "payload"
    staging.mkdir(mode=0o700)                      # refuses if a run left one behind
    home = staging
    try:
        if one_folder:
            read, files, total = copy_tree(paths[0], payload)
        else:
            payload.mkdir(mode=0o700)
            rows = []
            for path in paths:
                digest, size = copy_file(path, payload / path.name)
                rows.append((os.fsencode(path.name), digest, size))
            rows.sort()
            read = b"".join(f"{digest}  {size}  ".encode("ascii") + rel + b"\n" for rel, digest, size in rows)
            files, total = len(rows), sum(size for _, _, size in rows)
        os.sync()                                   # the copy is on the disk before it is read back
        back, files_back, total_back = pack.manifest_of(payload)
        if back != read or (files_back, total_back) != (files, total):
            raise Refused("the copy read back differently from what was read at the source")
        ident = hashlib.sha256(back).hexdigest()[:8]
        if expect_id is not None and ident != expect_id:
            raise Refused(f"the source hashes to the id {ident}, not to the expected {expect_id}")
        folder_name = f"{name}-{ident}"
        final = lane / folder_name
        if final.exists() or final.is_symlink():
            raise Refused(f"archives/sessions/{folder_name} exists already")
        if ident in pack.sets_in(room):
            raise Refused(f"a set with the id {ident} is held already: the same bytes were packed before")
        pack.write_new(staging / "MANIFEST", back)
        stamp = now.strftime("%Y-%m-%d %H:%M:%S %Z").strip()
        shown = title or name
        came_from = f"{paths[0]}/" if one_folder else ", ".join(str(p) for p in paths)
        set_md = (
            f"# Session set {folder_name}\n\n"
            f"- Title: {shown}\n"
            f"- Owner: {owner}\n"
            f"- Operation: {operation}\n"
            f"- Taken from: {came_from}\n"
            f"- Packed: {stamp}\n"
            f"{previous}"
            + (PRIVATE_LINE if private else f"- Files: {files}\n- Bytes: {total}\n")
            + f"- Manifest sha256: {hashlib.sha256(back).hexdigest()}\n\n"
            "The payload is a copy of the set as it stood at the place it was taken from, byte for byte; "
            "that place was left as it was. It is a record: it is not edited. `pack.py verify` checks it "
            "against the manifest. It was never in storage/active, so `pack.py unpack` does not apply to it.\n"
        )
        pack.write_new(staging / "SET.md", set_md.encode("utf-8"))
        os.rename(staging, final)
        home = final
        pack.write_head(room)                       # the head is part of the take: if it fails, the copy is dropped
    except BaseException:
        try:
            drop_own_copy(home)
        finally:
            pack.restore_head(room, head_before)
        raise
    return final


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="take.py", description=__doc__.split("\n\n")[0])
    parser.add_argument("--room", help="the room; default: found above this script")
    parser.add_argument("sources", nargs="*", help="absolute path of one set folder, or of loose files")
    parser.add_argument("--owner", help="new take: registry key of who answers for the set")
    parser.add_argument("--operation", help="new take: one line on what the set is")
    parser.add_argument("--title", help="one line for the record; default: the set's name")
    parser.add_argument("--set-name", help="the set's name; default: the folder's name")
    parser.add_argument("--expect-id", help="refuse unless the set hashes to this id")
    parser.add_argument("--private", action="store_true", help=f"the set {PRIVATE_REASON}; record no counts (PoT 5.1.4)")
    parser.add_argument("--restore-counts", action="append", metavar="ID",
                        help="restore counts for one taken set by ID, only when the private mark is no longer authorized")
    args = parser.parse_args(argv)
    if args.restore_counts:
        take_options = (args.owner, args.operation, args.title, args.set_name, args.expect_id)
        if len(args.restore_counts) != 1 or args.sources or args.private or any(v is not None for v in take_options):
            parser.error("--restore-counts takes one set ID and may only be combined with --room")
    elif not args.sources or args.owner is None or args.operation is None:
        parser.error("a new take needs sources, --owner and --operation")
    try:
        room = pack.room_of(args.room)
        if args.restore_counts:
            final = restore_counts(room, args.restore_counts[0])
            print(f"counts restored: archives/sessions/{final.name}")
        else:
            final = take(room, args.sources, args.owner, args.operation, args.title, args.set_name,
                         args.expect_id, datetime.datetime.now().astimezone(), args.private)
            print(f"taken: archives/sessions/{final.name}")
    except Refused as refusal:
        print(f"refused: {refusal}", file=sys.stderr)
        return 2
    except PermissionError:
        print("refused: permission denied", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
