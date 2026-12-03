#!/usr/bin/env python3
"""Build a Codex succession capsule from this room or another room's pointers."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
INVENTORY = ROOT / "logs"
REGISTRY = ROOT / "ops/etc/resident-identities.json"
# Filter short hex marks, long runs and UUIDs, including Git hashes. The
# resolved working root and target room are inserted separately, unchanged;
# either room path containing a full session-identifier shape is refused.
IDENTIFIER_SHAPE = re.compile(r"[0-9a-f]{7,}(?:-[0-9a-f]+)*", re.IGNORECASE)
SESSION_IDENTIFIER_SHAPE = re.compile(r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}", re.IGNORECASE)
CLAUDE_READY = (
    "For this birth, write nothing. Reply with the single lowercase word ready and nothing else. "
    "The rest of this capsule is context for later.\n"
)
CANON_FILES = [
    "AGENTS.md", "PoT.md", "ops/lib/manifests/CONTEXT.md",
    "ops/lib/manifests/CONSTRAINTS.md", "CLAUDE.md", "RoR.md",
    "NOW.md", "INDEX.md", "docs/ops/README.md", "docs/MANUAL.md",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--key", required=True, help="Resident registry key.")
    parser.add_argument("--registry", type=Path, default=REGISTRY, help="Resident identity registry.")
    parser.add_argument("--room", type=Path, default=ROOT, help="Target room (default: this room).")
    parser.add_argument("--inventory-dir", type=Path, help="Inventory and current capsule directory (default: target room logs).")
    parser.add_argument("--output", help="Optional output path.")
    return parser.parse_args()


def run_git(args: list[str]) -> str:
    result = subprocess.run(["git", *args], cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    return result.stdout.strip() if result.returncode == 0 else result.stderr.strip()


def read_first_lines(path: Path, max_lines: int) -> str:
    if not path.exists():
        return "missing"
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    return "\n".join(lines[:max_lines])


def read_summary(path: Path) -> str:
    if not path.exists():
        return "No current evidence file found."
    text = path.read_text(encoding="utf-8", errors="replace").strip()
    return text[:6000]


def load_json(path: Path) -> dict:
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def room_briefing(room: Path) -> str:
    """Name only instructions and read-in entry points present in the target."""
    def present(ref: str) -> bool:
        path = room / ref
        return path.is_file() and path.resolve().is_relative_to(room)

    lines = ["Read the target room's own instructions and follow its read-in:"]
    for ref in ("AGENTS.md", "CODEX.md", "CLAUDE.md", "PoT.md", "README.md", "docs/START-HERE.md"):
        if present(ref):
            lines.append(f"- `{ref}`")
    for ref, invocation in (("ops/bin/help", "ops/bin/help read"), ("ops/bin/open", "ops/bin/open")):
        if present(ref):
            lines.append(f"- Read-in entry point: `{invocation}`")
    if len(lines) == 1:
        lines.append("- No known instruction or read-in file was found in the target room.")
    body = IDENTIFIER_SHAPE.sub("[identifier omitted]", "\n".join(lines))
    return f"# Codex Succession Capsule\n\nTarget room: `{room}`.\n\n{body}\n"


def orientation_header(key: str, registry: Path) -> str:
    try:
        data = json.loads(registry.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, ValueError) as exc:
        raise ValueError("resident identity registry could not be read") from exc
    rows = data.get("identities") if isinstance(data, dict) else None
    if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
        raise ValueError("resident identity registry has no valid identities list")
    matches = [row for row in rows if row.get("key") == key]
    if not matches:
        raise ValueError("resident key is not in the registry")
    if len(matches) != 1:
        raise ValueError("resident key is ambiguous in the registry")
    role, person, provider = (matches[0].get(field) for field in ("role", "person", "provider"))
    for part in (role, person):
        if (not isinstance(part, str) or not part or part != part.strip()
                or not part.isprintable() or any(char in part for char in "`()<>")
                or IDENTIFIER_SHAPE.search(part)):
            raise ValueError("registry role or person cannot form an orientation label")
    if provider not in ("claude", "codex", "copilot"):
        raise ValueError("registry provider is not recognized")
    ready = CLAUDE_READY if provider == "claude" else ""
    return f"<session_clinic_orientation>\nYou are `{role} ({person})`.\n{ready}</session_clinic_orientation>\n\n"


def build_capsule(inventory_dir: Path, room: Path | None = None, *, key: str,
                  registry: Path = REGISTRY) -> str:
    root = ROOT.resolve()
    room = root if room is None else room.resolve()
    if any(SESSION_IDENTIFIER_SHAPE.search(str(path)) for path in (root, room)):
        raise ValueError("working root or target room path contains a session-identifier shape")
    header = orientation_header(key, registry)
    if not room.is_dir():
        raise ValueError(f"target room is not a directory: {room}")
    if room != root:
        return header + room_briefing(room)
    now = dt.datetime.now().isoformat(timespec="seconds")
    branch = run_git(["branch", "--show-current"])
    head = run_git(["rev-parse", "--short", "HEAD"])
    status = run_git(["status", "--short"]) or "clean"
    canon_lines = "\n".join(f"- `{item}`" for item in CANON_FILES)
    session_assets = load_json(inventory_dir / "codex-session-assets-current.json")
    bloat = load_json(inventory_dir / "codex-session-bloat-analysis-current.json")
    status_excerpt = read_first_lines(ROOT / "NOW.md", 60)
    review_excerpt = read_first_lines(ROOT / "docs/ops/README.md", 80)
    session_summary = read_summary(inventory_dir / "codex-session-assets-summary.txt")
    bloat_summary = read_summary(inventory_dir / "codex-session-bloat-analysis-summary.txt")

    session_files = session_assets.get("session_files", "unknown")
    total_bytes = session_assets.get("total_bytes", "unknown")
    parse_errors = bloat.get("parse_errors", "unknown")
    line_count = bloat.get("line_count", "unknown")

    intro = f"""# Codex Succession Capsule

