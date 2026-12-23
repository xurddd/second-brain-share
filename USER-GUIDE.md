# User Guide — Second Brain

A unified, minimalist, visual, and tool-agnostic system to **think, study, execute projects, and retain reusable knowledge**. You reason, decide, dictate, or tick checkboxes in Obsidian; any AI agent compatible with `AGENTS.md` and `.agents/skills/` handles organizing, syncing, human-first formatting, and verifying the vault.

Quick access: [[Home]] · [[99 System/Tasks.base#Board|Tasks Board]] · [[99 System/Projects.base#All|All Projects]] · [[99 System/To Practice.base|To Practice]] · [[99 System/Knowledge.base|Knowledge]] · [[99 System/Sources.base|Sources]] · [[99 System/Profile|My Profile]].

---

## 1. First Launch: Fill Out Your About Me (`99 System/Profile.md`) by Voice

Before using the vault daily, give the agent context about yourself so it calibrates depth, examples, and pacing accurately.

**Easiest method (2–3 minutes):** open your AI agent in this vault folder, **turn on your microphone / voice dictation**, and talk naturally about these points:

1. **What you currently work on or study:** your role, the kind of projects you handle, and typical day-to-day problems (omit confidential company details).
2. **Education & background:** degrees, career trajectory, and foundations you already have.
3. **What you already know well:** tools, subjects, or skills you feel comfortable with.
4. **What you want to learn or strengthen:** specific gaps, technical fundamentals, or any subject you want to study.
5. **Your medium-term goals:** where you want to take your career, studies, or personal projects.
6. **How you like to learn and work:** theory-first vs. practical examples, preferred rigor, direct vs. step-by-step explanations.
7. **Your workflow & physical tools:** whether you use notebooks for math/sketches, end-of-day voice dumps, etc.
8. **Interests outside work:** hobbies, science, history, books, sports, music, or any curiosity you want to explore here.

### Ready-to-Use Prompt
Paste or say this right before your voice dictation:

> *"Let's fill out my profile (`99 System/Profile.md`). I'm going to talk freely about myself; organize it clearly and concisely without assuming mastery in topics I didn't claim. Here goes: [your voice dictation]."*

The agent will trigger the `setup-profile` skill, update [[99 System/Profile|99 System/Profile.md]], and only ask 2–3 brief follow-ups if something helpful is missing. You can update it anytime as your goals evolve.

---

## 2. Quick System Map (01–99 Architecture)

| Location | Purpose |
| --- | --- |
| [[Home]] | **Visual Command Center:** split physically into **💼 Professional** (cyan cards) and **⚡ Personal & Learning** (violet cards, amber ideas, and `To Practice` table). |
| `01 Professional/` | Everything work-related (`scope: work`): `Projects/`, `Tasks/` (1-click `✓` checkbox + priority/timeline), and `Info/` (team, 1:1s, stakeholders, processes). |
| `02 Personal/` | Personal & study domain (`scope: personal \| study`): `Projects/`, `Ideas/` (not yet started, `project_status: idea`), and `Tasks/`. |
| `03 Learning/` | Lifelong portable brain: `Knowledge/` (standalone concepts split by `intent` and real evidence) and `Sources/` (papers, books, courses, repos). |
| `04 Daily/` | Unified monthly chronological log (`YYYY-MM.md`). Only records days with real input. |
| `05 Inbox/` | Quick ambiguous captures that do not yet fit elsewhere. |
| `99 System/` | `Conventions.md`, `Profile.md`, `Index.json`, `Templates/`, `Attachments/` (`YYYY-MM-DD-topic.jpg`), and all 5 `.base` views. |

**Healthy boundary:** put real **outcome tasks** tied to work, studies, or projects here. Time-specific reminders and errands (*"call dentist at 5 PM"*) belong in your reminders or calendar app.

---

## 3. Everyday Workflows (Natural Language)

No slash commands, templates, or skill names to memorize. Open your agent in the vault folder and talk or type naturally:

### A. Daily Dump / End-of-Day Update (`process-daily-dump`)
> *"Today we finalized the API design for Project X, and we're waiting on the platform team to approve permissions. I need to prepare load tests before Friday (high priority). Also had an idea to build a personal finance visualizer. Update everything."*

What happens: logs a brief summary in `04 Daily/YYYY-MM.md`, updates Project X in `01 Professional/Projects/`, creates the task in `01 Professional/Tasks/` (with `due_date`, `priority: P1`, and `done: false`), ensures the project embeds its live task table, captures the idea in `02 Personal/Ideas/` with `project_status: idea`, and reconciles any `✓` checkboxes you ticked manually in Obsidian.

### B. Guided Tutoring (`consolidate-knowledge`)
> *"I want to understand how gradient descent works using this chapter and my notes; teach me block by block at a practical level."*

What happens: reads saved context, proposes a short dependency-ordered roadmap, teaches conversationally, corrects misconceptions, and selectively saves durable notes in `03 Learning/Knowledge/` and `03 Learning/Sources/`.

### C. Active Recall & Practice (`review-knowledge`)
> *"Quiz me on one of the concepts from my To Practice list."*

What happens: checks [[99 System/To Practice.base|To Practice]] (sorted by oldest `last_evidence`), asks a concrete question without revealing the answer, evaluates your attempt, and logs dated evidence.

### D. Research Without Hoarding (`research-topic`)
> *"Compare PostgreSQL vs. DuckDB for local analytics using primary sources and tell me what to benchmark first. Don't save notes yet."*

What happens: cross-checks accessible sources and explains trade-offs and limits without cluttering the vault with unstudied notes.

### E. Projects, Decisions & Ideas (`track-project`)
> *"Log that in Project X we ruled out Option A due to maintenance overhead and chose Option B; if p95 latency stays above 200 ms after two weeks, we'll revisit."*

What happens: updates the project note in human-first format (status callout at the top, open questions, narrative context, and decision cards separating hypotheses, rejected options, and verification criteria).

### F. Regaining Clarity (`review-pulse`)
> *"How am I doing overall? Help me refocus."*

What happens: scans `01 Professional/`, `02 Personal/`, recent `04 Daily/`, and `03 Learning/` to surface WIP overload, stale blockers, manual task checkoffs awaiting sync, stalled projects, and 2–3 clear focus decisions.

### When NOT to Save
Say **"just chatting"** or **"don't save this session"** and the agent will not modify any files.

---

## 4. Visual UX & Editing in Obsidian

1. **Pre-wired Obsidian UI (`.obsidian/`):**
   - The `.obsidian/snippets/second-brain-ui.css` stylesheet is already enabled in `.obsidian/appearance.json` with a **60-30-10** ergonomic palette, domain color coding (cyan for Professional, violet for Personal, amber for Ideas, emerald for Learning), generous reading width (`66rem` notes / `78rem` dashboard), and quiet hover-only Base toolbars.
   - Install the **Minimal** theme in *Settings → Appearance → Themes* for the exact intended look (and optionally the **Homepage** community plugin pointed at `Home` to auto-open your Command Center on startup).
2. **Bidirectional 1-click tasks ([[Home]] and [[99 System/Tasks.base|Tasks]]):**
   - Click the `✓` checkbox (`done`) on any card or table row to complete a task immediately — it vanishes from active views, frees up your WIP slot, and moves to `Completed`.
   - Next time you talk to your agent, it automatically reconciles `status: done` + `completed_at` and logs significant completions to `04 Daily/` and the linked project.
   - Click any table cell directly to update `status`, `priority` (`P1`/`P2`/`P3`), or pick `due_date` from Obsidian's native calendar picker.
3. **Human-first projects ([[99 System/Projects.base|Projects]]):**
   - Switch between `Active`, `Professional`, `Personal`, `Ideas`, and `All`.
   - Every active project opens with a cyan `[!abstract]` Current State banner, conditional live tasks (`![[99 System/Tasks.base#For Project]]`, only when open tasks exist), amber `[!question]` risks, and indigo `[!todo]` roadmap — before narrative context and emerald `[!tip]` decision cards.
4. **Quick jump:** press `Cmd+O` (or `Ctrl+O`) to open any note by title or alias.

---

## 5. Handwritten Notes & Learning States

- **Photos / notebooks:** attach a photo in `99 System/Attachments/` only when it captures a derivation, diagram, or revealing mistake (*"Check this notebook photo and point out the first unjustified step without solving the whole thing"*).
- **Learning states (`learning_status`):**
  - `unassessed`: explained or saved for reference, not yet tested.
  - `self_reported`: you state you understand it, without an observed check.
  - `in_progress`: actively working through the concept and its edge cases.
  - `demonstrated`: dated, scoped evidence exists under `## Learning Evidence` (never implies permanent universal mastery).
- **`intent: learn` vs. `intent: reference`:** expresses whether you want to keep practicing the topic. Passing an exercise updates `last_evidence`, but keeps the concept in `To Practice` until you switch `intent` to `reference`.

---

## 6. Maintenance, Verification & Privacy

- **Local verification & index (zero dependencies):** after any batch of edits, the agent runs:
  ```bash
  python3 scripts/verify_vault.py
  python3 scripts/index_vault.py
  ```
- **Optional terminal shortcut (macOS/Linux zsh):** install the `sb` shortcut with `python3 scripts/install_access.py` to jump straight into your vault folder from any terminal.
- **Backups & sync:** Obsidian's native `File Recovery` is enabled; pair this folder with **Obsidian Sync**, iCloud/Syncthing, or a private Git repo for backups.
- **Privacy:** never store credentials, API keys, or confidential company documents without explicit authorization; anonymize client names and sensitive metrics in `01 Professional/` notes.
