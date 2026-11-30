# DP-SES-0031: Routes: queued messages to Codex, and the sweep's notes

- Packet: DP-SES-0031
- Branch: agent/dp-ses-0031-2026-11-30
- Base: commit 9255f49e96fa0ac1782be679a9e4c6b4736e407d
- Opened: 2026-11-30T15:44:12Z
- Integrator: claudine-colbert
- Contractor: session-doctor
- Auditor: claude-bernard
- Orchestrator: jo-hamming
- Authority: The operator's sentence on cleaning up the paste wording and talking with Codex, kept with the Session Continuity Manager's codex-talk case, digest 0fdb7edc

## Objective

The operator directed that the wording saying a Codex resident is reached only by the operator's paste be cleaned up wherever it stands, after the room measured a queued message from a Claude resident to a Codex resident open in the plugin, its receipt and the Auditor's audit. The board, the Manual, the resident packet's form and spec, the packet report form, the closeout spec and the CC GUI page state the present routes: a Codex resident open in the plugin is reached by a queued message from a Codex or a Claude resident, and otherwise by the operator's paste; a Copilot resident by the operator's paste; no route yet from Codex to Claude. Delivery is the message reaching the resident's own chat; acknowledgement is its reply or record. Nothing is installed. Three sweep notes ride along.

## Scope

- NOW.md
- docs/MANUAL.md
- docs/ops/specs/runbook/agent-input.md
- ops/src/runbook/agents/agent-input.yaml
- ops/src/reports/packet.md.tpl
- docs/ops/registry/runbook.md
- docs/ops/specs/scripts/closeout.md
- docs/ops/specs/runbook/ccgui.md
- ops/src/runbook/ccgui/prompts.json
- docs/ops/specs/runbook/claudegui.md
- ops/bin/help
- docs/ops/specs/binaries/help.md

## Gates

- full

## Results

- Closed: 2026-11-30T15:55:04Z
- Contractor: session-doctor
- Paths changed: 12
- Deviations: 0
- Tree: tree db1dfb3f1f6a2994c45c75757746247ab230177a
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
- Gate: exit 0 in 1 s: tools/test/test_identity.py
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
- Gate: exit 0 in 37 s: tools/test/test_packet.py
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
- Gate: exit 0 in 263 s: tools/test/test_rotate.py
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

The room's text no longer says that a Codex resident is reached only by the operator's paste. The board's routes line, kept within one screen, and the Manual's line that a file proves no delivery now give the present routes: session messages for Claude residents; for a Codex resident open in the plugin a queued message from a Codex or a Claude resident, sent with the Codex program's own queue command without its resume option, and otherwise the operator's paste; the operator's paste for a Copilot resident; no route yet from Codex to Claude. The work-order form, its spec, its registry row and the packet report form widen the delivery rule and keep the three states of PoT 1.2.7 apart: prepared when written, delivered on reaching the resident's own chat, acknowledged by the receiver's reply or record. The form's version goes from 3 to 4 for that change of rule. In the form's spec I also changed three lines beyond the two the Integrator listed, where the same carrying by the operator stood, and a pronoun for the operator in one of them. The closeout spec and the Manual say the card can also go as a queued message. The CC GUI page gains two measured bullets: queued messages, with what is not measured, and prompt files as slash commands, read from the program and not run. Sweep notes: the Codex master's export time is the plugin's own export of today; the Claude panel's page names Swttch from the plugin's own record; the help self-test's quoted-line match is strict, so a one-word name is not met by the word standing elsewhere, with two new expectations in case 17. The sends are receipted in archives/receipts/codex-talk-20261130.md. One run of the help self-test failed while I worked, on the board's width limit, and passes now, 17 of 17; the template self-test passes, 18 of 18. Nothing is installed; the route's contract is the Control room's canon, not yet ratified. Deviations 0.

## Audit

- Verdict: PASS
- Auditor: claude-bernard
- Audited: 2026-11-30T16:02:06Z
- Tree: tree db1dfb3f1f6a2994c45c75757746247ab230177a

## Audit note

PASS. Read whole: the leaf, the diff on tree db1dfb3f1f6a against commit 9255f49e96fa, and the source of each claim. Scope: 12 paths, all named, 0 outside. Authority: digest 0fdb7edc recomputes; the sweep answers my notes on DP-SES-0029 and DP-SES-0030.
Routes: the board line is 200 characters. The Manual, the packet form and spec, the registry row and the closeout spec say prepared, delivered and acknowledged apart (PoT 1.2.7). The paste lines left name the Orchestrator, a Copilot resident.
Measured by me: the plugin classes hold the prompt folder parts and the slash prefix; that folder is empty; the managed daemon holds no session file, and five resident processes each hold theirs and the queue database; the Swttch record reads its id, name and version 0.39.0; the Codex master export time equals the kept export.
Case 17: a mutant that renames the result line of myself.py, while the word stays in the file, fails with the right fault. No reader pins the packet template version.
The receipt codex-talk-20261130 exists, and my two audit lines stand word for word in its packed case.
Gate: my full run on an export, 59 of 59 exit 0.
Notes, not conditions. N1: the saved Closeout card opens as carried by the operator, so it cannot go as a queued message unchanged. N2: the help curriculum closeout lines omit the queued route. N3: the Codex to Codex leg is the Control room measure.
