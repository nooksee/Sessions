# Technical Specification: take tests

Suite: `tools/test/test_take.py` (TEST-59). Tool: `ops/lib/scripts/take.py`. Original writer: `session-doctor`. Adopting writer: `joe-codex`. Status: built; 45 tests.

## First Principles Rationale

Taking a copy must leave its source intact, and private handling must not emit counts outside the set.

## Mechanics and Sequencing

Run `python3 -I -B tools/test/test_take.py`. The fixtures use invented sources, room, registry and process table in unique owned folders under the checkout's `var/tmp/`. Checks cover copying and readback, denied size and copy scans, source ancestors, metadata, shared exclusion, source links, reserve space, duplicates, chain ordering, binary routing and exit codes. Private cases cover the law-or-operator reason, loose-file count suppression, verification faults and redacted show views. The failed-record-rename probe asserts that the head and record stay unchanged and that the private conversion can be retried.

Cleanup tests cover a closed copy root and a denied cleanup scan after the head changes. The latter leaves a named refusal and restores the prior head. A denied source-file read refuses on one line and drops the unfinished copy.

Invalid manifest names or link targets refuse during take. Bad link text introduced into the staged copy is also refused by the independent readback, with the old head and the source unchanged.

Count restoration through `pack take` matches a plain take for current and older private marks, in place, with no change to the payload, manifest, ID or head. The suite pins refusal for mixed command arguments, an ineligible record or origin, unreadable or altered manifest evidence, malformed manifest rows and a held writer lock. A failed rename keeps the prior record without leaving a part file and a retry restores the totals. `show` lists the restored totals; `verify` succeeds on intact contents and resumes ordinary mismatch reporting after the mark is lifted.

A valid manifest and matching ID do not substitute for one matching SHA-256 line in the record: a different hash or a doubled line refuses. A private line ending with a lone carriage return or ending at EOF without a line feed also refuses. These refusals leave the record unchanged.

## Anecdotal Anchor

The failed-record-rename regression reproduced an inconsistent head on the old audited bytes and passes with the corrected one-line head.

## Integrity Filter Warnings

The suite does not read real backup media or a real set. A verified synthetic copy is not a custody proof.
