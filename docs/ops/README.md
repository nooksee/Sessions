# Sessions operations: the continuity system, one map

Owner: Integrator. Originally written 2026-10-30. Convention: STELA, the house convention, kept in the operator's Control tree and not in this repository. PoT 1.1 defines the filing boundaries; CONSTRAINTS C01 gives the filing mechanics. `storage/` carries named working cases, `var/tmp/` carries task scratch, `logs/` carries telemetry, and kept records belong in `archives/` or custody. Each tool has one word, a registered source path, specification and tests; imported shell tools retain `.sh`. Scratch mechanics are in `var/README.md` and the manual; clearing all working cases is not a cleanup procedure.

CONTEXT is the canonical read-in and domain-pointer inventory. CONSTRAINTS
contains human-consumed operating requirements delegated by PoT; neither
creates a compiler, hook or daemon reader. Each entry point must point readers
to these contracts. The map owns current locations, custody/Control ownership
and bounded migration holds; those holds do not create a permanent storage
state exception.

Paths in these documents use two tokens. `<control>` is the Control root on the
operator's host, and `<room>` is this room's root inside it, `<control>/Sessions`;
on a clone, the clone's root takes the place of `<room>`. The tools find the room
from their own location; code defaults and tests keep their literal paths.

## Foundational policy adoption

RoR-18 adopts the reviewed policy at SHA-256
`2dc41d8754189cbb52d65bca4bc387ba508eedf1cd2156f2e62f408b86eb21e7`
with its CONSTRAINTS/CONTEXT read-in contracts and entry-point wiring.
The private receipt of case `pot-adoption-20261104` (`SESSIONS.md` locates the case after packing) records the actual source
head, application time, contract hashes, custody and checks. The preserved
proposal and clause map remain historical preparation evidence, not another
active policy. The gauge and mind-lock migration holds below ended with the state cutover
of 2026-11-04 16:57 (`archives/receipts/state-cutover-20261104.md`); the closeout hold
remains; the adoption itself moved no state.

## The system: four tools, one loop

```
 ops/etc/resident-identities.json      (the registry: who each resident is; the authority)
            |
            v
 [gauge]  reads each body's own API token count  -->  logs/gauges/ledger.jsonl (private telemetry)
            |   when: the closeout reserve before the rotation line (closeout spec)
            v
 [closeout]  hook puts the card in the resident's own context (Codex: the operator is notified)
            |   the resident parks work, writes its closing handoff,
            |   and writes any idea that stays true as a leaf
            v
 [mind]  a leaf  archives/mind/MIND-<date>-<NNN>.md   (out of Git; custody-backed),
         a pointer line in the room's root  MIND.md,  a ledger line in logs/mind/
            |
            v
 [rotate]  capsule = registry header + own mind pointers + transition note + first-turn line,
           plus the donor's own summary and recent window, word for word
           -> static gates -> custody (two drives) -> the operator's go -> verified swap -> registry and binding
           -> labels (spares say "spare body, do not open") -> receipt in archives/receipts/
            |
            v
 [gauge]  the successor's first reading confirms the wake, and the loop begins again
```

## Where everything lives

