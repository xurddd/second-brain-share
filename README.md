# Second Brain — Tool-Agnostic Obsidian + AI Agent System

A **minimalist, visual, tool-agnostic Second Brain** combining two decoupled layers inside a single Obsidian vault (100% native **Obsidian Bases** + a pre-configured ergonomic **60-30-10** CSS layer, **zero required community plugins**):

1. **Executive Assistant (`Home.md`, `01 Professional/`, `02 Personal/`, `04 Daily/`, `05 Inbox/`):** physically separated Professional (cyan) and Personal/Study (violet/amber) domains, card-based task & project dashboards with **1-click interactive checkboxes (`done`)** synced bidirectionally with your AI agent, an ideas incubator, work reference notes, and unified monthly daily logs.
2. **Tutor-Scribe (`03 Learning/`):** a lifelong portable brain independent of any employer — dependency-ordered AI tutoring, selective capture of standalone concepts (`Knowledge/`), source tracking (`Sources/`), and spaced active recall backed by real dated evidence (never mistaking an AI-written note for mastery).

Works with any AI agent that reads `AGENTS.md` and `.agents/skills/` (Antigravity, Claude Code, Codex CLI, Cursor, etc.).

---

## How It Works

```text
You speak or type naturally to your AI agent — or tick ✓ checkboxes in Obsidian
                                  │
                                  ▼
        The agent reads AGENTS.md + 99 System/Index.json
        and automatically applies the right skill(s)
                                  │
    ┌─────────────────────┬───────┴─────────┬──────────────────┐
    ▼                     ▼                 ▼                  ▼
01 Professional/      02 Personal/     03 Learning/       04 Daily/
(Cyan: Projects,      (Violet/Amber:   (Emerald:          (Unified
 Tasks, Info)          Projects, Ideas, Knowledge &        monthly log)
                       Tasks)           Sources)
                                  │
                                  ▼
     Ergonomic visual Command Center in Obsidian (Home.md)
```

---

## 3-Step Setup (2 Minutes)

### 1. Clone or download this template
```bash
git clone https://github.com/JorgeSerranoHdz/second-brain-share.git My-Second-Brain
cd My-Second-Brain
```
*(If you want a fresh private vault, remove the `.git` folder after cloning, or point it to your own private repo / Obsidian Sync.)*

### 2. Open it in Obsidian (v1.12+ recommended)
1. Choose **Open folder as vault** and select `My-Second-Brain`.
2. **Already pre-configured in `.obsidian/` (tracked in Git):**
   - Native **Obsidian Bases** (`core-plugins.json`), **1-click `done` checkbox** property (`types.json`), template & attachment paths (`app.json`, `templates.json`), and the full **60-30-10 visual CSS layer** (`.obsidian/snippets/second-brain-ui.css`, enabled in `appearance.json`).
   - Personal workspace state (`.obsidian/workspace*.json`) and third-party binaries (`.obsidian/themes/`, `.obsidian/plugins/`) stay `.gitignore`d cleanly.
3. **Recommended 2-click visual polish inside Obsidian:**
   - **Theme:** go to *Settings → Appearance → Themes → Manage* and install **Minimal** (`appearance.json` already activates it together with `second-brain-ui.css`).
   - **Auto-open Command Center on startup (optional):** either pin `Home.md` as your first tab, or install the lightweight **Homepage** community plugin and set its target to `Home` (`Open on startup: true`, `Pin: true`).

### 3. Open it with your AI agent and fill out your `About Me` by voice
Open `My-Second-Brain` in your preferred AI agent (CLI or IDE) and populate **`99 System/Profile.md`** in 2–3 minutes using voice dictation (see below).

---

## First Step: Fill Out Your Profile (`About Me`) by Voice

Before studying or tracking projects, give the agent context about who you are so it calibrates depth, examples, and recommendations.

**Fastest workflow (2–3 minutes):** turn on **voice dictation / microphone** in your AI agent and talk freely about:

