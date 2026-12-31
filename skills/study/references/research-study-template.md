# Vision & Technology Research Study Template

Use this structure for `docs/study/research/YYYY-MM-DD-<short-slug>.md` when researching the technologies, best-in-class patterns, options, and quality standards needed to deliver a founder's vision or planned module—assuming zero prior knowledge of the underlying technologies.

Adapt depth to the scope (tighter for a single module, deeper for a full product vision). If adding to an existing codebase, ground every integration note in verified repo files.

```markdown
# Technology Research Study: <Vision, Product, or Module Name>

> **Date:** YYYY-MM-DD  
> **Type:** <New Product Vision / New Module in Existing Project / Technology Exploration>  
> **Status:** Draft — Pending Founder Sign-Off *(change to "Approved" once decisions are locked)*  
> **Goal:** Research what technologies this vision actually needs, raise technical taste on what "great" looks like, and define a clear, high-standard plan before building.

---

## 1. Vision & Desired Experience

- **What you want to deliver (plain English):** <1–2 sentences focused on the user outcome, not tech jargon.>
- **What "great" feels like to the user:** <2–4 sensory/experiential qualities—e.g., instant feedback, zero lost work, effortless onboarding, trustworthy reliability.>
- **Context & constraints:**
  - *Stage & scale target:* <e.g., v1 launch for first 500 users → 10x growth path>
  - *Top priority:* <Speed to launch / low monthly spend / rock-solid reliability / full ownership>
  - *Existing codebase context:* <"Greenfield" OR summary of existing stack/files inspected>
- **Explicitly out of scope for v1:** <What we are intentionally deferring so v1 stays sharp instead of bloated>

---

## 2. What Technologies This Vision Actually Needs (From Zero)

Break down every technical capability required—including invisible pieces a non-technical founder wouldn't know to ask for—explained in plain English:

| Capability Needed | What It Does (Plain English) | Everyday Analogy | Why It Matters to Your Vision | Needed in v1? |
| :--- | :--- | :--- | :--- | :--- |
| e.g., Background Job Queue | Runs slow tasks out of sight and retries if they fail | A kitchen ticket rail so customers don't stand at the stove | Keeps the app feeling instant instead of freezing | Yes |
| ... | ... | ... | ... | Yes / Later |

---

## 3. How Best-in-Class Products Do This (Benchmarks)

Research 2–3 real-world leaders or reference patterns in this category so the founder builds concrete taste:

1. **<Category Leader / Reference Pattern 1>**
   - *What makes theirs feel great:* ...
   - *The technical choice behind that feeling:* ...
   - *What we should borrow (and what's overkill for v1):* ...
2. **<Category Leader / Reference Pattern 2>**
   - *What makes theirs feel great:* ...
   - *The technical choice behind that feeling:* ...
   - *What we should borrow (and what's overkill for v1):* ...

---

## 4. Raising Your Taste: Mediocre vs. Great Delivery

This is the quality bar separating a default, demo-grade AI build from a genuinely great product:

| Layer | Mediocre / Demo-Grade Build (What to Watch Out For) | High-Taste / Production-Grade Build (What to Demand) | Why Users Notice |
| :--- | :--- | :--- | :--- |
| e.g., Perceived Speed | Full-page spinners while waiting for every request | Optimistic updates, skeleton loaders, smart caching | Feels twice as fast and trustworthy |
| e.g., Failure Handling | Cryptic error or silent failure when an API times out | Graceful retry, clear user message, saved draft state | Users never lose work or trust |
| ... | ... | ... | ... |

---

## 5. Technology Options Compared (Build vs. Buy & Stack Paths)

Compare 2–4 researched, current options side-by-side:

| Dimension | Option A: <Lean / Managed> | Option B: <Balanced Standard> | Option C: <Custom / Full Control> |
| :--- | :--- | :--- | :--- |
| **Plain-English summary** | ... | ... | ... |
| **Specific tools / stack** | ... | ... | ... |
| **Speed to ship v1** | Fast | Moderate | Slower |
| **Cost profile (now → at scale)** | ... | ... | ... |
| **Engineering complexity** | Low | Medium | High |
| **Vendor lock-in / switching cost** | ... | ... | ... |
| **Best fit when...** | ... | ... | ... |

### Honest Pros & Catches
- **Option A — <Name>:** *Why you'd love it:* ... *Biggest catch:* ...
- **Option B — <Name>:** *Why you'd love it:* ... *Biggest catch:* ...
- **Option C — <Name>:** *Why you'd love it:* ... *Biggest catch:* ...

---

## 6. Recommended Blueprint

- **Recommended path:** **<Option X>** — *Why:* <2–3 clear sentences linking back to your vision, constraints, and existing codebase.>
- **30-second pitch (how to explain this to an engineer, co-founder, or investor):**
  > "<Confident, plain-English summary>"

### Proposed Architecture & Flow

```mermaid
flowchart LR
    user["User"] --> ui["Interface (...)"]
    ui --> core["Core Logic / Module (...)"]
    core --> store["Data & External Services (...)"]
```

*(If building inside an existing project, clearly mark **Existing** vs. **New** pieces and where they connect.)*

---

## 7. Hidden Gotchas & "Unknown Unknowns"

Things founders rarely hear about until after launch—surfaced now so you avoid costly rewrites:

1. **<Gotcha / Edge Case>** — *What happens if ignored:* ... *How to design for it in v1:* ...
2. **<Security / Privacy / Compliance Trap>** — ...
3. **<Pricing Cliff / Rate Limit / Scaling Limit>** — ...
4. **<Operational Need>** — (monitoring, backups, analytics, alerts, or recovery)

---

## 8. Plain-English Glossary

| Term | Plain-English Meaning | Everyday Analogy | Why It Matters Here |
| :--- | :--- | :--- | :--- |
| **Term** | ... | ... | ... |

---

## 9. Open Decisions Before Building

| # | Decision Needed | Recommended Default | Cost to Change Later | Status |
| :--- | :--- | :--- | :--- | :--- |
| 1 | ... | ... | Low / Medium / High | Open |
| 2 | ... | ... | Low / Medium / High | Open |

---

## 10. High-Taste Direction Brief (Ready for an AI Agent or Engineer)

Once you approve the decisions above, use this brief to steer implementation toward a great result instead of a generic one:

- **Chosen stack & architecture:** <Option X + key libraries/services>
- **Core capabilities to build:** <Concrete bullet list>
- **Non-negotiable taste & quality standards:**
  - <e.g., Optimistic UI + clear empty/loading/error states on every screen>
  - <e.g., Idempotent webhook/payment handling with structured logging>
  - <e.g., Auth & permission checks enforced server-side, never UI-only>
- **Phased delivery:**
  - *Phase 1 (High-taste v1):* ...
  - *Phase 2 (Scale & polish):* ...
- **Starter prompt you can give your AI coding agent:**
  > "<A tight, high-taste instruction block referencing this study doc and the exact quality bars to uphold>"

---

## 11. Founder Notes & Final Sign-Off

<!-- Preserved across revisions -->
- ...
```
