# Pre-Build Feasibility & Options Study Template

Use this structure for `docs/study/feasibility/YYYY-MM-DD-<short-slug>.md` when a founder or builder has an idea for a new project or a new module and needs technical clarity before committing to a build—modeled after an infrastructure feasibility study.

Adapt depth to the scope (lighter for a small module, fuller for a greenfield product). If this is a module inside an existing repo, ground every recommendation in the existing codebase.

```markdown
# Feasibility & Technical Study: <Project or Module Name>

> **Date:** YYYY-MM-DD  
> **Type:** <New Project (Greenfield) / New Module in Existing Project>  
> **Status:** Draft — Pending Founder Sign-Off *(change to "Approved" once decisions are locked)*  
> **Goal:** Turn the rough idea for <Name> into a clear, technically sound plan with understood options, costs, risks, and trade-offs before writing code.

---

## 1. Idea & Scope Summary

- **The goal (plain English):** <1–2 sentences on what the user wants to achieve and for whom.>
- **Success looks like:** <2–4 concrete outcomes that define a great v1.>
- **Constraints & assumptions:**
  - *Stage / Scale target:* <e.g., MVP for first 100 users / production module for existing app>
  - *Budget / Speed priority:* <e.g., ship fast with managed services / minimize monthly spend>
  - *Existing project context:* <"Greenfield" OR summary of existing stack & constraints from repo files>
- **Explicitly out of scope for v1:** <What we are intentionally deferring to avoid overbuilding>

---

## 2. What Technical Pieces This Idea Actually Needs

Before comparing tools, break down the building blocks required (in plain English + analogies):

| Capability Needed | Plain-English Role | Everyday Analogy | Needed in v1? |
| :--- | :--- | :--- | :--- |
| e.g., Event / Webhook Handling | Receives updates from external services reliably | A mailroom that logs every delivery | Yes |
| ... | ... | ... | Yes / Later |

---

## 3. Options Comparison (Build vs. Buy & Architecture Paths)

Compare 2–4 realistic approaches—like reviewing competing infrastructure proposals before procuring.

| Dimension | Option A: <Lean / Managed> | Option B: <Balanced Standard> | Option C: <Custom / Heavyweight> |
| :--- | :--- | :--- | :--- |
| **Plain-English summary** | ... | ... | ... |
| **Core stack / services** | ... | ... | ... |
| **Time to build v1** | Fast | Moderate | Slower |
| **Ongoing cost profile** | ... | ... | ... |
| **Technical complexity** | Low | Medium | High |
| **Scaling ceiling** | ... | ... | ... |
| **Vendor lock-in / switching cost** | ... | ... | ... |
| **Best fit when...** | ... | ... | ... |

### Option Breakdown
- **Option A — <Name>:** *Strengths:* ... *Biggest catch:* ...
- **Option B — <Name>:** *Strengths:* ... *Biggest catch:* ...
- **Option C — <Name>:** *Strengths:* ... *Biggest catch:* ...

---

## 4. Recommended Blueprint

- **Recommended path:** **<Option X>** — *Why:* <2–3 sentences tying directly to the founder's goals, constraints, and existing codebase.>
- **How to explain this plan in 30 seconds:**
  > "<Confident plain-English pitch a founder can share with a co-founder, engineer, or investor>"

### Proposed Architecture & Integration Flow

```mermaid
flowchart LR
    user["User / Trigger"] --> entry["Existing App / New Entry Point"]
    entry --> core["New Module (...)"]
    core --> store["Storage / External Service (...)"]
```

*(If adding a module to an existing project, clearly distinguish **Existing** vs. **New** components and note where it plugs in, e.g., routes, database tables, auth, or background jobs.)*

---

## 5. Hidden Gotchas & "Unknown Unknowns"

Things non-technical founders often discover too late—surfaced up front so the build is great:

1. **<Risk / Edge Case Title>** — *What can go wrong:* ... *How to prevent it in v1:* ...
2. **<Security / Privacy / Compliance Consideration>** — ...
3. **<Cost / Rate-Limit / Scaling Trap>** — ...
4. **<Operational / Maintenance Need>** — (e.g., monitoring, backups, retries, error handling)

---

## 6. Key Terms to Know (Mini-Glossary)

| Term | Plain-English Meaning | Analogy | Why It Matters for This Idea |
| :--- | :--- | :--- | :--- |
| **Term** | ... | ... | ... |

---

## 7. Open Decisions Before Building

Lock these in before asking an AI agent or engineer to write code:

| # | Decision Needed | Recommended Default | Impact if Changed Later | Status |
| :--- | :--- | :--- | :--- | :--- |
| 1 | ... | ... | Low / Medium / High | Open |
| 2 | ... | ... | Low / Medium / High | Open |

---

## 8. Ready-to-Build Brief (Once Approved)

A tight technical handoff you can feed directly to an AI coding agent or developer:
- **Chosen approach:** <Option X>
- **Core components to build:** <Bullet list of concrete modules/endpoints/models>
- **Must-have guardrails:** <Auth, validation, error handling, tests, limits>
- **Phased rollout:**
  - *Phase 1 (MVP):* ...
  - *Phase 2 (Hardening / Next):* ...

---

## 9. Founder Notes & Final Sign-Off

<!-- Preserved across revisions -->
- ...
```
