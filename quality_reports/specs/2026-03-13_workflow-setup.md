# Requirements Spec: Workflow Setup
**Date:** 2026-03-13
**Status:** COMPLETED
**Author:** Mesfin

---

## Objective

Adapt the `claude-code-my-workflow` template (originally for econometrics lecture slides) to serve as the working environment for a PhD dissertation on Ethiopian educational history and labor market outcomes.

---

## Requirements

### MUST Have
- [x] CLAUDE.md filled with dissertation title, author, chapter list, and current writing format (Word)
- [x] WORKFLOW_QUICK_REF.md non-negotiables filled for this project (data provenance, historical citations, comparative structure, temporal consistency, chapter integration)
- [x] domain-reviewer.md customized for historical/comparative analysis (not econometrics)
- [x] MEMORY.md updated with dissertation-specific learned patterns
- [x] Constitutional governance file created with 5 immutable articles

### SHOULD Have
- [x] Constitutional governance explains amendment process (permanent vs one-time exception)
- [x] Workflow notes that Word is current format but LaTeX/Quarto migration is possible

### MAY Have
- [ ] New dissertation-specific skills (e.g., `/validate-historical-claim`) — deferred to later session
- [ ] Chapters/ and Data/ folders created on disk — deferred until actual drafts are added

---

## Clarity Status

| Aspect | Status | Notes |
|--------|--------|-------|
| Dissertation structure | CLEAR | 4 chapters + intro + conclusion defined in global CLAUDE.md |
| Writing format | CLEAR | Word (.docx) confirmed by user |
| Quantitative tools | ASSUMED | R assumed (IPUMS common in R); Stata also possible |
| Institution name | ASSUMED | Left as "PhD Dissertation" — user did not specify |
| Existing drafts | ASSUMED | User said "messy and not well developed" — interpreted as drafts exist |

---

## Files Modified

| File | Change |
|------|--------|
| `CLAUDE.md` | Filled all placeholders; adapted for dissertation |
| `.claude/WORKFLOW_QUICK_REF.md` | Filled non-negotiables and preferences |
| `.claude/agents/domain-reviewer.md` | Replaced econometrics lenses with historical/comparative lenses |
| `MEMORY.md` | Added dissertation-specific learned patterns |
| `.claude/rules/constitutional-governance-dissertation.md` | Created — 5 articles |
| `quality_reports/specs/2026-03-13_workflow-setup.md` | This file |

---

## Verification

- [x] CLAUDE.md has no `[BRACKETED PLACEHOLDERS]` remaining
- [x] WORKFLOW_QUICK_REF.md non-negotiables fully filled
- [x] domain-reviewer.md references historical/comparative lenses
- [x] MEMORY.md has dissertation-specific entries
- [x] Constitutional governance file exists with 5 articles
- [x] CLAUDE.md is under 150 lines
