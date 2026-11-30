# Technical Specification: pack binary

Binary: `ops/bin/pack`. Tests: TEST-58 and TEST-59. Adopting writer: `joe-codex`. Status: implemented; wired to no hook or timer.

## First Principles Rationale

One doorway serves the kept-set operation and its readers. The scripts own validation, writes and recovery.

## Mechanics and Sequencing

- `python3 -I -B ops/bin/pack [--room DIR] report|pack|show|verify|unpack ...` runs [pack.py](../scripts/pack.md).
- `python3 -I -B ops/bin/pack take [--room DIR] ...` runs [take.py](../scripts/take.md). The first argument selects this route; the script receives all arguments after `take`.
- `python3 -I -B ops/bin/pack take [--room DIR] --restore-counts ID` routes to the same script and restores only the counts of one eligible taken set. It does not accept the options for a new copy.
- The binary uses only the standard library and replaces its process with the selected script at the same isolation flags. Argument handling, output and exit status are those of that script.

## Anecdotal Anchor

The packing and copying tools were developed separately. The binary joins their invocation without joining or duplicating their write logic.

## Integrity Filter Warnings

The binary supplies no new authority, defaults or recovery policy. Read the selected script's help before using it on a named case.
