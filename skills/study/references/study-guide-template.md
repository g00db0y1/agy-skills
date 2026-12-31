# Project Study Guide & Taste Audit Template

Use this structure for `docs/study/project-study.md`. Ground every claim in verified repository files and current engineering research—omit empty boilerplate.

```markdown
# Project Study Guide: <Project Name>

> **Last updated:** YYYY-MM-DD  
> **Scope:** <Full repository / specific app or package>  
> **Goal:** Understand how <Project Name> works, why its tech decisions were made, and how to elevate its technical quality and taste.

---

## 1. Executive Mental Model

- **What this project does (plain English):** <2–3 sentences describing the product and who uses it.>
- **Everyday analogy:** <Concrete real-world analogy mapping the major pieces.>
- **30-second technical pitch:** <How to summarize the architecture confidently to an engineer, co-founder, or investor.>

---

## 2. Tech Stack Rationale

| Layer | Technology | What It Does (Plain English) | Why It Fits Here (vs. Alternatives) | How to Explain This Choice |
| :--- | :--- | :--- | :--- | :--- |
| Frontend / UI | ... | ... | ... (vs. ...) | "..." |
| Backend / API | ... | ... | ... (vs. ...) | "..." |
| Database / Storage | ... | ... | ... (vs. ...) | "..." |
| Auth / Security | ... | ... | ... (vs. ...) | "..." |
| Hosting / Infra | ... | ... | ... (vs. ...) | "..." |
| Key Libraries | ... | ... | ... | "..." |

*Evidence:* `<manifest/config files inspected>`

---

## 3. Architecture & Data Flow

### System Overview

```mermaid
flowchart LR
    user["User (Browser / Client)"] --> app["App Layer (...)"]
    app --> api["API / Server Logic (...)"]
    api --> db["Database (...)"]
```

### Core User Journey: <Name of Primary Flow>

```mermaid
sequenceDiagram
    actor User
    participant UI as Frontend
    participant API as Backend
    participant DB as Database
    User->>UI: Action
    UI->>API: Request
    API->>DB: Read / Write
    DB-->>API: Result
    API-->>UI: Response
    UI-->>User: Updated view
```

**Step-by-step in plain English:**
1. ...
2. ...
3. ...

### Where Things Live (Codebase Map)

| Path | Responsibility | Plain-English Role |
| :--- | :--- | :--- |
| `src/...` | ... | ... |

---

## 4. Key Design Decisions & Trade-Offs

Repeat for the 3–7 most impactful decisions observed in the codebase. Clearly label whether rationale is **documented** or **inferred from code**.

### Decision 1: <Short Decision Title>
- **What was chosen:** <Concrete choice with file reference(s)>
- **Why it makes sense here:** <Documented or inferred rationale>
- **Alternatives not chosen:** <1–2 realistic alternatives>
- **Trade-offs & risks:** <What this choice costs or limits>
- **When to revisit:** <Clear trigger—scale, team size, compliance, feature need>
- **How to defend it:**
  > *If asked: "<Likely tough question from an engineer or stakeholder>"*  
  > *Answer: "<Clear, honest 2–3 sentence explanation>"*

---

## 5. Technical Taste & Quality Bar Audit

Compare the current codebase against what best-in-class products do—so you know what to keep and what to push your AI agent or engineers to elevate:

- **What is already high-taste / solid:**
  - <Concrete strength with file reference>
- **Where quality is currently demo-grade or fragile (Mediocre → Great upgrades):**

| Area | Current State in Repo | What "Great" Looks Like | Impact on Your Vision | High-Taste Prompt to Ask Next |
| :--- | :--- | :--- | :--- | :--- |
| e.g., Error & Empty States | Raw error strings in UI (`path`) | Friendly recovery UI + retry | Builds user trust | "..." |
| ... | ... | ... | ... | "..." |

---

## 6. Project Glossary

| Term | Plain-English Meaning | Analogy | Where It Appears Here |
| :--- | :--- | :--- | :--- |
| **Term** | ... | ... | `path/to/file` |

---

## 7. Tailored Learning Roadmap (Building Deeper Taste)

Focus only on concepts that directly sharpen your judgment on *this* codebase.

### Tier 1 — Learn First (To Confidently Explain & Direct This App Today)
1. **<Concept>** — *Why it matters here:* <Tie to specific feature/file>. *Taste question to master:* <...>

### Tier 2 — Learn Next (As Features & Users Grow)
1. **<Concept>** — *Why it matters here:* <Tie to scaling, security, or UX polish>.

### Tier 3 — Optional Deep Dives
1. **<Concept>** — *Why it matters here:* <Useful when debugging or optimizing>.

---

## 8. My Notes & Open Questions

<!-- Preserved across future updates of this study guide -->
- ...
```
