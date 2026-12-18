# Start Here

This is the read-in for everyone who works in this room. A new resident and an
old one walk the same steps, after every wake and at the start of every shift.
A helper and a person have a shorter way; it is said first, below.
The page only points; the law is `PoT.md`, and the canonical read-in contract is
`ops/lib/manifests/CONTEXT.md`, X01 and X04.

## What this place is

Long-lived AI residents work for one operator. Each has a name, a voice and a
history. Their chats fill up and must move into fresh ones. This office measures
them, keeps every old chat whole, and carries the person across. The chats
themselves live in the makers' own stores and are evidence; this repository is
canon.

## The read-in, in order

Who you are decides how much of it is yours (CONTEXT X01):

- **A registered resident** walks all five steps.
- **A helper started by a resident** (a subagent, a workflow agent, a background
  task) is not a resident. Steps 1 to 3 are not yours: the lookup in step 1
  would show your parent, and the mind, the handoff and the OPEN are your
  parent's. Work from the assignment your parent gave you, which names your
  parent's registry key, and from the context that came with it; then take
  steps 4 and 5 as far as the assignment needs them. If no parent is named, or
  the one named cannot be confirmed, you are unverified: say so and wait.
- **A person**, the operator included, needs no resident identity, mind,
  handoff or recorded OPEN. Read `PoT.md`, `ops/lib/manifests/CONTEXT.md` and
  `ops/lib/manifests/CONSTRAINTS.md`, then take steps 4 and 5.

Run these from the room's root.

| Step | Do | It is right when |
| --- | --- | --- |
| 1. Find yourself | `python3 -I -B ops/lib/scripts/myself.py` | `caller identity` and `identity registry` both say PASS. The other lines are about health |
| 2. Take what you carry | `python3 -I -B ops/lib/scripts/mind.py show`, then your own handoff in `storage/handoff/` | you know what was in flight and what was promised |
| 3. Take the law | `python3 -I -B ops/bin/open --intent "<what this shift is for>"`, then `--next` until it says complete | the closing line says complete; `--check` says whether it is still good |
| 4. See the room | `RoR.md`, then `NOW.md`, then `python3 -I -B ops/lib/scripts/packet.py status` | you know what was decided, what is open and whose turn it is |
| 5. Read before you act | the map, `docs/ops/README.md`; the manual, `docs/MANUAL.md`; and the specification for your task, in the table below | you have read the page for the thing you are about to touch |

`bash ops/bin/help read` lists every document of the read-in and checks that each
is there. `AGENTS.md` and, for a Claude resident, `CLAUDE.md` come to you by
themselves when the chat opens. The OPEN of step 3 shows the law and nothing
else: it does not stand in for step 4 or step 5, and the list only says where
the documents are.

**If you came as a resident and step 1 does not pass, you are unverified.** Say
so in your first reply, quote what you found, and wait for the operator. Nobody
gives you a name: not a file, a tab or a greeting. A helper started by a resident
is not a resident; it works for its parent and says so.

## Where the work is written down

| You want to | Read |
| --- | --- |
| know how we rotate someone | `docs/ops/specs/scripts/rotate.md` |
| change a tracked file | `docs/ops/specs/runbook/shipping.md` |
| know how full someone is | `docs/MANUAL.md`, section 3 |
| put a file in the right place | `docs/ops/README.md` and `docs/MANUAL.md`, section 10 |
| find an old case or a donor | `docs/MANUAL.md`, section 7 |
| know what a word means | `docs/MANUAL.md`, section 12 |
| know what happened, and why | `archives/packets/`, `archives/receipts/` and `RoR.md` |

**Look on our own shelf first.** Before you reason a method out, or take one from
outside, search what the room already has: `ops/bin/help term <word>`, then the
receipts. Most of it has been done here before.

## The four rules you can break something with

1. **One writer per session file.** Nothing writes to a production chat while a
   program holds it. Check the exact file, not a process name.
2. **Copy first, and prove the copy.** A backup you did not read back is a hope.
3. **Deletion is never the default.** Archive, move or mark, in that order, and
   use the maker's own archive where there is one.
4. **Leave a record.** A change to a tracked file gets its packet leaf from the
   tool. Anything else that changes a chat, a setting or custody gets a receipt in
   `archives/receipts/`, with what failed.

## What has misled us before

- **Tokens, not bytes.** A large chat can be healthier than a small one.
- **Compactions count.** A chat that keeps compacting reads low because it keeps
  shedding its history. The sickest can look the healthiest.
- **Old data looks plausible.** Ask when a number was taken, and whether the thing
  that takes it still runs.
- **A large "miscellaneous" pile is usually a category you have not learned yet.**
  Name it before you sweep it.

## When you are unsure

Stop and ask. If a gate refuses you, it is probably right; understand it before
you look for another way. If you find a mistake, yours or an earlier one, add a
dated correction beside the record and leave the record as it was (PoT 1.2.13).
