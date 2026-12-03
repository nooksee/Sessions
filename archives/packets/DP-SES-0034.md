# DP-SES-0034: Successor tools: founding orientation and a capsule room

- Packet: DP-SES-0034
- Branch: agent/dp-ses-0034-2026-11-30
- Base: commit 544c566d3165652c5d6c07e5b4725ad7686959a5
- Opened: 2026-11-30T19:51:19Z
- Integrator: claudine-colbert
- Contractor: joe-codex
- Auditor: claude-bernard
- Orchestrator: jo-hamming
- Authority: The operator's direction to carry the room's move through, kept in the Session Continuity Manager's room-move case, digest 24512c5c

## Objective

Before the room's move, the tools that read a resident's body learn the Codex successor's founding turn. myself.py and identity.py read a Codex thread's orientation only from its first user message when it opens with the orientation tag, with the parser that reads a Claude body; a later message of any route is never a claim. A body never rotated has no orientation, and the body leg says so in its own word, which alone does not make the result fail closed. A disagreeing orientation, and rows that do not parse, stay loud, and the result line names the legs that carry identity. capsule.py takes the target room and names only that room's files. Tests on invented bodies and rooms; specs, two new suite specs and the counts follow. The order answers the five design questions.

## Scope

- ops/lib/scripts/myself.py
- docs/ops/specs/scripts/myself.md
- tools/test/test_myself.py
- docs/ops/specs/tools/test/myself.md
- ops/lib/scripts/identity.py
- docs/ops/specs/scripts/identity.md
- tools/test/test_identity.py
- docs/ops/specs/tools/test/identity.md
- ops/lib/scripts/capsule.py
- docs/ops/specs/scripts/capsule.md
- tools/test/test_capsule.py
- docs/ops/specs/tools/test/capsule.md
- docs/ops/registry/test.md

## Gates

- full

## Results

- Closed: 2026-12-02T18:07:04Z
- Contractor: joe-codex
- Paths changed: 13
- Deviations: 2
- Tree: tree 34536a776eddb42046f05daca430ec2e0c3fd4e6
- Gate: exit 0 in 1 s: tools/test/test_alerts.py
- Gate: exit 0 in 0 s: tools/test/test_alerts_arity.py
- Gate: exit 0 in 0 s: tools/test/test_anchor.py
- Gate: exit 0 in 0 s: tools/test/test_archive.py
- Gate: exit 0 in 0 s: tools/test/test_bloat.py
- Gate: exit 0 in 0 s: tools/test/test_capsule.py
- Gate: exit 0 in 0 s: tools/test/test_chamber.py
- Gate: exit 0 in 11 s: tools/test/test_closeout.py
- Gate: exit 0 in 0 s: tools/test/test_condense.py
- Gate: exit 0 in 0 s: tools/test/test_conflicts.py
- Gate: exit 0 in 1 s: tools/test/test_constitution.py
- Gate: exit 0 in 1 s: tools/test/test_custody.py
- Gate: exit 0 in 0 s: tools/test/test_dossier.py
- Gate: exit 0 in 0 s: tools/test/test_elide.py
- Gate: exit 0 in 0 s: tools/test/test_estimate.py
- Gate: exit 0 in 0 s: tools/test/test_filing.py
- Gate: exit 0 in 0 s: tools/test/test_fingerprint.py
- Gate: exit 0 in 0 s: tools/test/test_gate.py
- Gate: exit 0 in 3 s: tools/test/test_gauge.py
- Gate: exit 0 in 0 s: tools/test/test_history.py
- Gate: exit 0 in 2 s: tools/test/test_identity.py
- Gate: exit 0 in 0 s: tools/test/test_identity_held.py
- Gate: exit 0 in 0 s: tools/test/test_images.py
- Gate: exit 0 in 0 s: tools/test/test_inventory.py
- Gate: exit 0 in 0 s: tools/test/test_items.py
- Gate: exit 0 in 0 s: tools/test/test_janitor.py
- Gate: exit 0 in 0 s: tools/test/test_limits.py
- Gate: exit 0 in 0 s: tools/test/test_media.py
- Gate: exit 0 in 9 s: tools/test/test_mind.py
- Gate: exit 0 in 0 s: tools/test/test_miner.py
- Gate: exit 0 in 1 s: tools/test/test_myself.py
- Gate: exit 0 in 0 s: tools/test/test_name_counts.py
- Gate: exit 0 in 3 s: tools/test/test_notice.py
- Gate: exit 0 in 2 s: tools/test/test_open.py
- Gate: exit 0 in 0 s: tools/test/test_pack.py
- Gate: exit 0 in 42 s: tools/test/test_packet.py
- Gate: exit 0 in 2 s: tools/test/test_prepare.py
- Gate: exit 0 in 0 s: tools/test/test_pressure.py
- Gate: exit 0 in 0 s: tools/test/test_prime.py
- Gate: exit 0 in 0 s: tools/test/test_pycharm.py
- Gate: exit 0 in 10 s: tools/test/test_redact.py
- Gate: exit 0 in 0 s: tools/test/test_reid.py
- Gate: exit 0 in 0 s: tools/test/test_resources.py
- Gate: exit 0 in 0 s: tools/test/test_retention.py
- Gate: exit 0 in 0 s: tools/test/test_role_names.py
- Gate: exit 0 in 1 s: tools/test/test_ror_join.py
- Gate: exit 0 in 305 s: tools/test/test_rotate.py
- Gate: exit 0 in 0 s: tools/test/test_rotation.py
- Gate: exit 0 in 2 s: tools/test/test_rounds.py
- Gate: exit 0 in 0 s: tools/test/test_sandbox.py
- Gate: exit 0 in 0 s: tools/test/test_successor.py
- Gate: exit 0 in 0 s: tools/test/test_tablet.py
- Gate: exit 0 in 2 s: tools/test/test_take.py
- Gate: exit 0 in 0 s: tools/test/test_telemetry.py
- Gate: exit 0 in 0 s: tools/test/test_transcripts.py
- Gate: exit 0 in 0 s: tools/test/test_vitals.py
- Gate: exit 0 in 0 s: tools/test/test_watch.py
- Gate: exit 0 in 0 s: tools/test/test_workers.py
- Gate: exit 0 in 0 s: ops/bin/help --test
- Gate: exit 0 in 1 s: ops/bin/template --test

