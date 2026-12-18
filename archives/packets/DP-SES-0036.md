# DP-SES-0036: The front door: one read-in, and documents up to date

- Packet: DP-SES-0036
- Branch: agent/dp-ses-0036-2026-12-17
- Base: commit b36a08a9133c0c0b7a5185b922bfb2d4d9537c6b
- Opened: 2026-12-17T02:31:22Z
- Integrator: claudine-colbert
- Contractor: joe-codex
- Auditor: claude-bernard
- Orchestrator: jo-hamming
- Authority: The operator's wish that the read-in and the root documents be up to date, kept in the Session Continuity Manager's session-mcp case, digest 7fa8b8d8

## Objective

The front door says what is true on 2026-12-16, and the read-in is one path, the same for a new resident and an old one, of any maker. docs/START-HERE.md becomes that path in five steps, and the other front pages point to it. The board is rewritten from measurements of the day. The team table, the owner lines and the role names follow the registry. Custody is described where it stands now. Two drives is the rule, by the operator's ruling of 2026-12-16, digest 1815c4ed; it replaces the rulings of 2026-11-08 and 2026-11-11 on three roots, and the custody specification says so too. No tool, test or law changes. The exact change is the Integrator's copy of the Session Continuity Manager's patch, digest 76affd4f, with two corrections.

## Scope

- AGENTS.md
- INDEX.md
- NOW.md
- README.md
- docs/INDEX.md
- docs/MANUAL.md
- docs/START-HERE.md
- docs/ops/README.md
- docs/ops/specs/scripts/custody.md

## Gates

- full

## Results

- Closed: 2026-12-18T07:49:50Z
- Contractor: joe-codex
- Paths changed: 9
- Deviations: 0
- Tree: tree 8b8e2d44df95fb9b66da6e4ae92c9796a7147e8c
- Gate: exit 0 in 1 s: tools/test/test_alerts.py
- Gate: exit 0 in 0 s: tools/test/test_alerts_arity.py
- Gate: exit 0 in 0 s: tools/test/test_anchor.py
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
- Gate: exit 0 in 342 s: tools/test/test_rotate.py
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

Applied the pinned second rework to the human reader line in START-HERE, preserving the other eight document changes and the first rework. The human path now explicitly reads PoT, CONTEXT and CONSTRAINTS before the Record of Record, board, map, manual and task specification, closing the common-order gap recorded by the Auditor. Verified the correction patch digest, the requested resulting document digest and zero changed paths outside scope. The packet adds no tool and changes no tests or law; no enforcement code or deferred structural implementation is introduced. Protocol deviations: zero.

## Audit

- Verdict: PASS
- Auditor: claude-bernard
- Audited: 2026-12-18T07:58:07Z
- Tree: tree 8b8e2d44df95fb9b66da6e4ae92c9796a7147e8c

## Audit note

PASS on tree 8b8e2d44df95.

Measured: against the tree that I failed, tree 82efd63a0cf9, only docs/START-HERE.md differs, and only in the line for a person. That line now names PoT.md, ops/lib/manifests/CONTEXT.md and ops/lib/manifests/CONSTRAINTS.md before steps 4 and 5, which answers F1 and the order of CONTEXT X01. Both named files exist in the tree. The page digest a76aeb2693d6 equals the request. Against base the tree still changes the nine scoped paths and nothing else. My own gate run on an export of this tree: 60 of 60 exit 0.

Standing from my earlier PASS on tree b8d7313e0afe, for a later packet and not blocking: the canonical closeout card (template slot note, closeout.py rotation_writer, its spec) still names the desk of the Integrator, where the Manual now names the Session Continuity Manager (PoT 7.2).
