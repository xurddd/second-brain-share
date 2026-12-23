# Conventions

## 1. Folder Architecture (01–99)

| Folder / File | Role |
| --- | --- |
| `Home.md` | Command center and Obsidian entry point, physically split into **💼 Professional** (cyan cards) and **⚡ Personal & Learning** (violet cards, amber ideas, and `To Practice` table). |
| `01 Professional/` | Everything work-related (`scope: work`): `Projects/`, `Tasks/` (one lightweight note per outcome task, `done: true/false`), and `Info/` (team, 1:1s, stakeholders, processes, and general company context outside a specific project). |
| `02 Personal/` | Everything personal and study-related (`scope: personal \| study`): `Projects/` (active/paused/closed), `Ideas/` (not yet started, `project_status: idea`), and `Tasks/`. When promoting an idea to `active`, move it from `02 Personal/Ideas/` to `02 Personal/Projects/` and update links. |
| `03 Learning/` | Lifelong portable brain (independent of any job): `Knowledge/` (reusable concepts, `type: knowledge`) and `Sources/` (papers, books, courses, repos, `type: source`). |
| `04 Daily/` | One file per month (`YYYY-MM.md`, headings `## YYYY-MM-DD`). Unified work + personal chronological summary without duplicating content. |
| `05 Inbox/` | Ambiguous captures whose destination is not yet clear (not a mandatory daily queue). |
| `99 System/` | `Conventions.md`, `Profile.md`, `Index.json`, `Templates/`, `Attachments/` (PDFs and selective photos `YYYY-MM-DD-topic.jpg`), and `.base` views. |

Use a project subfolder `<Name>/<Name>.md` inside `Projects/` only when child application notes (`role: application`) exist.

**Naming & links:** use clean, human-readable filenames with spaces and none of `/ : # ^ | [ ]` (e.g., `Gradient Descent.md`), matching the `# H1` title. Before creating a note, check `99 System/Index.json` for synonyms and alternative spellings. Use optional `aliases`. Link only to existing targets; use root-relative paths when ambiguous.

## 2. Minimal, Normalized YAML Schema

| Property | Applies To | Values / Format |
| --- | --- | --- |
| `type` | All typed notes | `task`, `project`, `knowledge`, `source` (optional/freeform in `01 Professional/Info/`) |
| `created`, `updated` | All typed notes | Local ISO date `YYYY-MM-DD`; preserve `created` |
| `areas` | Knowledge, Source, Project | Consistent human-readable YAML list without arbitrary hyphens (e.g., `[Mathematics, Machine Learning, History]`) |
| `learning_status` | Knowledge | `unassessed`, `in_progress`, `self_reported`, `demonstrated` |
| `intent` | Knowledge | `reference` or `learn` (practice intent; independent of assessment) |
| `last_evidence` | Knowledge (optional) | `YYYY-MM-DD` of last observed practice/application; sorts `To Practice` |
| `source_status` | Source | `pending`, `in_progress`, `paused`, `consulted`, `completed` |
| `project_status` | Project | `idea`, `active`, `paused`, `closed` |
| `scope` | Project, Task | `work` (in `01 Professional/`), `personal` or `study` (in `02 Personal/`) |
| `role`, `project` | Child application note only | `role: application`, `project: <Parent Project Name>` |
| `done` | Task | Boolean `false` / `true` (`checkbox` property in Obsidian Bases for 1-click completion) |
| `status` | Task | `in_focus`, `todo`, `waiting`, `done`, `dropped` |
| `priority` | Task | `P1` (high), `P2` (medium), `P3` (low) |
| `project` | Task (optional) | Wikilink to parent project, e.g. `"[[01 Professional/Projects/My Project|My Project]]"` |
| `due_date`, `completed_at` | Task (optional) | ISO date `YYYY-MM-DD` (real deadlines only; set `completed_at` on close) |

When creating notes from `99 System/Templates/`, always resolve `{{date:YYYY-MM-DD}}` and `{{title}}`, and remove template comments and empty sections.

## 3. Task Lifecycle & Daily Log (Executive Assistant)

- **What belongs in `Tasks/`:** only actionable **outcome tasks** with real substance (not 2-minute errands, time-based alarms, or speculative future phases). Always file by domain: `01 Professional/Tasks/` (`scope: work`) or `02 Personal/Tasks/` (`scope: personal | study`).
- **Focus WIP limit (≤ 3):** at most **3 open tasks** across both domains may be `status: in_focus` at once. If a fourth is requested, agree on which one moves back to `todo`.
- **External blockers:** when waiting on someone else, move to `waiting` and highlight the blocker with `> [!warning] Blocker`.
- **Bidirectional completion (manual or AI):** in Obsidian, clicking the `✓` checkbox (`done: true`) removes the task from active views immediately and moves it to `Completed`. Whenever the agent runs (`process-daily-dump`, `review-pulse`, or task edits) and sees `done: true` with `status != "done"`, it reconciles `done: true`, `status: done`, `completed_at: YYYY-MM-DD`, and propagates material outcomes to `04 Daily/YYYY-MM.md` and the linked project.
- **Project task embed sync:** when linking an open task to a project (`project: "[[...]]"`), ensure the project includes `### Open Project Tasks` + `![[99 System/Tasks.base#For Project]]` right under `[!abstract]`. When a project has **0 open tasks**, omit or remove that embed so the note never renders an empty table.
- **Monthly log (`04 Daily/YYYY-MM.md`):** concise bullet entries under `## YYYY-MM-DD` capturing facts, decisions, completions, or new ideas with links to affected notes. Never transcribe full chats.

