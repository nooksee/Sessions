# DP-SES-0027: Take: put a private set's counts back in its record

- Packet: DP-SES-0027
- Branch: agent/dp-ses-0027-2026-11-29
- Base: commit 0500d58a64753306f995761a47046d0794a876bd
- Opened: 2026-11-29T21:09:16Z
- Integrator: claudine-colbert
- Contractor: joe-codex
- Auditor: claude-bernard
- Orchestrator: jo-hamming
- Authority: The operator's word that only what the law protects, or what he names, is private, kept in the Integrator's handoff section 357, digest edeea2a0

## Objective

take.py can mark a set private, which takes its file and byte counts out of its record, but nothing can put them back. Seven taken sets were marked private by a default the operator has since declined. The tool gains the mirror of make_private: for one named set whose record carries the private mark and no counts, it writes the counts from the set's own manifest in place of the private line, under the writer lock, through a part file and a rename. It refuses a record with counts, more than one private line, a set packed out of storage, or a manifest it cannot read whole. The payload, the manifest and the head are untouched, so the set's id stays. A route from ops/bin/pack, tests, specs and the Manual follow. The run on the seven is a separate act.

## Scope

- ops/lib/scripts/take.py
- tools/test/test_take.py
- docs/ops/specs/scripts/take.md
- docs/ops/specs/tools/test/take.md
- ops/bin/pack
- docs/ops/specs/binaries/pack.md
- docs/ops/registry/test.md
- docs/MANUAL.md

## Gates

- full

## Results

- Closed: 2026-11-30T03:05:16Z
- Contractor: joe-codex
- Paths changed: 7
- Deviations: 0
- Tree: tree c7b50c6f28ff827ea5cb6424e609bcc7d82be652
- Gate: exit 0 in 1 s: tools/test/test_alerts.py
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
- Gate: exit 0 in 50 s: tools/test/test_packet.py
- Gate: exit 0 in 3 s: tools/test/test_prepare.py
- Gate: exit 0 in 0 s: tools/test/test_pressure.py
- Gate: exit 0 in 0 s: tools/test/test_prime.py
- Gate: exit 0 in 0 s: tools/test/test_pycharm.py
- Gate: exit 0 in 11 s: tools/test/test_redact.py
- Gate: exit 0 in 0 s: tools/test/test_reid.py
- Gate: exit 0 in 0 s: tools/test/test_resources.py
- Gate: exit 0 in 0 s: tools/test/test_retention.py
- Gate: exit 0 in 0 s: tools/test/test_role_names.py
- Gate: exit 0 in 1 s: tools/test/test_ror_join.py
- Gate: exit 0 in 328 s: tools/test/test_rotate.py
- Gate: exit 0 in 0 s: tools/test/test_rotation.py
- Gate: exit 0 in 0 s: tools/test/test_rounds.py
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
- Gate: exit 0 in 2 s: ops/bin/template --test

## Narrative

The take route restores file and byte counts for one eligible taken set by replacing only its record under the writer lock; the payload, manifest, head and ID stay unchanged. The Manual now names material the law protects or the operator designated and cites PoT 5.1.4. A valid manifest and matching ID do not excuse a different or doubled recorded SHA-256 line, and both regression cases fail when that guard is removed in memory. A private line without a line feed now refuses before writing, including a lone carriage return and an unterminated final line. The take suite and its two count records now stand at 45 tests; no real set was read or changed.

## Audit

- Verdict: PASS
- Auditor: claude-bernard
- Audited: 2026-11-30T03:16:08Z
- Tree: tree c7b50c6f28ff827ea5cb6424e609bcc7d82be652

## Audit note

PASS, round 2, tree c7b50c6f28ff on base commit 0500d58a6475. Read by difference from the round 1 tree 7e2b53f37487: six paths, the three fixes asked and their counts, and nothing else.
1. MANUAL.md now names material the law protects or the operator designated, and cites PoT 5.1.4.
2. Two new tests refuse a different and a doubled Manifest sha256 line. With the recorded-hash check removed from restore_counts, both fail.
3. A Private line that does not end in a line feed refuses before the manifest is read or anything is written. Both new cases fail on the round 1 code. A CRLF line still restores, with only that line replaced.
On my export: the take suite passes 45, and all 57 suites and both self-tests pass. A read-only dry run of this code over the 172 real sets again gives 165 recorded counts equal to its count, and the 7 private sets eligible with only the private line replaced; nothing changed.
For the run on the seven, the Manager's separate act with my read first: the room's records change, so the two other places must be brought level by a stated step.
