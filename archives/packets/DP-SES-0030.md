# DP-SES-0030: Claude panel: its prompts saved, and stale prompts gated

- Packet: DP-SES-0030
- Branch: agent/dp-ses-0030-2026-11-30
- Base: commit 808de65730743f8f4cfec89d7ba0c0dc02789725
- Opened: 2026-11-30T13:56:55Z
- Integrator: claudine-colbert
- Contractor: session-doctor
- Auditor: claude-bernard
- Orchestrator: jo-hamming
- Authority: The operator's sentences on the Claude panel's prompts and their home in the runbook folder, kept in the Session Continuity Manager's case, digest 615b72cc and digest 30799cf0

## Objective

The Claude residents' panel has a prompt library of its own, whose live side is outside the repository. On the operator's word its six prompts were written there, read by the Auditor and looked at by the operator. As the operator asks, they are kept as an adapter in the runbook folder, the way the Codex plugin's are: a master prompts.json in the panel's own export format with the room as its placeholder, a spec sheet with its registry row and index line, the Manual's section on the prompts, and the help tool's curriculum. So that a stale prompt fails the packet that causes it, help's self-test gains checks: the two masters hold the same prompts, every path a prompt names exists, and every check-line name it quotes is found in myself.py. The sheet says what makes a prompt stale.

## Scope

- ops/src/runbook/claudegui/prompts.json
- docs/ops/specs/runbook/claudegui.md
- docs/ops/registry/runbook.md
- docs/INDEX.md
- docs/MANUAL.md
- ops/bin/help
- docs/ops/specs/binaries/help.md
- docs/ops/registry/binaries.md
- docs/ops/specs/runbook/ccgui.md

## Gates

- full

## Results

- Closed: 2026-11-30T14:07:12Z
- Contractor: session-doctor
- Paths changed: 9
- Deviations: 0
- Tree: tree 572010d422fc4b4d5e32f29dc0f46d8e5472fc9c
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
- Gate: exit 0 in 1 s: tools/test/test_name_counts.py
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
- Gate: exit 0 in 0 s: tools/test/test_ror_join.py
- Gate: exit 0 in 261 s: tools/test/test_rotate.py
- Gate: exit 0 in 0 s: tools/test/test_rotation.py
- Gate: exit 0 in 2 s: tools/test/test_rounds.py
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
- Gate: exit 0 in 1 s: ops/bin/template --test

## Narrative

A second master joins the runbook home: ops/src/runbook/claudegui/prompts.json holds the six prompts of the Claude residents' panel in that panel's own export format, with the room as its placeholder; each has the same id, name and words as in the Codex plugin's master. A new sheet, registered as RUNBOOK-06 and indexed, records where the panel keeps its library and what its program was read to do with it, the order in which the store is written on the operator's word, what makes a saved prompt stale and what catches it, and the check after an update of the program. The help tool's curriculum says where each panel lists the prompts, and its self-test gains a seventeenth case: the two masters hold the same prompts, every path a prompt names exists, and every check-line name it quotes is found in myself.py. The case passes on the room and on a fresh fixture, and a fixture with one master changed, a named path gone, a quoted line renamed or a master absent each reports its fault. The Manual's paragraph now names both panels and says that Comeback addresses a Claude or a Codex resident, which answers the Auditor's first note on the last packet. The CC GUI page points to the new sheet. Not done: the panel's other settings are not walked, and the sheet says so; the room's move and a retitle of a seat are named in the sheet as events that stale a prompt and that no gate catches. Deviations 0.

## Audit

- Verdict: PASS
- Auditor: claude-bernard
- Audited: 2026-11-30T14:14:18Z
- Tree: tree 572010d422fc4b4d5e32f29dc0f46d8e5472fc9c

## Audit note

PASS. Read whole: the leaf, the diff on tree 572010d422fc against commit 808de6573074, and the source of each claim. Scope: 9 paths, all named, 0 outside.
Authority: the kept words are digest 615b72cc and digest 30799cf0; the second asks that the adapters be stored in the runbook home with a sheet or the Manual and help. The operator look is digest 95fcc97a.
Master: its keys are those of the operator export; its six equal the Codex master by id, name and content, and equal the live store rows by uuid, name, content, order and times, with the room put back.
Sheet: the facts I read in backend 0.39.0 hold: allocate, settle, mutate, all, the limits of 60 and 100000, the id pattern and the push down on insert.
Case 17: on mutant copies it fails with the right fault for a changed master, a renamed check line in myself.py, and a moved named path; its fixture fails four ways.
Readers: no other text counts 16 cases; the Manual now says Comeback addresses a Claude or a Codex resident, which answers my first note on DP-SES-0029.
Gate: my full run on an export, 59 of 59 exit 0.
Notes, not conditions. N1: the editor plugin is Swttch itself; its jar swttch-0.39.0 carries the backend, so the sheet could name it so. N2: the quoted line check finds a name anywhere in myself.py, so a one word name such as result cannot fail.