## 4. General Concepts vs. Situated Applications

- A `03 Learning/Knowledge/` note must match the scope of its title and remain understandable without the originating chat or project. A well-introduced contextual example is welcome.
- A situated application preserves case-specific data, decisions, or consequences: keep it as a section inside the project note, or split it into a child note (`role: application`) only when it answers a standalone retrievable question. Link general theory rather than duplicating it; never auto-create two notes per concept.
- A book or course by itself lives in `03 Learning/Sources/`; create a project only when there is an explicit multi-piece goal to coordinate.

## 5. When to Save & How to Integrate

| Situation | Action |
| --- | --- |
| Transient clarification, repetition, or passing mention | Answer directly; do not write a file. |
| Refinement or nuance for an existing note | Integrate into the relevant passage; add a section only if it needs its own development. |
| Worked concept worth retrieving independently | Create a standalone note in `03 Learning/Knowledge/`. |
| General work context (1:1s, team, processes, company) | Save or update in `01 Professional/Info/` without inventing artificial projects. |
| Deep case-specific application inside a project | Create a child note (`Application.md`) in the project folder and link it. |
| New actionable future idea | Create a note in `02 Personal/Ideas/` (or `01 Professional/Projects/` if work-related) with `project_status: idea` and `scope`. |
| Valuable but ambiguous capture | Save briefly in `05 Inbox/` without inventing context. |
| Study or project progress / continuity | Update the top `> [!abstract] Current State` block (and `> [!question]` / `> [!todo]` if applicable) in projects, or `## Progress & Connections` in sources. |

**Integrated notes:** re-read the entire note before editing; reorder, condense, and remove resolved misconceptions or redundancies instead of appending session diaries. Preserve personal ideas, open questions, sources, and real learning evidence. Use concise inline attribution rather than repetitive bureaucratic disclaimers when frontmatter already states `learning_status`.

## 6. Tutoring Rhythm, Evidence & Practice (Tutor-Scribe)

- **Orient & pace:** turn the goal into an observable capability, propose a short dependency-ordered roadmap from accessible sources, and start on the right block without forcing the user to design the syllabus. Pace conversationally: problem → intuition → mechanism → worked example → limits.
- **Adapt to observed signals:**
  - *New topic with no foundation:* explain or walk through an example before asking a question.
  - *Already worked idea:* ask a concrete question and wait for the user's attempt before revealing the answer.
  - *Sound reasoning with a minor slip:* correct the slip and move forward.
  - *Correct answer without justification or with heavy hints:* probe the *why* or a nearby variant; do not assume transfer.
  - *Blocking confusion:* repair the minimum prerequisite or switch representation instead of piling on difficulty.
  - *User wants to skip or reduce depth:* respect it, marking the gap only if it affects upcoming blocks.
- **Spaced active recall:** when resuming an `intent: learn` topic, prioritize by relevance, prior difficulty, and oldest `last_evidence`. Offer a brief recall prompt before showing a summary; respect if the user prefers to continue directly.
- **Real evidence:** `self_reported` reflects what the user says they understand. `demonstrated` requires `## Learning Evidence` with date, prompt, observed answer, hints used, criteria, and limits; update `last_evidence` in frontmatter. `intent: learn` expresses practice intent and does **not** change when passing an exercise or reaching `demonstrated`.
- **Handwritten notes & photos:** store selective photos in `99 System/Attachments/YYYY-MM-DD-topic.jpg`. Never guess illegible symbols or transcribe whole notebooks.

## 7. Visual Standard, Human Writing & Semantic Color Grammar

The vault uses **Minimal** + `.obsidian/snippets/second-brain-ui.css` with a **60-30-10** ergonomic color architecture (low-glare neutral slate surfaces, calibrated typography, and color reserved strictly for semantic meaning).

- **Domain color coding (cards & file explorer sidebar):**
  - **Cyan-Blue (`#38bdf8`):** `01 Professional/` (work tasks and projects).
  - **Violet (`#c084fc`):** `02 Personal/` (personal and study tasks/projects).
  - **Amber (`#f59e0b`):** `02 Personal/Ideas/` (unstarted ideas).
  - **Emerald (`#34d399`):** `03 Learning/` and completed checkboxes (`✓`).
- **Human-first prose:** prefer clear paragraphs and clean tables over repetitive `- **Field:** value` walls. Use **bold** sparingly for quick-scan anchors (warm gold), *italics* for terminology/emphasis (soft lavender), and `` `inline code` `` for ISO dates, paths, commands, parameters, and properties (mint pill).
- **Fixed semantic callout grammar:**

| Callout | Color in Obsidian | Exclusive Meaning in Second Brain |
| --- | --- | --- |
| `[!abstract]` / `[!summary]` | **Cyan / Sky** | Project **Current State**, task **Definition of Done**, or concept executive summary |
| `[!question]` / `[!warning]` | **Amber / Orange** | **Open questions, risks**, blockers (`waiting`), and common pitfalls/limits |
| `[!todo]` | **Indigo** | **Roadmap** and concrete next steps |
| `[!tip]` / `[!success]` | **Emerald** | **Decisions made**, validated evidence, and completions |
| `[!info]` | **Cobalt Blue** | **Governance**, reference architecture, and structured info |
| `[!note]` / `[!example]` | **Violet** | **Operating model**, supporting context, or worked example |
| `[!danger]` / `[!bug]` | **Rose / Coral** | Critical blocker, severe risk, or non-negotiable warning |

- **Zero empty noise:** never leave empty sections, unresolved template placeholders, or embedded Base views with `0 results` inside project notes.
