#!/usr/bin/env python3
"""pack: move a finished case out of storage/active into archives/sessions as one session set.

A session set is the whole working set of one finished case. Packing gives it a folder
named <name>-<id>, where <id> is the first 8 hex of the sha256 of its manifest, so the
name says what the set is and the id says exactly which bytes it holds.

    archives/sessions/<name>-<id>/
        SET.md      who owned the case, what it was for, where it came from, the counts
        MANIFEST    one line per entry of payload/: sha256, bytes, path
        payload/    the case, byte for byte, as it stood in storage/active

SESSIONS.md at the room's root is the pointer-first head: one line, the path of the newest
set's record, written only by this tool. It lists nothing. `pack.py show` prints the list of
sets, made from their own records each time and stored nowhere.

What this tool will not do:
  * It deletes no payload. A pack is a rename on one disk; `unpack` puts the set back.
  * It never replaces a file or a folder that exists.
  * It follows no link, and it packs nothing that lies outside storage/active.
  * It opens files only to hash them.

Scratch build of 2026-11-27, written by the Session Continuity Manager (session-doctor) on
the operator's order of that day. It reaches main only by a packet.
"""

from __future__ import annotations

import argparse
import datetime
import fcntl
import functools
import hashlib
import json
import os
import re
import stat
import sys
import threading
from contextlib import contextmanager
from pathlib import Path

NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,99}$")
SET_FOLDER = re.compile(r"^(?P<name>[A-Za-z0-9][A-Za-z0-9._-]{0,99})-(?P<id>[0-9a-f]{8})$")
MANIFEST_CONTROL = re.compile(rb"[\x00-\x1f\x7f]")
LINK_SEPARATOR = b" -> "
HEAD = "SESSIONS.md"
PROC = Path("/proc")


class Refused(Exception):
    """A precondition failed; nothing was changed, or what was changed has been put back."""


_locks = threading.local()


@contextmanager
def writer_lock(room: Path):
    """One nonblocking OS lock for both tools; nested calls share this thread's hold.

    The lock inode is retained, never unlinked. A different process or thread must
    acquire its own lock. Forked children do not inherit the reentrancy claim.
    """
    key = (os.getpid(), str(room.absolute()))
    held = getattr(_locks, "held", {})
    if key in held:
        yield
        return
    logs = room / "logs"
    no_link_path(logs)
    logs.mkdir(mode=0o700, exist_ok=True)
    fd = os.open(logs / "pack.lock", os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW | os.O_NONBLOCK, 0o600)
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_uid != os.getuid() or stat.S_IMODE(info.st_mode) != 0o600:
            raise Refused("the writer lock is not an owner-only regular file")
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise Refused("another packer holds the room writer lock") from None
        held[key] = fd
        _locks.held = held
        try:
            yield
        finally:
            del held[key]
            fcntl.flock(fd, fcntl.LOCK_UN)
    finally:
        os.close(fd)


def writer(function):
    @functools.wraps(function)
    def locked(room, *args, **kwargs):
        with writer_lock(room):
            return function(room, *args, **kwargs)
    return locked


def room_of(arg: str | None) -> Path:
    if arg:
        room = Path(arg).resolve()
    else:
        here = Path(__file__).resolve()
        room = next((p for p in here.parents if (p / "PoT.md").is_file() and (p / "storage").is_dir()), None)
        if room is None:
            raise Refused("no room found above this script; give --room")
    for need in ("storage/active", "archives"):
        if not (room / need).is_dir():
            raise Refused(f"{room}: not a room, {need}/ is absent")
    return room


