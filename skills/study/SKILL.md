---
name: study
description: Run plain-English, founder-ready technical studies stored in the project's docs/ folder—both BEFORE building (pre-build feasibility & options studies to turn a rough project or module idea into clear technical requirements, architecture options, hidden gotchas, and a build brief) and AFTER/DURING building (inspecting a codebase or recent AI changes to explain tech stack rationale, architecture and data flow diagrams, design decisions and trade-offs, a project glossary, and a tailored learning roadmap)—followed by interactive walkthroughs, trade-off workshops, Q&A, and defense drills. Use automatically whenever the user wants to study, research, clarify, learn, understand, explain, or defend an idea, planned module, existing tech stack, architecture, design decisions, or recent AI-generated changes, or explicitly invokes the "study" skill.
---
# Study Skill

Bridge the gap between **product vision** and **technical clarity** across the entire lifecycle:

- **Before building (Pre-Build Feasibility Study):** Act like an independent engineering study commissioned before buying infrastructure—help a founder turn a rough project or module idea into clear technical building blocks, side-by-side options, hidden gotchas, and a confident, ready-to-build blueprint.
- **During & after building (Project, Topic & Change Studies):** Turn any existing codebase or recent AI-generated changes into grounded study guides so founders, builders, and non-technical teammates **genuinely understand** how the system works and **confidently explain and defend** its tech stack and design decisions.

---

## Core Principles

1. **Evidence First, Never Guess**
   - For existing codebases or new modules inside an existing project, always inspect the actual repository before writing explanations or recommendations.
   - Cite real files, configs, dependencies, and commits.
   - Clearly distinguish **explicitly documented reasons** (READMEs, ADRs, comments, commits) from **inferred rationale** or **stated assumptions**.

2. **Founder & Builder Voice (Accessible + Credible)**
   - Write in plain English with concrete, everyday analogies—never leave technical jargon unexplained.
   - Focus on *why* choices exist, *what alternatives were traded off*, *what risks or hidden traps to watch*, and *how to explain each decision clearly* to engineers, investors, or teammates.
   - Real technical credibility comes from honesty: surface shortcuts, cost cliffs, vendor lock-in, scaling limits, and "unknown unknowns" up front.

3. **Always Store in `docs/`**
   - Check the project root for a `docs/` folder. **If `docs/` does not exist, create it.**
   - Save study outputs under `docs/study/`:
     - Pre-build feasibility / options studies: `docs/study/feasibility/YYYY-MM-DD-<short-slug>.md`
     - Main living project study guide: `docs/study/project-study.md`
     - Change / commit / PR explainers: `docs/study/changes/YYYY-MM-DD-<short-slug>.md`
     - Focused subsystem deep-dives (optional): `docs/study/topics/<short-slug>.md`
     - Index (create/update when 2+ study files exist): `docs/study/README.md`
   - If a target study file already exists, read it first and update it in place—**preserve any user-written notes** (e.g., `## My Notes`, `## Founder Notes`).

4. **Hybrid Delivery (Document + Interactive Clarification & Coaching)**
   - Put the full structured reference in `docs/study/`.
   - In chat, deliver a concise executive summary with clickable links to the created/updated files—do not paste the entire document verbatim.
   - End every study session with actionable interactive next steps tailored to the mode.

---

## Step 1: Determine Study Mode

Inspect the user's request and pick the matching mode (or combine them if requested):

| Mode | When to Use | Primary Output |
| :--- | :--- | :--- |
| **Pre-Build Feasibility Study** | User has an idea for a new project or a new module/feature and wants technical clarity, options, risks, and architecture guidance *before* building | `docs/study/feasibility/YYYY-MM-DD-<slug>.md` |
| **Full Project Study** | User wants to study, understand, or explain an existing project end-to-end | `docs/study/project-study.md` |
| **Change / Commit Study** | User asks what an AI agent, commit, diff, or PR just built and why | `docs/study/changes/YYYY-MM-DD-<slug>.md` (and refresh `project-study.md` if stack/architecture shifted) |
| **Focused Topic Study** | User asks about one existing subsystem (e.g., auth, database, deployment, state) | `docs/study/topics/<slug>.md` (linked from `project-study.md` / `README.md`) |

