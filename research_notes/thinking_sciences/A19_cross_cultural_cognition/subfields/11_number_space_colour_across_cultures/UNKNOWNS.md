# Number, space, colour across cultures: what we don't know and should test
*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding
| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| A19.11-U1 | Does a written running tally beat mental counting at equal tokens? | "Exact counts by written tally or code" rule | O2/O3, S4 | K24, K15; d01-d03; single-source, budgets not matched | Counting items, sizes 5-100, 10 per size; plain vs written tally vs code tally; exact-match accuracy, NAE | Tally arm beats plain by 10 or more points exact match at sizes 20 and above | High |
| A19.11-U2 | Does naming the reference frame before answering raise spatial accuracy? | Frame-naming step for spatial items | S1/S2 | K18, K28; c17, d10; single-source, one 8B VLM | 100 text spatial items (ego, allo, ambiguous); plain vs frame-first; accuracy | 3 or more points gain overall, none lost on allo items | High |
| A19.11-U3 | Does rewriting the scene into the reference-object frame (by code) help text agents? | Change-representation step for allocentric items | O6, S2 | K18; c22 (+8 to +11 for VLMs); single-source | Allocentric text items; plain vs code-converted frame; accuracy | 5 or more points on allocentric items | Med |
| A19.11-U4 | Is the "build a mental map first" line the cause of the DeepSeek-V3.2 result? | Mental-map line for spatial items | S2 | K19; c21; single-source, no ablation | Same items with and without the map instruction; accuracy | 3 or more points gain | Med |
| A19.11-U5 | Should the agent declare "exact" or "approximate" before a quantity answer? | Exact/approximate flag | S0 GATE | K04, K02; a03, b07; contested, human-only | Mixed quantity questions; plain vs flag; accuracy and tokens | Equal or better accuracy with 10% fewer tokens, or 3 or more points more accurate | Low |
| A19.11-U6 | Does the exact-counting cutoff move with model size, and is approximate-only error scalar (CV constant)? | Per-model counting cut-off stored in class pass rates | memory, S0 | K01, K24; d02, d03; single-source, older models | Counting 3-100, counting blocked vs allowed, 2 model sizes; error SD vs n | Error SD proportional to n and tally removes it in both sizes | Low |
| A19.11-U7 | Do category labels bias judgement more after delay or long context? | Re-check with label withheld for graded judgements | S8, G3 | K08; b17; contested, human-only | Graded comparisons with a label cue; delayed vs simultaneous; bias toward prototype | Delayed bias larger by 5 or more points, and withholding the label cuts it | Low |
| A19.11-U8 | Do LLM similarity ratings work as a cheap proxy for perceptual similarity? | Soft prior in high-r domains only | memory | K10; a07; established numbers, older models | 6 domains, current models vs human data; Pearson r | r of .85 or more in pitch, loudness, colour with current models | Low |
| A19.11-U9 | Does frame naming help in non-English prompts and languages with absolute frames? | Language-specific frame prompt | S1 | none; no study found (d15) | Same spatial items in 3 languages; plain vs frame-first | Gain at least as large as in English | Low |
| A19.11-U10 | Does a scaffold change the Imel and Zaslavsky iterated-learning result? | Nothing in schema; checks a compression prior | none | K12; b24, c02; single-source | Iterated in-context chains, scaffold vs plain; efficiency and alignment | Scaffold arm closer to human categories by 0.05 or more on alignment | Low |
| A19.11-U11 | Do agents skip enumeration inside longer tasks, and does a code check of stated counts help? | S4 rule: code verifies any stated count | S4, G5 | K15; c12; single-source | Items with a stated count inside a longer task; with vs without code check; final accuracy | Catches 5 percent or more wrong counts with no loss elsewhere | Med |

## Open questions we cannot test on our bench yet
- Non-English frame and number behaviour: no multilingual item sets with human baselines. Unblock: translate items into languages with absolute frames or unusual numeral systems and find human data.
- Human data for LLM numerosity and spatial benchmarks: several studies lack a human control (c16, c21). Unblock: collect human accuracy on the same items.
- Winawer-type boundary effect in LLMs: human numbers not verified (d06). Unblock: open the PNAS full text and build a discrimination task.
- LLM SNARC test: no design for a "motor" response in a text model. Unblock: use response-position or order effects in lists.
- Weber-fraction fit for LLM approximate counting: needs a scalar-variability model and many trials per size.
- WCS naming beyond Russian and Japanese: needs low-resource human WCS data in machine-readable form.
- Matched-token comparison for Hou et al.: needs reruns that log tokens.

## Order to run
1. A19.11-U1 (tally vs mental count): cheapest, highest expected gain, direct test of the only strong LLM result here.
2. A19.11-U2 (frame naming before spatial answers): cheap prompt change; models rarely state a frame, so headroom is real.
3. A19.11-U11 (code verifies stated counts): small cost, extends U1 to exact quantities inside longer tasks.
