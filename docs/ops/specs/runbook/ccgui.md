# CC GUI: the settings continuity relies on

Registry entry: `docs/ops/registry/runbook.md` (`RUNBOOK-05`). Written 2026-11-24 by the Session Continuity Manager, on the operator's direction, after a panel-by-panel walk of the plugin with him. Status: maintained by the Session Continuity Manager; changed when the plugin, the operator's choices or a measurement changes.

## 1. What this page is

CC GUI is the JetBrains plugin "Claude, Codex and More", plugin id `com.github.idea-claude-code-gui`, measured at version 0.6.6-fix1 by a walk of its panels on 2026-11-24, and at version 0.6.7 by its files on 2026-11-30; the panel rows that no file answers were last read at 0.6.6-fix1. Since JetBrains AI Chat was removed on 2026-11-24, it is the operator's surface for the Codex residents. Swttch remains the surface for the Claude residents; that panel has a Prompt Library of its own, which `RUNBOOK-06` (`docs/ops/specs/runbook/claudegui.md`) records.

The plugin's settings are host software and stay off the repository. They live in the user's `~/.codemoss/` folder, in the IDE's own options, and in the configuration that every resident shares: `~/.codex/` for Codex and `~/.claude/` for Claude. This page records only the settings that continuity depends on: the value, why, and who may change it. It also records what the plugin was measured to do, and how to check it again after an update.

One page per program. Settings are not portable between programs, so this page borrows nothing from another, and a later surface gets its own page.

**Who does what:**
- The operator decides every value.
- The Desktop Software and Maintenance resident changes host software and shared configuration on the operator's word.
- The Session Continuity Manager measures, keeps this page and its working parts, and runs the re-check in section 5.

## 2. Settings, panel by panel

| Panel | Setting | Value | Why | Changed by |
| --- | --- | --- | --- | --- |
| Basic, Behavior | AI session title generation | Disabled | When enabled it names threads, and it can write a Codex thread's own name. | the operator |
| Basic, Behavior | Match sessions by Git remote repository | Disabled | When enabled, history from other folders with the same remote is mixed in, and the rooms blur. | the operator |
| Basic, Behavior | Send Opened File Path | Disabled | A resident prompt carries only what the operator types. | the operator |
| Basic, Environment | Claude CLI path, working directory | empty | The defaults are used; Claude residents are not run here. | the operator |
| Provider Management, Codex | providers | only the Codex CLI login | Adding, importing or switching a provider rewrites the shared Codex login of every Codex resident, as happened on 2026-11-23. Revoke Authorization withdraws the plugin's use of that login. Neither is done while residents run. | the operator, then the maintenance resident |
| Provider Management, Claude Code | local settings and CLI login | not authorized | Claude residents are attended in Swttch. Authorizing would let the plugin use and write the Claude settings that every Claude resident shares. | the operator |
| Provider Management, CLI | Codex CLI | the standalone package behind `~/.local/bin/codex`, at least the version that last wrote any resident thread | An older reader over threads written by a newer one is avoided. The page's hint to install the CLI with npm globally is not followed, since it would place a second Codex beside the standalone one. | the maintenance resident |
| Permissions | Codex sandbox | danger-full-access | Equal to the shared Codex configuration the residents already run under. | the operator |
| none: the shared Codex configuration, `~/.codex/config.toml` | `approval_policy` | `never` | The residents already run under it; a program that changes it changes the turns of every Codex resident. | the operator, then the maintenance resident |
| none: the shared Codex configuration, `~/.codex/config.toml` | `notify` | Token Tracker's script, `~/.tokentracker/bin/notify.cjs`, run by `node` through `/usr/bin/env` | It runs after each turn of every Codex resident. It is Token Tracker's, kept by the operator with the usage page; any other value is reported. | the operator, then the maintenance resident |
| Prompt Library | prompts | global prompts only: those of `prompts.json` (section 4), each saved under the Codex provider | Global prompts are kept in `~/.codemoss/prompt.json`. Project prompts are written into the project folder (`.codemoss/prompt.json`), which this room's Git ignores and the parent Control repository does not. A prompt is listed only in chats of the provider it is saved under (section 3); the plugin's Claude side is not authorized, so none is saved for it. | the operator; on the operator's word the Session Continuity Manager writes the file (section 4) |
| Prompts (custom prompts) | attached to a resident | none | Such a prompt is sent as system instructions at the start of a conversation, above the resident's own. | the operator |
| Prompt Enhancer | use on a resident prompt | never | It rewrites what was typed before sending. | the operator |
| Skills; MCP Servers (Codex) | toggles | as the shared Codex configuration holds them | A toggle here edits the configuration every Codex resident runs with. | the maintenance resident, on the operator's word |
| Hooks | Claude Stop and SessionEnd | Token Tracker's, kept | The operator keeps the usage page for budgeting. The tracker's own telemetry is off in its own configuration. | the operator |
| Usage Statistics | the page | kept | It is Token Tracker: opening it starts the tracker and installs its hooks again. | the operator |
| Session history | delete | not used | Deleting removes the session file permanently, with no trash. Archive through the Codex CLI instead (`codex archive`, reversed by `codex unarchive`). | the operator |
| Appearance, notifications, pet | all | free | No bearing on continuity. | the operator |

