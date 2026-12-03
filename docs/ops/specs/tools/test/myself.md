# Technical Specification: tools/test/test_myself.py

Test file: `Sessions/tools/test/test_myself.py`. Tool under test: `Sessions/ops/lib/scripts/myself.py`. Tool spec: `docs/ops/specs/scripts/myself.md`. Registry entry: `docs/ops/registry/test.md` (`TEST-21`). Spec written 2026-11-05 by Claudine Colbert with the W3 window change. Status: 106 tests.

## Purpose
Prove, on synthetic records only, that the self-check finds its caller from the native signal, compares it with the registry and fails closed on every unknown, and that its context-pressure leg reads the caller's own body through the gauge's reader and resolves a Claude window only from the gauge's reviewed table for the caller's own model.

## Invocation
- Command, from the room root: `python3 -I -B tools/test/test_myself.py`
- Required flags: none. Positional arguments: none (standard `unittest` arguments are accepted).
- Expected exit behavior: `0` when all 106 tests pass; `1` when any fails or errors.

## Inputs
- A `Fixture` per test: a synthetic room with a registry, roster and host bindings, a synthetic `/proc` tree for the caller's ancestry, a synthetic Codex or Claude body, a synthetic copy of the gauge's window table in the gauge spec's row form (`model=claude-fixture|window=1000|source=fixture table|observed=2026-08-09`), and a synthetic shared status-line record that the leg must ignore.
- Invented session identifiers, persons and roles. No real registry, body, record or provider is read.

## Outputs
- `unittest` progress and a summary line. Writes only inside each test's temporary directory.

## Invariants and failure modes
- `ResidentSelfCheckTests`: caller identification from the native signal and ancestry, registry, roster and binding agreement, orientation claims, coverage and fail-closed exits.
- Successor coverage uses the measured Codex opening row kinds and roles and varies the number of injected instructions. An agreeing or disagreeing founding claim is selected; multiple tagged opening user messages fail, later messages are ignored, and a tagged message with no parseable claim does not fall through. The first lineage capsule supplies older corroboration when the opening is untagged, including a mismatch when the older name disagrees. A capsule whose name cannot be read is undetermined and is never replaced by a later named capsule. A NUL row in the opening prevents comparison; after a native compaction with no capsule it leaves absence unknown. Both corrupt-row cases still fail body metrics. The result names the two identity legs.
- `HeldResidentTests`: a registry-only resident held from the launcher: absent from the launcher passes; present in it, bound under another key, with non-private bindings, through a link, by alias, with a malformed collection or an unknown launcher value, it is a finding.
- `SharedGaugePressureTests`: the context-pressure leg agrees with the gauge's reader on the same synthetic bodies: ordinary readings, sidechains, zero usage, compaction before and after a fresh reading, incomplete rows, reader failure and repeated runs.
- `WindowTableTests` (W3, 2026-11-05):
  1. `test_a_model_in_the_table_resolves_with_provenance`: the leg passes with the table's window, reports the model, `tokens_source=caller-native-body` and `window_source=gauge spec table: fixture table, observed 2026-08-09`, names the table among its surfaces and never names the shared record.
  2. `test_a_model_absent_from_the_table_is_undetermined`: a table without the caller's model leaves the leg UNDETERMINED with the gauge's reason and the note that the shared record is not used.
  3. `test_the_shared_record_is_never_used`: a shared record naming another model, or the caller's model with another window, or absent, changes nothing; with the table lacking the model, a matching shared record does not supply a window.
  4. `test_a_pre_compaction_reading_stays_unknown`: a compaction boundary after the last reading leaves the leg UNDETERMINED.
  5. `test_an_unreadable_table_is_undetermined`: an absent table, one not in UTF-8, one with no rows and a folder in its place each leave the leg UNDETERMINED.
  6. `test_a_gauge_that_cannot_load_is_undetermined`: in process, a gauge that fails to load gives no window and names the cause.

- `AutoMemoryTests` (2026-11-09): the tenth leg. The room setting `false` passes and the whole check passes; no setting, or a settings file without the key, is a finding with exit 1; `true` and any non-boolean value are findings; the local file wins over the project file; the launch switch is read by its value, loosely, and a name that merely ends in it does not count; a `--settings` argument, as a path, in its `=` form or as inline JSON, wins over the room's files, and an absent one decides nothing; an unparseable file, a JSON array, a file over 64 KiB, a linked file and an unreadable environment are UNDETERMINED; a Codex caller and a row of another room pass unjudged, and a row written through a link to this room is this room; no identity, no room, a row naming no room or no launch is UNDETERMINED; the leg prints no session and no argument and writes nothing; the live paths name this room.

Two tests of the removed shared-record path (its age and its future date) were removed with it, and the coverage test now removes the window table instead of the shared record.

**Mutation check, 2026-11-05.** Each new guard was disabled in turn (7 mutations: an absent model as unknown, no shared-record fallback, an unreadable table as unknown, the named table read, a gauge failure as unknown, the table as a surface, and the provenance reported); the suite caught 7 of 7.

## Not covered
- The live room: no test reads the real registry, body, table, shared record or the room's own settings.
- Any real launch: the leg's reading of a real provider process is observed only at a resident's native wake.
- Whether the gauge's table rows are right: they are reviewed in the gauge's spec.
- Any threshold: the rotation line and the percentage formula are unchanged and not re-tested here.
