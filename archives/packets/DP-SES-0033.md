# DP-SES-0033: Tools find the room from their own place

- Packet: DP-SES-0033
- Branch: agent/dp-ses-0033-2026-11-30
- Base: commit 4e5950fa0542bffa5af4c21ebee9364852734646
- Opened: 2026-11-30T19:00:50Z
- Integrator: claudine-colbert
- Contractor: joe-codex
- Auditor: claude-bernard
- Orchestrator: jo-hamming
- Authority: The operator's rulings that Sessions depends on no one and that the room is the root of its own disk, kept in the Session Continuity Manager's handoff, digest 33d20fc0 and digest 55eda106

## Objective

Fourteen ported tools set their root at the parent folder and reach the room by its folder name. At the root of its own disk the room has no such parent, so they would break at the move. Each takes the room as three levels above itself, as every other tool does. A default into a folder the room retired becomes a required argument, and the tool refuses with one line when it is missing. A new suite pins the rule for every room tool, and the suite that pinned the parent anchor is rewritten. Specs, registry rows and the Manual follow. History is not edited.

## Scope

- ops/lib/scripts/archive.py
- ops/lib/scripts/bloat.py
- ops/lib/scripts/chamber.py
- ops/lib/scripts/condense.py
- ops/lib/scripts/dossier.py
- ops/lib/scripts/history.py
- ops/lib/scripts/images.py
- ops/lib/scripts/inventory.py
- ops/lib/scripts/items.py
- ops/lib/scripts/limits.py
- ops/lib/scripts/pressure.py
- ops/lib/scripts/prime.py
- ops/lib/scripts/sandbox.py
- ops/lib/scripts/transcripts.py
- docs/ops/specs/scripts/archive.md
- docs/ops/specs/scripts/bloat.md
- docs/ops/specs/scripts/chamber.md
- docs/ops/specs/scripts/condense.md
- docs/ops/specs/scripts/dossier.md
- docs/ops/specs/scripts/history.md
- docs/ops/specs/scripts/images.md
- docs/ops/specs/scripts/inventory.md
- docs/ops/specs/scripts/items.md
- docs/ops/specs/scripts/limits.md
- docs/ops/specs/scripts/pressure.md
- docs/ops/specs/scripts/prime.md
- docs/ops/specs/scripts/sandbox.md
- docs/ops/specs/scripts/transcripts.md
- tools/test/test_prime.py
- tools/test/test_anchor.py
- docs/ops/specs/tools/test/anchor.md
- docs/ops/registry/scripts.md
- docs/ops/registry/test.md
- docs/MANUAL.md

## Gates

- full

## Results

- Closed: 2026-11-30T19:34:59Z
- Contractor: joe-codex
- Paths changed: 34
- Deviations: 0
- Tree: tree 2734cf79ba8df26dd5552730cf4f06a6cf1e7ed7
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
- Gate: exit 0 in 8 s: tools/test/test_mind.py
- Gate: exit 0 in 0 s: tools/test/test_miner.py
- Gate: exit 0 in 1 s: tools/test/test_myself.py
- Gate: exit 0 in 1 s: tools/test/test_name_counts.py
- Gate: exit 0 in 3 s: tools/test/test_notice.py
- Gate: exit 0 in 3 s: tools/test/test_open.py
- Gate: exit 0 in 0 s: tools/test/test_pack.py
- Gate: exit 0 in 44 s: tools/test/test_packet.py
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
- Gate: exit 0 in 299 s: tools/test/test_rotate.py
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

Fourteen ported tools anchor at their own room and seven retired defaults require explicit destinations. The round two rework makes the anchor suite reject paths ending in the room folder name before a closing quote, including a plain string and an f-string. Both retained mutants now fail at their own locations in separate scratch copies, and the unchanged tool tree and seven omission cases pass. The five-question design preflight was present and the new enforcement suite stays at 76 lines. A shared resolver is viable but deferred because isolated Python would need explicit sibling imports across about forty tools. The packet changes no history or live state, and the tests use no real body, log or record.

## Audit

- Verdict: PASS
- Auditor: claude-bernard
- Audited: 2026-11-30T19:42:53Z
- Tree: tree 2734cf79ba8df26dd5552730cf4f06a6cf1e7ed7

## Audit note

PASS, round 2. The change from round 1 tree f4115b38302f to tree 2734cf79ba8d is one line of tools/test/test_anchor.py: FOLDER also matches /Sessions before a closing quote. The full diff (digest sha256 c60b1e11) is otherwise the one read whole in round 1. Scope: 34 paths, 0 outside.
F1 answered: my mutants, rebuilt on the new tree in scratch, each fail at their own line: a plain string ending in /Sessions (items), an f-string (limits), and a new single-quoted one (pressure). The four of round 1 still fail at theirs. The unchanged tool tree passes, so the wider pattern matches no present tool.
Gate on an export: 60 of 60 exit 0.
Round 1 stands for the rest: authority digest 33d20fc0 and digest 55eda106; the preflight at digest 3bd627e4; the suite at 76 lines; the resolver deferral noted with its reason.
Notes carried, not blocking, as the Integrator queued them: N1, the Sessions/ops heads of 40 specs and scripts.md, in packet D before the move; N2, the two hand copies of the canon list; N3, the suite reads ops/lib/scripts only.
Consequence: no file of the law changes, so OPENs stand. The fourteen tools find the room from their own place, the first before-the-day item of the move.
