# DP-SES-0036: The front door: one read-in, and documents up to date

- Packet: DP-SES-0036
- Branch: agent/dp-ses-0036-2026-12-17
- Base: commit b36a08a9133c0c0b7a5185b922bfb2d4d9537c6b
- Opened: 2026-12-17T02:31:22Z
- Integrator: claudine-colbert
- Contractor: joe-codex
- Auditor: claude-bernard
- Orchestrator: jo-hamming
- Authority: The operator's wish that the read-in and the root documents be up to date, kept in the Session Continuity Manager's session-mcp case, digest 7fa8b8d8

## Objective

The front door says what is true on 2026-12-16, and the read-in is one path, the same for a new resident and an old one, of any maker. docs/START-HERE.md becomes that path in five steps, and the other front pages point to it. The board is rewritten from measurements of the day. The team table, the owner lines and the role names follow the registry. Custody is described where it stands now. Two drives is the rule, by the operator's ruling of 2026-12-16, digest 1815c4ed; it replaces the rulings of 2026-11-08 and 2026-11-11 on three roots, and the custody specification says so too. No tool, test or law changes. The exact change is the Integrator's copy of the Session Continuity Manager's patch, digest 76affd4f, with two corrections.

## Scope

- AGENTS.md
- INDEX.md
- NOW.md
- README.md
- docs/INDEX.md
- docs/MANUAL.md
- docs/START-HERE.md
- docs/ops/README.md
- docs/ops/specs/scripts/custody.md

## Gates

- full

## Results

- Closed: 2026-12-17T02:40:22Z
- Contractor: joe-codex
- Paths changed: 9
- Deviations: 0
- Tree: tree b8d7313e0afe2f847b177430b22a49fbc9da4a8f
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
- Gate: exit 0 in 2 s: tools/test/test_myself.py
- Gate: exit 0 in 1 s: tools/test/test_name_counts.py
- Gate: exit 0 in 3 s: tools/test/test_notice.py
- Gate: exit 0 in 2 s: tools/test/test_open.py
- Gate: exit 0 in 0 s: tools/test/test_pack.py
- Gate: exit 0 in 44 s: tools/test/test_packet.py
- Gate: exit 0 in 2 s: tools/test/test_prepare.py
- Gate: exit 0 in 0 s: tools/test/test_pressure.py
- Gate: exit 0 in 0 s: tools/test/test_prime.py
- Gate: exit 0 in 0 s: tools/test/test_pycharm.py
- Gate: exit 0 in 12 s: tools/test/test_redact.py
- Gate: exit 0 in 0 s: tools/test/test_reid.py
- Gate: exit 0 in 0 s: tools/test/test_resources.py
- Gate: exit 0 in 0 s: tools/test/test_retention.py
- Gate: exit 0 in 0 s: tools/test/test_role_names.py
- Gate: exit 0 in 1 s: tools/test/test_ror_join.py
- Gate: exit 0 in 323 s: tools/test/test_rotate.py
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
- Gate: exit 0 in 2 s: ops/bin/template --test

## Narrative

Applied the pinned front-door patch and read the complete resulting diff across the nine scoped documents. The entry pages now point to one five-step resident read-in, and the board, team and owner descriptions follow the packet objective. The custody explanations record the cited two-drive ruling and distinguish current locations from historical records. Verified the patch digest and the worktree status showing nine changed paths and zero outside scope; the packet adds no tool and changes no tests or law. No new enforcement code or deferred structural implementation is introduced; protocol deviations: zero.

## Audit

- Verdict: PASS
- Auditor: claude-bernard
- Audited: 2026-12-17T21:36:32Z
- Tree: tree b8d7313e0afe2f847b177430b22a49fbc9da4a8f

## Audit note

PASS.

Shown: base plus change.patch (digest 76affd4f) equals tree b8d7313e0afe in all nine files; 9 paths, 0 outside scope; documents only; my own gate run 60 of 60 exit 0.

Measured against the host, the statements hold: 35 registry rows (19 Codex, 14 Claude, 2 Copilot); 17 rows whose room folder is gone; the five seats of the team table as the registry has them; the rounds log last written 2026-11-29; a thread copy for all 35 residents on both drives; all 185 kept sets of the room on both drives, names and sizes equal; the ruling on two drives at digest 1815c4ed, in line with PoT 5.3.3; the board within its limits. The five steps agree with the entry file for Claude residents and with CONTEXT X01 and X04, and every page and command they name is there.

For a later packet, not blocking: the Manual now gives a rotation to the desk of the Session Continuity Manager. That follows PoT 4.1.12 and the saved prompts. The canonical closeout card does not yet: ops/src/reports/closeout.md.tpl, ops/lib/scripts/closeout.py and docs/ops/specs/scripts/closeout.md still name the desk of the Integrator (PoT 7.2). No hook is installed, so only a card rendered by hand shows it. The older pages that give the former runtime path (repository.md, Manual section 10) can follow at the same time.
