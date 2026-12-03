# Technical Specification: identity tests

Suite: `tools/test/test_identity.py` (TEST-20). Tool: `ops/lib/scripts/identity.py`. Status: 86 tests, one optional comparison skipped in the ordinary synthetic run.

## First Principles Rationale

The registry and the provider's own witnesses must agree without reading a label or a body from an unintended source. The body name corroborates identity; it is not the provider label.

## Mechanics and Sequencing

Run `python3 -I -B tools/test/test_identity.py` from the room. Fixtures supply synthetic registry, roster, bindings, provider stores and label sources. The suite covers registry and provider agreement, stored folders and labels, provider-specific source selection, notes on uncompared rows, and structural orientation detection shared with the self-check. The Codex fixtures copy the measured exec row kinds and roles, with invented text; zero, one and two injected user messages give the same founding selection. They cover duplicates and unreadable claims and ignore a tag after the first reply. Both providers consume actual capsule writer output from a synthetic registry: the measured Codex opening and the latest tagged Claude user message. Seven invented legacy capsules cover the measured headline, payload and position shapes; the wrong legacy name stays on the problems list. Tests distinguish a native compaction alone, a native compaction followed by a capsule, a capsule with a missing history field and a capsule whose name is not read even when a later capsule has a name. A failure or error exits nonzero.

## Anecdotal Anchor

The successor tools packet recognizes a tagged founding message before the first assistant reply, even when the provider injects instructions ahead of it. An older lineage capsule remains corroboration when no tagged opening message exists; later queued or pasted orientations are ignored. Both name forms are tested without a history field. A native compaction in a body with an unparseable row leaves capsule absence unknown.

## Integrity Filter Warnings

The ordinary gate does not enable the optional `LIVE` comparison. Synthetic results do not establish the layout or payload of a real provider thread, and the suite does not launch or rotate a resident.