def registry_keys(room: Path) -> set[str]:
    """The keys the room's registry holds. The file is read for its keys and nothing else."""
    try:
        data = json.loads((room / "ops/etc/resident-identities.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise Refused(f"the registry cannot be read, so the owner cannot be checked ({type(error).__name__})")
    rows = data.get("identities") if isinstance(data, dict) else None
    keys = {row["key"] for row in rows or [] if isinstance(row, dict) and isinstance(row.get("key"), str)}
    if not keys:
        raise Refused("the registry names no resident, so the owner cannot be checked")
    return keys


def no_link_path(path: Path) -> None:
    """Reject links in existing path components, including the walk root."""
    path = path.absolute()
    for component in reversed((path, *path.parents)):
        try:
            mode = component.lstat().st_mode
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(mode):
            raise Refused("a path to the set or its record contains a link")


def read_regular(path: Path) -> bytes:
    no_link_path(path)
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as handle:
        if not stat.S_ISREG(os.fstat(handle.fileno()).st_mode):
            raise Refused("a set record is not a regular file")
        return handle.read()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    no_link_path(path)
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as handle:
        if not stat.S_ISREG(os.fstat(handle.fileno()).st_mode):
            raise Refused("a payload file is not a regular file")
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def refuse_holders(paths: list[Path]) -> None:
    """Check visible process metadata, not process contents, before moving any source."""
    prefixes = tuple(os.fsencode(path) for path in paths)
    caller_uids = {os.getuid(), os.geteuid()}
    unobserved_caller = set()
    unobserved_foreign = set()

    def inside(target: bytes) -> bool:
        for spelling in (target, target.removesuffix(b" (deleted)")):
            if any(spelling == p or spelling.startswith(p + b"/") for p in prefixes):
                return True
        return False

    def check_link(link: Path, kind: str) -> None:
        try:
            target = os.readlink(os.fsencode(link))
        except (FileNotFoundError, ProcessLookupError):
            return
        if inside(target):
            raise Refused(f"a process has a {kind} inside a source")

    def check_maps(process: Path) -> None:
        with (process / "maps").open("rb") as maps:
            for line in maps:
                fields = line.rstrip(b"\n").split(None, 5)
                if len(fields) == 6 and inside(fields[5].replace(b"\\012", b"\n")):
                    raise Refused("a process has a memory map inside a source")

    def present(process: Path) -> bool:
        try:
            process.lstat()
        except (FileNotFoundError, ProcessLookupError):
            return False
        return True

    def process_uids(process: Path) -> set[int]:
        with (process / "status").open("rb") as status:
            for line in status:
                if line.startswith(b"Uid:"):
                    values = line[4:].split()
                    if len(values) == 4 and all(value.isdigit() for value in values):
                        return {int(value) for value in values}
                    break
        return set()

    def observe(process, reader, *args):
        try:
            return reader(*args)
        except (FileNotFoundError, ProcessLookupError):
            if present(process):
                raise Refused("a live process could not be checked for holders") from None
        except PermissionError:
            # A known UID is evidence about ownership, not evidence of no holder.
            # Only skip this observation; readable views of that process still count.
            try:
                uids = process_uids(process)
            except (FileNotFoundError, ProcessLookupError):
                if not present(process):
                    return None
                uids = set()
            except OSError:
                uids = set()
            if not uids:
                raise Refused("cannot establish whose process has an unreadable holder view") from None
            unknown = unobserved_caller if uids & caller_uids else unobserved_foreign
            unknown.add(process.name)

    try:
        for process in PROC.iterdir():
            if not process.name.isascii() or not process.name.isdecimal():
                continue
            observe(process, check_link, process / "cwd", "working folder")
            for fd in observe(process, lambda: tuple((process / "fd").iterdir())) or ():
                observe(process, check_link, fd, "open file")
            observe(process, check_maps, process)
    except OSError as error:
        raise Refused(f"the process table could not be checked for holders ({type(error).__name__})") from None
    if unobserved_caller:
        print(f"warning: holder status unknown for {len(unobserved_caller)} caller-UID process(es)", file=sys.stderr)
    if unobserved_foreign:
        print(f"warning: holder status unknown for {len(unobserved_foreign)} process(es) of another user", file=sys.stderr)


def refuse_scan(error: OSError) -> None:
    """A directory scan cannot establish a complete inventory after an I/O error."""
    raise Refused(f"cannot scan a directory ({type(error).__name__})") from error


def manifest_bytes(text: str, field: str = "path") -> bytes:
    value = os.fsencode(text)
    if MANIFEST_CONTROL.search(value):
        raise Refused(f"a manifest {field} contains a control byte")
    return value


def manifest_link(relative: bytes, target: str) -> bytes:
    value = relative + LINK_SEPARATOR + manifest_bytes(target, "link target")
    boundary = len(relative)
    # The separator must occur exactly at the boundary, even counting overlaps.
    if value.find(LINK_SEPARATOR) != boundary or value.rfind(LINK_SEPARATOR) != boundary:
        raise Refused("a manifest link path or target has an ambiguous separator")
    return b"link  0  " + value


def manifest_of(root: Path) -> tuple[bytes, int, int]:
    """The manifest of everything under root: bytes, the count of files, the sum of their sizes.

    One line per entry, sorted by path: a file as `<sha256>  <bytes>  <path>`, a link as
    `link  0  <path> -> <target>` (never followed), an empty folder as `dir  0  <path>/`.
    """
    no_link_path(root)
    lines: list[tuple[bytes, bytes]] = []
    files = total = 0
    for folder, subfolders, names in os.walk(root, onerror=refuse_scan, followlinks=False):
        base = Path(folder)
        no_link_path(base)
        for sub in list(subfolders):
            manifest_bytes(sub)
            if (base / sub).is_symlink():            # a link to a folder is an entry, not a folder to enter
                subfolders.remove(sub)
                names.append(sub)
        if not subfolders and not names and base != root:
            rel = manifest_bytes(base.relative_to(root).as_posix())
            lines.append((rel, b"dir  0  " + rel + b"/"))
        for name in names:
            path = base / name
            rel = manifest_bytes(path.relative_to(root).as_posix())
            mode = os.lstat(path).st_mode
            if stat.S_ISLNK(mode):
                lines.append((rel, manifest_link(rel, os.readlink(path))))
            elif stat.S_ISREG(mode):
                size = os.lstat(path).st_size
                lines.append((rel, f"{sha256_file(path)}  {size}  ".encode("ascii") + rel))
                files += 1
                total += size
            else:
                raise Refused(f"not a file, a folder or a link: {path}")
    lines.sort()
    return b"".join(line + b"\n" for _, line in lines), files, total


def sets_in(room: Path) -> dict[str, Path]:
    """{id: folder} for every set under archives/sessions."""
    lane = room / "archives/sessions"
    no_link_path(lane)
    found: dict[str, Path] = {}
    if lane.is_dir():
        for entry in sorted(lane.iterdir()):
            match = SET_FOLDER.match(entry.name)
            if match and not entry.is_symlink() and entry.is_dir():
                if match["id"] in found:
                    raise Refused(f"two sets share the id {match['id']}: {found[match['id']].name} and {entry.name}")
                found[match["id"]] = entry
    return found


def find_set(room: Path, ident: str) -> Path:
    sets = sets_in(room)
    if ident in sets:
        return sets[ident]
    for folder in sets.values():
        if folder.name == ident:
            return folder
    raise Refused(f"no set with the id or folder name {ident!r}")


def write_new(path: Path, data: bytes, mode: int = 0o600) -> None:
    """Create path with data; refuse if it exists."""
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, mode)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
    except BaseException:
        path.unlink()
        raise


def record_field(folder: Path, label: str) -> str:
    """The value of one `- Label: value` line of a set's record; empty when the line is absent."""
    try:
        text = read_regular(folder / "SET.md").decode("utf-8")
    except PermissionError:
        raise  # an unreadable record does not establish that a field is absent
    except OSError:
        return ""
    mark = f"- {label}: "
    return next((line[len(mark):] for line in text.splitlines() if line.startswith(mark)), "")


def head_line(folder: Path) -> str:
    return f"archives/sessions/{folder.name}/SET.md\n"


def ordered_sets(room: Path) -> list[Path]:
    """Newest chain first; older unlinked records are ordered by their Packed lines."""
    folders = list(sets_in(room).values())
    by_record = {head_line(folder).rstrip("\n"): folder for folder in folders}
    legacy = []
    parents: dict[Path, Path | None] = {}
    referenced = set()
    for folder in folders:
        value = record_field(folder, "Previous")
        if not value:
            legacy.append(folder)
            continue
        if value == "none":
            parents[folder] = None
        elif value in by_record and by_record[value] not in referenced:
            parents[folder] = by_record[value]
            referenced.add(by_record[value])
        else:
            raise Refused("a set's previous link is missing or shared")
    legacy.sort(key=lambda f: (record_field(f, "Packed")[:19], f.name), reverse=True)
    if not parents:
        return legacy
    tips = set(parents) - referenced
    if len(tips) != 1:
        raise Refused("the sets do not form one previous chain")
    tip = tips.pop()
    chain = []
    seen = set()
    while tip in parents:
        if tip in seen:
            raise Refused("the previous chain has a cycle")
        seen.add(tip)
        chain.append(tip)
        tip = parents[tip]
    if len(chain) != len(parents):
        raise Refused("the sets do not form one previous chain")
    return chain + legacy


def newest_set(room: Path) -> Path | None:
    return next(iter(ordered_sets(room)), None)


def previous_line(room: Path, before: bytes | None) -> str:
    folder = newest_set(room)
    expected = head_line(folder).encode("utf-8") if folder is not None else None
    if before != expected:
        raise Refused("the head does not match the sets; verify or recover before adding a set")
    return "- Previous: " + (head_line(folder) if folder is not None else "none\n")


@writer
def replace_head(room: Path, data: bytes | None) -> None:
    head = room / HEAD
    no_link_path(head)
    if data is None:
        head.unlink(missing_ok=True)
        return
    part = room / f".{HEAD}.part-{os.getpid()}"
    created = False
    try:
        write_new(part, data)
        created = True
        os.replace(part, head)
    finally:
        if created and part.exists():
            os.unlink(part)


@writer
def write_head(room: Path) -> None:
    """Make SESSIONS.md name the newest set: one line, through a new file and one rename. No set, no head."""
    folder = newest_set(room)
    replace_head(room, head_line(folder).encode("utf-8") if folder is not None else None)


@writer
def restore_head(room: Path, before: bytes | None) -> None:
    """Put SESSIONS.md back to the bytes it held before a run that failed. Never raises: it runs inside an undo."""
    try:
        if head_bytes(room) != before:
            replace_head(room, before)
    except (OSError, Refused):
        pass


def head_bytes(room: Path) -> bytes | None:
    head = room / HEAD
    no_link_path(head)
    return read_regular(head) if head.exists() else None


def check_head(room: Path) -> list[str]:
    """The faults of the head: it must be one line naming the newest set's record, or absent when there is no set."""
    folder = newest_set(room)
    held = head_bytes(room)
    if folder is None:
        return [] if held is None else [f"{HEAD}: a head stands though no set is held"]
    if held is None:
        return [f"{HEAD}: absent, though {len(sets_in(room))} set(s) are held"]
    if held != head_line(folder).encode("utf-8"):
        return [f"{HEAD}: not the one line that names the newest set, {folder.name}"]
    return []


def listing(room: Path) -> list[str]:
    """One line per set, newest first, made from the sets' own records. Printed, never stored."""
    folders = ordered_sets(room)
    out = []
    for folder in folders:
        came = record_field(folder, "Source") or record_field(folder, "Taken from")
        files, total = record_field(folder, "Files"), record_field(folder, "Bytes")
        counts = (f"{files} files, {total} bytes" if files and total and not record_field(folder, "Private")
                  else "private, counts not recorded")
        out.append(f"{record_field(folder, 'Packed')[:19]}  {folder.name}  {record_field(folder, 'Owner')}  "
                   f"{record_field(folder, 'Title')}; from {came}; {counts}")
    return out


@writer
def pack(room: Path, sources: list[str], owner: str, operation: str, title: str | None,
         set_name: str | None, now: datetime.datetime) -> Path:
    active = room / "storage/active"
    lane = room / "archives/sessions"
    no_link_path(active)
    no_link_path(lane)
    if not sources:
        raise Refused("nothing named to pack")
    paths: list[Path] = []
    for source in sources:
        manifest_bytes(source)
        if "/" in source or source in (".", "..", ".gitkeep") or not NAME.fullmatch(source):
            raise Refused(f"{source!r}: give the bare name of one entry of storage/active")
        path = active / source
        if path.is_symlink() or not path.exists():
            raise Refused(f"storage/active/{source}: absent, or a link")
        paths.append(path)
    if len(set(paths)) != len(paths):
        raise Refused("an entry is named twice")
    one_folder = len(paths) == 1 and paths[0].is_dir()
    if not one_folder and any(p.is_dir() for p in paths):
        raise Refused("pack one case folder, or one or more loose files as one set; not a mix")
    name = set_name or (paths[0].name if one_folder else None)
    if not name:
        raise Refused("loose files need --set-name")
    if not NAME.fullmatch(name):
        raise Refused(f"--set-name {name!r}: letters, digits, dot, dash and underscore only")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,39}", owner):
        raise Refused(f"--owner {owner!r}: a registry key")
    if owner not in registry_keys(room):
        raise Refused(f"--owner {owner!r}: the registry holds no such key")
    for label, value in (("--operation", operation), ("--title", title or "")):
        if "\n" in value or "\r" in value:
            raise Refused(f"{label}: one line")
    if not operation.strip():
        raise Refused("--operation: say what the case was for")
    head_before = head_bytes(room)
    previous = previous_line(room, head_before)
    refuse_holders([path.absolute() for path in paths])
    lane.mkdir(mode=0o700, exist_ok=True)
    if os.stat(lane).st_dev != os.stat(active).st_dev:
        raise Refused("storage/active and archives/sessions are on two disks; this build packs by rename only")

    staging = lane / f".staging-{os.getpid()}"
    payload = staging / "payload"
    staging.mkdir(mode=0o700)                      # refuses if a run left one behind
    home = staging                                  # where the set stands now: staging, then its final folder
    moved: list[tuple[str | None, Path]] = []       # (name inside payload, or None for the payload itself; where it came from)

    def put_back() -> None:
        """Undo the pack from wherever it stopped: every moved entry returns, and the set's own files go."""
        pay = home / "payload"
        for inside, back in reversed(moved):
            there = pay if inside is None else pay / inside
            if (there.exists() or there.is_symlink()) and not back.exists():
                os.rename(there, back)
        for leftover in ("MANIFEST", "SET.md"):
            if (home / leftover).exists():
                os.unlink(home / leftover)
        if pay.is_dir() and not any(pay.iterdir()):
            pay.rmdir()
        if home.is_dir() and not any(home.iterdir()):
            home.rmdir()
        restore_head(room, head_before)

    try:
        if one_folder:
            before, files, total = manifest_of(paths[0])
            os.rename(paths[0], payload)
            moved.append((None, paths[0]))
        else:
            for path in paths:
                if not stat.S_ISREG(os.lstat(path).st_mode):
                    raise Refused(f"storage/active/{path.name}: not a regular file")
            rows = sorted((os.fsencode(p.name), sha256_file(p), os.lstat(p).st_size) for p in paths)
            before = b"".join(f"{digest}  {size}  ".encode("ascii") + rel + b"\n" for rel, digest, size in rows)
            files, total = len(rows), sum(size for _, _, size in rows)
            payload.mkdir(mode=0o700)
            for path in paths:
                os.rename(path, payload / path.name)
                moved.append((path.name, path))
        after, files_after, total_after = manifest_of(payload)
        if after != before or (files_after, total_after) != (files, total):
            raise Refused("the payload read back differently after the move")
        ident = hashlib.sha256(after).hexdigest()[:8]
        folder_name = f"{name}-{ident}"
        final = lane / folder_name
        if final.exists() or final.is_symlink():
            raise Refused(f"archives/sessions/{folder_name} exists already")
        if ident in sets_in(room):
            raise Refused(f"a set with the id {ident} exists already: the same bytes were packed before")
        write_new(staging / "MANIFEST", after)
        stamp = now.strftime("%Y-%m-%d %H:%M:%S %Z").strip()
        shown = title or name
        source_text = (f"storage/active/{paths[0].name}/" if one_folder
                       else ", ".join(f"storage/active/{p.name}" for p in paths))
        set_md = (
            f"# Session set {folder_name}\n\n"
            f"- Title: {shown}\n"
            f"- Owner: {owner}\n"
            f"- Operation: {operation}\n"
            f"- Source: {source_text}\n"
            f"- Packed: {stamp}\n"
            f"{previous}"
            f"- Files: {files}\n"
            f"- Bytes: {total}\n"
            f"- Manifest sha256: {hashlib.sha256(after).hexdigest()}\n\n"
            "The payload is the case as it stood, byte for byte. It is a record: it is not edited. "
            "`pack.py verify` checks it against the manifest. `pack.py unpack` puts it back; once the "
            "receipt of its pack is written the set is a kept record (PoT 1.1.5), and putting it back "
            "takes the operator's word.\n"
        )
        write_new(staging / "SET.md", set_md.encode("utf-8"))
        os.rename(staging, final)
        home = final
        # The head is part of the pack: if it cannot be written, the whole pack is undone.
        write_head(room)
    except BaseException:
        put_back()
        raise
    return final