## Narrative

F3 preserves both resolved room paths, refuses a full session-identifier shape in either before output, and leaves the remaining text filtered; F4 keeps an unread first legacy capsule and catches M10. F5 restores the tool-relative root and canon-file existence assertions without changing the patched-root builds: all eleven capsule tests pass, M22 fails the root assertion, and M24 fails the canon-file assertion. The dated export passed all 60 gates. The design preflight was present, this round adds four test lines, and no viable structural fix in this round was deferred. The round-one self-check baseline invocation used system scratch; the round-one identity baseline invocation used system scratch. Round four incurred no additional deviations or live acts.

## Audit

- Verdict: PASS
- Auditor: claude-bernard
- Audited: 2026-12-03T06:07:36Z
- Tree: tree 34536a776eddb42046f05daca430ec2e0c3fd4e6

## Audit note

PASS, round 4. Tree 34536a776edd on commit 544c566d3165: 13 paths, 0 outside scope. The change since round 3 read whole: four lines added to tools/test/test_capsule.py and nothing else (delta digest 6787c2dc; full diff digest 99e8f0d8). F5 is closed: test_room_canon_and_no_retired_instructions again asserts that ROOT is the tool's resolved path, parents 3, and that every CANON_FILES entry exists there, both computed from the tool's own path. The gate passes 60 of 60 on an export at a path holding the tree mark. Mutants: 25 of 25 caught, control clean; M22 and M24 now fail test_capsule. Round 3 also dropped DP-SES-0024's INVENTORY assertion; a mutant naming another inventory folder still fails test_capsule (the CLI output test), on round 4 as on round 2, so it leaves no gap. identity.py, myself.py and capsule.py are byte-equal to round 3, so the round-3 real-store table stands for this tree, inferred and not re-measured: named 7 to 7; capsule without name 5 to 1; no capsule 3 to 6; unknown 0 to 1; parity on all 15. No finding. Nit carried by the Integrator: dates inside other quoted paths.