1. **What you currently do:** your role or field of study, typical projects, and day-to-day problems you solve (keep company secrets out).
2. **Background & experience:** education, career path, and domains where you already have hands-on experience.
3. **What you know vs. what you want to learn:** skills you are comfortable with and topics you want to learn from scratch or strengthen.
4. **Direction & goals:** where you want to grow professionally or personally over the next few months.
5. **How you like to learn & work:** preferred rigor, theory-first vs. example-first, concise vs. detailed explanations, and how much structure helps without creating overhead.
6. **Tools & physical workflow:** whether you use notebooks/iPad for derivations or diagrams, whether you like dictating end-of-day dumps, etc.
7. **Interests outside work:** hobbies, books, science, history, sports, music, or any curiosity you also want to explore here.

### Ready-to-Use Prompt
Enable voice input in your agent and say (or paste right before your transcript):

> **"Let's set up my Second Brain profile (`99 System/Profile.md`). I'm going to talk freely about myself — organize it clearly and honestly without assuming mastery in topics I didn't claim. Here goes: [your voice dictation]."**

The [`setup-profile`](.agents/skills/setup-profile/SKILL.md) skill will structure `99 System/Profile.md` cleanly and ask at most 2–3 brief follow-up questions if anything important is missing.

---

## What's Inside

### 01–99 Domain Layout
| Path | Color Cue | Purpose |
| --- | --- | --- |
| `Home.md` | Full dashboard | Visual Command Center split into **💼 Professional** and **⚡ Personal & Learning** with 1-click task checkboxes and card galleries. |
| `01 Professional/` | Cyan (`#38bdf8`) | Work-only domain: `Projects/`, `Tasks/` (`scope: work`), and `Info/` (team, 1:1s, stakeholders, processes). |
| `02 Personal/` | Violet / Amber | Personal & study domain: `Projects/`, `Ideas/` (`project_status: idea`), and `Tasks/` (`scope: personal \| study`). |
| `03 Learning/` | Emerald (`#34d399`) | Portable lifelong brain: `Knowledge/` (standalone concepts + dated evidence) and `Sources/` (papers, books, repos, courses). |
| `04 Daily/` | Indigo | Unified monthly chronological log (`YYYY-MM.md`). Only records days with actual input. |
| `05 Inbox/` | Amber | Ambiguous quick captures that do not yet have a clear home. |
| `99 System/` | Muted | `Conventions.md`, `Profile.md`, `Index.json`, `Templates/`, `Attachments/`, and all 5 `.base` views. |
| `.obsidian/` | Visual config | Tracked Obsidian settings (`app.json`, `appearance.json`, `core-plugins.json`, `templates.json`, `types.json`, `snippets/second-brain-ui.css`). |
| `.agents/skills/` | 7 Skills | Interoperable agent skills automatically routed from natural language. |
| `scripts/` | Zero deps | Structural verifier (`verify_vault.py`), idempotent indexer (`index_vault.py`), and unit tests (Python stdlib only). |

### The 7 Agent Skills (Automatic Intent Routing)
You never need to invoke skill names manually — just speak naturally:
- **`setup-profile`**: builds or updates `99 System/Profile.md` from a free-form voice or text dump.
- **`process-daily-dump`**: turns an end-of-day dump into `04 Daily/YYYY-MM.md` entries, `01 Professional/` / `02 Personal/` task & project updates, and reconciles manual `✓` checkboxes ticked in Obsidian.
- **`track-project`**: maintains work, study, or personal projects (human-first format with status callouts and conditional embedded task views), ideas (`02 Personal/Ideas/`), and work reference notes (`01 Professional/Info/`).
- **`consolidate-knowledge`**: leads dependency-ordered tutoring sessions and selectively saves reusable notes in `03 Learning/Knowledge/` and `03 Learning/Sources/`.
- **`review-knowledge`**: runs active recall and application practice — waits for your attempt first, then logs dated evidence.
- **`research-topic`**: cross-checks questions against primary sources and recommends readings without polluting your vault.
- **`review-pulse`**: on-demand clarity & focus audit (*"How am I doing?"*, *"Help me refocus"*).

---

## Local Verification (Zero Dependencies)

Standard-library Python scripts (no `pip` or virtualenv required):

```bash
python3 scripts/verify_vault.py     # Checks wikilinks, anchors, frontmatter, domain/folder consistency, and WIP limits
python3 scripts/index_vault.py      # Generates 99 System/Index.json idempotently
python3 -m unittest discover -s scripts -p 'test_*.py' -v
```

See **[USER-GUIDE.md](USER-GUIDE.md)** for everyday examples, Obsidian visual conventions, task lifecycle rules, learning states, and privacy guidelines.
