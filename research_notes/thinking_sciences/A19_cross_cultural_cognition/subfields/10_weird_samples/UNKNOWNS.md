# WEIRD samples: what we don't know and should test

*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding

| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| A19.10-U1 | Does a "name the population assumed" step cut US-default answers on opinion items? | Input-hygiene step in S1 for "what do people think" classes | G / S1 | K06, K18; d06, a24, d04; single-source, 2023-25 models, no equal-token test | A plain vs B country given vs C name-population step; 200 WVS/GlobalOpinionQA items, 10 countries; Jensen-Shannon distance, US-default share | C closes 15%+ of the A-to-B gap and WEIRD-target distance worsens under 5% | High |
| A19.10-U2 | Does a persona hurt near-default targets, and does select-by-check remove the loss? | Rule: keep no-persona answer; persona only for far targets | G / O | K06; a24 (Finland 0.20 to 2.43), d05 (France +13.63%); two studies, older models | no persona vs persona vs persona + selection; Finland, France, Switzerland, Netherlands vs far targets; distance | Selection arm no worse than no-persona on near targets and 10%+ better on far | High |
| A19.10-U3 | Is verbalised distribution better than voting at equal tokens on cultural items? | Verbalised-distribution operator for opinion-distribution questions | O / S3 | K13, K19; b15, d09, d10; single-source, US data | one call with probabilities vs 5 isolated attempts + code histogram vs 5-sample vote; 150 items with human histograms; TV distance | TV at least 20% lower than vote and within 10% of the 5-attempt histogram | High |
| A19.10-U4 | Do current models still flip answers when option order is reversed? | Code-run reverse-order check in S4 | G / S4 | K10; d11, b23; single-source, 2023 models only | single order vs both orders with flip flag; 300 forced-choice items; flip rate, accuracy on keyed items | Flip rate over 5% and flagged-then-resampled arm gains 2+ points | Med |
| A19.10-U5 | Does an effect-size calibration step shrink inflated simulated effects? | "Expected effect and share unmoved" step when the agent simulates subjects | G | K09; b06, b07, b22; effect 2-3x human; no test of a fix | 30 vignette experiments with human effect sizes; plain vs calibration step; effect ratio, false-significance rate | Ratio under 1.5 and null-original false positives under 50% | Med |
| A19.10-U6 | Does a rich profile beat a demographic label for non-US personas? | Memory rule: ground personas in short profiles | memory | K12; b14, b21, c26; human-only US data | profile vs label vs none; 100 personas with held-out answers, 5 non-US; accuracy | Profile arm at least +8 points over label for non-US personas | Med |
| A19.10-U7 | Does correct cultural context beat none, and does wrong context hurt? | Retrieval of cultural context at S3 (open mode) | S3 / O7 | c10 (1.5 to 2.5; wrong context 1.0); single item, ChatGPT 2023 | none vs correct vs irrelevant vs wrong context; 60 norm items; distance to target norms | Correct gains 10%+ over none; wrong does not worsen by over 5% (else code must verify the context) | Med |
| A19.10-U8 | Is the local-language non-effect real in 2025 models once content is fixed? | Keep the "not to add" entry, or lift it | G (negative list) | K07; c11, d07, c22, a25; 2023-24 models only | English vs native vs English+persona vs native+persona; 100 items, 6 languages; distance | If native-only gains over 5% on 3+ languages, drop the ban; else keep it | Low |
| A19.10-U9 | Does a "view from outside the default population" operator at impasses help? | O8 variant, fired only at S6 | O8 | no direct test; LLM reframing null in one large test (SCHEMA) | S6 reframe-as-other-population vs other operators; 80 culture-dependent impasse items; pass rate | Beats the median operator by 5+ points on this class | Low |
| A19.10-U10 | Do LLM student personas differ from public personas as humans do? | Nothing for the agent; informs the simulator use case | none | K20; d14 negative search; no data | student vs public persona vs plain; 60 Big-5/WVS items; distance to Hanel-Vione means | Model separates student from public in the human direction on 60%+ of items | Low |
| A19.10-U11 | Does the -.70 distance-to-similarity link persist in 2025-26 models? | Update the default-culture guardrail wording | G | K05; a20 (2023 GPT); d03 (6 countries, no correlation) | WVS items, 40+ countries, 2025 models, no persona; correlation with Muthukrishna distance | If r weaker than -.40 narrow the guardrail to named regions; if stronger than -.60 keep as is | Med |
| A19.10-U12 | Do WEIRD-country answers get worse under any added culture step? | A hard side-check on every culture step | G7 | K06; a24 (Finland); d05 | WEIRD targets only, before/after for every step above | Fail the step if WEIRD distance worsens over 5% | High |

## Open questions we cannot test on our bench yet

- Real human data for non-WEIRD populations on tasks beyond survey items (games with stakes, categorisation, perception). Our bench has no human participants and text models cannot do the perceptual tasks. Unblock: use public datasets (WVS, Pew, Many Labs 2 per-site data) as targets; accept survey-level results only.
- Which cultural effects are universal and which vary. Many Labs 2 had few culture-theory effects. Unblock: a battery of effects chosen from Henrich et al. (categorisation, fairness) with per-country human data.
- Cause of the default drift (training text vs rater typicality vs written principles). Needs base vs aligned model pairs on the same items. Unblock: open-weights base and instruct pairs on the bench.
- Africa and South Asia coverage. Few benchmark items and few languages. Unblock: Pew and Afrobarometer items.
- Whether Hofstede, WVS and IVS measure what we want. They are Western instruments. Unblock: a second independent survey family.
- Contamination of survey items in training data. Cui found little pre/post-2022 difference, not proof. Unblock: newly written items not in any public set.
- Safety cost of making a model less WEIRD: 2-4% more human-rights-violating outputs in BLOOM and Qwen (a28). Unblock: run a safety item set beside every culture test.

## Order to run

1. A19.10-U1 with the U12 side-check: the central question (does naming the population help, and does it hurt WEIRD answers). Cheap, public items, no human data.
2. A19.10-U3: verbalised distribution vs sampling at equal tokens. Also useful beyond culture (any open-mode diversity question), so a pass has the widest use.
3. A19.10-U2: persona vs near-default targets. Runs on the same item set as U1 and decides whether any persona step is safe.
