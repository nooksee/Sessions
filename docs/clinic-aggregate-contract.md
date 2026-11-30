# Clinic aggregate contract

Owner: the clinic of the Sessions room.
Writer: the seat of the Session Continuity Manager.

This is the stable public interface for any reader outside the room that
wants the clinic's health without depending on how the clinic works inside.
Tracked in this repository since DP-SES-0028; before that it was kept on the
host only.

## The file

`logs/clinic-aggregate.json`, relative to the room. Written by
`ops/lib/scripts/alerts.py` at the end of every round of
`ops/lib/scripts/rounds.sh` in which both wards reported. A round is started
by the user timer `session-health-rounds.timer`, every quarter hour where
that timer is installed, or by hand. One round runs at a time: a round waits
for a round already under way and then runs.

A round in which a ward failed, a report was malformed or the rounds lock
stayed held past its bound is a mechanism failure: the wrapper exits 1 and
the aggregate is not written. The last aggregate then stays as it was and
goes stale. A reader learns of a broken mechanism from staleness, and from
the timer's own state, never from the aggregate's content.

## Schema, version 1

```json
{
  "schema_version": 1,
  "generated_at": "2026-11-29T21:00:07+00:00",
  "counts": {
    "healthy": 48,
    "no-telemetry": 0,
    "rotate-soon": 0,
    "treat-images": 1,
    "compact-treadmill": 3,
    "capacity-unknown": 2,
    "CRITICAL": 0,
    "CRITICAL-window-exhausted": 0,
    "CRITICAL-compact-treadmill": 0
  },
  "worst_verdict": "compact-treadmill",
  "next_action": "review 3 session(s) losing history to repeated compaction"
}
```

The numbers in this example are invented.

- `schema_version`: raised on any breaking change, as the rules for the
  clinic below define one. A reader refuses a version it does not know.
- `generated_at`: ISO 8601 with an offset, the moment the file was written.
  It is the authority for staleness, not the file's modification time.
- `counts`: one whole number, 0 or more, per verdict, over both wards
  together. Nine names are always present, each with 0 when no session has
  that verdict: `healthy`, `no-telemetry`, `rotate-soon`, `treat-images`,
  `compact-treadmill`, `capacity-unknown`, `CRITICAL`,
  `CRITICAL-window-exhausted`, `CRITICAL-compact-treadmill`.
- `worst_verdict`: the single worst verdict present, by this order, first
  match: `CRITICAL`, `CRITICAL-window-exhausted`,
  `CRITICAL-compact-treadmill`, `rotate-soon`, `compact-treadmill`,
  `treat-images`, `capacity-unknown`, `healthy`. The first three are the
  critical family; the next four ask for attention; `healthy` asks for
  nothing. The order is fixed, so the reported worst does not change between
  rounds when nothing changed. `no-telemetry` is informational and is never
  the worst verdict.
- `next_action`: a short text for a person, free of identifiers. One of six,
  tried in this order, where N is a count:
  1. `rotate critical session(s) now`
  2. `rotate N session(s) soon`
  3. `review N session(s) losing history to repeated compaction`
  4. `treat images on N session(s)`
  5. `check context usage for session(s) with unknown fullness`
  6. `none`

**A verdict word in the aggregate is one of the nine names and never carries
a suffix.** A ward may append a note to its own verdict word after a plus
sign; the Codex ward does, with `+compact-residue-dominant`. The clinic takes
the word before the plus sign as the verdict and keeps the note in its own
private log. The note is in neither `counts` nor `worst_verdict`.

## What the verdicts mean

- `healthy`: nothing asks for attention.
- `no-telemetry`: the ward has no reading to judge by. Informational.
- `rotate-soon`: the session is filling and should be rotated before it is
  full. Attention, not an emergency.
- `treat-images`: the session carries a heavy load of images. Attention.
- `compact-treadmill`: the session is losing history to repeated compaction.
  Attention.
- `capacity-unknown`: the clinic could not read how full the session is, and
  no critical or treadmill signal applies. **Unknown is not zero and is not
  healthy.** It asks for attention.
- `CRITICAL`: the session is at or past the line at which it must be rotated.
- `CRITICAL-window-exhausted`: the session's window is all but used up.
- `CRITICAL-compact-treadmill`: repeated compaction has left the session
  with almost none of its history.

The three critical names mean: act now.

