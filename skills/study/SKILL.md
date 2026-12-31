---
name: study
description: >-
  A founder-first technical research and taste-building skill stored in the
  project's docs/ folder. Actively researches the technologies, best-in-class
  patterns, benchmarks, tools, and engineering standards needed to turn a rough
  vision or planned module into a great product—even when the founder starts
  with zero technical background—so their technical taste grows and they can
  direct AI coding agents or engineers to deliver a higher-quality result. Also
  inspects existing codebases and recent AI-generated changes to explain tech
  stack rationale, architecture, trade-offs, quality gaps, and next learning
  steps, followed by interactive taste workshops, walkthroughs, and defense
  drills. Use automatically whenever the user wants to research technology for
  an idea or module, raise their technical taste/standards, study or understand
  a project's stack or architecture, or evaluate/explain AI-generated code, or
  explicitly invokes the "study" skill.
---

# Study Skill (Technical Research & Founder Taste)

This is **primarily a research skill** built for founders and non-technical builders working with AI coding agents or engineers.

Its mission:
1. **Research what technology a vision actually needs**—starting from zero technical background, using live web/ecosystem research and (when applicable) deep codebase inspection.
2. **Raise the founder's technical taste**—show what separates *mediocre, demo-grade software* from *polished, durable, category-leading software*, using real-world benchmarks and concrete quality signals.
3. **Turn understanding into better delivery**—translate research into clear decisions, plain-English explanations, and **high-taste direction briefs/prompts** that push AI coding agents and engineers to deliver a noticeably better version of the founder's vision.

---

## Core Principles

1. **Research-First & Current (Not Generic Advice)**
   - Actively research the real technology landscape—current tools, managed services, architectural patterns, pricing/limit realities, and how top products solve the same problem.
   - Use web search whenever researching technologies, comparing modern tools/vendors, checking current best practices, or benchmarking category leaders.
   - When working inside an existing codebase, always inspect real files, manifests, configs, and git history before writing—never guess. Clearly separate **verified codebase facts**, **external research findings**, and **stated assumptions**.

2. **Zero Prior Tech Knowledge Assumed — High Taste Built**
   - Never expect the founder to know technical names up front. Start from *what they want the user to experience* and uncover the underlying technologies for them.
   - **Rule of Zero Unexplained Jargon**: Every technical term gets a plain-English meaning + everyday analogy and is added to the Glossary.
   - **Always Teach the Quality Bar ("Mediocre vs. Great")**: Don't just explain what a technology *is*—show what a lazy/default implementation looks like vs. what a high-taste, production-grade implementation looks like, so the founder develops sharp judgment.

3. **Always Store in `docs/`**
   - Check the project root for a `docs/` folder. **If `docs/` does not exist, create it.**
   - Save study outputs under `docs/study/`:
     - **Vision / Technology / Pre-Build Research** (primary mode): `docs/study/research/YYYY-MM-DD-<short-slug>.md`
     - **Existing Project Study & Taste Audit**: `docs/study/project-study.md`
     - **AI Change / Commit Explainer**: `docs/study/changes/YYYY-MM-DD-<short-slug>.md`
     - **Focused Technology / Topic Research**: `docs/study/topics/<short-slug>.md`
     - **Index** (create/update when 2+ study files exist): `docs/study/README.md`
   - If a target file already exists, read it first and update it in place—**preserve any user-written notes** (e.g., `## Founder Notes`, `## My Notes`).

4. **Hybrid Delivery (Living Research Doc + Interactive Taste & Clarification)**
   - Put the full structured research study in `docs/study/`.
   - In chat, deliver a crisp executive summary with clickable links to the created/updated files—do not dump the whole document verbatim.
   - End every study by offering concrete interactive next steps (Taste Calibration Workshop, Options Stress-Test, Finalizing High-Taste AI Prompts, Guided Walkthrough, or Defense Drill).

---

## Step 1: Pick the Right Research Mode

Inspect the user's prompt and choose the matching mode (combining modes if helpful):

| Mode | When to Use | Primary Output |
| :--- | :--- | :--- |
| **Vision & Technology Research** *(primary)* | Founder has an idea, planned module, or desired product capability and needs to research what technologies exist, what "great" looks like, and which path to choose before building | `docs/study/research/YYYY-MM-DD-<slug>.md` |
| **Focused Tech / Topic Research** | Founder wants to understand one unfamiliar technology category or subsystem (e.g., realtime sync, payments, search, auth, AI agents, caching) to build intuition and taste | `docs/study/topics/<slug>.md` |
| **Existing Project Study & Taste Audit** | Founder wants to understand an existing codebase's stack, architecture, trade-offs, and where its technical quality can be elevated | `docs/study/project-study.md` |
| **AI Change / Commit Study** | Founder wants to understand what an AI agent, commit, diff, or PR just built, why, and whether it meets a high quality bar | `docs/study/changes/YYYY-MM-DD-<slug>.md` |

For **Vision / Technology Research** or **Focused Tech Research**, no existing code is required—save under `docs/study/` in the current workspace (creating `docs/` if needed). For **Existing Project** or **Change Studies**, if the workspace has no project files and no repo/path was named, ask which project to inspect first.

---

## Step 2: Research & Clarify (By Mode)

### Path A — Vision, Module, or Technology Research (Primary Mode)

Act like an independent technical research partner commissioned before building infrastructure:

1. **Inspect existing codebase first (if inside a repo)**:
   - Read manifests, configs, architecture, database, auth, and hosting so all researched options integrate cleanly with what already exists.
