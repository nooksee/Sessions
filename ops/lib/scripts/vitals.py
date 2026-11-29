#!/usr/bin/env python3
"""Read-only Claude clinic: current fullness, compaction damage and media.

Capacity uses the gauge's reading and reviewed model window against closeout's
rotation line. Byte size is a column, not a capacity signal. Media can give an
advisory; repeated or lossy recent compactions are a separate damage signal.
Missing or superseded capacity evidence is shown explicitly.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import importlib.util
import json
import os
import stat
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # Direct invocations must not cache the sibling readers.


def load_neighbor(name: str):
    spec = importlib.util.spec_from_file_location(f"vitals_{name}", Path(__file__).with_name(name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


gauge = load_neighbor("gauge")
closeout = load_neighbor("closeout")
PROJECTS_ROOT = gauge.CLAUDE_ROOT
WARN_IMG_MB = 10.0

# Compaction telemetry. Claude Code writes a `compact_boundary` system row
# carrying `compactMetadata` with preTokens, postTokens, and
# cumulativeDroppedTokens. This checker did not read it until 2026-08-05, which
# is why it rated this resident `healthy` at 21 MB on the same day the resident
# delivered a fabricated finding to Control after a compaction that carried
# 12,705 of 974,001 tokens forward -- a 1.3% carry.
#
# Carry ratio is the damage signal, not file size. A compaction that keeps
# almost nothing preserves conclusions while discarding the evidence that
# produced them, and the resident then relays those conclusions without being
# able to re-derive them.
WARN_COMPACTS = 3
CRIT_COMPACTS = 8
WARN_CARRY_PCT = 25.0
CRIT_CARRY_PCT = 5.0

# Only compactions inside this window count toward a treadmill verdict.
#
# A transplanted resident inherits its donor's compaction rows, because the
# donor's active window is copied in verbatim. Jean-Luc Claude was staffed
# 2026-08-02 and carries eight compactions dated 2026-06-20 to 2026-07-07, all
# of them Addition II's history and none of them his. Counting those rated him
# CRITICAL on his third day alive.
#
# Recency separates the two cleanly and needs no marker string: a compaction
# from four weeks ago says nothing about whether this body is shedding context
# now, whoever it originally belonged to.
RECENT_DAYS = 14

# Nested donor compactions can report postTokens above preTokens, yielding
# carry ratios of 150% or 375%. Those are measurement artifacts of the donor's
# own nesting, not signal. Anything above this is discarded rather than trusted.
MAX_PLAUSIBLE_CARRY_PCT = 100.0

VERDICT_ORDER = {
    "healthy": 0,
    "treat-images": 1,
    "capacity-unknown": 2,
    "compact-treadmill": 3,
    "CRITICAL-compact-treadmill": 4,
    "CRITICAL": 5,
}


def claude_names(identities: list) -> dict[str, str]:
    """Name only unique Claude registry bindings, without inferring from the cwd."""
    names, seen, ambiguous = {}, set(), set()
    for row in identities:
        if not isinstance(row, dict) or row.get("provider") != "claude":
            continue
        native, role, person = (row.get(k) for k in ("session_id", "role", "person"))
        if not isinstance(native, str) or not native:
            continue
        if native in seen:
            ambiguous.add(native)
        seen.add(native)
        if all(isinstance(v, str) and v.strip() and len(v.splitlines()) == 1 and
               not v.endswith(("\r", "\n")) for v in (role, person)):
            names[native] = f"{role.strip()} ({person.strip()})"
    return {key: name for key, name in names.items() if key not in ambiguous}


def patient_label(path: Path, names: dict[str, str]) -> str:
    # Key the body by its store-relative name, not the display name or short
    # session prefix. Use a tag so a registered label does not expose its store.
    relative = os.fsencode(path.parent.name) + b"/" + os.fsencode(path.name)
    tag = hashlib.sha256(relative).hexdigest()[:16]
    return f"{names.get(path.stem, path.parent.name)} [{tag}] / {path.name[:20]}"


class ClaudeStoreError(OSError):
    """The complete Claude body list could not be established."""


def claude_bodies(root: Path) -> list[Path]:
    """List the whole two-level store or refuse, without a partial result."""
    bodies = []
    scope = "Claude projects root"
    try:
        stores = sorted(root.iterdir())
        scope = "Claude store folder or body metadata"
        for store in stores:
            if not stat.S_ISDIR(store.stat().st_mode):
                continue
            for body in sorted(store.iterdir()):
                if body.name.endswith(".jsonl") and stat.S_ISREG(body.lstat().st_mode):
                    bodies.append(body)
    except OSError as exc:
        raise ClaudeStoreError(f"cannot scan {scope} ({type(exc).__name__})") from exc
    return bodies


def capacity(path: Path, windows: dict) -> tuple[float | None, str | None]:
    try:
        reading = gauge.read_claude(path)
    except OSError:
        return None, "usage-unreadable"
    if reading.get("compaction_after"):
        return None, "awaiting-post-compaction-usage"
    if "tokens" not in reading:
        return None, "usage-unavailable"
    if not isinstance(reading.get("model"), str) or not reading["model"]:
        return None, "model-unavailable"
    # The status line does not name a body; do not borrow its unverified window.
    gauge.resolve_window(reading, windows, None)
    if not reading.get("window"):
        return None, "window-unknown"
    if reading["tokens"] > reading["window"]:
        return None, "usage-exceeds-window"
    return reading["tokens"] / reading["window"], None


def parse_stamp(value) -> dt.datetime | None:
    if not isinstance(value, str):
        return None
    try:
        return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None


def scan_images(obj, acc):
    """Count inline media payloads, in BOTH shapes a Claude body uses.

    A Claude body carries media two ways. The message content block,
    `{"type": "image", "source": {"data": ...}}`, and the tool result,
    `toolUseResult.file = {"filePath": ..., "base64": ..., "originalSize": ...}`,
    which has no `type` and no `source` at all.

    Only the first was counted until 2026-09-08. Measured on Home Advisor that
    day: the checker reported 100.6 MB across 209 blocks against an actual
    170.1 MB across 355 -- it was blind to 69.5 MB, 40.8 percent of her real
    media load, and the operator was shown the smaller number.

    The same second shape was found and fixed in
    `externalize_claude_image_payloads.py` on 2026-08-28. The treatment learned
    it; the detector did not, so for eleven days the tool that removes media
    saw more than the tool that looks for it. Fixing one half of a pair and not
    the other is how a measurement quietly stops being a measurement.
    """
    if isinstance(obj, dict):
        if obj.get("type") == "image" and isinstance(obj.get("source"), dict):
            data = obj["source"].get("data") or ""
            if data:
                acc[0] += 1
                acc[1] += len(data)
        b64 = obj.get("base64")
        if isinstance(b64, str) and b64 and not b64.startswith("[media externalized"):
            acc[0] += 1
            acc[1] += len(b64)
        for v in obj.values():
            scan_images(v, acc)
    elif isinstance(obj, list):
        for v in obj:
            scan_images(v, acc)


def measure(path: Path, windows: dict | None = None) -> dict:
    size = path.stat().st_size
    rows = users = assistants = bad = 0
    acc = [0, 0]  # image_count, image_bytes
    compacts = recent = 0
    last_meta: dict | None = None
    dropped = 0
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=RECENT_DAYS)
    with path.open(encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except Exception:
                bad += 1
                continue
            if not isinstance(r, dict):
                bad += 1
                continue
            rows += 1
            t = r.get("type")
            if t == "user":
                users += 1
            elif t == "assistant":
                assistants += 1
            # Count the system boundary row, not the summary row: each
            # compaction emits exactly one boundary. Matching on the string
            # anywhere in the line would also hit ordinary prose that happens
            # to discuss compaction, which inflated an earlier hand count of
            # this resident from 3 to 15.
            if r.get("subtype") == "compact_boundary":
                compacts += 1
                meta = r.get("compactMetadata")
                if isinstance(meta, dict):
                    dropped = max(dropped, meta.get("cumulativeDroppedTokens") or 0)
                    stamp = parse_stamp(r.get("timestamp"))
                    # A boundary at row 0 is the seam this body was cut at, not
                    # a symptom. A resident rotated by an active-window trim
                    # starts with the boundary as its tree root; counting it
                    # would greet the successor with a CRITICAL verdict earned
                    # entirely by its predecessor. Same error class as counting
                    # a donor's inherited compactions, and it survives the
                    # recency window because the cut is by definition recent.
                    origin_seam = rows == 1
                    if stamp is not None and stamp >= cutoff and not origin_seam:
                        recent += 1
                        last_meta = meta
            scan_images(r, acc)

    img_mb = acc[1] / 1e6
    carry_pct: float | None = None
    if last_meta:
        pre = last_meta.get("preTokens") or 0
        post = last_meta.get("postTokens") or 0
        if pre:
            ratio = 100.0 * post / pre
            if ratio <= MAX_PLAUSIBLE_CARRY_PCT:
                carry_pct = ratio

    starved = carry_pct is not None and carry_pct < WARN_CARRY_PCT
    gutted = carry_pct is not None and carry_pct < CRIT_CARRY_PCT
    fullness, capacity_reason = capacity(path, gauge.window_table(gauge.SPEC) if windows is None else windows)

    if fullness is not None and fullness >= closeout.DUE:
        verdict = "CRITICAL"
    elif recent >= CRIT_COMPACTS or (recent >= 1 and gutted):
        verdict = "CRITICAL-compact-treadmill"
    elif recent >= WARN_COMPACTS or (recent >= 1 and starved):
        verdict = "compact-treadmill"
    elif fullness is None:
        verdict = "capacity-unknown"
    elif img_mb >= WARN_IMG_MB:
        verdict = "treat-images"
    else:
        verdict = "healthy"
    return dict(size=size, rows=rows, users=users, assistants=assistants,
               bad=bad, img_count=acc[0], img_mb=img_mb, verdict=verdict,
               compacts=compacts, recent=recent, carry_pct=carry_pct,
               dropped=dropped, fullness=fullness, capacity_reason=capacity_reason)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=PROJECTS_ROOT)
    ap.add_argument("--registry", type=Path, default=gauge.REGISTRY)
    ap.add_argument("--only-flagged", action="store_true",
                    help="omit healthy rows")
    args = ap.parse_args()

    try:
        files = claude_bodies(args.root)
    except ClaudeStoreError as exc:
        print(f"vitals: {exc}", file=sys.stderr)
        return 1
    try:
        identities = json.loads(args.registry.read_text(encoding="utf-8"))["identities"]
        if not isinstance(identities, list):
            raise TypeError
    except (OSError, ValueError, KeyError, TypeError):
        identities = []
        print("vitals: registry unavailable; using store folder names")
    names = claude_names(identities)
    windows = gauge.window_table(gauge.SPEC)
    print(f"{'size':>7} {'rows':>6} {'imgMB':>6} {'imgs':>5} {'cmp':>7} {'carry':>6} {'fullness':>9}  "
          f"{'verdict':<26}  room / session")
    print(f"{'':>7} {'':>6} {'':>6} {'':>5} {'rec/tot':>7}")
    worst = "healthy"
    flagged = []
    for f in files:
        label = patient_label(f, names)
        try:
            m = measure(f, windows)
        except OSError:
            m = dict(verdict="capacity-unknown", capacity_reason="body-unreadable")
        if VERDICT_ORDER[m["verdict"]] > VERDICT_ORDER[worst]:
            worst = m["verdict"]
        if m["verdict"] != "healthy":
            flagged.append((label, m))
        if args.only_flagged and m["verdict"] == "healthy":
            continue
        if "size" not in m:
            print(f"    ?MB      -      -     -       -      -  -({m['capacity_reason']})  "
                  f"{m['verdict']:<26}  {label}")
            continue
        carry = "-" if m["carry_pct"] is None else f"{m['carry_pct']:.1f}%"
        cmp_col = f"{m['recent']}/{m['compacts']}"
        fullness = (f"-({m['capacity_reason']})" if m["fullness"] is None else f"{m['fullness']:.1%}")
        print(f"{m['size']//1_000_000:>5}MB {m['rows']:>6} {m['img_mb']:>6.1f} "
              f"{m['img_count']:>5} {cmp_col:>7} {carry:>6} {fullness:>9}  "
              f"{m['verdict']:<26}  {label}")
    print(f"\nworst verdict: {worst}   flagged: {len(flagged)}")
    for label, m in flagged:
        if m["verdict"] == "treat-images":
            action = "elide images (Tier-B, keep every turn)"
        elif m["verdict"] == "capacity-unknown":
            action = f"check context usage ({m['capacity_reason']})"
        elif m["verdict"].endswith("compact-treadmill"):
            carry = "unknown" if m["carry_pct"] is None else f"{m['carry_pct']:.1f}%"
            action = (f"rotate: {m['recent']} compaction(s) in the last "
                      f"{RECENT_DAYS} days (of {m['compacts']} total), last "
                      f"carried {carry}, {m['dropped']:,} tokens dropped")
        else:
            action = "rotate / trim"
        print(f"  [{m['verdict']}] {label} -> {action}")
    return 2 if worst.startswith("CRITICAL") else 0


if __name__ == "__main__":
    raise SystemExit(main())
