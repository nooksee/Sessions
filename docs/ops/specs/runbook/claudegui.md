# The Claude panel: the prompt library continuity relies on

Registry entry: `docs/ops/registry/runbook.md` (`RUNBOOK-06`). Written 2026-11-30 by the Session Continuity Manager, on the operator's direction, after the operator showed the panel's Prompt Library and saved a first prompt in it. Status: maintained by the Session Continuity Manager; changed when the program, the operator's choices or a measurement changes.

## 1. What this page is

The Claude panel is Swttch, the operator's surface for the Claude residents: a JetBrains plugin whose folder and program file carry the name `swttch`, whose own name reads Claude Code with GUI, and whose id and settings folder carry the name `claude-code-gui`; measured at version 0.39.0 by the plugin's own record and by the path of its backend. The CC GUI page (`RUNBOOK-05`) names the same surface Swttch. It is a different program from CC GUI, the Codex residents' surface, and nothing on this page is carried over from that one.

The program's settings are host software and stay off the repository; they live in the user's `~/.claude-code-gui/` folder. This page is an adapter between that program and the room, as `RUNBOOK-05` is for CC GUI: when the program changes, this page and its working part change, and the residents do not.

**What this page covers, and what it does not.** It covers the panel's Prompt Library, the one part of the program that continuity relies on so far. The program's other settings have not been walked panel by panel and are not recorded here; nothing is claimed about them.

**Who does what:**
- The operator decides which prompts are saved.
- The Session Continuity Manager measures, keeps this page and its working part, and writes the library's store on the operator's word (section 4).
- The Auditor reads a write of the store before it runs and audits it after.

## 2. The Prompt Library, as measured

**Where the operator finds it.** A slash typed in a chat's input opens a menu; its entry Prompt Library lists the saved prompts.

**Where it is kept.** Read from the program's backend file at version 0.39.0 on 2026-11-30, not run; the file carries its source comments.
- **The store.** A prompt is one row of the table `prompt_items`, kept as one JSON line in `~/.claude-code-gui/entities/prompt/prompt_items.entity.jsonl`. The file does not exist until the first prompt is saved.
- **A row.** `id` (a whole number of 1 or more), `projectId` (a whole number, or null for a prompt shared by every project), `uuid`, `name`, `content`, `priority` (a whole number), `createdAt` and `updatedAt`. The types are checked strictly when the file is read; a line that fails is kept aside as it was and is not dropped.
- **Limits.** A name is at most 60 characters, content at most 100,000, and a `uuid` is letters, digits and hyphens, 1 to 64 characters.
- **Order.** The library lists the rows of its scope by `priority`, lowest first. The program adds a new prompt at priority 1 and pushes the others down.
- **Every read is from the file.** Nothing is cached in the backend, so a change of the file shows the next time the library is opened. Measured on 2026-11-30: after six rows were appended from outside the program, the operator's next look found the list good, with no restart of the editor in between.
- **A hand edit is foreseen.** The program's own comment says that a hand edit has to survive its next save, and a rewrite puts back every line that is not a row of the table.
- **No lock between processes.** The program orders the writes of one process only, and several backend processes run at once: three and then four were counted on 2026-11-30.
- **Numbers come from a second file.** The table's record in `~/.claude-code-gui/entities/system/table_metadatas.entity.jsonl` holds `lastId`, `rowCount` and `lineCount`. The program takes a new row's number from that record before it writes the row, without looking at the store. After every whole read of the table it puts the counts right and raises `lastId` to the highest number in the file; it never lowers it. The program rewrites that file for its other tables too, the drafts of the chats' inputs among them; on 2026-11-30 it had been rewritten 14 seconds before the write.
- **Export and import.** The library exports and imports a file whose format name is `claude-code-prompts-export-v2`: `format`, `exportTime`, `promptCount`, `prompts` (each with `id`, `name`, `content`, `createdAt`, `updatedAt`), `categories` and `links`. An import of the master through the panel is unexercised.

## 3. Working part

The page's working part sits in the room's runbook home, `ops/src/runbook/claudegui/`, in a folder that carries the page's one-word name:
- `prompts.json`: the operator's six prompts in the Prompt Library's own export format, in the library's order: Comeback, Compaction prep, Packet status, Closeout card, Wake check and Identity check. Each carries the `uuid` of its row in the store. The room is written as `<room>`. The file was built by the Session Continuity Manager in the export format; the panel did not export it, and its `exportTime` is the time the rows were made.

