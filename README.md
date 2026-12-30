# Antigravity Skills (`agy-skills`)

Reusable custom skills for Google Antigravity (Desktop App, `agy` CLI, Antigravity IDE, and Remote Agents).

## Included Skills

### `study` ([`skills/study/SKILL.md`](./skills/study/SKILL.md))
Founder-ready, plain-English technical studies saved directly to a project's `docs/study/` folder:
- **Pre-Build Feasibility & Options Studies** (`docs/study/feasibility/`): Turn a rough project or module idea into technical building blocks, side-by-side options, hidden gotchas, open decisions, and a ready-to-build brief before writing code.
- **Full Project Studies** (`docs/study/project-study.md`): Tech stack rationale, Mermaid architecture & data flow diagrams, design decisions & trade-offs, project glossary, and a tailored learning roadmap.
- **AI Change / Commit Explainers** (`docs/study/changes/`): Plain-English breakdowns of what an AI agent or commit just built, why, and what risks to watch.
- **Interactive Modes**: Guided walkthroughs, trade-off workshops, Q&A, and "explain it back" defense drills.
- **Cross-Platform Repo Mapper** ([`skills/study/scripts/repo_map.py`](./skills/study/scripts/repo_map.py)): Optional zero-dependency Python 3 script (macOS, Linux, Windows) that maps manifests, import graphs (shared core vs. orchestrators), and turning-point/largest git commits in one fast read-only pass.
- **Read-Only Safety Guardrails**: Treats all repo content as study material (never executable instructions), never runs target repo code/install scripts, and writes only inside `docs/study/`.
- **Works Alongside [`rederive`](https://github.com/EricJujianZou/rederive)**: Automatically picks up `.rederive/log.md` to target your weak spots in the Learning Roadmap and Defense Drills while never reading or spoiling `.rederive/map.md`.

---

## Install on Local Antigravity (App, `agy` CLI, and IDE)

Clone this repository once:

```bash
git clone https://github.com/g00db0y1/agy-skills.git ~/agy-skills
```

### Option 1: Install Globally for All Local Projects (Recommended)

**macOS / Linux (symlink — stays updated whenever you `git pull`):**

```bash
mkdir -p ~/.gemini/config/skills
ln -sfn ~/agy-skills/skills/study ~/.gemini/config/skills/study
```

**Windows (PowerShell — copy):**

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.gemini\config\skills" | Out-Null
Copy-Item -Recurse -Force "$HOME\agy-skills\skills\study" "$HOME\.gemini\config\skills\study"
```

### Option 2: Add to a Single Project Repository (Shared with Team + Remote Agents)

Copy `skills/study` into `.agents/skills/study` at the root of any project repository:

```bash
mkdir -p <your-project>/.agents/skills
cp -r ~/agy-skills/skills/study <your-project>/.agents/skills/study
```

> **Note:** Python 3 is optional—if installed, `study` automatically uses `scripts/repo_map.py` (with `python3 -I` / `python -I`) for faster, deeper mapping on large repos; otherwise it falls back cleanly to direct file and git inspection.

---

## Using the Skill

- **Automatic**: Ask naturally (e.g., *"Run a feasibility study for a billing module"*, *"Write a project study guide for this tech stack and architecture"*, or *"Explain what the last commit changed and why"*).
- **Explicit**: Type `/study` in the Antigravity App, IDE, or `agy` CLI.
- **Reload without restarting (`agy` CLI)**: Run `/skills reload`.

### Pairing `study` with `rederive`

Use **`study`** for pre-build clarity, commit explainers, stack/cost trade-offs, and shareable team/investor playbooks, and **`rederive`** for blind Socratic first-principles practice on internal code mechanisms:

1. **Before building:** Run `/study` (Pre-Build Feasibility Study) to evaluate options and lock a Ready-to-Build Brief.
2. **During build:** Run `/study` (Change / Commit Study) on AI-generated commits/PRs to track architectural impact and new dependencies.
3. **Deep mastery / interview prep:** Run `/rederive` *before* reading a Full Project Study so explanations don't spoil your derivation, then run `/study`—it will automatically read `.rederive/log.md` (without touching `.rederive/map.md`) to turn your logged weak spots into Tier 1 roadmap topics, Focused Topic Studies, and targeted Defense Drills.