If the user is asking for a **Full Project / Change / Topic Study** and the current workspace has no project files (and no repo/path was named), ask which project or directory they want to study first. For a **Pre-Build Feasibility Study** on a brand-new idea, no existing code is required—save under `docs/study/feasibility/` in the current workspace (creating `docs/` if needed).

---

## Step 2: Gather Context (By Mode)

### Path A — Pre-Build Feasibility Study (Idea → Technical Clarity)

Treat this like an infrastructure feasibility study before procurement:

1. **Check for existing project context**:
   - If working inside an existing repo (building a new module/feature), inspect its manifests, configs, architecture, database, auth, and hosting first so every proposed option integrates cleanly with what already exists.
2. **Clarify the idea before committing to a blueprint**:
   - If the idea is high-level or underspecified, ask **3–5 crisp, plain-English scoping questions** first (use `ask_question` when helpful) covering only what genuinely changes the technical recommendation:
     - Who uses it and what is the core outcome?
     - Expected scale, budget sensitivity, and speed-to-launch priority?
     - Must-have constraints (real-time, offline, payments, auth/roles, third-party integrations, compliance/privacy)?
     - Build-vs-buy comfort (prefer managed SaaS/APIs vs. owning everything in-house)?
   - If the user says "just draft a study first" or already gave rich context, proceed immediately and list explicit assumptions + open decisions to confirm afterward.
