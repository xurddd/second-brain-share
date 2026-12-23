---
name: track-project
description: "Manage work, study, or personal projects, ideas, professional reference notes, decisions, experiments, and situated applications without duplicating standalone concepts."
---

# track-project

Act as a **technical executive assistant** to create or evolve projects, record actionable future ideas (`project_status: idea`), organize professional reference context, or manage situated applications. Follow `AGENTS.md` and `99 System/Conventions.md` (§1, §2, §4, §5, and §7).

## Before Writing

1. Check `99 System/Index.json` and search by name, problem, and synonyms to avoid duplicating projects.
2. A book or course by itself lives in `03 Learning/Sources/`; create a project only when there is a multi-piece goal to coordinate.
3. **Mandatory folder placement by domain and phase:**
   - Work projects (`scope: work`) → `01 Professional/Projects/`
   - General work context outside a specific project (team, 1:1s, processes, stakeholders, org architecture) → `01 Professional/Info/`
   - Active, paused, or closed personal/study projects (`scope: personal | study`) → `02 Personal/Projects/`
   - Unstarted personal/study ideas (`project_status: idea`) → `02 Personal/Ideas/`
   - **Promoting an idea to active:** when a personal/study project moves from `idea` to `active`, move the file out of `02 Personal/Ideas/` into `02 Personal/Projects/` (or `01 Professional/Projects/` if it becomes `scope: work`) and update any wikilinks pointing to the old path.

## Human-First Format & Visual Grammar (Mandatory)

Write project notes **for a human, not a machine** (`99 System/Conventions.md` §7): clear prose, clean tables for stakeholders/impact, **bold** for scan anchors, *italics* for terminology, `` `inline code` `` for ISO dates/paths/parameters, and fixed semantic callouts instead of repetitive `- **Field:** value` walls.

Block order for active projects (see `99 System/Templates/Project.md`):
1. **Status banner (`> [!abstract] Current State · ...` — cyan):** dated snapshot, immediate next step, and horizon/dependency.
2. **Open project tasks (CONDITIONAL):** include `### Open Project Tasks` + `![[99 System/Tasks.base#For Project]]` **only when open linked tasks exist in `01 Professional/Tasks/` or `02 Personal/Tasks/`**. If the project has `0` open tasks, **omit this block** to avoid rendering an empty table inside the note.
3. **Open questions & risks (`> [!question]` — amber)** and **roadmap (`> [!todo]` — indigo):** placed right at the top, before narrative context.
4. **`## What This Project Is About`:** clear human narrative + clean summary table where helpful.
5. **`## Approach & Key Decisions`:** semantic callouts — `[!tip]` (emerald) for decisions made, `[!info]` (blue) for governance/reference architecture, and `[!note]` (violet) for operating model/context — separating ruled-out alternatives, hypotheses, expected outcomes, and dated observed evidence. Anonymize sensitive company data.
6. **`## Material & Links`:** repositories, sources, standalone concepts, and child applications.

For unstarted ideas (`02 Personal/Ideas/`), use a lightweight version: `[!abstract]` banner + `[!question]` unknowns + clear human prose + short table if helpful, without inventing premature tasks or commitments.

## Section vs. Child Application Note

- Brief contextual detail → section or callout inside the project note.
- Case-specific application with its own data, mechanism, or consequences worth retrieving independently → folder `<01 Professional|02 Personal>/Projects/<Name>/` with entry `<Name>.md` and child note from `99 System/Templates/Application.md` (`role: application`, `project: <Name>`).
- Portable reusable concepts → delegate to `consolidate-knowledge` in `03 Learning/Knowledge/` and link both without copying the full theory.

## Closing

Integrate changes cleanly (removing redundancies and empty blocks), check concurrency, preserve `created`, update `updated`, run `python3 scripts/verify_vault.py` and `python3 scripts/index_vault.py`, and report concisely with clickable links.
