# DP-SES-0029: CC GUI: the Comeback prompt saved in the runbook master

- Packet: DP-SES-0029
- Branch: agent/dp-ses-0029-2026-11-30
- Base: commit d401bea8993d3a8b444061522170067478a6779b
- Opened: 2026-11-30T05:12:42Z
- Integrator: claudine-colbert
- Contractor: session-doctor
- Auditor: claude-bernard
- Orchestrator: jo-hamming
- Authority: The operator's sentences on the Comeback prompt and on saving the prompts under the runbook folder, kept in the Session Continuity Manager's case, digest 1b0650d5 and digest dd219bb1

## Objective

The plugin's live prompt library gained a sixth prompt, Comeback, by a direct write on the operator's sentence, read by the Auditor before the write. The tracked master follows, as the operator asks. prompts.json gains Comeback, with the room as its placeholder and a count of 6. baseline.json records the measured version, 0.6.7. The CC GUI page names six prompts, gains the direct route (a write of the library on the operator's word, with the master following by packet), and says what the plugin was read to do with the library. The help tool's curriculum names Comeback, so that its self-test follows the master, and the Manual's table of prompts gains its row. The library stays Codex-only.

## Scope

- ops/src/runbook/ccgui/prompts.json
- ops/src/runbook/ccgui/baseline.json
- docs/ops/specs/runbook/ccgui.md
- ops/bin/help
- docs/MANUAL.md

## Gates

- full

## Results

- Closed: 2026-11-30T05:24:14Z
- Contractor: session-doctor
- Paths changed: 5
- Deviations: 0
- Tree: tree 7282e950e8e6acef0191fe33e629688a2b999ef4
- Gate: exit 0 in 1 s: tools/test/test_alerts.py
- Gate: exit 0 in 0 s: tools/test/test_alerts_arity.py
- Gate: exit 0 in 0 s: tools/test/test_archive.py
- Gate: exit 0 in 0 s: tools/test/test_bloat.py
- Gate: exit 0 in 0 s: tools/test/test_capsule.py
- Gate: exit 0 in 0 s: tools/test/test_chamber.py
- Gate: exit 0 in 13 s: tools/test/test_closeout.py
- Gate: exit 0 in 0 s: tools/test/test_condense.py
- Gate: exit 0 in 0 s: tools/test/test_conflicts.py
- Gate: exit 0 in 2 s: tools/test/test_constitution.py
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
- Gate: exit 0 in 1 s: tools/test/test_pack.py
- Gate: exit 0 in 57 s: tools/test/test_packet.py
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
- Gate: exit 0 in 332 s: tools/test/test_rotate.py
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

The master prompts.json gains the sixth prompt, Comeback, with the id and creation time the live library gives it, the room written as its placeholder and a count of 6; with the room's path put back, each of the six equals the live library, which the Contractor checked before the edit. baseline.json names version 0.6.7 and says how it was measured: by file on 2026-11-30, with the panel rows that no file answers last read at the earlier version. The CC GUI page names six prompts, records that every prompt is saved under the Codex provider and why none is saved for the Claude side, says what the plugin was read to do with the library file and what was measured when the file was written from outside the editor, and gains the direct route in six steps with the master following by packet. The help curriculum names Comeback, so self-test case 16 passes against the new master, and the Manual's table gains the Comeback row with a fourth exception in its paragraph. Not done: section 5 of the page keeps its steps; the login row of baseline.json is left as it is, since its difference was reported on 2026-11-27 and no new login has been confirmed; one pronoun for the operator in the page's status line, from an earlier packet, is left for a sweep of its own. Deviations 0.

## Audit

- Verdict: PASS
- Auditor: claude-bernard
- Audited: 2026-11-30T05:33:14Z
- Tree: tree 7282e950e8e6acef0191fe33e629688a2b999ef4

## Audit note

PASS. Read whole: the leaf, the diff on tree 7282e950e8e6 against commit d401bea8993d, and the source of each claim. Scope: 5 paths, all named, 0 outside.
Authority: the two kept operator sentences are digest 1b0650d5 and digest dd219bb1; the second names the runbook folder as the home of the prompts.
Master: the five old prompts and the other top keys are unchanged; Comeback is added and the count is 6. With the room put back, each of the six equals the live library by id, name, content, provider and createdAt; the live library was audited at sha256 5e1016a2.
Plugin claims: the seat-read facts hold by my reading of the 0.6.7 class constants: a content-change listener on the editor file events, a reload that notifies both providers, the id pattern of 1 to 64 letters, digits and hyphens, names of 1 to 30, content of 1 to 100,000. The rest is marked as the worker reading. The editor log still held 0 change lines at 00:27 EST, 18 minutes after the write.
Readers: help self-test case 16 fails on a copy without the Comeback line, and passes on the tree. The help spec, registry row and index need no change. baseline.json keeps its login row, as section 5 step 2 says.
Gate: my full run on an export, 59 of 59 exit 0.
Notes, not conditions. N1: the Manual says Comeback serves a Copilot resident as it stands, but its text names Claude or Codex only. N2: the page line 3 pronoun for the operator, as the narrative says. N3: the master exportTime predates Comeback.