**The same six as the Codex plugin's.** Each prompt has the same id, name and words as in `ops/src/runbook/ccgui/prompts.json`, and the help tool's self-test holds the two masters to each other (section 5). How a prompt is worded, and why the saved Closeout card is a second text kept by hand, is in `RUNBOOK-05`, section 4, and is not repeated here. The saved Closeout card names the desk of the Session Continuity Manager as the one that runs the rotation, so in this panel it does not serve the Integrator or the Session Continuity Manager, as the Manual says.

Nothing for this program is kept in `storage/`, which holds case payload and handoffs, not tool state (PoT 1.1.4). The master holds no secret value. The panel's account and login files are never opened; they were seen by name only.

## 4. How the prompts change

`prompts.json` is the master, and the library's store is a copy of it with the room's path in place of `<room>`. A change of the prompts runs in this order. It was first used on 2026-11-30, for the six.

1. **The operator's word names the act and the store.** A write of this store also changes one line of the program's table records, so the operator is asked one line and the answer is kept word for word.
2. **The way back first.** The store is copied into the change's case, and its hash is recorded.
3. **A candidate.** It keeps every present row byte for byte. New rows are appended in the form the program itself writes, with the next numbers and the next priorities, so nothing present is rewritten. The builder first proves that it reproduces each present row.
4. **The Auditor reads the candidate and the write before anything is written** (PoT 6.1.2).
5. **The write, in the program's own order.** It refuses unless the store is still the one measured. Then the table's record takes the numbers: `lastId`, `rowCount` and `lineCount` are raised in that one line, every other line of the records file is kept byte for byte, by a part file and a rename after a last look. Then the rows are appended in one write. Then it reads back: the store equals the candidate, and for every table the record's last number is not below the highest number in its file.
6. **The operator types in no chat for the seconds of the write,** since the program rewrites the records file for its other tables. If a process of the program rewrote that file across the write, one of the two changes is lost: the read back, or a second reading some seconds later, shows it, and the program's next whole read of the prompt table raises `lastId` again.
7. **The operator's look,** before any new prompt is saved in the panel: the slash, then Prompt Library.
8. **The master follows by packet,** with this page, the Manual and the curriculum of `ops/bin/help`. The change is complete only when that packet has landed (PoT 7.2).

**Why the record is raised first.** If rows were appended and the record left behind, a prompt saved in the panel before any whole read could be given a number that a hand-written row already has, and the later row of a number replaces the earlier one when the table is read.

A change of a prompt's words, or a removal, rewrites rows that are present. That has not been done by hand; when it is first needed its steps are written here, and the panel's own edit and delete remain the operator's.

## 5. What makes a prompt stale

A saved prompt names tools and quotes their output, so it can fall behind the room. The same holds for the Codex plugin's prompts; `RUNBOOK-05` points here.

| What changes | What goes stale | What catches it |
| --- | --- | --- |
| A tool a prompt names is moved or renamed in the room | the prompt's command | the help tool's self-test: every path a prompt names exists |
| A check line of `myself.py` is renamed | the prompt's quoted line name | the self-test: every quoted line name stands in `myself.py` as the script holds it, a whole quoted name or the name before a colon |
| One master is changed and not the other | one panel's prompts | the self-test: both masters hold the same ids, names and words |
| The room moves to another path | every live prompt in both panels, at once: each names the room's path | nothing automatic. It is a step of the move: the masters hold `<room>`, so each store is written again from its master with the new path, by this page's section 4 and `RUNBOOK-05`'s direct route |
| A seat named in a prompt is retitled | the prompts that name the seat | nothing automatic: the registry's titles are not tracked. It is checked at a retitle |
| A prompt is edited in a panel | the master falls behind the live list | the Session Continuity Manager compares each live list with its master at a wake, and after an update of either program |
| The program changes its store | this page's section 2 and the write of section 4 | section 6 |

The self-test's three checks read tracked files only, so a packet that would stale a prompt fails its own gate.

## 6. After an update of the program, or when something looks changed

Before the store is written again, in this order:
1. **The program's version,** by the path of its backend. If it is not the version of section 1, section 2 is read again in the new backend file before any write.
2. **The table's layout.** The record of `prompt_items` in the table records holds `schemaVersion`; it is 1 as measured. The program refuses to write a table whose layout is newer than it knows, and so does the Session Continuity Manager.
3. **The live list against the master.** Each row's `uuid`, name and content equal the master's, with the room's path in place of `<room>`. A prompt in the library beyond the master is the operator's and is left alone; it is reported.

A difference is reported to the operator with what was measured.
