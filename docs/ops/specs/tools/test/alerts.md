# Technical Specification: alerts tests

Suite: `tools/test/test_alerts.py` (TEST-25). Tool: `ops/lib/scripts/alerts.py` (SCRIPT-27). Status: 58 synthetic tests.

## Mechanics and Sequencing

Run `python3 -I -B tools/test/test_alerts.py`. Invented bodies, ward reports and registry rows exercise verdict ranks, notification wording, helper rollup, patient binding, the private panel, and its separation from the public aggregate. The unknown-capacity verdict reaches the diff, aggregate and panel as noncritical. A malformed Claude data row leaves all alert state and projections unwritten. An invented rounds wrapper run with stubs proves an alert-parser failure is not reported as a healthy round.

## Integrity Filter Warnings

Fixtures and their reports stay under owned `var/tmp/` directories. The wrapper tests stub collectors and notifications; neither a real provider nor any installed unit runs.

Invented critical and healthy copies of one registered Claude session both reach the aggregate in either order, while the panel marks the binding ambiguous. A repeated ward key in either order leaves all three prior projections unchanged. Whitespace around registry names does not break the ward-to-panel binding.

The denied-store probe leaves the panel visibly unavailable, without partial inventory. Stubbed ward crashes and missing completion markers preserve the prior aggregate and refuse the round. A valid critical Claude exit and a header-only Codex ward still reach alerts.
