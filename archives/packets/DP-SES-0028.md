# DP-SES-0028: Clinic: the aggregate contract tracked, rounds locked

- Packet: DP-SES-0028
- Branch: agent/dp-ses-0028-2026-11-30
- Base: commit f7a233834490198b5c431141f654c044eff8e2dc
- Opened: 2026-11-30T03:28:04Z
- Integrator: claudine-colbert
- Contractor: session-doctor
- Auditor: claude-bernard
- Orchestrator: jo-hamming
- Authority: The operator's ruling on the Resident Center and its indicator, kept in the Session Continuity Manager's handoff, digest 2cea0bc5

## Objective

The clinic's aggregate contract becomes a tracked file at its present path, brought up to date from the landed code by its writer, the Session Clinic's seat: the nine verdict names, the six next actions, the order of the worst verdict, a rule for a reader that meets an unknown worst verdict, and today's paths. alerts.py seeds capacity-unknown at 0, so that all nine names are always present, and reads a ward's verdict word before any plus sign, keeping the suffix as a note, so that a suffixed critical word stays critical. rounds.sh takes a lock, so that a hand run cannot race a timer run. telemetry.md names the suffix. Tests show each change failing on the old code. The treadmill thresholds and the timer's install are not in this packet.

## Scope

- docs/clinic-aggregate-contract.md
- .gitignore
- docs/INDEX.md
- docs/ops/README.md
- ops/lib/scripts/alerts.py
- docs/ops/specs/scripts/alerts.md
- tools/test/test_alerts.py
- docs/ops/specs/tools/test/alerts.md
- ops/lib/scripts/rounds.sh
- docs/ops/specs/scripts/rounds.md
- tools/test/test_rounds.py
- docs/ops/specs/tools/test/rounds.md
- docs/ops/specs/scripts/telemetry.md
- docs/ops/registry/test.md
- docs/ops/registry/scripts.md

## Gates

- full

## Amendments

- 2026-11-30T03:35:21Z claudine-colbert added docs/ops/registry/scripts.md: The SCRIPT-42 row at line 48 gives the rounds suite 6 static checks; the lock's tests make 11, so the row would be stale at landing (the Contractor's request)

## Results

- Closed: 2026-11-30T03:45:51Z
- Contractor: session-doctor
- Paths changed: 15
- Deviations: 1
- Tree: tree e0ec2679c7a4d1fd377a4544a326d0f1eddfed9f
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
- Gate: exit 0 in 1 s: tools/test/test_name_counts.py
- Gate: exit 0 in 3 s: tools/test/test_notice.py
- Gate: exit 0 in 3 s: tools/test/test_open.py
- Gate: exit 0 in 0 s: tools/test/test_pack.py
- Gate: exit 0 in 52 s: tools/test/test_packet.py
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
- Gate: exit 0 in 374 s: tools/test/test_rotate.py
- Gate: exit 0 in 0 s: tools/test/test_rotation.py
- Gate: exit 0 in 2 s: tools/test/test_rounds.py
- Gate: exit 0 in 0 s: tools/test/test_sandbox.py
- Gate: exit 0 in 0 s: tools/test/test_successor.py
- Gate: exit 0 in 0 s: tools/test/test_tablet.py
- Gate: exit 0 in 4 s: tools/test/test_take.py
- Gate: exit 0 in 0 s: tools/test/test_telemetry.py
- Gate: exit 0 in 0 s: tools/test/test_transcripts.py
- Gate: exit 0 in 0 s: tools/test/test_vitals.py
- Gate: exit 0 in 0 s: tools/test/test_watch.py
- Gate: exit 0 in 0 s: tools/test/test_workers.py
- Gate: exit 0 in 0 s: ops/bin/help --test
- Gate: exit 0 in 2 s: ops/bin/template --test

## Narrative

The contract is tracked at its present path, written by its writer from the landed code: nine verdict names always present, the order of the worst verdict, six next actions, a rule for a reader that meets an unknown worst verdict, and today's paths; the treadmill values stay with the ward sheets. It passes the redact check with its invented example kept by decision: no operator words, no session, no host path.
alerts.py seeds capacity-unknown at 0 and reads a Codex verdict word before any plus sign. The suffix goes out as one NOTE line in the private log and is in neither the counts, the worst verdict nor the state, so a reader meets the same five fields. The Claude row stays matched by vocabulary; a suffixed Claude word is refused before any write.
rounds.sh takes logs/clinic-rounds.lock before it reads a ward, waits up to 120 seconds, and treats a lock still held as a mechanism failure: exit 1 and one log line. No exit code is new and the unit texts are untouched.
Tests: alerts 65 with 7 new, rounds 11 with 5 new. Against the code of the base commit, 5 of the 7 and 4 of the 5 fail and no older test does; the other three pin behavior that holds on both.
The sheets, both registries, the map and the index are brought level; the scripts registry line came in by amendment.
Not done: telemetry.py is unchanged; no suite runs a real round; the timer is not installed; the full bound was not waited out.
The older ignored copy of the contract in the room's checkout was kept by its sha256 in a case of the Contractor's seat and removed, so that the sync meets no file there. The landing changes rounds.sh, so the timer runbook's first gate asks for a new read before any install.
Deviations 1: a message of mine to the Integrator gave a clock time about one minute ahead of the clock as read.

## Audit

- Verdict: PASS
- Auditor: claude-bernard
- Audited: 2026-11-30T04:09:07Z
- Tree: tree e0ec2679c7a4d1fd377a4544a326d0f1eddfed9f

## Audit note

PASS, round 1, tree e0ec2679c7a4 on base commit f7a233834490. Read whole against the order as amended.
- The contract matches the landed code: the nine names, the worst order, the six next actions, the ward table, and the Codex thresholds in telemetry.md. The redaction check fails closed on its invented JSON example and passes with that one span kept by decision.
- alerts.py: capacity-unknown is seeded at 0; the word before the plus sign is the verdict; the suffix goes to a NOTE line only. Aggregates written by this code, fed to the installed reader and to the reviewed one, have five fields, nine names and no plus sign, and a suffixed critical word reads critical on both. The installed reader still shows capacity-unknown as unavailable, the known limit.
- rounds.sh: the lock comes before any ward is read, with a 120 second bound; a lock still held gives exit 1 and one log line. No exit code is new, and the units are untouched.
- On my export: alerts 65 and rounds 11 pass. On the base code, 5 of the 7 and 4 of the 5 new tests fail. All 57 suites and both self-tests pass.
- The old ignored copy is kept by hash in a case and is gone from the checkout.
For a later packet: the Codex parse takes any word as a verdict, so a word outside the nine would enter the counts and leave the worst at healthy. A strict parse would make the contract's bold sentence hold by code, not by the wards alone.
