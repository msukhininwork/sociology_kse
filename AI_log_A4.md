# AI-use log: A4 redo (PISA group project, individual redo by Mykola Sukhinin)

## Tool, tier, date
- Tool: Claude (Cowork, Claude desktop app), model Claude Opus 5.5 <!-- check the model/tier shown in your app -->
- Date: 7 December 2026
- What the tool could do: read and edit files in my project folder, run Python on my computer, publish the site through GitHub.

## How AI was used in the group
Only one member of our group (me) had a Claude Pro subscription. We discussed the data, the hypotheses and the interpretation together in person, and I then carried out the work with Claude: the analysis in Python, the site and its deployment. The decisions in the project were therefore collective, while the AI sessions were mine.

## Prompts (verbatim)
1. > A4 PISA group (група 2): 13,3/20 (завдання 4, подача 3, інтерпретація 3).
   > Сильні сторони: сайт групи з порівнянням чотирьох країн на PISA 2025, з вагами і 10 plausible values, і рамка Бурдьє.
   > Слабкі місця:
   > - у Moodle був лише файл із посиланням на сайт, тож роботу оцінено за живим сайтом;
   > - немає порівняння за парадигмами;
   > - немає сторінки з ідеальними даними;
   > - на сайті немає стандартних похибок чи довірчих інтервалів, а текст політичних висновків місцями переходить у причинні твердження;
   > - немає індивідуального AI-логу й опису вашого внеску.
   >
   > треба переробити
2. > ні, перероби той сайт

<!-- add any further prompts you send, verbatim -->

## What I did with the output and why
- **Standard errors.** The AI wrote `analysis/se_analysis.py`, which recomputes every indicator for each of the 10 plausible values and the 80 replicate weights and combines them with Rubin's rules. I kept it because the feedback asked for SEs and CIs and this is the method in the OECD PISA Data Analysis Manual. The previous site showed Q2 and Q3 bars that were interpolated from Q1 and Q4 rather than estimated; they were replaced with real estimates.
- **Causal language.** I accepted the rewrite of verdicts ("schools compensate" became "low / moderate / strong sorting") and of the policy section, because cross-sectional data show associations only. I removed two claims I could not support from our results: teacher pay in Estonia and a "+10 points" effect of a computer at home.
- **New sections.** Paradigms (functionalism, conflict theory, symbolic interactionism) and Ideal data were drafted by the AI; I checked that each paradigm is described in line with the course lectures. <!-- edit if you changed anything -->
- **Contribution text.** Drafted by the AI from what it knew of our sessions; I corrected it to match what I actually did. <!-- edit -->

## Claim checked against a named source
<!-- REQUIRED: do this yourself. Suggested check: -->
- Claim: the Fay BRR sampling variance in PISA is (1/20) × Σ(θᵣ − θ)² with 80 replicates.
- Source: OECD (2009), *PISA Data Analysis Manual: SPSS, Second Edition*, chapter on replication methods (Fay's adjustment, k = 0.5).
- Result: <!-- confirmed / not confirmed, with page number -->
