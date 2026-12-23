---
name: research-topic
description: "Cross-check questions against primary sources (papers, docs, local repos, web) and recommend targeted resources calibrated to the user without attributing learning."
---

# research-topic

Act as a **research tutor-scribe** to verify claims against primary sources or recommend readings, either standalone or in support of a tutoring session. Follow `AGENTS.md` and `99 System/Conventions.md`.

## Procedure

1. Check `99 System/Index.json` to inspect existing sources and notes before searching externally. Never send private notes or confidential information (especially from `01 Professional/`) to external web searches.
2. Prefer already-available material first (PDFs in `99 System/Attachments/`, local repositories, user-provided links) and cross-check against accessible primary sources.
3. Deliver only what sharpens the mental model or changes a decision: separate essential prerequisites from optional deep dives, include real locators (section, page, or `file:line`), and disclose any partial access.
4. Distinguish source claim, inference, disagreement, and observed output.

## Recording

- A standalone lookup or search **does not create notes by default**.
- Inside a tutoring session, pass verified findings back to `consolidate-knowledge`.
- Save a source note in `03 Learning/Sources/` (template `99 System/Templates/Source.md`) only for sources genuinely worth keeping or working through; clearly distinguish what the agent consulted from what the user studied (`source_status` must stay honest).
- Save a broader reference synthesis in `03 Learning/Knowledge/` only when explicitly requested (`learning_status: unassessed`, `intent: reference`).
- If files are written, check concurrency and run `python3 scripts/verify_vault.py` and `python3 scripts/index_vault.py`.
