# Antigravity Skills (`agy-skills`)

Reusable custom skills for Google Antigravity (Desktop App, `agy` CLI, Antigravity IDE, and Remote Agents).

## Included Skills

### `study` ([`skills/study/SKILL.md`](./skills/study/SKILL.md))
Founder-ready, plain-English technical studies saved directly to a project's `docs/study/` folder:
- **Pre-Build Feasibility & Options Studies** (`docs/study/feasibility/`): Turn a rough project or module idea into technical building blocks, side-by-side options, hidden gotchas, open decisions, and a ready-to-build brief before writing code.
- **Full Project Studies** (`docs/study/project-study.md`): Tech stack rationale, Mermaid architecture & data flow diagrams, design decisions & trade-offs, project glossary, and a tailored learning roadmap.
- **AI Change / Commit Explainers** (`docs/study/changes/`): Plain-English breakdowns of what an AI agent or commit just built, why, and what risks to watch.
- **Interactive Modes**: Guided walkthroughs, trade-off workshops, Q&A, and "explain it back" defense drills.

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

---

## Using the Skill

- **Automatic**: Ask naturally (e.g., *"Study this project's tech stack and design decisions"*, *"Run a feasibility study for a billing module"*, or *"Explain what the last commit changed and why"*).
- **Explicit**: Type `/study` in the Antigravity App, IDE, or `agy` CLI.
- **Reload without restarting (`agy` CLI)**: Run `/skills reload`.