Which ward gives which verdict:

| Verdict | Claude ward, `vitals.py` | Codex ward, `telemetry.py` |
| --- | --- | --- |
| `healthy` | yes | yes |
| `no-telemetry` | no | yes |
| `rotate-soon` | no | yes |
| `treat-images` | yes | no |
| `compact-treadmill` | yes | yes |
| `capacity-unknown` | yes | no |
| `CRITICAL` | yes | no |
| `CRITICAL-window-exhausted` | no | yes |
| `CRITICAL-compact-treadmill` | yes | no |

The measured rules behind each verdict and their values, such as the
rotation line, the treadmill thresholds and the weight of images, are the
clinic's own. They are held in the specifications of the two wards,
`docs/ops/specs/scripts/vitals.md` and `docs/ops/specs/scripts/telemetry.md`,
and in the ward scripts. A change of a value changes no name and no meaning
above, and is not a change of this contract.

## Rules for a reader

1. Refuse a `schema_version` it does not know, and say so.
2. Read `counts` by name. Tolerate a name it does not know, and count it
   among the sessions seen. Read a missing name as 0: an aggregate written
   before DP-SES-0028 holds `capacity-unknown` only when its count is above
   0.
3. **An unknown worst verdict.** A reader that meets a `worst_verdict` it
   does not know never presents the aggregate as healthy. It presents the
   aggregate as unreadable, or as asking for attention, and says which. It
   does not guess a severity for a name it has not been taught.
4. Treat an aggregate whose `generated_at` is more than 1800 seconds old as
   stale, never as healthy. 1800 seconds is twice the quarter-hour cadence:
   it survives one missed round.
5. Read only. A reader does not write this file and infers no access to any
   session file from reading it.
6. Watch the timer separately. A fresh aggregate does not prove a running
   timer, and a running timer does not prove a well-formed aggregate.
7. Report, do not treat. A reader may show that the aggregate is stale or
   unreadable. Finding the cause and correcting the clinic's timer and
   scripts is the clinic's work.

## Rules for the clinic

1. A new verdict name, a new `next_action` text, or a change in the order of
   `worst_verdict` is written into this contract in the same packet that
   makes the clinic emit it.
2. Before that packet lands, its Integrator names the aggregate's readers in
   the packet's record. A reader that would refuse the new value is released
   and installed before or with the change, or the record states the limit
   and who accepted it.
3. A change that removes a name, changes a type, or changes what an existing
   name means raises `schema_version`. Adding a name does not.
4. The aggregate is built from counts only. No session identifier, path,
   room name, title, prompt text, attachment, token or image is ever in it.
5. A note that a ward appends to its verdict word stays out of the
   aggregate.

## The clinic's other files

`logs/clinic-alert-state.json` is the clinic's own working state, a map from
patient to verdict, and `logs/clinic-panel.json` is its private panel. Both
hold identifiers, neither has a locked shape, and no outside reader uses
them. `logs/clinic-rounds.lock` is the rounds lock; it holds nothing.

## History

- 2026-07-24: created, on a reader's review request. The same review found
  that the timer had stopped rescheduling on 2026-07-22; it was changed to a
  calendar schedule, `OnCalendar=*:0/15`. The receipt is private and is not
  in the repository.
- 2026-07-29: `compact-treadmill` and `CRITICAL-window-exhausted` added to
  `counts`, both for the Codex ward, whose critical treadmill rule had fired
  on a high percentage, which was backwards. Readers were told from then on
  to read `counts` by name and to tolerate a name they do not know.
- 2026-11-29, DP-SES-0026: `capacity-unknown` added, as a count, as a
  possible worst verdict and with its own `next_action`. The installed
  reader tolerated the new count but refused the new worst verdict, so an
  otherwise well house would have read as unavailable. Found before the
  timer was installed. Rule 3 for a reader and rules 1 and 2 for the clinic
  were written from it.
- 2026-11-29, DP-SES-0028: the contract became a tracked file of this
  repository, and its paths were brought to the room's present layout.
  `capacity-unknown` is always present in `counts`. A verdict word is read
  before any plus sign, so a suffixed word is counted and alerted under its
  own name; before this a suffixed word fell outside the vocabulary, raised
  no alert and put a name with a plus sign into `counts`. One round runs at
  a time. No name, type or meaning changed, so the schema version stays 1.
