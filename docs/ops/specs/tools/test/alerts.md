# Technical Specification: alerts tests

Suite: `tools/test/test_alerts.py` (TEST-25). Tool: `ops/lib/scripts/alerts.py` (SCRIPT-27). Status: 65 synthetic tests.

## Mechanics and Sequencing

Run `python3 -I -B tools/test/test_alerts.py`. Invented bodies, ward reports and registry rows exercise verdict ranks, notification wording, helper rollup, patient binding, the private panel, and its separation from the public aggregate. The unknown-capacity verdict reaches the diff, aggregate and panel as noncritical. A malformed Claude data row leaves all alert state and projections unwritten. An invented rounds wrapper run with stubs proves an alert-parser failure is not reported as a healthy round.

## Integrity Filter Warnings

Fixtures and their reports stay under owned `var/tmp/` directories. The wrapper tests stub collectors and notifications; neither a real provider nor any installed unit runs.

Invented critical and healthy copies of one registered Claude session both reach the aggregate in either order, while the panel marks the binding ambiguous. A repeated ward key in either order leaves all three prior projections unchanged. Whitespace around registry names does not break the ward-to-panel binding.

The denied-store probe leaves the panel visibly unavailable, without partial inventory. Stubbed ward crashes and missing completion markers preserve the prior aggregate and refuse the round. A valid critical Claude exit and a header-only Codex ward still reach alerts.

Seven tests pin what the aggregate's contract promises (DP-SES-0028). With no unknown patient the counts hold exactly the nine names, `capacity-unknown` at 0. A Codex verdict word with a suffix after a plus sign is split at the first plus sign: a suffixed critical word is reported as worsened, raises the critical signal, is counted under its own name, becomes the worst verdict, and leaves no name with a plus sign in the counts or the state; a suffixed attention word keeps its tier; a suffixed healthy word raises nothing. The suffix appears on one `NOTE` line, and a word without a suffix leaves none. A suffixed Claude word is refused as a malformed row. Five of the seven fail on the code before the packet; the unsuffixed-word and Claude-row tests hold on both and pin behavior that must not change.
