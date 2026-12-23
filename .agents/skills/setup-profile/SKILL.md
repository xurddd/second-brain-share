---
name: setup-profile
description: "Create or update 99 System/Profile.md (About Me) from a voice dictation or free-form user introduction without inventing mastery or experience."
---

# setup-profile

Use this skill when the user wants to initialize or update their profile (`99 System/Profile.md`), especially when onboarding by voice dictation.

## Core Points to Cover

Organize only what the user actually shared into the three sections of `99 System/Profile.md`:

1. **Professional Context & Direction:** current role or field of study, education and prior experience, typical problems they work on, and medium-term goals.
2. **Strengths & Areas to Strengthen:** skills or domains they are comfortable with, topics they want to learn or reinforce, and an explicit calibration rule (never assume deep mastery purely from profession or steer general topics back to work by default).
3. **Learning & Working Preferences:** preferred learning style, rigor, explanation format, physical tools/voice workflow, and interests outside work.

## Procedure

1. Read the current `99 System/Profile.md`. If it already has real content, merge updates without losing valid context.
2. If the user simply says *"let's set up my profile"* without providing details yet, show a short bullet list of the points above and invite them to talk freely by voice or text in a single turn.
3. Write a concise, honest `99 System/Profile.md`:
   - Remove the starter template HTML comment.
   - **Never invent** credentials, skills, or goals the user did not state.
   - **Privacy:** if the transcript includes confidential company details, client names, or secrets, abstract them or alert the user.
4. If an important piece is missing for tutoring calibration (e.g., preferred explanation depth or target areas to learn), ask **at most 2–3 brief follow-up questions** after saving the initial version.
5. Run `python3 scripts/verify_vault.py` and share a link to `99 System/Profile.md`.
