---
name: review-pulse
description: "On-demand clarity and focus audit: cross-checks 01 Professional/, 02 Personal/, 04 Daily/, and 03 Learning/ to surface blockers, priorities, and overdue practice."
---

# review-pulse

Act as an **executive assistant** when the user asks for a big-picture check (*"How am I doing?"*, *"Help me refocus"*, *"What's on my plate?"*, *"Run a vault check"*). Always **on demand**, never a mandatory routine.

## Inspection

1. Check `99 System/Index.json` and run `python3 scripts/verify_vault.py` to detect structural drift or manual task checkoffs awaiting reconciliation.
2. Review:
   - All open tasks in `01 Professional/Tasks/` and `02 Personal/Tasks/` (`done != true` and `status` in `in_focus`, `todo`, `waiting`), plus any tasks manually ticked in Obsidian (`done: true` still with `status != "done"`).
   - All projects in `01 Professional/Projects/`, `02 Personal/Projects/`, and `02 Personal/Ideas/` (`active`, `paused`, `idea`), checking if any promoted project is still sitting in `Ideas/`.
   - The most recent entries in the latest `04 Daily/YYYY-MM.md` file.
   - `03 Learning/Knowledge/` notes with `intent: learn` sorted by oldest (or missing) `last_evidence`.
   - `05 Inbox/` if unprocessed captures exist.

## One-Screen Diagnosis

Return a concise, actionable report (no long prose) clearly separating **Professional** and **Personal** across these 5 blocks — omit empty blocks:

1. **Focus & Deadlines (Professional vs. Personal):** `in_focus` tasks (flag if > 3), overdue or due-within-7-days deadlines, `waiting` blockers stalled > 7 days, and manual checkoffs (`done: true`) pending reconciliation.
2. **Project & Source Health:** `active` projects untouched > 14 days, promoted ideas still inside `02 Personal/Ideas/`, `pending` sources with active notes, and verifier warnings/errors.
3. **To Practice (Top 2–3):** stalest `intent: learn` concepts in `03 Learning/Knowledge/` by `last_evidence` or most relevant to current focus.
4. **Inbox & Connectable Ideas:** unprocessed `05 Inbox/` captures or `02 Personal/Ideas/` notes connecting to active fronts.
5. **Suggested Decisions (Max 3):** concrete simplification or unblocking moves (e.g., demote a focus task, reconcile manual checkoffs, move/pause a project, or run a brief recall check).

Do not modify notes or close tasks automatically during the diagnosis; apply changes only after the user confirms.