| Piece | Path | Kind | Status |
| --- | --- | --- | --- |
| gauge | `ops/lib/scripts/gauge.py`, `docs/ops/specs/scripts/gauge.md`, `tools/test/test_gauge.py` | tool | built 10-30; the Auditor reviews |
| gauge ledger | `logs/gauges/ledger.jsonl` by default | private telemetry | the history moved here in place on 2026-11-04 with its inodes (`archives/receipts/state-cutover-20261104.md`); `storage/gauges` is absent, and a recreated one would block default append; `--no-ledger` remains read-only |
| clinic rounds units | `ops/src/units/session-health-rounds.service` and `ops/src/units/session-health-rounds.timer` | user unit source texts | quarter-hour clinic schedule with one room-path slot; see [rounds](specs/scripts/rounds.md) for separately authorized installation and inverse |
| clinic aggregate contract | `docs/clinic-aggregate-contract.md` | public interface contract | tracked since DP-SES-0028; says what `logs/clinic-aggregate.json` holds and what a reader outside the room may rely on; written by the Session Continuity Manager's seat; a new verdict name or next action enters it in the packet that makes the clinic emit it |
| clinic rounds lock | `logs/clinic-rounds.lock` | private tool state | one round at a time: `rounds.sh` waits for it up to 120 seconds, and a lock still held then is a mechanism failure; the file holds nothing and is created by the first round |
| mind write lock | `<room>/logs/mind.lock` | shared room-wide exclusion | no legacy lock existed at the cutover of 2026-11-04, so the first authorized write creates this one; a legacy `<room>/storage/mind.lock` would block new writes; never a per-task lock |
| closeout | `ops/lib/scripts/closeout.py`, `docs/ops/specs/scripts/closeout.md`, `tools/test/test_closeout.py` | tool | implemented; synthetic coverage is not native delivery or installation proof |
| closeout state | `logs/closeout/` by default | private runtime state and diagnostics; unwired | legacy `storage/closeout` blocks default card delivery until reviewed migration; explicit state selection retains its interface |
| operator notice | `ops/lib/scripts/notice.py`, `docs/ops/specs/scripts/notice.md`, `tools/test/test_notice.py` | tool; source implemented, review and integration pending; unwired | consumes one exact gauge row using the shared closeout decision, submits only an operator notice; neither native context delivery nor display is proved |
| notice state | `logs/notices/<key>.json` and sibling `<key>.lock` | private runtime state, created only on an explicit accepted run | 0700/0600, hashed native binding, nonblocking flock and atomic state; separate from hook state, no existing state moved |
| mind | `ops/lib/scripts/mind.py`, `docs/ops/specs/scripts/mind.md` | tool | pointer-first index, concept leaves, ledger; no per-entry approval (the operator's design of 2026-11-09) |
| mind index | `<room>/MIND.md`, one pointer line per live leaf, at most 200 | durable, out of Git | written only by the tool |
| mind leaves | `<room>/archives/mind/MIND-<date>-<NNN>.md` | durable, immutable, out of Git, two-drive custody | concepts only; the tool screens out dates, counts, paths, commands and the rest of the present |
| mind ledger | `<room>/logs/mind/ledger.jsonl` | private telemetry | one line per add or retire: id, agent, time, hash, size |
| rotate | `ops/lib/scripts/rotate.py`, `docs/ops/specs/scripts/rotate.md`, `tools/test/test_rotate.py` | tool | default synthetic phases 0 to 9 remain dry-run only; separate slice-6 disposable engine has explicit plan/go/instrument gates and resumable checkpoints; no accepted live rotation or provider-load proof |
| disposable rotate state | `logs/rotate/<operation>/` | private runtime checkpoint, only on an explicit reviewed operation | slice 6 source interface: 0700 operation, 0600 lock/state/preimages; hash-bound plan and separate go/proof per action; no resident binding, provider driver or inferred live authority |
| room Claude settings | `.claude/settings.json` at the room's root | private, host-local, out of Git by the `.claude/` line (a tracked copy would overwrite the host's own file on a pull) | must hold `"autoMemoryEnabled": false`: a Claude resident of this room wakes from its own mind and handoff (CONTEXT X01), never from a memory the provider shares across the room; `myself.py` reports it as its `auto memory` leg |
| team room | `storage/handoff/{shannon,claudine,joe}.md`, and `storage/handoff/port.md` (the port writer's handoff, 2026-11-01) | private, ignored working notes | results are promoted to `archives/receipts/` or the office handoff |
| task scratch | `var/tmp/<owner>-<operation>.<unique>/`, skeleton described in `var/README.md` | ephemeral, ignored | owner-scoped; PoT 1.1.13; no persistent state or automatic purge |
| packet | `ops/lib/scripts/packet.py`, `docs/ops/specs/scripts/packet.md`, `tools/test/test_packet.py` | tool | one dispatch packet per pull request, end to end; stations bound to registry keys; the required check runs its gate (CONSTRAINTS C17; manual section 1B) |
| packet working files | `storage/handoff/PACKET.md` (the draft), `storage/handoff/RESULTS.md` (the gate log) | private, ignored, latest-wins handoffs | written by the tool; the newest replaces the last; neither is a record |
| packet worktree | `var/tmp/packet/`, with `var/tmp/PACKET.md.prev` and `var/tmp/PACKET.abandoned.patch` beside it | ephemeral, ignored; the one active packet's Git worktree | a fixed name by design, unlike owner-scoped task scratch; made by `open`, removed by `ship` or `abandon`; the room's own checkout stays on clean `main` |
| packet ledger and lock | `logs/packets/ledger.jsonl`, `logs/packets/lock` | private telemetry and tool state | one line per station; holds each contract's digest and function keys; 0600 in a 0700 folder |
| packet leaves | `archives/packets/DP-SES-NNNN.md`, `archives/packets/README.md` | durable record; admitted; public | one per landed packet, written only by the tool and never edited after landing |
| incoming payload | `storage/intake/` | working data; only `.gitkeep` admitted | payload ignored; awaiting classification, not executable installation or authority |
| active case payload | `storage/active/` | working data; only `.gitkeep` admitted | payload ignored; owner, operation and closeout; no operational code trees |
| session set head | `SESSIONS.md` | private, ignored pointer | one line giving the newest set's `SET.md`; `ops/bin/pack show` locates other sets from their records |
| kept session sets | `archives/sessions/` | private, ignored records | one folder per set with `SET.md`, `MANIFEST` and `payload/` |
| session set writer lock | `logs/pack.lock` | private local state | persistent inode; `pack.py` and `take.py` share owner-only writer exclusion |
| mind project record | `archives/mind-manifest-20261101/` | durable, private and ignored | packed 2026-11-01; `MANIFEST.txt` holds every file's source and sha256; integrated by the port (`archives/receipts/mind-manifest-integration-20261101.md`, a private receipt); preservation does not imply Git admission |
| receipts | `archives/receipts/<what>-<date>.md` | durable; selective Git admission | original/private sources remain kept; only explicitly admitted redacted records enter Git, as `.gitignore` names them |
| board history | `archives/board-history-20261105.md` | durable record; admitted | the dated boards that stood on `NOW.md` from 2026-07-25 to 2026-11-03, moved on 2026-11-06 so the board stays orientation (PoT 1.3.3), as a public copy rendered by the redact tool from a private source under `archives/words/`; the board keeps one Updated line and this pointer |
| board history | `archives/board-history-20261107.md` | durable record; admitted | the board as it stood on 2026-11-07, moved whole when `NOW.md` was cut to one screen (P5.2) |
| custody | `<control>/Backup/Codex-Session-Preservation/<batch>/` (tier 1, on `user_vol`, /dev/sdb1 as measured 2026-11-13), mirrored under the same folder name on `hard_vol1` (tier 2 by the operator's ruling of 2026-11-08; /dev/sdd2; read back directly) and on `hard_vol2` (/dev/sdc1; the 6 TB drive that replaced the failing one, counted by his ruling of 2026-11-11). A device name can change at a boot; the mount names are what the custody commands use | durable | The failing drive is replaced and is no longer attached to the host (PoT 5.3.3). The roots do not all hold every batch: on 2026-11-13 they held 90, 18 and 47 batch folders (the first also two loose files of an earlier form), and what a batch has is read from its own manifest on each root. Batches from before the replacement also have a copy on the boot drive under the operator's home directory under `.local/state/` (/dev/sda2, interim): `Sessions-Custody-Interim-20261104/<batch>/` holds the receipts, evidence and ledger-sources batches of 11-01 and 11-02; `Central-RoR-First-Render-20261104/` and `Sessions-State-Cutover-20261104/` hold the ledger render and the gauge-history preimages of 11-04, each with a sibling under `Backup/`; `sessions-history-20261104/` and `sessions-prerewrite-20261104/` hold the bundles of the repository before the history rewrite of 11-04 with the export of its pull requests, `sessions-identities-20261104/` the first public-gate repository before its re-creation with its four pull requests and the mailmap, and `sessions-port-110126-retired-20261104/` the porter's working copy of the room, retired from `Projects/` with its manifest beside it (receipt `archives/receipts/history-rewrite-20261104.md`) |
| help | `ops/bin/help`, `docs/ops/specs/binaries/help.md` | binary | adapted from STELA 10-30; read-only wayfinding (`docs/ops/registry/binaries.md`) |
| template | `ops/bin/template`, `docs/ops/specs/binaries/template.md` | binary | adapted from STELA 10-30; new tool skeleton (`docs/ops/registry/binaries.md`) |
| open | `ops/bin/open`, `docs/ops/specs/binaries/open.md`, `tools/test/test_open.py` | binary | built 11-12 after STELA's `open`; the read-in: shows the law from `main` to the caller it finds, with the clauses of the functions the open packet gives that caller, and records that it did; no other tool requires it yet |
| pack | `ops/bin/pack`, `docs/ops/specs/binaries/pack.md` | binary | lists and verifies kept sets, routes authorized packing and reversal to `pack.py`, and external copy-in to `take.py` |
| read-in ledger | `logs/open/ledger.jsonl`, `logs/open/pending/<key>.json`, `logs/open/lock` | private telemetry and tool state | one line per complete OPEN: the key, a digest of the body, the three hashes of the law, the commit of `main`, the intent, the open packet with the caller's functions in it, and what was shown; 0600 in 0700 folders |
| manual | `docs/MANUAL.md` | document | written 10-30; operator console for the loop |
| index | `docs/INDEX.md` | document | updated 11-03; maintained pointers to current docs and forms |
| registries | `docs/ops/registry/{scripts,binaries,test,runbook}.md` | document | maintained inventories; one row per tool, binary, test suite and runbook |

## What 2026-10-29 to 2026-11-01 left, and its place

- `archives/mind-manifest-20261101/`: the whole mind project as of 2026-11-01, packed by the Integrator with a hash manifest: the v1 proposal and package, Claudio's audit, the v2 tool as it stands, the law, the handoff excerpts and the notes. It is the durable record. `storage/candidates/mind-manifest-20261029/` and `storage/lab/jojo-production/working-snapshots/claudio-20261030-mind-audit/` are its working duplicates, disposable.
- `storage/candidates/`, the build records of this office's rotations and capsules from 2026-07 to 2026-10, moved to custody on 2026-11-04 as batch `sessions-storage-candidates-20261104` (three roots, direct-read verified) and removed from the room at the operator's direction; `splice_window.py` and the gates, the ingredients of `rotate.py`, are in custody with them.
- `storage/lab/` (formerly the Lab folder): in custody entire as batch `sessions-storage-lab-20261104` (2026-11-04); this desk's folders removed from the room, the other residents' folders kept until their owners say, ignored by Git.

## Ported later (the operator: no side path now)

- `Scripts/`: ported 2026-11-01 to `ops/lib/scripts/`, one word each with a spec each (`docs/ops/specs/runbook/port.md`; its receipt, `archives/receipts/port-20261101.md`, is private); its two frozen remains are under `archives/legacy/Scripts/`.
- The retired folders Archived, Attic, Plans and Intake were frozen unchanged under `archives/legacy/` on 2026-11-01. `Resident-Center/`, `Config/` and the rest of `Scripts/` left the room in block 7 for Control's frozen runtime custody at `<control>/Control-Runtime/` (Control's decision; PoT 3.4).
- `HANDOFF.md`, `INDEX.md` and `START-HERE.md` became pointer-first root files on 2026-11-01; their former contents are at `archives/legacy/HANDOFF.md`, `archives/legacy/INDEX.md` and `docs/START-HERE.md`. `NOW.md` stays the present-state board. The root `START-HERE.md` pointer was retired on 2026-11-04 at the operator's direction; `docs/START-HERE.md` is the orientation. The same night the public gate completed: the history rewritten, the repository re-created under the name `nooksee/Sessions` and switched public, the receipt in `archives/receipts/`.

## Rules for every new file

1. Before creating a folder, find the existing base folder it belongs in.
2. One word per script; a spec with the same name; tests beside it in `tools/test`.
3. Apply PoT 1.1.4 and 1.1.13: the active case references its uniquely allocated `var/tmp/` scratch; use `mktemp -d` as shown in `var/README.md`. Kept results follow PoT 1.1.5 and 5.3 before the scratch is closed.
4. A root file is a pointer, not a document, except the surfaces the law places at the root (PoT 1.1.9): `PoT.md`, `RoR.md`, `NOW.md` (orientation, 1.3.3) and `DOCTRINE.md` (historical craft, 1.3.12), and the public front page `README.md`.

## Existing state consumers held for bounded migration

The source defaults below use `logs/`. The gauge and mind-lock migrations ran
on 2026-11-04 (`archives/receipts/state-cutover-20261104.md`); the closeout hold stands. No
source change itself moves an existing object.
The shared no-write legacy guard is `ops/lib/statepaths.py`, used lazily by
default gauge append and mind write locking. Closeout retains its own guard.
Each actual migration preserves the old inputs, exclusion and recovery path.

| Consumer / owner | Existing path | Hold or ending condition | Bounded migration action |
| --- | --- | --- | --- |
| `gauge.py`; tool writer; cutover performed by the Integrator | `logs/gauges/ledger.jsonl` with sibling `ledger.lock`, moved in place from `storage/gauges/` on 2026-11-04 16:57 | Done (`archives/receipts/state-cutover-20261104.md`): history and lock inodes preserved, prefix verified, custody on two drives first. Any legacy node or unsafe ancestor still blocks default append; explicit custom output remains supported and grants no migration authority | Quiesce all ledger writers, inventory readers and both paths, verify custody and source stability, preserve the ledger prefix and shared lock inode during the reviewed cutover, verify ownership/privacy/identity, then prove one synthetic or separately authorized append preserves the prefix. No automatic copying or history reset. |
| `mind.py`; tool writer | `<room>/logs/mind.lock`, created by the first authorized write; no legacy lock existed at the cutover of 2026-11-04 (`archives/receipts/state-cutover-20261104.md`) | Done, nothing to move. Any legacy node or unsafe ancestor blocks a new write. The lock remains one shared object for every writer in the room | Close all old/new writers, preserve evidence, check OS lock ownership and retain the same inode if a legacy lock exists. Verify every active caller selects the new path before allowing writes. Do not copy an old lock into a second object, unlink a held inode, create a task-local replacement or mistake an absent pathname for proof of writer closure. This changes no mind content. |
| `closeout.py`; designated closeout tool writer | Legacy `storage/closeout/`; source default `logs/closeout/` (`state.json`, `log.jsonl`, lock and temporary state) | Tool remains unwired. Any legacy node, including a broken link, makes default delivery unknown; legacy bytes are neither copied nor replaced. The new location may record that diagnostic, never a delivered band. | Before wiring, inventory both actual paths and readers. Preserve/hash legacy state if present; stage and verify the reviewed private copy and deduplication state, then release the old canonical path under the named migration/custody operation. Explicit `--state-dir` remains supported. No automatic move, source activation or persistent state in `var/tmp/`. |

No persistent state moves to `var/tmp/`, and no consumer state is migrated as
a side effect of this source-only change. The new defaults and legacy guards
are source behavior; the gauge and mind-lock cutover ran on 2026-11-04
(`archives/receipts/state-cutover-20261104.md`); the closeout migration has not.

## Case routing mechanics

New incoming data uses `storage/intake/`; accepted working-case payloads use
`storage/active/`. No new loose files go on the storage root. Existing named
handoffs remain private working notes. Git admits only `storage/.gitignore`,
`storage/README.md` and the direct lane `.gitkeep` files; payload is denied by
default, including nested notes and code. Check the exact staged path set
before any commit; do not rely on ignore rules to constrain a forced add.
Operational state consumers remain only under the bounded migration holds
above and CONSTRAINTS C01; the current location is recorded here, not in law.
Operational code belongs in `ops/bin/`, `ops/lib/scripts/`, `ops/src/` or
`tools/test/`, with its specifications and operator guidance in `docs/`.
Use the pack binary for authorized moves of finished cases into kept sets. The
head in `SESSIONS.md` is a pointer, not a second list or evidence of custody.
Independent product code stays in its project repository. STELA's map makes
the same distinction between operational assets, project code and payload.
The generator refuses root-level storage report output and tool generation
beneath storage, including resolved aliases. `var/tmp/` remains the home for
synthetic code checkouts, probes and intermediates, not a retained deployment.
