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

- Closed: 2026-11-29T20:03:08Z
- Contractor: joe-codex
- Paths changed: 19
- Deviations: 0
- Tree: tree 882d79c9ddbc689bdfe730ccaa373fd6ee012d74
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
- Gate: exit 0 in 8 s: tools/test/test_mind.py
- Gate: exit 0 in 0 s: tools/test/test_miner.py
- Gate: exit 0 in 1 s: tools/test/test_myself.py
- Gate: exit 0 in 1 s: tools/test/test_name_counts.py
- Gate: exit 0 in 3 s: tools/test/test_notice.py
- Gate: exit 0 in 2 s: tools/test/test_open.py
- Gate: exit 0 in 0 s: tools/test/test_pack.py
- Gate: exit 0 in 49 s: tools/test/test_packet.py
- Gate: exit 0 in 3 s: tools/test/test_prepare.py
- Gate: exit 0 in 0 s: tools/test/test_pressure.py
- Gate: exit 0 in 0 s: tools/test/test_prime.py
- Gate: exit 0 in 1 s: tools/test/test_pycharm.py
- Gate: exit 0 in 11 s: tools/test/test_redact.py
- Gate: exit 0 in 0 s: tools/test/test_reid.py
- Gate: exit 0 in 0 s: tools/test/test_resources.py
- Gate: exit 0 in 0 s: tools/test/test_retention.py
- Gate: exit 0 in 0 s: tools/test/test_role_names.py
- Gate: exit 0 in 1 s: tools/test/test_ror_join.py
- Gate: exit 0 in 437 s: tools/test/test_rotate.py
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
- Gate: exit 0 in 2 s: ops/bin/help --test
- Gate: exit 0 in 2 s: ops/bin/template --test

## Narrative

The audit rework shares a directory scan between the Claude ward and panel, so a denied store refuses the report or makes the panel unavailable without partial counts. Rounds now validates both collector exit codes and output markers before invoking alerts, preserves diagnostic output, and leaves the previous alert state and aggregate alone after a failed ward. A valid critical Claude exit still reaches alerts, and a header-only Codex report remains valid. Invented denied stores and crashed or incomplete ward reports exercise the refusals. No live body, unit or service was changed.

## Audit

- Verdict: PASS
- Auditor: claude-bernard
- Audited: 2026-11-29T20:15:04Z
- Tree: tree 882d79c9ddbc689bdfe730ccaa373fd6ee012d74

## Audit note

Round 2, by difference from the round 1 tree. PASS.

Both fails are fixed. vitals lists the store folder by folder and refuses whole, exit 1 and no rows, when the root or a store folder cannot be read: with the only critical body in a store at mode 000, 300 or 600 it now refuses where it printed healthy. The alerts panel uses the same lister and says it is unavailable, with no partial inventory. rounds.sh requires telemetry exit 0 with its header and vitals exit 0 or 2 with its worst verdict line; otherwise it logs a mechanism failure, skips alerts and exits 1. Run for real in scratch with a denied store, it exited 1 and left the prior aggregate as it was; readable, it exited 2 with the critical action. Suites pass, 13, 55, 6 and 26 tests; the new tests fail on the round 1 code in 8 subtests. All 57 suites pass on an export of the tree. The real store reads as before, 23 bodies, exit 2.

Notes, not fail reasons. telemetry, outside this scope, finds Codex rollouts with rglob, which skips an unreadable folder, so the Codex ward keeps the blind spot this round closed for the Claude ward; a later packet could give it the same lister. An unreadable window table makes every body window-unknown: explicit, but the reason does not say the table was unreadable.
