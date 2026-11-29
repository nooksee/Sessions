# DP-SES-0025: The packer: pack and take land, with their binary

- Packet: DP-SES-0025
- Branch: agent/dp-ses-0025-2026-11-28
- Base: commit edb3846984b70652727065ade04abd106a5082ba
- Opened: 2026-11-28T17:30:13Z
- Integrator: claudine-colbert
- Contractor: joe-codex
- Auditor: claude-bernard
- Orchestrator: jo-hamming
- Authority: The operator's order that storage holds no operational file, and his correction of the head, kept in the Session Continuity Manager's handoff, digest 91f58f09, digest d39f9cfb and digest 2cc673c7

## Objective

The packer that emptied storage/active lands on main, so that no operational file stays in scratch or storage. pack.py and take.py arrive with the operator's correction: SESSIONS.md is a one-line head that names the newest set, and the list of sets is generated from the sets' own records. Then the Auditor's open nits and run conditions become code, each with a test: one writer at a time; no memory-mapped holder missed; no count of a private set outside it; a private set's writes in an order that can always finish; no link followed while walking a set; each new set naming the one before it; and SESSIONS.md and archives/sessions pinned as ignored. A binary, specs, suites, registry rows and the map follow, and three tracked lines stop naming a case by its storage path. History is not edited.

## Scope

- ops/lib/scripts/pack.py
- ops/lib/scripts/take.py
- ops/bin/pack
- docs/ops/specs/scripts/pack.md
- docs/ops/specs/scripts/take.md
- docs/ops/specs/binaries/pack.md
- tools/test/test_pack.py
- tools/test/test_take.py
- docs/ops/specs/tools/test/pack.md
- docs/ops/specs/tools/test/take.md
- docs/ops/registry/scripts.md
- docs/ops/registry/test.md
- docs/ops/registry/binaries.md
- docs/ops/README.md
- docs/ops/specs/scripts/prepare.md
- docs/ops/specs/scripts/custody.md
- docs/MANUAL.md
- ops/bin/help
- docs/ops/specs/binaries/help.md

## Gates

- full

## Results

