# Technical Specification: rounds

Script: `ops/lib/scripts/rounds.sh` (SCRIPT-42). Tests: `tools/test/test_rounds.py` (TEST-40). Status: wrapper and user unit source texts; no installation.
The room-owned wrapper collects Codex and Claude reports and writes its consolidated report and log.

## Mechanics and Sequencing

Resolve the room from the script location. Take the rounds lock, `logs/clinic-rounds.lock`, before any ward is read and before any file of the round is written: one round runs at a time. A round that finds the lock held waits for it, up to 120 seconds, and then runs as usual; a round over every session file on the host took 7.0 seconds when measured on 2026-11-29. A lock still held at the bound is a stuck round and a mechanism failure: append one log line that names the lock, return 1, and write nothing else, so the raw ward reports, the consolidated report, the alert state and the aggregate keep their prior bytes. A lock that cannot be opened or asked for is the same failure. The lock is advisory and is released when the round ends, however it ends. `SESSION_ROUNDS_LOCK_WAIT` shortens the bound for tests; a value that is not a whole number falls back to 120. The round's time stamp is read once the lock is held.

Run telemetry.py and vitals.py and preserve both outputs. Require telemetry exit 0 and its table header; a header-only Codex ward is valid. Require vitals exit 0 or 2 and its worst-verdict footer. A failed or incomplete ward is a mechanism failure: mark the consolidated report and log, return 1, and do not invoke alerts.py or replace the last alert state or aggregate.

If both wards pass, send the reports to alerts.py. Append the summary and diff to the clinic log. Notify only on a new or worsened condition. Exit 2 for the critical alert signal, 1 for a mechanism failure (a failed ward, a failed alert report or a stuck lock), otherwise 0. No other exit is used. `SESSION_ROUNDS_NOTIFY=0` suppresses notifications for tests.

## Unit texts and installation boundary

`ops/src/units/session-health-rounds.service` is a user oneshot for the room wrapper. `SuccessExitStatus=2` records the clinic's critical finding as a successful service run without changing the wrapper's exit code. A failed service result means the mechanism failed, not that a patient is critical. `session-health-rounds.timer` in that folder names the service and schedules it at each quarter hour (`OnCalendar=*:0/15`). The timer name is the indicator's lookup key.

In a separately reviewed installation with the operator's go, inventory and preserve the exact prior user unit files and their enabled and active states. Render the one `@SESSIONS_ROOT@` slot as the canonical absolute room path in scratch. Refuse line breaks, quotes, backslashes, dollar signs and percent signs rather than guessing at systemd escaping. Verify no slot is left and the rendered path selects this room's wrapper. Install only those two verified user unit files, reload the user unit definitions, enable and start the timer, and verify its next scheduled run and service result. Read any critical finding from the clinic log, not from the service result. Neither a running timer nor a successful service result proves a healthy ward. With the timer installed, a round may also be started by hand, through the service or by running the wrapper: it waits for a round under way and cannot race it.

The inverse stops and disables the newly introduced timer, restores the saved unit files or removes only the new replacements, reloads the user unit definitions, and restores and verifies the prior states. Capture the service result and journal before withdrawal. This packet supplies source text only and performs none of those actions.

## Boundaries

No external detector is invoked and no drift state is written. The operator ended that binding in DP-SES-0024. This specification authorizes no service, timer or host change.
