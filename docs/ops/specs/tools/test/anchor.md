# Technical Specification: anchor tests

Suite: `tools/test/test_anchor.py` (TEST-60). Status: two tests, including seven synthetic refusal cases.

## First Principles Rationale

Moving or renaming the room must not change where its tools find its own files. The script template anchors at the room; the static suite catches the obsolete parent anchor in ported or hand-written tools.

## Mechanics and Sequencing

Run `python3 -I -B tools/test/test_anchor.py` from the room. The first test reads the files under `ops/lib/scripts/` listed by Git, including new nonignored files in a packet worktree. An export without Git metadata uses a tree walk and skips bytecode caches. An above-room parent subscript or chain, or a path that uses the literal room folder name, fails with its location.

The second test copies each of the seven tools with a retired default into a separate invented room under `var/tmp/`. It omits the replacement argument and requires a nonzero exit, exactly one refusal line naming that argument, no standard output and no added paths. The child process receives an invented Codex store path and no command search path.

## Anecdotal Anchor

DP-SES-0033 replaced the parent anchor in fourteen ported tools and removed seven destination defaults that named retired folders.

## Integrity Filter Warnings

The static check covers the literal anchor idioms it names, not computed paths. The invocation cases do not read real bodies, logs or records and do not launch providers or a VM. They are not a live room move or custody proof.
