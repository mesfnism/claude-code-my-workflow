# Workflow Quick Reference

**Model:** Contractor (you direct, Claude orchestrates)

---

## The Loop

```
Your instruction
    ↓
[PLAN] (if multi-file or unclear) → Show plan → Your approval
    ↓
[EXECUTE] Implement, verify, done
    ↓
[REPORT] Summary + what's ready
    ↓
Repeat
```

---

## I Ask You When

- **Design forks:** "Option A (fast) vs. Option B (thorough). Which?"
- **Argument ambiguity:** "Spec unclear on X. Assume Y?"
- **Source conflict:** "Two sources contradict each other. Which do you trust?"
- **Scope question:** "Also revise section Y while here, or focus on X?"

---

## I Just Execute When

- Fix is obvious (typo, formatting, citation format)
- Verification (compilation, output checks)
- Documentation (session logs, commits)
- Plotting (per established figure standards)
- Deployment (after approval)

---

## Quality Gates (No Exceptions)

| Score | Action |
|-------|--------|
| >= 80 | Ready to commit |
| < 80  | Fix blocking issues first |

---

## Non-Negotiables

- **[DATA PROVENANCE]** Every quantitative claim must cite: source name + year + any filtering/processing applied (e.g., "IPUMS Ethiopia Census 1994, restricted to age 15–65")
- **[HISTORICAL CITATIONS]** All historical claims cite a specific author, year, and publication or archive — no vague "see X" references
- **[COMPARATIVE STRUCTURE]** All Ethiopia/Sub-Saharan Africa comparisons use the same categories, indicators, and time periods across chapters
- **[TEMPORAL CONSISTENCY]** No anachronisms — events described in the period they occurred; dates verified against sources
- **[CHAPTER INTEGRATION]** Claims in Ch1 (history) must be consistent with Ch2 (comparative), which must align with Ch3 (inequality) and Ch4 (labor market) — flag any contradictions

---

## Preferences

**Visual:** Publication-ready figures — white background, clear labels, consistent style across chapters
**Reporting:** Concise bullets first; full detail available on request
**Session logs:** Always — post-plan, incremental, end-of-session
**Replication:** Strict for quantitative chapters (Ch3, Ch4) — all R scripts must reproduce results exactly

---

## Exploration Mode

For experimental ideas, use **Fast-Track** workflow:
- Work in `explorations/` folder
- 60/100 quality threshold (vs. 80/100 for production)
- No plan needed — just a 2-min research value check
- See `.claude/rules/exploration-fast-track.md`

---

## Next Step

You provide task → I plan (if needed) → Your approval → Execute → Done.
