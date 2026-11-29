# Technical Specification: pack

Script: `ops/lib/scripts/pack.py`. Tests: `tools/test/test_pack.py` (TEST-58). Original writer: `session-doctor`. Adopting writer: `joe-codex`. Status: implemented; no scheduled execution.

## First Principles Rationale

Storage is a working lane. A finished case can become one kept set without scattering its files or turning the root pointer into a second ledger. The set holds its own record, manifest and payload; the root records only the head.

## Mechanics and Sequencing

1. Run through [pack](../binaries/pack.md). `report` reads metadata in the active lane and does not pack anything. A scan error refuses the report without printing partial totals. Permission denials are one-line refusals with status 2.
2. `pack` accepts one bare case directory or named loose files from `storage/active/`. Loose files require `--set-name`; all packs require an owner found in the room registry and a one-line operation. The active lane and destination must share a filesystem. The packer checks readable Linux process metadata for working folders, open files and memory maps at or beneath the sources. A visible holder, an unreadable table, or a denied process whose ownership cannot be established causes refusal. When permission is denied for a process with known UIDs, only that view is unknown; readable views of the same process are still checked. A successful scan reports unknown process counts on stderr, separately for processes whose reported UIDs match the caller's real or effective UID and for other users. A matching UID does not guarantee access, and the OS can also hide processes entirely. An unknown is not a negative finding. This preflight does not prove a source idle or exclude concurrent writers; establish that source writers are stopped before invoking the packer.
3. The source is manifested, renamed into a new staging set, and manifested again. A matching readback gives the name suffix (the first eight hex digits of the manifest SHA-256). A set contains `SET.md`, `MANIFEST` and `payload/`. The tool does not descend into payload links; the manifest records the link text. It refuses linked set roots, linked records or manifests, and any directory scan error rather than accepting an incomplete inventory.
   The manifest keeps the existing `link  0  path -> target` form. A link row must have exactly one ` -> ` separator, including overlapping occurrences. File, folder and link names and link targets cannot contain ASCII control bytes (hex `00` through `1f` or `7f`); either violation is a one-line refusal. Valid rows retain the same bytes.
4. Both writers share the nonblocking owner-only `logs/pack.lock`. The lock file stays in place. A new set records the pre-write head as `Previous` (or `none` in an empty room). The one-line `SESSIONS.md` moves to the new `SET.md` even if its clock is older. Head replacements use a new part file and rename it; a failed acquisition never removes another part. A failed pack attempts to return moved entries and restore the head.
5. `show` generates a list from the new chain and then older records ordered by their `Packed` lines. `show ID` displays one record. Neither view reports file or byte totals from a private record. `verify ID` checks the one manifest and payload; `verify` also checks the head. Faults in private payloads omit mismatch counts. An access denial reading a set record is a refusal, not an absent field.
6. `unpack ID` verifies and returns a moved set to unoccupied active paths. It refuses taken sets and sets named as a predecessor by a newer kept record. The remaining sets determine the new head; no set means no head. Unpack retains the record and manifest through the head update and then cleans up the set. If a move, head write or cleanup raises an error, it reverses completed moves, restores any removed metadata and restores the prior head after the set is back. If the inverse is blocked, it reports incomplete rollback for reconciliation and does not overwrite occupied paths. It can also reverse a pack interrupted after its set rename but before the head update. A retained receipt still requires the operator's word before unpacking (PoT 1.1.5).

## Anecdotal Anchor

The original packing run stored a list in the root file. The operator reduced it to one pointer, keeping the case records as the source of the list. Older set records are preserved byte for byte during adoption.

## Integrity Filter Warnings

Packing is not custody, a deletion permit, or permission to move an active case. The manifest covers payload entries, not the truth of a record's owner or classification. Do not repair a bad head or chain by editing a kept record; retain the evidence and reconcile the intended inverse. The lock coordinates cooperating packer writers only.
