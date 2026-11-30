# Technical Specification: take

Script: `ops/lib/scripts/take.py`. Tests: `tools/test/test_take.py` (TEST-59). Original writer: `session-doctor`. Adopting writer: `joe-codex`. Status: implemented; no scheduled execution.

## First Principles Rationale

An external preserved set can join the room's kept sets without altering the source. The readback and optional expected ID bind what was copied; they never authorize removal from the source medium.

## Mechanics and Sequencing

1. Use [pack take](../binaries/pack.md) with an absolute external directory or regular loose files, a registered owner and an operation. Loose files require `--set-name`. Linked source components, the room itself, its descendants and its ancestors are refused before scanning the source tree. The input is never renamed or removed.
2. Under the same lock as [pack](pack.md), check space plus a two-GiB reserve. Hash while copying into an owned staging set. Read back the staged payload; compare its manifest and check `--expect-id` when supplied. A directory scan error in sizing, copying or readback refuses the take; an incomplete staged copy is not certified. Permission denials are one-line refusals with status 2. Refuse duplicate IDs. Copy link text, not link targets.
   Source names, copied entries and staged readback use the [packer manifest rules](pack.md#mechanics-and-sequencing): no control bytes in names or link targets and exactly one separator in a link row. Invalid fields refuse before the set is kept or the head changes.
3. Write the record and manifest, place the set under `archives/sessions/`, and advance `SESSIONS.md` from the recorded predecessor. If a late step fails, discard only the new copy and attempt to restore the old head even if cleanup fails. Cleanup opens the owned copy root and its directories before descent; it does not follow links. If it cannot finish, the refusal names the unfinished copy for reconciliation before retry. A taken set has no active-lane origin and cannot be unpacked there.
4. Use `--private` only for material the law protects or the operator designated (PoT 5.1.4). The record omits file and byte counts, but the manifest remains inside the private set. The `make_private` source helper replaces only the record of an eligible taken set, under the same lock; it changes neither head nor manifest. It is not a command-line subcommand.
5. When the private mark no longer applies and the change is authorized, `pack take --restore-counts ID` restores the totals for one taken set by its eight-digit ID. It accepts only `--room` alongside that option, never arguments for a new take. Under the same lock it requires one private line ending in a line feed, regardless of the reason wording, no existing Files or Bytes line, and a taken-set origin rather than a case packed from `storage/active/`. It reads the whole regular manifest and checks it against the ID and exactly one matching SHA-256 line in the record; missing, unreadable, incomplete, malformed or ambiguous evidence refuses. Count only regular-file rows and sum their recorded sizes, excluding links and empty directories. Replace the private line in `SET.md` with those counts through an exclusive part file and one rename; a failed rename keeps the prior record. The payload is not read, and the payload, manifest, head and ID stay unchanged.

## Anecdotal Anchor

The earlier private loose-set format printed a count in its root pointer. One-line heads no longer carry that information. The private reason in the record is law or operator designation, not a standing preference of a resident.

## Integrity Filter Warnings

The copy is not an independent custody clearance. Keep the kept lane, manifests, source paths and head out of Git and do not publish them. A private set's file and byte counts stay inside that set (PoT 5.1.4). Do not infer authorization to read or change another set from the availability of this tool.
