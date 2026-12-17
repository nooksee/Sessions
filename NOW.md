# Session Continuity Command Center

Updated: 2026-12-16, DP-SES-0036: the front door brought up to date.
Status: active current-state board. At most 40 lines of at most 200 characters, checked by `ops/bin/help --test`.
Detail: the manual, `archives/packets/` and `archives/receipts/`. This board grants no live act.

## Now

- **Read-in:** the same for a new resident and an old one: `docs/START-HERE.md`.
- **Repository:** `nooksee/Sessions`, public; `main` protected (strict `sessions-gates`); a change lands only as one dispatch packet (PoT 6.1.4).
- **Team:** a packet's leaf names by registry key who carries each function: Integrator, Contractor, Auditor, Orchestrator (PoT 6.1.4).
- **Routes:** Claude: session messages. Codex open in the plugin: a queued message, else the operator's paste. Copilot: the operator's paste. No route from Codex to Claude. Present routes, not a rule.
- **Rotation:** `alan-codex` moved to a new chat on 2026-12-16 through Codex's own app server; the operator accepted the resident. First of its kind; the way is in `docs/ops/specs/scripts/rotate.md`.
- **Residents:** 35 in the registry on 2026-12-16: 19 Codex, 14 Claude, 2 Copilot.
- **Custody:** the kept sets and a copy of every resident's thread stand on `hard_vol1` and `hard_vol2`, under `Backup/`. Two drives is the rule (operator, 2026-12-16). Manual, section 7.
- **Host:** Control's; its maintenance resident keeps the software.

## Next

- `david-codex` is the next to be rotated. It waits for the independent review of the rotation tools (PoT 6.1.3) and the operator's word.
- The tools of the Codex rotation get a home under `ops/`, with a spec and a suite.
- The prompt masters take the operator's present set, with blanks, for all three panels.

## Open

- 17 registry rows name a room's old folder. The correction needs independent review and the operator's named go.
- The clinic's rounds have no timer. Its log was last written on 2026-11-29; a timer needs review and a named go.
- The mind and the handoffs: a proposal to bound handoffs is due, now that a real rotation is accepted. The Session Continuity Manager's own was cut to one page on 2026-12-16.
- A closeout notice has not been sent for real, and no closeout hook is installed. Each needs its own named go.
- The tracks of November (W3, W4, W6, W7, W8) are at rest; none has a packet. Their last board is `NOW.md` at commit 02bfb30.
- `storage/lab/`: the other residents' folders stay until their owners say.

## Later

- STELA's `llms` files and their engine for the read-in: a project of its own, by the operator's word of 2026-12-16.