def verify(room: Path, folder: Path) -> list[str]:
    """The faults of one set; an empty list means the payload is what the manifest says."""
    no_link_path(folder / "payload")
    no_link_path(folder / "MANIFEST")
    no_link_path(folder / "SET.md")
    faults: list[str] = []
    match = SET_FOLDER.match(folder.name)
    manifest = folder / "MANIFEST"
    if not manifest.is_file() or not (folder / "payload").is_dir():
        return [f"{folder.name}: MANIFEST or payload/ is absent"]
    kept = read_regular(manifest)
    if hashlib.sha256(kept).hexdigest()[:8] != match["id"]:
        faults.append(f"{folder.name}: the manifest does not hash to the id in the folder name")
    now, _, _ = manifest_of(folder / "payload")
    if now != kept:
        if record_field(folder, "Private"):
            faults.append(f"{folder.name}: private payload differs from the manifest; counts withheld")
        else:
            was, is_ = set(kept.splitlines()), set(now.splitlines())
            faults.append(f"{folder.name}: payload differs from the manifest; "
                          f"{len(was - is_)} line(s) of the manifest unmatched, {len(is_ - was)} line(s) of the payload unlisted")
    extra = sorted(e.name for e in folder.iterdir() if e.name not in ("SET.md", "MANIFEST", "payload"))
    if extra:
        faults.append(f"{folder.name}: entries beside the set's own three: {', '.join(extra)}")
    return faults


