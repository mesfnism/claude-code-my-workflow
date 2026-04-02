# CLAUDE.MD — Ethiopian Education Dissertation

**Project:** Educational Expansion, Educational Inequality, and Labor Market Consequences: Historical, Comparative, Political Economy and Economic Perspectives
**Author:** Mesfin
**Status:** In progress
**Branch:** main

---

## Core Principles

- **Plan first** — enter plan mode before non-trivial tasks; save plans to `quality_reports/plans/`
- **Verify after** — confirm output at the end of every task
- **Single source of truth** — Word chapters are authoritative for now; LaTeX/Quarto migration possible later
- **Quality gates** — nothing ships below 80/100
- **[LEARN] tags** — when corrected, save `[LEARN:category] wrong → right` to MEMORY.md

---

## Folder Structure

```
pr1/
├── CLAUDE.md                    # This file
├── MEMORY.md                    # Persistent learning across sessions
├── Bibliography_base.bib        # Centralized bibliography
├── .claude/                     # Rules, skills, agents, hooks
├── Chapters/                    # Dissertation chapter drafts (.docx / .tex)
├── Data/                        # IPUMS census data, labor force surveys
├── Figures/                     # Tables, charts, maps
├── scripts/R/                   # R scripts for quantitative analysis
├── quality_reports/             # Plans, session logs, specs
├── explorations/                # Research sandbox (60/100 threshold)
├── templates/                   # Session log, quality report templates
├── master_supporting_docs/      # Reference papers, existing drafts
└── Slides/ Quarto/ Preambles/   # Available for future LaTeX/Quarto migration
```

---

## Current Writing Format

**Active:** Word (.docx) — chapters drafted and edited in Word
**Future option:** LaTeX (.tex) or Quarto (.qmd) — migration can be done chapter by chapter

---

## Commands

```bash
# Quality score (for .qmd or .tex files when used)
python scripts/quality_score.py Chapters/file.qmd

# R analysis
Rscript scripts/R/analysis.R

# Deploy to GitHub Pages (when applicable)
./scripts/sync_to_docs.sh
```

---

## Quality Thresholds

| Score | Gate | Meaning |
|-------|------|---------|
| 80 | Commit | Good enough to save |
| 90 | PR | Ready for sharing/review |
| 95 | Excellence | Aspirational |

---

## Skills Quick Reference

| Command | What It Does |
|---------|-------------|
| `/proofread [file]` | Grammar/typo/clarity review |
| `/review-paper [file]` | Full manuscript review (structure, argument, referee objections) |
| `/lit-review [topic]` | Literature search + synthesis + gap identification |
| `/research-ideation [topic]` | Research questions + empirical strategies |
| `/interview-me [topic]` | Interactive research interview |
| `/data-analysis [dataset]` | End-to-end R analysis with publication-ready output |
| `/review-r [file]` | R code quality review |
| `/validate-bib` | Cross-reference citations against bibliography |
| `/devils-advocate` | Challenge argument or design decisions |
| `/context-status` | Show session health + context usage |
| `/deep-audit` | Repository-wide consistency audit |
| `/commit [msg]` | Stage, commit, PR, merge |
| `/learn [skill-name]` | Extract discovery into persistent skill |
| `/compile-latex [file]` | 3-pass XeLaTeX + bibtex (when using LaTeX) |
| `/deploy [name]` | Render Quarto + sync to docs/ (when using Quarto) |

---

## Current Chapter State

| Chapter | File | Status | Notes |
|---------|------|--------|-------|
| Ch1: Historical & Political Economy (1908–2018) | `Chapters/Chapter1_History.docx` | Draft — needs development | Secondary literature + enrollment stats |
| Ch2: Comparative Ethiopia vs Sub-Saharan Africa | `Chapters/Chapter2_Comparative.docx` | Draft — needs development | Narrative + enrollment indicators |
| Ch3: Intergenerational Educational Inequality | `Chapters/Chapter3_Inequality.docx` | Draft — needs development | IPUMS 1984/1994/2007 quantitative decomposition |
| Ch4: Labor Market Consequences | `Chapters/Chapter4_LaborMarket.docx` | Draft — needs development | Labor force surveys + censuses |
| Introduction | `Chapters/Introduction.docx` | Not started | — |
| Conclusion | `Chapters/Conclusion.docx` | Not started | — |
