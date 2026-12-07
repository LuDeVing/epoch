# Within-culture comparisons: what we don't know and should test
*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding

| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| A19.06-U1 | Does a neutral solver plus persona critic beat a neutral solver alone? | One "different reader" critic pass at S5/S8 | S5, S8, G5 | K11, K16; d08 single-source, about 3x calls, no token-matched control | Arms: plain; plain plus critic persona at equal total tokens; persona solver. 100 checkable reasoning items; accuracy and flips | Critic arm beats plain by 2 or more points over 3 seeds at equal tokens | High |
| A19.06-U2 | Does a persona in the solver lower our agent's accuracy? | A written ban on solver personas (confirms G4/G5) | G4, G5 | K16; d06, d09, d11 (older models) | Plain vs class/region persona solver; 100 items; accuracy | Persona arm lower by 1 point or more, or no better: keep the ban | High |
| A19.06-U3 | Does the agent as judge penalise hedged or class-marked style at equal content? | A content-only normalisation step before any model judging | G5 | K12; c07, c08 (older judges) | 60 identical-content answers in 3 styles; judge raw vs normalised; mean score gap | Raw gap 0.3 or more on a 5-point scale and normalised gap under 0.1 | High |
| A19.06-U4 | Does the agent default to one region on region-dependent questions? | S1 step: flag region dependence or ask | S0, S1 | K13; c05, b26 (single benchmark) | 100 region-dependent items; plain vs flag-instruction; flag rate and accuracy given region | Plain flag rate under 30% and accuracy up 5 points or more with flag at equal tokens | Med |
| A19.06-U5 | Do persona prompts shift the agent's holistic/analytic style more than the human within-country gap? | A rule, with numbers, that persona text never enters the solver | G5, G11 | K09, K14; no study found; human gap r=.15 (d05) to beta .56 (b05) | Triads (24) and AHS items; no persona vs rice/wheat/class persona; holistic share | Shift above 0.2 holistic share and within-persona variance below human | Med |
| A19.06-U6 | Is within-persona variance far below human variance? | Rule: LLM personas never stand in for human groups; log it | memory | K10, K17; c13, c14, c15 | 30 personas of one class on 40 survey items; output variance vs published human variance | LLM variance under half of human | Low |
| A19.06-U7 | Do style scores couple across tasks in our agent under a persona (humans: r about .04)? | Per-task independent sampling of framing | S9, memory | K05 [E] in humans; untested in LLMs | 5 style tasks, 50 personas; mean cross-task r | Mean r above .3: a persona makes a trait bundle, so forbid personas | Low |
| A19.06-U8 | Does widening the kept context at restatement help on context-heavy items? | A frame-width switch tied to a failed check | S1, S2, O6 | Human analogy only (a14 to a16) | Narrow vs wide restatement on items with distractors; accuracy | Wide wins by 3 points on context-dependent subset and loses under 1 elsewhere | Med |
| A19.06-U9 | Does an English cultural-perspective prefix help tasks needing a community's norms? | Optional S1 prefix for norm questions | S1 | K09; c09, c10 (survey alignment, not reasoning) | Norm questions with known local answers; plain vs prefix; accuracy | Gain of 5 points or more, no loss on neutral items | Low |
| A19.06-U10 | Are current models still holistic-leaning on AHS and triads? | Nothing (measurement baseline) | S6 log | K08; b23 (GPT-3.5/4 only) | 10 runs at temp 1; AHS, DSS, SCS, triads | Report only | Low |
| A19.06-U11 | Does selection of writers in training text give a migrant-city vs older-city style gap? | Nothing yet (research) | none | gap 7; d01 plausible in humans; d17 no study | Style classifier on city-labelled text | Gap larger than 0.2 SD | Low |

## Open questions we cannot test on our bench yet
- Kitayama 2006 and Italian primary statistics: need full-text access (paywalled, 403).
- Dong 2019 and English 2025 effect sizes: need the papers; only snippets were read.
- A real human within-country benchmark for LLM style (province or class triad data): the Talhelm data and the 2026 China collectivism index (OSF 10.17605/OSF.IO/DX9JW) could serve if raw data are obtained.
- Non-WEIRD, non-student human samples for class effects beyond India.
- Whether results hold for current frontier models: published LLM numbers are for GPT-3.5/4 and 2024-2025 models.
- A reliable ceiling for persona alignment: no unified number exists.

## Order to run
1. A19.06-U2 (solver persona vs neutral): cheapest, and it decides whether any persona text may enter the solver.
2. A19.06-U1 (neutral solver plus persona critic at equal tokens): the one item with a plausible accuracy gain, but the evidence has no token-matched control.
3. A19.06-U3 (judge style penalty with content-only rewrite): cheap, no new data, and it directly protects G5.
