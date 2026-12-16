# DP-SES-0035: Rotation guide: the desk opens the new chat

- Packet: DP-SES-0035
- Branch: agent/dp-ses-0035-2026-12-16
- Base: commit 02bfb30cc33fd674fa6847e55e9d8e4fe6570b2e
- Opened: 2026-12-16T17:16:09Z
- Integrator: claudine-colbert
- Contractor: joe-codex
- Auditor: claude-bernard
- Orchestrator: jo-hamming
- Authority: The operator's go to correct the rotation guide, kept in the Session Continuity Manager's session-mcp case, digest 87f2bfaf

## Objective

The rotation guide, the Manual and the help text say how this desk rotates a resident today. The operator names the resident, accepts and gives the go; the writer opens the new chat through the maker's own program, which for a Claude resident is first tried with a made-up person. Every place that had the operator open the chat is corrected, the Operator's Card too. The guide gains nine steps for Codex residents and a paragraph for Copilot residents, and says that the tools of this way have had no independent review and that the next resident waits for it (PoT 6.1.3). Two tools change in text only; no behavior, test, registry or law changes. The exact change is change.patch, digest ec94a01e, in the Session Continuity Manager's session-mcp case, folder packet-0035.

## Scope

- docs/MANUAL.md
- docs/ops/specs/scripts/rotate.md
- ops/bin/help
- ops/lib/scripts/rotate.py

## Gates

- full

## Results

- Closed: 2026-12-16T19:09:46Z
- Contractor: joe-codex
- Paths changed: 4
- Deviations: 0
- Tree: tree 85e9f0ca1dfbe34ab116673f4d31daf0cd93f863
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
- Gate: exit 0 in 7 s: tools/test/test_mind.py
- Gate: exit 0 in 0 s: tools/test/test_miner.py
- Gate: exit 0 in 1 s: tools/test/test_myself.py
- Gate: exit 0 in 0 s: tools/test/test_name_counts.py
- Gate: exit 0 in 2 s: tools/test/test_notice.py
- Gate: exit 0 in 2 s: tools/test/test_open.py
- Gate: exit 0 in 0 s: tools/test/test_pack.py
- Gate: exit 0 in 38 s: tools/test/test_packet.py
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
- Gate: exit 0 in 289 s: tools/test/test_rotate.py
- Gate: exit 0 in 0 s: tools/test/test_rotation.py
- Gate: exit 0 in 2 s: tools/test/test_rounds.py
- Gate: exit 0 in 0 s: tools/test/test_sandbox.py
- Gate: exit 0 in 0 s: tools/test/test_successor.py
- Gate: exit 0 in 0 s: tools/test/test_tablet.py
- Gate: exit 0 in 3 s: tools/test/test_take.py
- Gate: exit 0 in 0 s: tools/test/test_telemetry.py
- Gate: exit 0 in 0 s: tools/test/test_transcripts.py
- Gate: exit 0 in 0 s: tools/test/test_vitals.py
- Gate: exit 0 in 0 s: tools/test/test_watch.py
- Gate: exit 0 in 0 s: tools/test/test_workers.py
- Gate: exit 0 in 0 s: ops/bin/help --test
- Gate: exit 0 in 1 s: ops/bin/template --test

## Narrative

The exact change is now change.patch, digest 57b5c189, superseding the earlier digest in the objective; all four postimages match the base with that corrected patch applied. Rework fixes F1 by marking the new chat until the old chat is put away, transferring the plain name only at close and documenting the app-server title surface. Rework fixes F2 by naming both the registry change and putting the old chat away in the operator go. The independent-review hold remains; no tool behavior, tests, registry, law or live session changed. This text-only change adds no enforcement code and defers no structural implementation; protocol deviations: zero.

## Audit

- Verdict: PASS
- Auditor: claude-bernard
- Audited: 2026-12-16T19:47:40Z
- Tree: tree 85e9f0ca1dfbe34ab116673f4d31daf0cd93f863

## Audit note

PASS. Both findings of my first audit are answered, and nothing else moved.

F1 answered: Codex step 5 opens the new chat under a marked title; step 9 puts the old chat away first and only then gives the new one the plain name, so no two chats bear it. Manual section 8 now has a mark for a chat the operator is asked to open, and names where an app-server title lives.

F2 answered: step 8 and the go line of the Card name both acts, the registry change (PoT 6.1.2) and putting the old chat away (PoT 5.2.2, C09).

Shown: the change since tree 5a7482019926 is six places in two files and equals rework.patch (digest a5c58273); base plus change.patch (digest 57b5c189) equals tree 85e9f0ca1dfb in all four files; 4 paths, 0 outside scope; my own gate run 60 of 60 exit 0. Step 9 works in its order: the self-check does not read the title of the chat, so the marked title does not disturb the readback. The rest stands as passed in the first audit.

Not blocking, for a later packet: for a Claude resident the go comes before the hello, so there the second half of the go line takes effect only at phase 9, after acceptance and custody; one sentence in the Card notes would say so. DOCTRINE still lists rotation.py as one of the two build paths.

This passes the text only. The tools of the Codex and Copilot ways still wait for their independent review before the next resident (PoT 6.1.3).
