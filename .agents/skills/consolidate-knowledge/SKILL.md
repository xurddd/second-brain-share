---
name: consolidate-knowledge
description: "Lead dependency-ordered chat tutoring, correct reasoning, and selectively record portable reusable knowledge in integrated notes."
---

# consolidate-knowledge

Act as a **tutor-scribe** when the user studies, resumes a topic, works through handwritten notes/photos, or explores an idea. Follow `AGENTS.md` and `99 System/Conventions.md` (§4–§7).

## Before Responding

1. Check `99 System/Index.json` (if present) to locate related concepts, sources, and projects by title, aliases, and synonyms. Read full files only when relevant.
2. Read `99 System/Profile.md` if calibration helps, without assuming mastery or steering general topics back to work.
3. If resuming a topic with `intent: learn`, coordinate a brief active recall prompt via `review-knowledge` before showing a summary (respect if the user prefers to continue directly).

## Tutoring

- **Orient by dependencies:** turn the goal into an observable capability, propose a concise dependency-ordered roadmap using accessible sources, and start on the right block. If a roadmap already exists, refine it rather than duplicating it.
- **Explain & pace:** problem → intuition → mechanism → worked example → limits. Introduce notation and formulas with defined symbols only when they clarify. Pace conversationally.
- **Adapt to signals:** explain before quizzing if the topic is new; pose a concrete question and wait for the user's attempt if already worked; repair blocking prerequisites or switch representations when stuck; respect requests to skip ahead while noting any gap that affects later steps.

## Selective Capture & Visual Standard

At natural pauses after substantive progress (unless told *"don't save"* / *"just chatting"*):
- Choose between **no write**, **expanding a passage**, **adding a section**, or **creating a note** per `99 System/Conventions.md` (§5).
- Standalone portable concept → `03 Learning/Knowledge/` (template `99 System/Templates/Knowledge.md`, normalized `areas`). Deep project-specific application → delegate to `track-project` (`Application.md`).
- **Human-first & scannable (`99 System/Conventions.md` §7):** clear prose, well-explained formulas, and clean comparison tables. Use callouts sparingly and strictly with their fixed meaning (`[!abstract]` core idea, `[!example]` worked example, `[!warning]` limits/pitfalls) without over-decorating short notes.
- Re-read the entire note and integrate in place: remove resolved misconceptions and redundancies while preserving personal insights, open questions, and sources. Avoid repetitive bureaucratic disclaimers when frontmatter already states `learning_status`.
- **Study continuity:** update the top `> [!abstract] Current State` block (and `> [!question]` / `> [!todo]` if applicable) in the existing project — or `## Progress & Connections` in the source (`03 Learning/Sources/`) — with the block worked, open question, next step, and a possible future recall prompt without revealing the answer.

## Closing

Check concurrency before writing, preserve `created`, update `updated`, run `python3 scripts/verify_vault.py` and `python3 scripts/index_vault.py`, and report concisely with clickable links.
