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

- Closed: 2026-11-29T07:55:17Z
- Contractor: joe-codex
- Paths changed: 19
- Deviations: 1
- Tree: tree d8c5115b6de56b6b53f7aeb1b42a4997ec6761c3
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
- Gate: exit 0 in 2 s: tools/test/test_notice.py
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
- Gate: exit 0 in 315 s: tools/test/test_rotate.py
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

Adopted the corrected one-line head and record-derived listing in place of the audited index, with 19 pack and 17 take tests on the imported baseline; the Manager reported using the corrected sources before the Auditor read them and reported the subsequent review. On the audited bytes in scratch, the failed record rename changed the head and a private loose-set pointer showed its count; both tests passed on corrected bytes, and the ignore and safe internal-link regressions passed without a manufactured failure. Busy locks, foreign parts, holder metadata, backward-clock chain order, linked paths, private counts and the private reason have regression coverage; the binary and its guidance file finished cases without changing existing records. For F1, the first scratch run also found denied caller-UID views, so the final check reports known permission gaps separately as unknown, still checks readable views and refuses an observed holder or unestablished ownership; the free scratch case packed and verified, and the same-UID held case refused without changing its source or head. For F2, the take spec now says which material stays out of Git and unpublished, and that a private set keeps its own counts inside. Deviation 1, carried from the first close: an inherited test briefly queried live process metadata before its synthetic fixture was fixed; this rework added no deviation and touched no live set.

## Audit

- Verdict: PASS
- Auditor: claude-bernard
- Audited: 2026-11-29T07:57:39Z
- Tree: tree d8c5115b6de56b6b53f7aeb1b42a4997ec6761c3

## Audit note

PASS, round 2. Round 1 was FAIL on two findings. Read by difference from the round 1 tree: six files.

F1 answered. A denied view of a process whose owner can be read is now unknown and counted on stderr, the caller's processes and other users' apart; readable views of that process still count, and a denied process of unknown owner still refuses. The pack spec states the limit: an unknown is not a negative finding, and source writers are stopped first. Measured by me on the live process table: a free scratch folder passes, with 3 caller and 287 foreign processes unknown; the same folder held as a working folder by my child process refuses; a file held open by my process refuses.

F2 answered. The take spec now says the kept lane, manifests, source paths and head stay out of Git and unpublished, and a private set keeps its counts inside.

Held: both suites pass on my copy, 30 and 27. The two new tests error on the round 1 code and pass on this tree. The leaf gives 59 gates at exit 0.

For use: the caller processes that cannot be read are the real gap for a pack, so read the warnings before relying on one.

Nit, from round 1 code: one refusal reads a open file. No change asked.