@writer
def unpack(room: Path, folder: Path) -> list[str]:
    """Put a set back into storage/active and move the head to the set that is then newest. Returns the restored names."""
    # The head need not name the set: an interrupted pack can be reversed here.
    faults = verify(room, folder)
    if faults:
        raise Refused("the set does not verify, so it is not put back: " + "; ".join(faults))
    active = room / "storage/active"
    no_link_path(active)
    folders = ordered_sets(room)
    if any(record_field(other, "Previous") + "\n" == head_line(folder) for other in folders if other != folder):
        raise Refused("a newer kept set names this one as previous; put the newer set back first")
    head_before = head_bytes(room)
    next_set = next((other for other in folders if other != folder), None)
    head_after = head_line(next_set).encode("utf-8") if next_set is not None else None
    payload = folder / "payload"
    record, manifest = folder / "SET.md", folder / "MANIFEST"
    metadata = {node: (read_regular(node), stat.S_IMODE(node.lstat().st_mode)) for node in (manifest, record)}
    set_md = metadata[record][0].decode("utf-8")
    source = next((line[len("- Source: "):] for line in set_md.splitlines() if line.startswith("- Source: ")), "")
    if not source:
        raise Refused("the set has no active-lane source to restore")
    one_folder = source.endswith("/")
    if one_folder:
        targets = [(payload, active / Path(source.rstrip("/")).name)]
    else:
        names = [Path(part.strip()).name for part in source.split(",") if part.strip()]
        present = sorted(e.name for e in payload.iterdir())
        if sorted(names) != present:
            raise Refused("SET.md's source line and the payload disagree")
        targets = [(payload / n, active / n) for n in names]
    for _, back in targets:
        if back.exists() or back.is_symlink():
            raise Refused(f"storage/active/{back.name} exists; nothing is replaced")
    folder_mode = stat.S_IMODE(folder.lstat().st_mode)
    payload_mode = stat.S_IMODE(payload.lstat().st_mode)
    moved = []
    try:
        for there, back in targets:
            os.rename(there, back)
            moved.append((there, back))
        if head_before != head_after:
            replace_head(room, head_after)
        # Leave both records in place through the head update. The preimages also
        # let a failed cleanup restore a record already removed.
        for node in metadata:
            os.unlink(node)
        if not one_folder:
            payload.rmdir()
        folder.rmdir()
    except BaseException:
        recovery_faults = []

        def undo(action, *args):
            try:
                action(*args)
            except (OSError, Refused) as error:
                recovery_faults.append(error)

        def ensure_directory(path, mode):
            no_link_path(path)
            path.mkdir(mode=mode, exist_ok=True)

        def move_back(there, back):
            no_link_path(back.parent)
            no_link_path(there.parent)
            if there.exists() or there.is_symlink():
                raise Refused("an unpack rollback path is occupied")
            os.rename(back, there)

        def restore_metadata(node, before, mode):
            try:
                held = read_regular(node)
            except FileNotFoundError:
                write_new(node, before, mode)
            else:
                if held != before:
                    raise Refused("unpack rollback would replace changed metadata")

        def put_back_head():
            if head_bytes(room) != head_before:
                replace_head(room, head_before)

        undo(ensure_directory, folder, folder_mode)
        if not one_folder:
            undo(ensure_directory, payload, payload_mode)
        for there, back in reversed(moved):
            undo(move_back, there, back)
        for node, (before, mode) in metadata.items():
            undo(restore_metadata, node, before, mode)
        # Do not point the head at a set whose rollback did not complete.
        if not recovery_faults:
            undo(put_back_head)
        if recovery_faults:
            raise Refused("unpack rollback was incomplete; reconcile retained payload, metadata and head") from recovery_faults[0]
        raise
    return [back.name for _, back in targets]


