# Technical Specification: capsule

Script: `ops/lib/scripts/capsule.py`. Tests: `tools/test/test_capsule.py`.
Builds the local six-question succession capsule or a pointer-only briefing for a named target room.

## Mechanics and Sequencing

The root is three parents above the script. Inventory defaults to the room logs directory. CANON_FILES follows help read: AGENTS, PoT, CONTEXT, CONSTRAINTS, class-specific identity guidance, RoR, NOW, INDEX, system map and manual. The closing instruction repeats that list. No parent canon or Dropbox folder is read or named.

`--key KEY` is required. `--registry PATH` defaults to the room's `ops/etc/resident-identities.json`, including when the destination is another room. Both capsule forms begin with the `session_clinic_orientation` tag and the `You are` line, with the selected row's role and person in one backticked label. For a Claude row, the header directs the resident to write nothing and reply with the single lowercase word `ready`; the remaining capsule is context for later. Only the role and person are copied from the registry; the provider selects the first-turn instruction. An unreadable registry, missing or duplicate key, unknown provider or label that cannot be represented is refused before writing any output.

No capsule contains a full session-identifier shape. The resolved working root and target room are printed unchanged, including short hex runs; if either path contains a full session-identifier shape, the build refuses before writing output. Elsewhere, a run of at least seven hex characters, case-insensitive, together with any following hyphen-separated hex groups, is replaced with `[identifier omitted]`. This includes identifiers, shortened marks and Git hashes in excerpts and other quoted paths. A label containing such a run is refused rather than renamed.

Without `--room`, or when it names this room, active-work excerpts come from NOW.md and docs/ops/README.md. Inventory summaries and local Git metadata supply evidence; absent evidence is labelled.

`--room PATH` names an existing directory. For another room, the briefing lists only the target and its existing root instruction files and read-in entry points. It does not load this room's Git, status, canon or inventory, or follow a pointer outside the target. When no recognized path exists, it says so. The named files, not the capsule, own their instructions.

`--inventory-dir` and `--output` select the inventory directory and dated output path. The inventory directory defaults to `logs/` under the target, and the tool writes both a dated (or explicitly named) capsule and a current copy. With a different target, the inventory directory and default output paths must stay inside it. Nothing is written into a live session.

## Tests and limits

Synthetic registry, inventory, rooms, mocked excerpts and Git metadata pin the opening label, the Claude birth instruction, identifier omission, local anchoring and target-only instructions. The identity suite uses generated capsules in synthetic Codex and Claude bodies and reads their names back. This tool grants no succession or deployment authority.