## 3. What the plugin was measured to do

- **Lists.** The Codex history of a window is the window's folder and everything below it. The Control window therefore lists every room, and a room window lists its own residents only. The Sessions view reads the session files themselves, so a deleted file leaves it at once.
- **Folders.** A resumed chat keeps the working folder recorded in its own thread; the window's folder applies only to a new chat.
- **Identity signal.** The plugin's bridge passes its own permission key, `CLAUDE_SESSION_ID`, to every command a Codex resident runs. The identity check does not read that variable (DP-SES-0019), so a Codex resident in CC GUI verifies by its caller and registry legs.
- **File Context.** The chip attaches the editor's open file to a prompt. It is checked before a resident prompt is sent.
- **Titles.** A custom title is written only to `~/.codemoss/session-titles.json`; the Codex thread's own name is untouched. The title is what the history search finds.
- **Archive.** `codex archive` refuses a thread whose session file is already gone, and leaves it unchanged.
- **Prompts in the input.** An exclamation mark typed in the chat input opens a list of the global and project prompts, with an entry to create a new one.
- **Import.** A prompt whose id is already in the library is a conflict, resolved by the operator's choice of Skip, Overwrite or Duplicate; a prompt with a new id is added. A name is 1 to 30 characters.
- **The Prompt Library's file.** Read from the program file of version 0.6.7 on 2026-11-29 and 2026-11-30, not run. One file, `~/.codemoss/prompt.json`, holds the global prompts of every provider. A prompt is listed only in chats of the provider it is saved under: `codex` for Codex chats, and any other value, or none, counts as Claude's. The plugin reads the file at each request and keeps no copy on its Java side; a chat page keeps the list it was last sent. On its own add, edit, delete and import the plugin reads the file, changes it and rewrites the whole file, with no lock. An id is letters, digits and hyphens, 1 to 64 characters; a name is 1 to 30 characters; content is 1 to 100,000; `createdAt` is a whole number and sorts the list, newest first. The Session Continuity Manager read the field rules and the watcher itself; the rest was read by its worker and not read again.
- **A change of that file from outside.** The plugin's watcher listens for the editor's own content-change event on the file, and then sends the new list to the chats of both providers. Measured on 2026-11-30: a write of the file from outside the editor raised no such event in the editor's log in the five minutes after it. Whether the list then changes when a chat is opened anew, or only at the editor's next start, is not measured.
- **Prompt files as slash commands.** Read from the program file of version 0.6.7 on 2026-11-30, not run. For a Codex chat the plugin lists the files of the folder `.codex/prompts` under the user's home whose names end in `.md` and do not begin with a dot, and offers each as a slash command, `/prompts:` and the file's name without `.md`, with a description taken from the file's front matter. That folder is empty on this host, and the operator's prompts are not kept there. Not read: what the plugin sends when such a command is chosen, and whether the Codex program expands it.
- **Queued messages.** Measured on 2026-11-30 with the Codex program at version 0.171.0, by process names, open files and the shape of the session files, without their content. Each Codex resident open in the plugin runs as its own process of the Codex program, and that process holds the resident's session file and the program's queue database open; a managed daemon of the same program runs beside them and held no session file. A message queued for a resident's thread with the program's own `queue` command, without that command's `--resume` option, was taken by the resident's own process and started a turn of its own within ten seconds, three times out of three; the session file had one holder before and after each. In the turn one such message started, the receiver's identity check passed both identity legs. A Claude resident sends such a message from a shell; no route runs from a Codex resident to a Claude resident. Not measured: the `--resume` option, which by the program's help wakes a thread on the daemon and is not used, since the plugin's own process already holds the thread; a resident whose chat is not open; the same exchange after the editor restarts; how a queued message is taken while a turn is running. The sends are receipted in `archives/receipts/codex-talk-20261130.md`; the delivery rule is in `docs/MANUAL.md`, the line that a file proves no delivery.

## 4. Working parts

The page's working parts sit in the room's runbook home, `ops/src/runbook/ccgui/`, beside the other runbook assets. The folder carries the page's one-word name, and each part has a one-word name of its own:
- `baseline.json`: the values section 5 compares against, the adapter between this program and the room. When the plugin changes, this file and this page change, and the residents do not.
- `prompts.json`: the operator's global prompts, in the Prompt Library's own export format: Identity check, Wake check, Closeout card, Packet status, Compaction prep and Comeback. Each keeps the id of the prompt in the library, so an import that chooses Overwrite replaces that prompt in place. The room is written as `<room>`. Each is saved as one line; Comeback numbers its six steps in its text. The Claude panel's master, `ops/src/runbook/claudegui/prompts.json`, holds the same six, and the help tool's self-test holds the two to each other. What makes a saved prompt stale, and what catches it, is in `RUNBOOK-06`, section 5, for both panels.

