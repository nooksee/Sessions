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

- Closed: 2026-12-03T16:56:50Z
- Contractor: joe-codex
- Paths changed: 13
- Deviations: 2
- Tree: tree 35d13996525e10622479249f6f296bb0867fd5d3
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
- Gate: exit 0 in 2 s: tools/test/test_custody.py
- Gate: exit 0 in 0 s: tools/test/test_dossier.py
- Gate: exit 0 in 0 s: tools/test/test_elide.py
- Gate: exit 0 in 0 s: tools/test/test_estimate.py
- Gate: exit 0 in 0 s: tools/test/test_filing.py
- Gate: exit 0 in 0 s: tools/test/test_fingerprint.py
- Gate: exit 0 in 0 s: tools/test/test_gate.py
- Gate: exit 0 in 4 s: tools/test/test_gauge.py
- Gate: exit 0 in 0 s: tools/test/test_history.py
- Gate: exit 0 in 3 s: tools/test/test_identity.py
- Gate: exit 0 in 0 s: tools/test/test_identity_held.py
- Gate: exit 0 in 0 s: tools/test/test_images.py
- Gate: exit 0 in 0 s: tools/test/test_inventory.py
- Gate: exit 0 in 0 s: tools/test/test_items.py
- Gate: exit 0 in 0 s: tools/test/test_janitor.py
- Gate: exit 0 in 0 s: tools/test/test_limits.py
- Gate: exit 0 in 0 s: tools/test/test_media.py
- Gate: exit 0 in 10 s: tools/test/test_mind.py
- Gate: exit 0 in 0 s: tools/test/test_miner.py
- Gate: exit 0 in 2 s: tools/test/test_myself.py
- Gate: exit 0 in 1 s: tools/test/test_name_counts.py
- Gate: exit 0 in 3 s: tools/test/test_notice.py
- Gate: exit 0 in 3 s: tools/test/test_open.py
- Gate: exit 0 in 0 s: tools/test/test_pack.py
- Gate: exit 0 in 48 s: tools/test/test_packet.py
- Gate: exit 0 in 3 s: tools/test/test_prepare.py
- Gate: exit 0 in 0 s: tools/test/test_pressure.py
- Gate: exit 0 in 0 s: tools/test/test_prime.py
- Gate: exit 0 in 0 s: tools/test/test_pycharm.py
- Gate: exit 0 in 9 s: tools/test/test_redact.py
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

F1 uses the first user message after the ordered context and settings markers as the only possible founding claim; injected tags are skipped, later tags cannot found a claim, and tags outside the measured form are informational while lineage remains available. F2 separates resolved absence from incomplete evidence; malformed bodies and unnamed lineage still leave comparison incomplete. Three focused regressions fail on the prior tree and pass here, and the shared self-check confirms that a later tag does not change the result. The room-path refusals, first unread capsule rule and restored root and canon assertions remain unchanged. The design preflight was present, enforcement stays in the shared selector and identity report, and no viable structural fix was deferred. The round-one self-check baseline invocation used system scratch; the round-one identity baseline invocation used system scratch; round five incurred no additional deviations or live acts.

## Audit

- Verdict: PASS
- Auditor: claude-bernard
- Audited: 2026-12-03T17:10:49Z
- Tree: tree 35d13996525e10622479249f6f296bb0867fd5d3

## Audit note

PASS, round 5. Tree 35d13996525e on commit 544c566d3165: 13 paths, 0 outside scope. The change since round 4 read whole (delta digest fd63fe53; full diff digest 1abfba5f). F1 is closed: only the first user message after turn_context then thread_settings_applied, before the first reply, can found a claim; a later tag never does. F2 is closed: resolved absence prints as information, incomplete 0, exit 0; unknown absence and an unread capsule stay incomplete, and a Claude body with a broken row and no tag now reads absence unknown. Decision 1 meets the objective: fewer claims, never more, and an opening outside the form names no person. Six round 5 tests fail on round 4 code and pass here. Gate 60 of 60 on an export at a path holding the tree mark. Mutants: 35 of 37 caught, control clean; 12 new ones undo F1, F2 and the decision. One is equivalent. One survives, a nit: the outside-form line printed in the measured form changes no count, name or exit. Real store remeasured: every class equals round 4. Codex, 15 bodies: named 7 (6 agree, 1 differs), unread 1, no capsule 6, unknown 1; myself agrees on 15. 7 open in the measured form, 8 do not, none tagged; no outside-form line. Claude, 14 unchanged. Nit for the Integrator: myself.py does not show the outside-form line.
