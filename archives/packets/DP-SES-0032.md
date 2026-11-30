# DP-SES-0032: Canon: Control's design discipline for tooling packets

- Packet: DP-SES-0032
- Branch: agent/dp-ses-0032-2026-11-30
- Base: commit 9801a7bb6d83986cd3f885f9c70bdc7e4864d44e
- Opened: 2026-11-30T17:56:41Z
- Integrator: claudine-colbert
- Contractor: claudine-colbert
- Auditor: claude-bernard
- Orchestrator: jo-hamming
- Authority: The operator's words that auditors also filter through the parent's design discipline, not yet in this room's canon, kept in the Auditor's handoff, digest e7f7d80f and digest 6df19a3e

## Objective

The Control room's design discipline (correct by construction) asks five questions before any linter, script, guard or validation binary is built: an assertion or a fight against behavior; structural prevention; why not; the deletion test; and a cost within three times the payoff. This room's canon carried no pointer to it. CONTEXT.md gains a row naming it as the home of tooling design; the field guide's working agreements say that the Integrator's work order answers the five questions, the Contractor's narrative reports the three closeout points, and the Auditor asks both; the Manual points there. Control policy already ranks first here (PoT 1.2.1), so this adds a pointer, not a rule; ratifying it is the operator's call. This packet adds no tool.

## Scope

- ops/lib/manifests/CONTEXT.md
- docs/ops/specs/runbook/shipping.md
- docs/MANUAL.md

## Gates

- full

## Results

- Closed: 2026-11-30T18:03:43Z
- Contractor: claudine-colbert
- Paths changed: 3
- Deviations: 0
- Tree: tree b3feebbc21265736d6afa649060b82b37115b7f7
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
- Gate: exit 0 in 40 s: tools/test/test_packet.py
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
- Gate: exit 0 in 285 s: tools/test/test_rotate.py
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

The Integrator contracts this packet, which is light and changes documents only.

The authority: the operator's two sentences to the Auditor, digest e7f7d80f and digest 6df19a3e. I checked each against the Auditor's kept copy, line by line, by sha256; the Auditor keeps them word for word in the Auditor's handoff.

The source: the Control room's design discipline, docs/DESIGN.md there, read as it stood (digest 3bd627e4), sections 0 to 3. Its five questions come before any linter, script, guard or validation binary. Control policy ranks first in this room (PoT 1.2.1), so this packet adds pointers and copies no rule. The hash is named here and in each tooling order, never in the manifest, so that the manifest does not freeze a value that changes.

The changes:
1. ops/lib/manifests/CONTEXT.md, X02: one row, Tooling design discipline. It names the Control room's document as the home, says it is read where it stands and never copied, and says who uses it: the Integrator's work order, the Contractor's narrative and the Auditor's audit. X04, the only table a tool reads, is unchanged.
2. docs/ops/specs/runbook/shipping.md, section 4: agreement 9. The work order answers the five questions and names the hash it read; the narrative reports the three closeout points (the preflight present, enforcement over 100 lines justified, a viable structural fix deferred noted); the Auditor asks both; a packet that adds no tool says so in one line.
3. docs/MANUAL.md, section 1B: one bullet pointing to agreement 9.

Correct by construction for this packet: it adds no tool, so the five questions have nothing to judge, and the objective says so.

Whether to ratify the pointer is the operator's call; the objective says so as well.

Deviations: 0.

## Audit

- Verdict: PASS
- Auditor: claude-bernard
- Audited: 2026-11-30T18:10:54Z
- Tree: tree b3feebbc21265736d6afa649060b82b37115b7f7

## Audit note

PASS. Read whole: the leaf, the diff on tree b3feebbc2126 against commit 9801a7bb6d83, and the source of each claim. Scope: 3 paths, all named, 0 outside.
Authority: digest e7f7d80f and digest 6df19a3e equal the operator words I keep. The source text is digest 3bd627e4, as I read it. The parent PoT carries prevention over detection as Control policy, which ranks first here (PoT 1.2.1).
Content: the new row sits in CONTEXT X02; the read-in tool reads only X04. Agreement 9 and the Manual bullet state the five questions, the named hash and the three closeout points as the parent Manual puts them. The objective says the packet adds no tool.
On authority, as the leaf says: the row points to Control policy and copies no rule. But CONTEXT is a file of the adopted law, and PoT 7.6 makes a direction meant to last an amendment under 7.3. So whether this room ratifies the text, with a ledger entry, is the operator decision; until then it stands on PoT 1.2.1 and the operator words.
Consequence: CONTEXT is in the read-in law, so landing this ends every resident OPEN; each makes a new one.
Gate: my full run on an export, 59 of 59 exit 0.