**How a prompt is worded.** No prompt names a person. The operator is named by role, and a prompt that names its sender names it by seat and registry key: a name does not address one seat, and a key does. The Closeout card names the desk that runs a rotation by seat and key for the same reason, and because it serves residents of rooms that have an Integrator of their own.

**The saved Closeout card is a second text, kept by hand, not a rendering.** The canonical card's text has one source, the template `ops/src/reports/closeout.md.tpl`. `closeout.py` renders it with the measured figure, its window, the time of the reading and the rotation writer, and `ops/bin/template closeout` renders it from slots its caller supplies. The saved prompt follows the same five steps in its own words. Three differences matter: it has the resident read its own figure with `myself.py`, where the template has filled slots; its fourth step leaves out the template's words that a leaf is a concept, never a fact of the moment; and its last step names one desk, where the template has a slot. Nothing renders it. A change to the template, or to who runs a rotation, reaches the saved prompt only by a packet that changes `prompts.json` as well.

`prompts.json` is the master, and the Prompt Library is a copy of it. Every change to the prompts, and every return of them after a reinstall, runs in this order, unless the operator directs the direct route below:
1. **Export first.** The operator exports the library into the room's scratch, `var/tmp/ccgui/`, never into a folder of the room's checkout that Git does not ignore: any file there that Git lists stops the next ship. The export is the way back, and it shows any prompt changed in the plugin since the last import.
2. **The master changes by packet.** The Session Continuity Manager edits `prompts.json` in a packet, folding in any change the export shows; several changes travel in one packet. A new prompt is added when a routine repeats, not before.
3. **A copy with the room's path.** From the master on `main`, or from a tree the Auditor passed, the Session Continuity Manager writes a copy with the room's path in place of `<room>` into the same scratch folder.
4. **Import with Overwrite.** The operator imports that copy as global prompts and chooses Overwrite.
5. **Export again and compare.** The operator exports once more; the Session Continuity Manager compares that export with the copy, prompt by prompt.
   - **On a difference, stop.** Every file stays where it is: the first export is the way back, and all three are the evidence. The difference is reported to the operator.
   - **On a match,** the hash of each file goes into the Session Continuity Manager's handoff first. The copy and the second export are rebuildable from the master and are then deleted. The first export is deleted only when every prompt in it equals a version of the master in Git or was folded in at step 2; otherwise it goes to the day's custody batch before it is deleted (CONSTRAINTS C01).

**The direct route, on the operator's word.** When the operator directs it, the Session Continuity Manager writes the library's file itself, and steps 1 and 3 to 5 above are not run. It was first used on 2026-11-30, for Comeback. Its order:
1. **The way back first.** The present file is copied into the change's case, and its hash is recorded.
2. **A candidate.** It keeps every present prompt byte for byte, in the form the plugin itself writes, and each new prompt meets the field rules of section 3. The builder first proves that it reproduces the present file.
3. **The Auditor reads the candidate and the write before anything is written.** It is a change of configuration (PoT 6.1.2).
4. **The write** is a part file in the library's own folder, then a rename over the file, after a last look that the file is still the one measured. It is read back by its hash and as JSON.
5. **The operator's look.** An exclamation mark in a Codex chat shows the new prompt. Until it does, nothing is saved in the plugin's prompt screens, since a save there rewrites the whole file. If the list has not changed, it is looked at again after the editor's next start.
6. **The master follows by packet,** with this page, the Manual's table and the curriculum of `ops/bin/help`. The change is complete only when that packet has landed (PoT 7.2); until then step 7 of section 5 finds the library ahead of the master.

Nothing for this program is kept in `storage/`, which holds case payload and handoffs, not tool state (PoT 1.1.4). Neither file holds a secret value; a login is checked only for its size, time and mode.

## 5. After an update, or when something looks changed

Before any resident turn, in this order. `baseline.json` holds the expected values of each step:

1. **The plugin's version and the Codex CLI's version.** Provider Management, CLI, and the CLI's own `--version`.
2. **The shared Codex login and configuration.** The login file's size, time and mode, read by `stat` and never opened, equal `baseline.json` unless the operator logged in again; after a new login its new values replace them there. The sandbox, approval and notify entries are as section 2 holds them.
3. **The plugin's own configuration.** `aiTitleGenerationEnabled` is false; the current Codex provider is the CLI login; no stored provider exists.
4. **The shared Claude settings.** Their hooks are as section 2 holds them.
5. **Token Tracker.** Its telemetry is still off.
6. **The Behavior panel.** Its rows in section 2 hold.
7. **The Prompt Library.** The global prompts of `prompts.json` are present, each with its text as written there and the room's path in place of `<room>`; if not, they are put back as section 4 says.
8. **One resident's identity check, through the new build.** Both identity lines, caller and registry, pass.

A difference is reported to the operator and the maintenance resident with what was measured. It is not corrected by the continuity desk, which measures and records.
