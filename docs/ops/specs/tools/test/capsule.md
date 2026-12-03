# Technical Specification: capsule tests

Suite: `tools/test/test_capsule.py` (TEST-13). Tool: `ops/lib/scripts/capsule.py`. Status: eleven tests.

## First Principles Rationale

A capsule for a different room must not carry the source room's instructions or evidence. Existing target files, not the caller's working directory, determine what it points to.

## Mechanics and Sequencing

Run `python3 -I -B tools/test/test_capsule.py` from the room. All capsule builds use a patched root or an invented room, never the checkout path. Both output forms open with the exact synthetic registry label and instruct Claude to write nothing and answer `ready`. Dated working and target paths are preserved, while planted identifier shapes elsewhere are omitted. Target-room tests prove that only existing, contained instruction files and read-in entry points are listed, and that no local inventory, Git or excerpts are read for a foreign target. CLI tests write both outputs in an invented room and refuse a full session-identifier shape in either room path before writing, a missing target, an out-of-room inventory directory, a default output that points outside the target, an absent or ambiguous key, an unsupported provider and inadmissible label text. A failure or error exits nonzero.

## Anecdotal Anchor

The successor tools packet gave the capsule a target room so a resident moving between rooms can begin with the receiving room's own instructions.

## Integrity Filter Warnings

No real body, evidence, live session or other room is written by the suite. It does not exercise succession, custody or rebinding.
