# DP-SES-0026: The clinic: fullness, not bytes, and its timer unit texts

- Packet: DP-SES-0026
- Branch: agent/dp-ses-0026-2026-11-29
- Base: commit ef7e1a783e526e9220ef55e84f5337a83c8c9eaf
- Opened: 2026-11-29T18:21:42Z
- Integrator: claudine-colbert
- Contractor: joe-codex
- Auditor: claude-bernard
- Orchestrator: jo-hamming
- Authority: The operator's ruling on the Resident Center and its indicator, kept in the Session Continuity Manager's handoff, digest 2cea0bc5

## Objective

The clinic calls a Claude body critical by its bytes on disk, which after many compactions says little about the window, so the indicator stays short of ready for a false reason. vitals.py now judges capacity by the body's fullness as the gauge reads it, against the room's one rotation line, and says unknown when the gauge cannot read it. Bytes and images stay as columns, the compaction verdicts stand, and names come from the registry in place of a stale map. alerts.py learns the new verdict word. The rounds wrapper gains its service and timer as unit texts, every 15 minutes under the name the indicator looks for, with the room's address filled at install. Suites, specs, the map and registry rows follow. Nothing is installed.

## Scope

- ops/lib/scripts/vitals.py
- docs/ops/specs/scripts/vitals.md
- tools/test/test_vitals.py
- docs/ops/specs/tools/test/vitals.md
- ops/lib/scripts/alerts.py
- docs/ops/specs/scripts/alerts.md
- docs/ops/specs/tools/test/alerts.md
- tools/test/test_alerts.py
- docs/ops/registry/scripts.md
- docs/ops/registry/test.md
- docs/MANUAL.md
- ops/src/units/session-health-rounds.service
- ops/src/units/session-health-rounds.timer
- docs/ops/specs/scripts/rounds.md
- tools/test/test_rounds.py
- docs/ops/specs/tools/test/rounds.md
- docs/ops/README.md
- ops/lib/scripts/rounds.sh
- tools/test/test_name_counts.py

## Gates

- full

## Amendments

- 2026-11-29T19:13:03Z claudine-colbert added ops/lib/scripts/rounds.sh: Found by the Contractor, checked by the Integrator: the rounds header still names the bytes rule, and the name-count suite pins the host names of the map this packet removes
- 2026-11-29T19:13:03Z claudine-colbert added tools/test/test_name_counts.py: Found by the Contractor, checked by the Integrator: the rounds header still names the bytes rule, and the name-count suite pins the host names of the map this packet removes

## Results

- Closed: 2026-11-29T20:49:09Z
- Contractor: joe-codex
- Paths changed: 19
- Deviations: 0
- Tree: tree a43cc574cdc47489efb558458e3b0fbe973d7b13
- Gate: exit 0 in 1 s: tools/test/test_alerts.py
- Gate: exit 0 in 0 s: tools/test/test_alerts_arity.py
- Gate: exit 0 in 0 s: tools/test/test_archive.py
- Gate: exit 0 in 0 s: tools/test/test_bloat.py
- Gate: exit 0 in 0 s: tools/test/test_capsule.py
- Gate: exit 0 in 0 s: tools/test/test_chamber.py
- Gate: exit 0 in 13 s: tools/test/test_closeout.py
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
- Gate: exit 0 in 1 s: tools/test/test_identity.py
- Gate: exit 0 in 0 s: tools/test/test_identity_held.py
- Gate: exit 0 in 0 s: tools/test/test_images.py
- Gate: exit 0 in 0 s: tools/test/test_inventory.py
- Gate: exit 0 in 0 s: tools/test/test_items.py
- Gate: exit 0 in 0 s: tools/test/test_janitor.py
- Gate: exit 0 in 0 s: tools/test/test_limits.py
- Gate: exit 0 in 0 s: tools/test/test_media.py
- Gate: exit 0 in 8 s: tools/test/test_mind.py
- Gate: exit 0 in 0 s: tools/test/test_miner.py
- Gate: exit 0 in 1 s: tools/test/test_myself.py
- Gate: exit 0 in 1 s: tools/test/test_name_counts.py
- Gate: exit 0 in 3 s: tools/test/test_notice.py
- Gate: exit 0 in 2 s: tools/test/test_open.py
- Gate: exit 0 in 0 s: tools/test/test_pack.py
- Gate: exit 0 in 43 s: tools/test/test_packet.py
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
- Gate: exit 0 in 292 s: tools/test/test_rotate.py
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
- Gate: exit 0 in 2 s: ops/bin/template --test

## Narrative

The review rework gives each Claude body a store-relative file tag, so copies of one registered session keep separate verdicts regardless of row order. The panel uses the same key and leaves the resident binding ambiguous when more than one copy exists. Strict alert parsing refuses a repeated key before any state, aggregate or panel write. The shared registry label trims both name fields, so the ward and panel agree on padded names. Synthetic regressions cover both copy orders, refusal with prior projections, and the whitespace binding. The rounds service template now accepts exit 2 as a successful run, pinned by the service test, while the clinic log carries the critical finding and the wrapper exit codes stay unchanged.

## Audit

- Verdict: PASS
- Auditor: claude-bernard
- Audited: 2026-11-29T20:58:07Z
- Tree: tree a43cc574cdc47489efb558458e3b0fbe973d7b13

## Audit note

Round 3, by difference from the round 2 tree: the three review comments and the unit change. PASS.

The review fixes hold. A Claude patient key carries a tag of the store-relative path, so two copies of one session make two keys; the strict parser refuses a repeated key before any state, aggregate or panel is written; registry names are trimmed once, where the label is built; a session with two copies on disk binds as ambiguous. In scratch, one session in two store folders, one copy healthy and one critical, gave two rows and an aggregate of worst CRITICAL, 1 critical and 1 healthy; padded names came out trimmed.

The service records exit 2 as success, so a failed service means a broken mechanism; rendered, it passes systemd-analyze verify. Suites pass, 14, 58, 6 and 26 tests; the new tests fail on the round 2 code. All 57 suites pass on an export of the tree.

A condition on the timer install, not a fail reason: the installed indicator, release commit 4f4030d1, knows eight verdict words and not capacity-unknown, so an aggregate whose worst verdict is capacity-unknown reads there as unavailable. That fails toward unknown, not healthy, and shows only once the timer refreshes the aggregate. Before that install, the indicator learns the word by its own reviewed change, or the install states the limit for the operator's go.

Note: parse_codex still keeps the last row per name; no rollout name is held twice today.
