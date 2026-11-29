# Technical Specification: test_rounds.py

Test: `Sessions/tools/test/test_rounds.py`. Tool: `ops/lib/scripts/rounds.sh`.
Status: six static/syntax checks; the wrapper and units are never executed here.

## Purpose

Ensure the shell entry point remains present and syntactically valid, and
pin local reporting and absence of any external drift dependency.

## Invocation

Run `python3 -I -B tools/test/test_rounds.py` from the Sessions root.

## Inputs and Outputs

The suite reads the tracked wrapper and unit texts and runs `bash -n`. It does not
invoke collectors, notifications, the drift detector, any service, or any
session-body reader. It writes no files.

## Invariants and Failure Modes

1. The wrapper exists.
2. Bash accepts its syntax.
3. The wrapper retains local collectors and reporting, contains no drift
   detector or state, and retains the critical alert branch.
4. The service template is a user oneshot that selects the room wrapper and records exit 2 as success.
5. The timer names that service and schedules quarter hours.
6. The texts carry exactly one room placeholder and no host-specific root.

## Not Covered

Installed paths, live timer delivery, notifications and health data are outside
this suite. The alerts suite tests the wrapper using only invented stubs.