def report(room: Path, today: datetime.date) -> list[str]:
    """One line per entry of storage/active: what it is, how big, when last written, and whether it says who owns it."""
    out = []
    active = room / "storage/active"
    no_link_path(active)
    for entry in sorted(active.iterdir()):
        if entry.name == ".gitkeep":
            continue
        info = entry.lstat()
        if stat.S_ISLNK(info.st_mode):
            out.append(f"link     {entry.name}: a link at the root of storage/active")
            continue
        if stat.S_ISDIR(info.st_mode):
            files = []
            for folder, _, names in os.walk(entry, onerror=refuse_scan, followlinks=False):
                base = Path(folder)
                no_link_path(base)
                for name in names:
                    node = (base / name).lstat()
                    if stat.S_ISDIR(node.st_mode):
                        raise Refused("a directory was not classified for descent during the report scan")
                    if stat.S_ISREG(node.st_mode):
                        files.append(node)
            index = entry / "CASE.md"
            kind = "case    " if not index.is_symlink() and index.is_file() else "no-index"
        else:
            files = [info]
            kind = "loose   "
        size = sum(node.st_size for node in files)
        newest = max((node.st_mtime for node in files), default=info.st_mtime)
        age = (today - datetime.date.fromtimestamp(newest)).days
        out.append(f"{kind} {len(files):5d} files {size:12d} bytes  last written {age:3d} d ago  {entry.name}")
    return out


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="pack.py", description=__doc__.split("\n\n")[0])
    parser.add_argument("--room", help="the room; default: found above this script")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("report", help="list storage/active; changes nothing")
    p = sub.add_parser("pack", help="pack one case folder, or loose files as one set")
    p.add_argument("sources", nargs="+", help="bare names of entries of storage/active")
    p.add_argument("--owner", required=True, help="registry key of the case's owner")
    p.add_argument("--operation", required=True, help="one line: what the case was for")
    p.add_argument("--title", help="one line for the record; default: the set's name")
    p.add_argument("--set-name", help="the set's name; default: the case folder's name")
    s = sub.add_parser("show", help="list the sets, newest first, or print one set's SET.md")
    s.add_argument("id", nargs="?")
    v = sub.add_parser("verify", help="check one set against its manifest, or every set and the head")
    v.add_argument("id", nargs="?")
    u = sub.add_parser("unpack", help="put one set back into storage/active")
    u.add_argument("id")
    args = parser.parse_args(argv)
    try:
        room = room_of(args.room)
        if args.command == "report":
            lines = report(room, datetime.date.today())
            print("\n".join(lines) if lines else "storage/active is empty")
        elif args.command == "pack":
            final = pack(room, args.sources, args.owner, args.operation, args.title, args.set_name,
                         datetime.datetime.now().astimezone())
            print(f"packed: archives/sessions/{final.name}")
        elif args.command == "show":
            if args.id:
                folder = find_set(room, args.id)
                record = read_regular(folder / "SET.md").decode("utf-8")
                if record_field(folder, "Private"):
                    record = "".join(line for line in record.splitlines(keepends=True)
                                     if not line.startswith(("- Files: ", "- Bytes: ")))
                sys.stdout.write(record)
            else:
                lines = listing(room)
                print("\n".join(lines) if lines else "no set is held")
        elif args.command == "verify":
            folders = [find_set(room, args.id)] if args.id else list(sets_in(room).values())
            faults = [fault for folder in folders for fault in verify(room, folder)]
            if not args.id:
                faults += check_head(room)
            for fault in faults:
                print(f"FAULT {fault}")
            print(f"verify: {len(folders)} set(s), {len(faults)} fault(s)")
            return 1 if faults else 0
        elif args.command == "unpack":
            names = unpack(room, find_set(room, args.id))
            print("put back: " + ", ".join(f"storage/active/{n}" for n in names))
    except Refused as refusal:
        print(f"refused: {refusal}", file=sys.stderr)
        return 2
    except PermissionError:
        print("refused: permission denied", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