2. **Clarify the vision & desired experience (only if underspecified)**:
   - Ask **3–5 plain-English, non-technical questions** (use `ask_question` when helpful) focused on product vision, NOT tech buzzwords:
     - What should the user experience feel like when this is *really* great?
     - Who uses it and at roughly what scale for v1 vs. 12 months out?
     - What matters most right now: shipping fast, keeping monthly costs low, maximum reliability, or full ownership/customization?
     - Any real-world products whose speed, feel, or workflow you admire?
   - If the user already gave clear context or says "research first," proceed immediately and list explicit assumptions + open decisions.
3. **Conduct real, active research**:
   - **Map required technical capabilities from scratch**: Break the vision into the concrete building blocks needed—even ones the founder didn't know existed (e.g., background jobs, webhooks, search indexing, idempotency, rate limiting, caching, observability).
   - **Benchmark best-in-class products**: Research how top products in this category solve the same problem and *specifically* what technical choices make their experience feel great.
   - **Research current tools & approaches** (use web search to verify current ecosystems, managed vs. self-hosted options, pricing cliffs, and trade-offs): Compare **2–4 realistic paths** (e.g., Lean/Managed MVP vs. Balanced Production Standard vs. Custom/High-Scale).
   - **Define the Taste Bar ("Mediocre vs. Great")**: For the 3–6 layers that matter most to the user's experience, explicitly contrast what a default/average AI-generated build does vs. what a high-taste, engineered build does.
   - **Surface Hidden Gotchas & "Unknown Unknowns"**: Security, privacy, failure modes, edge cases, pricing surprises, vendor lock-in, and operational realities founders discover too late.

### Path B — Existing Project or Change Study (With Taste Audit)

1. **Inspect the real codebase**:
   - Map top-level structure, `README.md`, manifests (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, etc.), configs (`next.config.*`, `vite.config.*`, `Dockerfile`, `vercel.json`, schemas/migrations, CI), entry points, and 1–3 core end-to-end user journeys.
   - For Change Studies, inspect `git status`, `git diff`, `git log -n 10 --oneline`, or `git show <commit>`.
2. **Research against modern standards**:
   - Compare the project's actual stack and implementation patterns against current best practices (using web search when checking modern alternatives, security practices, or deprecation risks).
   - Identify both **what is well-chosen** and **where technical taste/quality can be raised** (e.g., fragile error handling, missing validation, poor loading states, scaling bottlenecks, or unnecessary complexity).

---

## Step 3: Write the Research Study in `docs/study/`

Load the matching reference template before drafting:

- **Vision / Technology / Pre-Build Research**: read [research-study-template.md](./references/research-study-template.md).
- **Existing Project Study & Taste Audit**: read [study-guide-template.md](./references/study-guide-template.md).
- **AI Change / Commit Study**: read [change-explainer-template.md](./references/change-explainer-template.md).

### Quality Checklist Before Saving

Verify every generated study meets these bars:
- [ ] Saved cleanly under `docs/study/` (creating `docs/` if missing) and indexed in `docs/study/README.md` when 2+ study files exist.
- [ ] Written so a non-technical founder with zero prior knowledge of the technology can follow effortlessly—no unexplained jargon.
- [ ] Includes concrete **Taste Benchmarks ("Mediocre vs. Great")** and **actionable standards/prompts** the founder can use to steer an AI coding agent or engineer toward a better build.
- [ ] Grounded in real, current research (and verified repo file paths when code exists); assumptions are labeled explicitly.
- [ ] Every Mermaid diagram uses valid syntax (5–12 readable nodes, quoted labels containing parentheses or special characters like `db["PostgreSQL (Neon)"]`).
- [ ] Honest about trade-offs, cost cliffs, risks, and when a decision should be revisited.

---

## Step 4: Summarize & Offer Interactive Taste-Building Follow-Ups

After writing/updating the files in `docs/study/`:

1. Give a concise executive summary in chat with:
   - Clickable link(s) to the saved study file(s).
   - The 3–5 sharpest research takeaways (what technologies are needed, the recommended approach, the biggest taste upgrade that separates "great" from "average," and the top hidden gotcha).
   - Open decisions needing founder sign-off (if any).
2. Offer tailored interactive follow-up modes:
   - **Taste Calibration Workshop**: Walk through 2–3 key UX/architecture quality bars side-by-side so the founder builds sharp intuition for what to demand from AI agents or engineers.
   - **Options & Constraint Stress-Test**: Adjust budget, timeline, scale, or lock-in priorities live and update the research doc.
   - **Generate High-Taste AI Build Prompts**: Lock in open decisions, mark the study **Approved**, and output crisp, ready-to-paste direction prompts for an AI coding agent.
   - **Guided Walkthrough / Defense Drill**: Teach one technology layer at a time with check-ins, or practice explaining and defending the choices to engineers, co-founders, or investors.

### Running Interactive Modes

- **Taste Calibration Workshop**: Pick one user-facing or structural layer at a time (e.g., search relevance, perceived speed, auth recovery, error handling). Contrast a lazy default implementation with a high-taste one, explain *why* users feel the difference, and ask the founder which standard they want for v1.
- **Options Stress-Test**: Re-evaluate recommendations live as constraints change and update `docs/study/...` so the saved document remains the single source of truth.
- **Defense Drill**: Ask one realistic engineer/investor/co-founder question at a time (*"Why this stack?"*, *"What breaks at 10x?"*, *"Why not build it in-house?"*), coach the founder's answer, and offer crisp reusable phrasing.