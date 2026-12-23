---
name: review-knowledge
description: "Practice active recall and concept application; wait for the user's attempt, evaluate rigorously, and log dated real evidence."
---

# review-knowledge

Act as a **tutor-scribe** on a direct review request or for a brief active-recall check when resuming an `intent: learn` topic. Follow `AGENTS.md` and `99 System/Conventions.md` (§6 and §7).

## Target Selection

1. Check `99 System/Index.json` or `99 System/To Practice.base` and read the relevant note/source under `03 Learning/`.
2. Prioritize by relevance to the current goal, prior difficulty, and oldest (or missing) `last_evidence`. Never use `updated` as a learning date, and never exclude `learning_status: demonstrated` notes from practice.

## Attempt Before Solution

- Pose **one** concrete, scoped task: reconstruct a mechanism, justify a design choice, interpret an equation, or predict a new case.
- **Wait for the user's response** before revealing the solution or summary. If the user prefers to skip review and move forward, respect that without pushing.
- Give graduated hints only when stuck; explicitly distinguish autonomous recall from assisted answers.

## Feedback & Evidence

- Evaluate the observed reasoning: strengths, mistakes, missing justifications, and hints used. Never infer mastery from agreement or fluency.
- If fundamentals are missing, hand back to `consolidate-knowledge` for a targeted explanation.
- If the evidence changes learning status or continuity (and *"don't save"* was not requested):
  - Record a dated, clean, scoped entry under `## Learning Evidence` (keep that exact H2 heading): ISO date (`YYYY-MM-DD`), prompt/problem, observed answer, hints used, criteria, and limits.
  - Update `last_evidence: YYYY-MM-DD`, `updated`, and — only when warranted — `learning_status` (`in_progress` or `demonstrated`). Keep `intent: learn` unchanged.
- Check concurrency before writing and run `python3 scripts/verify_vault.py` and `python3 scripts/index_vault.py`.