- Closed: 2026-11-29T18:02:02Z
- Contractor: joe-codex
- Paths changed: 19
- Deviations: 1
- Tree: tree 3c9b722e903e714b165e22d742c3b176df233539
- Gate: exit 0 in 0 s: tools/test/test_alerts.py
- Gate: exit 0 in 0 s: tools/test/test_alerts_arity.py
- Gate: exit 0 in 0 s: tools/test/test_archive.py
- Gate: exit 0 in 0 s: tools/test/test_bloat.py
- Gate: exit 0 in 0 s: tools/test/test_capsule.py
- Gate: exit 0 in 0 s: tools/test/test_chamber.py
- Gate: exit 0 in 12 s: tools/test/test_closeout.py
- Gate: exit 0 in 0 s: tools/test/test_condense.py
- Gate: exit 0 in 0 s: tools/test/test_conflicts.py
- Gate: exit 0 in 1 s: tools/test/test_constitution.py
- Gate: exit 0 in 0 s: tools/test/test_custody.py
- Gate: exit 0 in 0 s: tools/test/test_dossier.py
- Gate: exit 0 in 0 s: tools/test/test_elide.py
- Gate: exit 0 in 0 s: tools/test/test_estimate.py
- Gate: exit 0 in 0 s: tools/test/test_filing.py
- Gate: exit 0 in 0 s: tools/test/test_fingerprint.py
- Gate: exit 0 in 0 s: tools/test/test_gate.py
- Gate: exit 0 in 4 s: tools/test/test_gauge.py
- Gate: exit 0 in 0 s: tools/test/test_history.py
- Gate: exit 0 in 2 s: tools/test/test_identity.py
- Gate: exit 0 in 0 s: tools/test/test_identity_held.py
- Gate: exit 0 in 0 s: tools/test/test_images.py
- Gate: exit 0 in 0 s: tools/test/test_inventory.py
- Gate: exit 0 in 0 s: tools/test/test_items.py
- Gate: exit 0 in 0 s: tools/test/test_janitor.py
- Gate: exit 0 in 0 s: tools/test/test_limits.py
- Gate: exit 0 in 0 s: tools/test/test_media.py
- Gate: exit 0 in 7 s: tools/test/test_mind.py
- Gate: exit 0 in 0 s: tools/test/test_miner.py
- Gate: exit 0 in 1 s: tools/test/test_myself.py
- Gate: exit 0 in 1 s: tools/test/test_name_counts.py
- Gate: exit 0 in 3 s: tools/test/test_notice.py
- Gate: exit 0 in 2 s: tools/test/test_open.py
- Gate: exit 0 in 0 s: tools/test/test_pack.py
- Gate: exit 0 in 41 s: tools/test/test_packet.py
- Gate: exit 0 in 2 s: tools/test/test_prepare.py
- Gate: exit 0 in 0 s: tools/test/test_pressure.py
- Gate: exit 0 in 0 s: tools/test/test_prime.py
- Gate: exit 0 in 0 s: tools/test/test_pycharm.py
- Gate: exit 0 in 8 s: tools/test/test_redact.py
- Gate: exit 0 in 0 s: tools/test/test_reid.py
- Gate: exit 0 in 0 s: tools/test/test_resources.py
- Gate: exit 0 in 0 s: tools/test/test_retention.py
- Gate: exit 0 in 0 s: tools/test/test_role_names.py
- Gate: exit 0 in 1 s: tools/test/test_ror_join.py
- Gate: exit 0 in 280 s: tools/test/test_rotate.py
- Gate: exit 0 in 0 s: tools/test/test_rotation.py
- Gate: exit 0 in 0 s: tools/test/test_rounds.py
- Gate: exit 0 in 0 s: tools/test/test_sandbox.py
- Gate: exit 0 in 0 s: tools/test/test_successor.py
- Gate: exit 0 in 0 s: tools/test/test_tablet.py
- Gate: exit 0 in 1 s: tools/test/test_take.py
- Gate: exit 0 in 0 s: tools/test/test_telemetry.py
- Gate: exit 0 in 0 s: tools/test/test_transcripts.py
- Gate: exit 0 in 0 s: tools/test/test_vitals.py
- Gate: exit 0 in 0 s: tools/test/test_watch.py
- Gate: exit 0 in 0 s: tools/test/test_workers.py
- Gate: exit 0 in 0 s: ops/bin/help --test
- Gate: exit 0 in 1 s: ops/bin/template --test

## Narrative

Pack and take now share validation for names and link text while keeping the manifest row format unchanged. An ambiguous link separator or a control byte in an entry name or link target gives a one-line refusal. Synthetic tests cover both link fields, entry types, unchanged valid rows, and staged readback that discards an invalid copy and retains the old head. No live set was read or changed; the kept-set compatibility readback belongs to independent audit. One earlier deviation is carried: a prototype take fixture briefly queried real process metadata before isolation, and changed no state.

## Audit

- Verdict: PASS
- Auditor: claude-bernard
- Audited: 2026-11-29T18:12:23Z
- Tree: tree 3c9b722e903e714b165e22d742c3b176df233539

## Audit note

Round 5, by difference from the round 4 tree. PASS.

The ask is met by refusal, the row form unchanged. A link row must hold its separator once, at the boundary of path and target, so it parses one way. A control byte in a file, folder or link name, a link target or a source name is a one-line refusal, exit 2, in pack, take and take readback, before a set is kept or the head moves. Suites pass, 41 and 35 tests; the new tests fail on the round 4 code in 168 subtests. All 57 suites pass on an export of the tree.

Planted on real trees, no mocks: under the round 4 code a link named a -> b to c and a link named a to b -> c wrote one manifest, and a newline in a target wrote an extra row. Here both refuse, as do names holding 0x0a, 0x0d, 0x09, 0x1b or 0x7f. Ordinary rows, an arrow in a file or folder name included, keep their bytes. pack and take refuse through main on one line; nothing moves or is copied.

The kept sets: all 169 in the room archive, recomputed read-only with this manifest code, equal their stored MANIFEST and id. In all three archive places, no name or link target holds a control byte or an ambiguous separator.

Note, not a fail reason: SET_FOLDER is still used with match, so a lane folder whose name ends in a newline is taken as a set. Only a write into the lane from outside the tools makes one; verify of all sets then exits 1 with a fault. A later packet could use fullmatch there, as this round did for NAME.
