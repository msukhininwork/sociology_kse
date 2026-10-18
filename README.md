# Can School Compensate? — PISA 2025 Explorer

**Group project · KSE Sociology · 2026**

## Hypothesis
Students from different socioeconomic backgrounds have unequal starting opportunities.
Can schools compensate for this disadvantage? We compare four countries — Ukraine, Poland,
Estonia, and Romania — using PISA 2025 data.

## Live site
👉 [Open the dashboard](https://claude.ai/artifact/5WnsZbyJqnsQFFFVNX8FRP) *(share via GitHub Pages after deployment)*

## Files
- `index.html` — self-contained interactive dashboard (no build step needed)
- `data/results.json` — aggregate metrics computed from PISA 2025 microdata
- `analysis/analysis.py` — Python script that produces `data/results.json`
- `analysis/README.md` — analysis documentation

## Data source
PISA 2025 Student Public Use File (CY09_MS_STU_PUF.sav), OECD.
Raw microdata not included per OECD terms of use; aggregated results are in `data/results.json`.

## Key findings
| Country | Math mean | SES R² | Q4–Q1 gap | Between-school % | Verdict |
|---------|-----------|--------|-----------|------------------|---------|
| Ukraine | 431 | 7.6% | 62 pts | 36% | Partially compensates |
| Poland | 484 | 11.5% | 81 pts | 57% | Amplifies gap |
| Estonia | 508 | 11.4% | 76 pts | 24% | Compensates best |
| Romania | 419 | 24.1% | 132 pts | 62% | Amplifies gap |

## How to deploy on GitHub Pages
1. Push this folder to a GitHub repository
2. Go to Settings → Pages → Source → main branch / root
3. Your site will be live at `https://<username>.github.io/<repo>/`

## AI use log
Claude (claude.ai) assisted with: Python analysis pipeline, HTML/CSS/JS site,
interpretation of PISA technical documentation. All hypotheses, variable selection,
and sociological framing by the student group.

## Authors
Mykola Sukhinin et al. · KSE · msukhinin_work@kse.org.ua
