# Antigravity Skills (`agy-skills`)

Reusable custom skills for Google Antigravity (Desktop App, `agy` CLI, Antigravity IDE, and Remote Agents).

## Included Skills

### `study` ([`skills/study/SKILL.md`](./skills/study/SKILL.md))
A **founder-first technical research and taste-building skill** that stores structured studies in a project's `docs/study/` folder:
- **Vision & Technology Research** (`docs/study/research/` — primary mode): Even if you start with zero technical knowledge, actively researches what technologies your vision needs, how best-in-class products do it, what separates a **mediocre/demo-grade build** from a **high-taste/great build**, side-by-side options, hidden gotchas, and high-taste direction prompts for AI coding agents or engineers.
- **Focused Tech / Topic Research** (`docs/study/topics/`): Deep-dive research on any unfamiliar technology category or subsystem to build sharp intuition fast.
- **Existing Project Study & Taste Audit** (`docs/study/project-study.md`): Tech stack rationale, Mermaid architecture & data flow diagrams, design decisions & trade-offs, a **Technical Taste & Quality Bar Audit**, glossary, and a tailored learning roadmap.
- **AI Change / Commit Explainers** (`docs/study/changes/`): Plain-English breakdowns of what an AI agent or commit just built, why, and a **Taste & Quality Check** showing what's solid vs. what to push back on.
- **Interactive Modes**: Taste calibration workshops, options stress-testing, high-taste AI prompt generation, guided walkthroughs, and defense drills.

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

- **Automatic**: Ask naturally (e.g., *"Research the technologies I need to make a fast collaborative workspace and raise my taste before building"*, *"Study this project's stack and audit where quality can be elevated"*, or *"Explain what the last commit changed and check if it cut corners"*).
- **Explicit**: Type `/study` in the Antigravity App, IDE, or `agy` CLI.
- **Reload without restarting (`agy` CLI)**: Run `/skills reload`.
