# Technical Specification: test_rounds.py

Test: `Sessions/tools/test/test_rounds.py` (TEST-40). Tool: `ops/lib/scripts/rounds.sh`.
Status: 11 tests: six static/syntax checks of the tracked texts, and five lock checks that
run a copy of the wrapper with invented stubs. No unit, real collector or session reader runs.

## Purpose

Ensure the shell entry point remains present and syntactically valid, pin
local reporting and absence of any external drift dependency, and prove that
one round runs at a time.

## Invocation

Run `python3 -I -B tools/test/test_rounds.py` from the Sessions root.

## Inputs and Outputs

The static checks read the tracked wrapper and unit texts and run `bash -n`.
The lock checks copy the wrapper into an owned folder under `var/tmp/`, beside
invented `telemetry.py`, `vitals.py` and `alerts.py` stubs, and run that copy
with notifications off. The suite does not invoke a real collector, a
notification, the drift detector, any service, or any session-body reader. It
writes only inside its own scratch folder, which it removes.

## Invariants and Failure Modes

1. The wrapper exists.
2. Bash accepts its syntax.
3. The wrapper retains local collectors and reporting, contains no drift
   detector or state, and retains the critical alert branch.
4. The service template is a user oneshot that selects the room wrapper and records exit 2 as success.
5. The timer names that service and schedules quarter hours.
6. The texts carry exactly one room placeholder and no host-specific root.
7. A second round started while the first holds the lock reads no ward until
   the first has ended, then runs: the two rounds' ward marks are in order,
   both exit 0, and the aggregate is the second round's.
8. A lock held past the bound gives exit 1 and one log line that names
   `logs/clinic-rounds.lock` by its room-relative name; no ward is read, and
   the alert state, the aggregate, the consolidated report and both raw ward
   reports keep their prior bytes.
9. A finished round leaves the lock free: two rounds in a row both run, and
   the lock can be taken at once afterwards.
10. A bound that is not a number falls back to 120 seconds, and the round runs.
11. A lock file that cannot be opened gives exit 1 and a log line; no ward is
    read and the aggregate keeps its prior bytes.

Checks 7, 8, 10 and 11 fail on the wrapper as it stood before the lock. Check 9
holds on both: it proves only that the lock is released.

## Not Covered

Installed paths, live timer delivery, notifications and health data are outside
this suite. The full bound of 120 seconds is not waited out: the tests shorten
it through `SESSION_ROUNDS_LOCK_WAIT`. A round killed while it holds the lock is
not exercised; the kernel releases an advisory lock when its holder exits. The
alerts suite tests the wrapper's alert paths using only invented stubs.
