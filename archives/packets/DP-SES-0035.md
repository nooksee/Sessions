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

- Closed: 2026-12-16T21:57:29Z
- Contractor: joe-codex
- Paths changed: 4
- Deviations: 0
- Tree: tree 3e184e2ec680f5a1316f698a2a05f50293171880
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
- Gate: exit 0 in 1 s: tools/test/test_name_counts.py
- Gate: exit 0 in 2 s: tools/test/test_notice.py
- Gate: exit 0 in 2 s: tools/test/test_open.py
- Gate: exit 0 in 0 s: tools/test/test_pack.py
- Gate: exit 0 in 42 s: tools/test/test_packet.py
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
- Gate: exit 0 in 268 s: tools/test/test_rotate.py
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

The exact change is now change.patch, digest 4d7efe6f, superseding the earlier digest in the objective; all four postimages match the base with that corrected patch applied. Review rework makes the operator ask name the reading of earlier threads and makes the writer read only what that ask names, with the donor window as the fallback under PoT 5.1.2. The Manual Card and its note follow the same boundary, while the prior title and registry-change corrections remain. No tool behavior, tests, registry, law or live session changed; this text-only packet adds no enforcement code and defers no structural implementation. Protocol deviations: zero.

## Audit

- Verdict: PASS
- Auditor: claude-bernard
- Audited: 2026-12-16T22:16:35Z
- Tree: tree 3e184e2ec680f5a1316f698a2a05f50293171880

## Audit note

PASS. The review finding on pull request 127 (rotate.md, the reading of earlier threads) is answered by a fix, and the fix holds against PoT 5.1.2.

What changed since my pass on tree 85e9f0ca1dfb: five lines in two files. The ask of the operator now names the reading, all of the resident's threads with the earlier ones, and covers that reading and the opening of the new chat only. Without those words the writer reads the donor window only, the bound 5.1.2 itself gives. The Roles line, steps 1 and 3 of the Codex way, the ask line of the Card and its note say the same. Custody of every thread stays in step 2; copy and hash custody is not content inspection under the same clause.

Shown: the delta equals rework.patch (digest 1ed99ae6); base plus change.patch (digest 4d7efe6f) equals tree 3e184e2ec680 in all four files; 4 paths, 0 outside scope; my own gate run 60 of 60 exit 0. The rest stands as passed before. No tracked prompt master holds a Rotate prompt, so none is left behind in Git.

My own record: the first two passes quoted 5.1.2 and did not hold step 3 against it; the reviewer found it.

Before the ship: the finding is still to be answered on its thread on the pull request. Not blocking: the saved Rotate prompt outside Git should carry the same reading in every panel. The tools of the Codex and Copilot ways still wait for their independent review (PoT 6.1.3).