3. **Research & evaluate options**:
   - Break the idea down into its underlying **technical building blocks** (what capabilities are required, what's needed for v1 vs. later).
   - Compare **2–4 realistic options** (e.g., Lean/Managed MVP vs. Balanced Standard vs. Custom/High-Scale, or Build vs. Buy) with honest cost, speed, complexity, scaling, and lock-in trade-offs.
   - Identify **hidden gotchas / "unknown unknowns"** (edge cases, security/privacy traps, pricing cliffs, operational headaches) that non-technical founders rarely anticipate before building.
   - Use web search only when up-to-date pricing, API capabilities, or library trade-offs actually matter to the decision.

### Path B — Existing Project, Change, or Topic Study

Gather grounded evidence from the codebase before writing:

1. **Map the repository structure**: top-level directories, entry points, `README.md`, existing `docs/` or ADRs.
2. **Inspect the tech stack**:
   - Dependency manifests (`package.json`, `pyproject.toml`, `requirements.txt`, `go.mod`, `Cargo.toml`, `Gemfile`, etc.).
   - Framework & infra configs (`next.config.*`, `vite.config.*`, `tsconfig.json`, `vercel.json`, `Dockerfile`, `docker-compose.*`, `.github/workflows/*`, `.env.example`).
3. **Trace the architecture & data flow**:
   - Identify user-facing entry points, API routes/handlers, business logic, database schemas/migrations, auth layer, and external services.
   - Trace 1–3 core end-to-end user journeys from UI/input to persistence and back.
4. **Inspect recent changes (for Change Study or recent context)**:
   - Run read-only git checks (`git status`, `git diff`, `git log -n 10 --oneline`, or `git show <commit>`).

---

## Step 3: Write the Study Material in `docs/study/`

Load the matching reference template before drafting so sections stay thorough and consistent:

- **Pre-Build Feasibility Study**: read [feasibility-study-template.md](./references/feasibility-study-template.md).
- **Full Project Study**: read [study-guide-template.md](./references/study-guide-template.md).
- **Change / Commit Study**: read [change-explainer-template.md](./references/change-explainer-template.md).

### Required Coverage Checklist

- **For Pre-Build Feasibility Studies (`docs/study/feasibility/YYYY-MM-DD-<slug>.md`)**:
  1. **Idea & Scope Summary** (goal, success criteria, constraints/assumptions, explicit v1 non-goals)
  2. **Required Technical Building Blocks** (plain-English breakdown + analogies + v1 vs. later)
  3. **Options Comparison Matrix** (2–4 realistic approaches compared on speed, cost, complexity, scale, lock-in, and best-fit conditions)
  4. **Recommended Blueprint** (clear pick + 30-second pitch + clean Mermaid diagram showing integration with existing code if applicable)
  5. **Hidden Gotchas & "Unknown Unknowns"** (security, edge cases, pricing/scaling traps, operational needs)
  6. **Mini-Glossary** (plain-English meanings for any new technical terms introduced)
  7. **Open Decisions Checklist** (decisions to sign off on before building, with recommended defaults)
  8. **Ready-to-Build Brief** (concise handoff ready for an AI coding agent or engineer once approved)

- **For Full Project Studies (`docs/study/project-study.md`)**:
  1. **Executive Mental Model** (what it does, everyday analogy, 30-second technical pitch)
  2. **Tech Stack Rationale** (role, why it fits vs. alternatives, 1–2 sentence talking point)
  3. **Architecture & Data Flow** (Mermaid system overview + end-to-end user journey + codebase map)
  4. **Design Decisions & Trade-Offs** (3–7 grounded decisions with pros/cons, risks, when to revisit, and "how to defend it" Q&A)
  5. **Project Glossary** (plain-English definitions + analogies mapped to actual files)
  6. **Tailored Learning Roadmap** (Tier 1/2/3 concepts tied directly to files/features in this repo)

### Writing Quality Checklist

Before finishing the file(s), verify:
- [ ] `docs/study/` exists and files are saved cleanly inside `docs/`.
- [ ] Every existing tech claim, file path, and flow was verified directly in the repo; assumptions for planned ideas are labeled explicitly.
- [ ] No unexplained technical jargon remains; key terms are defined in the Glossary.
- [ ] Every Mermaid diagram uses valid syntax (5–12 readable nodes, quoted labels when containing parentheses or special characters like `db["PostgreSQL (Neon)"]`).
- [ ] Each major option or decision includes honest trade-offs and a clear "how to explain it" summary.

---

## Step 4: Deliver Summary & Offer Interactive Modes

After writing/updating the files in `docs/study/`:

1. Give a crisp, high-level summary in chat highlighting:
   - Where the study was saved (with clickable file links).
   - The 3–5 most important takeaways (for feasibility studies: the recommended option, top trade-off, and biggest hidden gotcha; for project studies: stack, architecture, and key risks).
   - Any open decisions that need founder sign-off.
2. Invite the user into **interactive mode**:
   - **For Pre-Build Feasibility Studies**:
     1. **Options Workshop**: Debate or stress-test any option (*"What if we cut budget?"*, *"What if we want zero vendor lock-in?"*) and refine the study.
     2. **Lock Decisions & Finalize Build Brief**: Walk through the open decisions one by one, mark the study **Approved**, and tighten the Ready-to-Build Brief so an AI agent or engineer can build it cleanly.
     3. **Defense Drill**: Practice pitching and defending this planned architecture to a co-founder, engineer, or investor.
   - **For Project / Change / Topic Studies**:
     1. **Guided Walkthrough**: Teach one module at a time in bite-sized lessons with quick comprehension check-ins.
     2. **Defense Drill ("Explain It Back")**: Practice answering 2–3 realistic questions an engineer, investor, or teammate would ask, with constructive coaching and refined phrasing.
     3. **Deep Dive / Q&A**: Zoom into any specific file, library, recent change, or learning roadmap topic.

### Running Interactive Modes

- **Options Workshop**: Adjust recommendations live as the founder shifts constraints (budget, timeline, compliance, team skills) and update `docs/study/feasibility/...` so the document stays the single source of truth.
- **Guided Walkthrough**: Teach one concept per turn (short, structured, analogy + concrete example), then ask one lightweight check-in question or offer to advance.
- **Defense Drill**: Ask one realistic stakeholder/engineer question at a time (*"Why Option B instead of A?"*, *"What breaks first at 10x scale?"*, *"How is user data protected?"*). Highlight what the founder nailed, fill gaps gently, and offer crisp reusable phrasing.
- **Change Explainer Follow-Up**: Always connect code diffs back to product behavior ("what changed for the user") and architectural impact ("did this add a new dependency, pattern, or risk?").