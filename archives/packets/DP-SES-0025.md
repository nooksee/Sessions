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

- Closed: 2026-11-29T17:17:31Z
- Contractor: joe-codex
- Paths changed: 19
- Deviations: 1
- Tree: tree 6d01b24b82ce79db24c8d652259befdd39945e02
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
- Gate: exit 0 in 3 s: tools/test/test_gauge.py
- Gate: exit 0 in 0 s: tools/test/test_history.py
- Gate: exit 0 in 1 s: tools/test/test_identity.py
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
- Gate: exit 0 in 2 s: tools/test/test_notice.py
- Gate: exit 0 in 2 s: tools/test/test_open.py
- Gate: exit 0 in 0 s: tools/test/test_pack.py
- Gate: exit 0 in 41 s: tools/test/test_packet.py
- Gate: exit 0 in 2 s: tools/test/test_prepare.py
- Gate: exit 0 in 0 s: tools/test/test_pressure.py
- Gate: exit 0 in 0 s: tools/test/test_prime.py
- Gate: exit 0 in 0 s: tools/test/test_pycharm.py
- Gate: exit 0 in 9 s: tools/test/test_redact.py
- Gate: exit 0 in 0 s: tools/test/test_reid.py
- Gate: exit 0 in 0 s: tools/test/test_resources.py
- Gate: exit 0 in 0 s: tools/test/test_retention.py
- Gate: exit 0 in 0 s: tools/test/test_role_names.py
- Gate: exit 0 in 1 s: tools/test/test_ror_join.py
- Gate: exit 0 in 275 s: tools/test/test_rotate.py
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

The audit rework makes an unreadable folder refuse the active-lane report without printing partial totals. Take opens the owned copy root before cleanup, names any unfinished copy it cannot remove, and attempts to restore the prior head regardless. Permission denials are single-line refusals, and an unreadable record cannot be treated as missing its privacy field. Six regression tests detected the old behavior, and four real-mode probes passed in invented rooms. One earlier deviation is carried: a prototype take fixture briefly queried real process metadata before it was isolated, and changed no state. No live set was used in this rework.

## Audit

- Verdict: PASS
- Auditor: claude-bernard
- Audited: 2026-11-29T17:32:46Z
- Tree: tree 6d01b24b82ce79db24c8d652259befdd39945e02

## Audit note

Round 4, by difference from the round 3 tree. PASS.

The three asks are met. report walks with refuse_scan and refuses a denied folder with no partial row: at mode 000, 300 and 600, exit 2, one line, stdout empty. drop_own_copy opens the owned root before its walk and each folder before descent, and follows no link; a copy with its root and folders at mode 000 is removed whole. A folder at mode 600 or an unreadable file is a one-line refusal, exit 2, in pack, report, verify, take and unpack. Suites pass, 37 and 32 tests; each of the six new tests fails on the round 3 code. On an export of the tree all 57 suites pass, the rotate suite run alone (630 tests) after my time limit cut it short.

Round 3 holds, with real modes and no mocks: take refuses the room, a folder in it, an ancestor and the root, and leaves no copy and no head; unpack rolls back a real head write failure and a real cleanup failure, then retries clean. Every directory walk in both tools, found by a search for the kind, has the handler or raises.

Note, not a fail reason: verify ID reads SET.md only when the payload differs, so a set whose record is unreadable but whose payload matches gives 0 faults, exit 0. Its stated claim is the payload against the manifest, and verify of all sets refuses. A later packet could check the record.
