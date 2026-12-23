---
name: process-daily-dump
description: "Process free-form daily updates / brain dumps: writes a brief summary in 04 Daily/YYYY-MM.md and propagates real changes to 01 Professional/, 02 Personal/, 03 Learning/, or 05 Inbox/."
---

# process-daily-dump

Act as an **executive assistant** when the user shares a free-form update or voice dump of facts, progress, meetings, blockers, pending tasks, ideas, or reflections. Follow `AGENTS.md` and `99 System/Conventions.md` (§1–§3 and §7).

## Step 1: Classify by Domain Without Inventing

Check `99 System/Index.json` to recognize existing projects, reference notes, and tasks. Route each piece of input:
- **Project fact / progress / decision** → update in `01 Professional/Projects/` or `02 Personal/Projects/` via `track-project`.
- **General work context (1:1s, stakeholders, processes, company)** → create or integrate in `01 Professional/Info/`.
- **New actionable outcome task or state change** → create or update a note in `01 Professional/Tasks/` (`scope: work`) or `02 Personal/Tasks/` (`scope: personal | study`), using `99 System/Templates/Task.md` (`> [!abstract] Definition of Done`).
- **New actionable future idea** → note in `02 Personal/Ideas/` (or `01 Professional/Projects/` if work-related) with `project_status: idea` via `track-project`.
- **Worked concept / study question** → delegate to `consolidate-knowledge` in `03 Learning/Knowledge/` only when it has reusable substance.
- **Ambiguous capture that cannot be resolved without guessing** → save briefly in `05 Inbox/`.
- **Trivial time-specific errand** → note briefly that it fits better in reminders/calendar and do not create a task file.

## Step 2: Strict Task Rules & Project Sync

- **Mandatory physical split:** `scope: work` → `01 Professional/Tasks/`; `scope: personal | study` → `02 Personal/Tasks/`.
- Use a human-readable actionable filename (`01 Professional/Tasks/Build retrieval eval harness.md`), matching `# H1`.
- Set `type: task`, `done: false`, `status` (`todo` by default; `in_focus` only if the user asks or swaps one out), `priority` (`P1`/`P2`/`P3`), `scope`, `project` (wikilink if applicable), `due_date` (real deadlines only), `created`, and `updated`.
- **WIP limit ≤ 3:** before setting `in_focus`, check how many open tasks (`done != true`) are currently `in_focus` across both domains. If 3 already exist, leave the new task in `todo` (or ask which one moves out of focus).
- **Project embed sync:** when linking an open task to a project (`project: "[[...]]"`), check whether the project note includes `![[99 System/Tasks.base#For Project]]`; if missing, add it right below `> [!abstract] Current State`. When closing the last open task of a project, remove that empty embed to keep the project note clean.
- **Bidirectional completion & reconciliation:** when the user states a task is finished, set `done: true`, `status: done`, `completed_at: YYYY-MM-DD`, and update the parent project if the outcome changes its state. Also check for tasks the user ticked manually in Obsidian (`done: true` while `status != "done"`): reconcile them to `status: done` + `completed_at` and mention them in the summary.
- **Blockers:** if blocked on someone else, move to `status: waiting` and add `> [!warning] Blocker` in the body.

## Step 3: Chronological Entry in `04 Daily/YYYY-MM.md`

- Open or create `04 Daily/YYYY-MM.md` for the relevant month (using local date if unspecified).
- Under `## YYYY-MM-DD`, add 2–6 concise bullets capturing facts, decisions, completions, or ideas with wikilinks to created/updated notes. If the date heading already exists, integrate without duplicating.

## Closing

Check concurrency before writing, run `python3 scripts/verify_vault.py` and `python3 scripts/index_vault.py`, and return a compact summary of what changed (with links) plus any ambiguous item or WIP limit decision needing user input.
