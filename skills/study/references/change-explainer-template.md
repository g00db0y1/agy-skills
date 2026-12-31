# Change / Commit Explainer Template

Use this structure for `docs/study/changes/YYYY-MM-DD-<short-slug>.md` when explaining recent AI-generated changes, commits, diffs, or pull requests—and checking whether they meet a high quality bar.

```markdown
# Change Study: <Short Title of What Changed>

> **Date:** YYYY-MM-DD  
> **Scope:** <Commit hash(es), PR, branch, or working tree diff>  
> **Impact Level:** <Small tweak / New feature / Architectural change / Dependency change>

---

## 1. Plain-English Summary

- **What changed for the user/product:** <1–2 sentences in non-technical terms>
- **What changed under the hood:** <1–2 sentences explaining the technical move>
- **How to explain this update in 1 sentence:** "<Concise summary for teammates or stakeholders>"

---

## 2. Why This Approach Was Taken

- **Problem solved:** <What needed to happen or what was broken>
- **Design choice made:** <How it was implemented and why that fits the existing codebase>
- **Alternatives considered / not taken:** <Other ways this could have been built, and why this route is simpler/better/safer>

---

## 3. What Actually Changed (File-by-File Map)

| File | Change Type | Plain-English Explanation |
| :--- | :--- | :--- |
| `path/to/file` | Added / Modified / Removed | <What this change does and why it was needed> |

*(Include a small Mermaid diagram here if the change alters data flow, adds a service, or introduces a new architectural boundary.)*

---

## 4. Taste & Quality Check (Solid vs. Push Back)

Evaluate whether this delivery feels production-grade or left demo-grade shortcuts:

- **What was done well:** <Clean patterns, safeguards, or polish observed>
- **Shortcuts, edge cases, or risks to watch:**
  - *New dependencies / external services:* <None, or list what was added and why>
  - *Gaps vs. a "great" implementation:* <Missing validation, error states, tests, security checks, or perf watch-outs>
- **High-taste follow-ups to ask your AI agent or engineer next:**
  1. ...
  2. ...

---

## 5. New Terms Introduced

| Term | Plain-English Meaning | Where Used |
| :--- | :--- | :--- |
| **Term** | ... | `path/to/file` |

---

## 6. Quick Self-Check

Can you answer these in your own words?
1. *Why did we make this change instead of `<alternative>`?*
2. *What part of the app is affected if `<edge case>` happens?*
```
