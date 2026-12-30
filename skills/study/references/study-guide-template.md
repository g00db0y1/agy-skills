# Project Study Guide Template

Use this structure for `docs/study/project-study.md`. Adapt headings and depth to the actual codebase—omit empty boilerplate and ground every claim in verified files.

```markdown
# Project Study Guide: <Project Name>

> **Last updated:** YYYY-MM-DD  
> **Scope:** <Full repository / specific app or package>  
> **Goal:** Understand how <Project Name> works under the hood and be able to clearly explain and defend its tech stack and design decisions.

---

## 1. Executive Mental Model

- **What this project does (plain English):** <2–3 sentences describing the product and who uses it.>
- **Everyday analogy:** <A concrete real-world analogy mapping the major pieces—e.g., storefront, kitchen, ledger, receptionist.>
- **30-second technical pitch:** <How to summarize the architecture in 2–3 confident sentences to an engineer, co-founder, or investor.>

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

*Evidence:* `<list key config/manifest files inspected, e.g., package.json, next.config.ts, prisma/schema.prisma>`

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
| `...` | ... | ... |

---

## 4. Key Design Decisions & Trade-Offs

Repeat for the 3–7 most impactful decisions observed in the codebase. Clearly label whether rationale is **documented** or **inferred from code**. *(If `.rederive/log.md` recorded any `better idea:` entries, surface them under **When to revisit**.)*

### Decision 1: <Short Decision Title>
- **What was chosen:** <Concrete choice with file reference(s)>
- **Why it makes sense here:** <Documented or inferred rationale>
- **Alternatives not chosen:** <1–2 realistic alternatives>
- **Trade-offs & risks:** <What this choice costs or limits>
- **When to revisit:** <Clear trigger—e.g., scale, team size, compliance, feature need>
- **How to defend it:**
  > *If asked: "<Likely tough question from an engineer or stakeholder>"*  
  > *Answer: "<Clear, honest 2–3 sentence explanation>"*

---

## 5. Project Glossary

| Term | Plain-English Meaning | Analogy | Where It Appears Here |
| :--- | :--- | :--- | :--- |
| **Term** | ... | ... | `path/to/file` |

---

## 6. Tailored Learning Roadmap

Focus only on concepts that directly unlock understanding of *this* codebase. *(If `.rederive/log.md` exists, prioritize its `struggled with:` and `did ok:` topics in Tier 1.)*

### Tier 1 — Learn First (To Confidently Explain This App Today)
1. **<Concept>** — *Why it matters here:* <Tie to specific feature/file>. *Key question to be able to answer:* <...>

### Tier 2 — Learn Next (As Features & Users Grow)
1. **<Concept>** — *Why it matters here:* <Tie to scaling, security, or upcoming complexity>.

### Tier 3 — Optional Deep Dives
1. **<Concept>** — *Why it matters here:* <Useful when debugging or optimizing>.

---

## 7. My Notes & Open Questions

<!-- Preserved across future updates of this study guide -->
- ...
```
