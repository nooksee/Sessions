# Technical Specification: vitals

Script: `ops/lib/scripts/vitals.py` (SCRIPT-19). Tests: `tools/test/test_vitals.py` (TEST-17). Status: read-only Claude ward; capacity by gauge fullness, with separate compaction and media signals. Map: `docs/ops/README.md`.

## First Principles Rationale

Disk bytes persist after compaction and cannot measure current context capacity. Compaction and carry quantify separate damage; image payload can justify an advisory without declaring context exhausted.

## Mechanics and Sequencing

1. Run `python3 -I -B ops/lib/scripts/vitals.py`. `--root` selects a Claude projects store and `--registry` selects the instance registry. `--only-flagged` omits healthy rows. The tool measures regular, nonlinked JSONLs one store folder below the root and writes no files. If the root, any store folder or body metadata cannot be scanned, exit 1 with a diagnostic before printing a ward report; no partial list becomes an all-clear.
2. `gauge.read_claude` selects the latest usage; `gauge.window_table` and `gauge.resolve_window` use the reviewed model window. There is no borrowed status-line fallback. Compare the unrounded fraction, tokens divided by window, against `closeout.DUE`. A fraction at or above that line is `CRITICAL`. No reviewed rotate-soon threshold exists for this ward.
3. The row shows fullness, or a dash with a reason for unavailable usage, a later compaction, an unknown model or window, or an out-of-window reading. An unreadable body has no invented counts. If no independent critical or treadmill signal applies, missing capacity is `capacity-unknown`, never `healthy` or zero.
4. The existing recent-compaction window and carry rules remain. Below capacity-critical, `CRITICAL-compact-treadmill` and `compact-treadmill` take precedence over the unknown, media and healthy verdicts. Size and image MB remain columns; a large image load with known low fullness gives `treat-images` only.
5. A unique Claude registry binding supplies `Role (Person)` for its session id, with surrounding whitespace trimmed from both fields; otherwise the store folder supplies the name. The patient key adds a 16-character hash tag of the store-relative file name and keeps the existing short body suffix. Copies in different stores can be counted separately without exposing the store name of a registered body. Exit 2 means at least one critical verdict; an unknown alone is not critical.

## Anecdotal Anchor

The tool came from `Scripts/check_claude_session_health.py` in the 2026-11-01 port. The synthetic regression shows that a 60 MB body with a 10 percent reading is healthy where the old code called it critical.

## Integrity Filter Warnings

The clinic reads measurements and body metadata, not intent. It does not append gauge ledger rows, write bodies, rotate a resident or authorize live collection by a test.