Generated: {now}

## 1. Operator And Interaction Rules
The operator holds final authority. The working root for this repo is `{root}`.

"""
    brief = f"""Standing behavior rules:

- No contractions across any scope, including project documents.
- Quantitative reporting is required for deviations from protocol.
- Absolute literalism applies; ambiguity should be clarified before risky action.
- Repo canon outranks session memory.
- Payload-changing operations require evidence, logs, and reversible posture unless explicitly authorized otherwise.

## 2. Active Repo And Canon
- Branch: `{branch}`
- Head: `{head}`
- Status:

```text
{status}
```

Boot canon:

{canon_lines}

## 3. Current Active Work Lanes
Current status excerpt:

```text
{status_excerpt}
```

Current system-map excerpt:

```text
{review_excerpt}
```

## 4. Changes Since Prior Checkpoint
Session evidence currently reports `{session_files}` local session assets totaling `{total_bytes}` bytes.

Latest session bloat analysis reports `{line_count}` JSONL lines and `{parse_errors}` parse errors for the analyzed session.

Session asset summary:

```text
{session_summary}
```

Session bloat summary:

```text
{bloat_summary}
```

## 5. Risks, Hard Rules, And Boundaries
- Do not edit live Codex session files.
- Do not commit raw sessions, repaired seeds, auth files, tokens, or credential material.
- Keep live session storage outside synchronised payload.
- Treat session derivatives as experimental boot aids, not canon.
- Preserve private quarantine separately from live payload.
- Exact duplicate retirement requires hash evidence.
- Non-exact duplicate or derivative-family work requires adjudication evidence.
- Keep handoffs in the private room handoff lane.

## 6. Next Concrete Move
If this capsule is used by a successor thread:

1. Read the boot canon listed above in order.
2. Follow the class-specific identity instructions before private evidence.
3. Run `git status --short --branch`.
4. Refresh only the evidence lane requested by the operator.
5. If session repair is the task, run read-only analysis first and operate on copies only.

payload_moves: 0
permanent_deletes: 0
source_session_edits: 0
"""
    return header + intro + IDENTIFIER_SHAPE.sub("[identifier omitted]", brief)


def main() -> None:
    args = parse_args()
    room = args.room.resolve()
    inventory_dir = args.inventory_dir if args.inventory_dir is not None else room / INVENTORY.name
    if room != ROOT.resolve() and not inventory_dir.resolve().is_relative_to(room):
        raise SystemExit("inventory directory must be inside the target room")
    try:
        text = build_capsule(inventory_dir, room, key=args.key, registry=args.registry)
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc
    if args.output:
        output = Path(args.output)
    else:
        stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
        output = inventory_dir / f"codex-succession-capsule-{stamp}.md"
    current = inventory_dir / "codex-succession-capsule-current.md"
    if room != ROOT.resolve():
        defaults = (current,) if args.output else (current, output)
        if any(not path.resolve().is_relative_to(room) for path in defaults):
            raise SystemExit("default capsule paths must stay inside the target room")
    inventory_dir.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")
    current.write_text(text, encoding="utf-8")
    print(f"capsule: {output}")
    print(f"current: {current}")
    print("payload_moves: 0")
    print("permanent_deletes: 0")
    print("source_session_edits: 0")


if __name__ == "__main__":
    main()
