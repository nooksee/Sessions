# Technical Specification: pack tests

Suite: `tools/test/test_pack.py` (TEST-58). Tool: `ops/lib/scripts/pack.py`. Original writer: `session-doctor`. Adopting writer: `joe-codex`. Status: built; 41 tests.

## First Principles Rationale

A preserving move must be provable on invented bytes before it is used on a case. Failures must leave the source and prior head available.

## Mechanics and Sequencing

Run `python3 -I -B tools/test/test_pack.py`. Each test uses a unique owned folder under the checkout's `var/tmp/` for its invented room, registry, payload and process table. The suite covers manifest and ID stability, unreadable scans, link handling, no replacement, append order when the clock goes backward, legacy records, a busy lock, source holders, owned parts, failure after moving, reversal, and read-only binary routing and status. Unpack failure injections cover a later move, head replacement and metadata cleanup; each successful inverse permits a retry. Denied views of known foreign and caller-UID processes are reported as unknown; a denied view must not hide a readable map, and a denied process of unestablished ownership still refuses. The ignore test copies only the tracked ignore rules to an invented repository and queries invented names.

Denied report scans print no partial rows. A denied child lookup or file read yields a one-line refusal with source bytes unchanged. Verification refuses a denied record instead of treating its privacy field as absent.

Manifest tests cover ambiguous link separators on both sides and across their boundary, control bytes in each entry type and link targets, one-line pack and verify refusals, and unchanged bytes for ordinary manifest rows.

## Anecdotal Anchor

An inherited timestamp-sorted head could point behind the last accepted move. The suite requires the predecessor chain and checks that the legacy records remain unchanged.

## Integrity Filter Warnings

No real set, registry, head, process table or custody disk is needed. Synthetic checks do not clear a live operation or attest to disk health.
