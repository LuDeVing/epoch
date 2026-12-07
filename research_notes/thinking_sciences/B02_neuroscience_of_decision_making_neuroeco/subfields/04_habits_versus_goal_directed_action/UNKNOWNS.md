# Habits versus goal-directed action: what we don't know and should test
*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding
| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| B02.04-U1 | Does code that compares notes with a new fact and forces a rewrite of the stored default cut default-keeping? | Step: "stored default vs new fact" diff, forced rewrite | G2, memory | K17, K26, K27; c07, d09, d10. Single-source, no matched arm anywhere | Plain notes agent vs code compare-and-revise. 60 multi-step items with one mid-run recorded change, 3 seeds. Metric: share of test steps using old default | Default-keeping falls 15+ points absolute, CI excludes 0, no rise on specificity control | High |
| B02.04-U2 | Does resolving stale-vs-new conflicts in code before the prompt beat asking the model to notice? | Code-side conflict resolution in S1 input hygiene | S1, memory | K28; d11. Single-source, Qwen3 0.6-8B, workshop paper | Plain prompt (stale value plus new evidence) vs code-resolved prompt. 100 items, our model and one small model. Metric: accuracy | Gain 10+ points on our model, no loss on no-conflict items | High |
| B02.04-U3 | Does stating a known change at the prompt top close the told-versus-experienced gap? | Rule: pin changed facts at prompt top | S1 | K18; c05. Single-source, Claude only | Change in notes vs change pinned at top. 60 items. Metric: change applied in next action | Applied share rises 15+ points | High |
| B02.04-U4 | Does a code staleness check on cached answers keep speed without stale errors? | Cache with code-side invalidation (input signature compare) for repeat items | G12, memory | K22, K29; c18, d13. Benchmarks do not test change | Cache only vs cache+check vs plain model; repeat items where 20% changed. Metric: stale-answer rate, tokens per item | Stale rate under 5% and tokens at most 70% of plain | Med |
| B02.04-U5 | Does a held-out revaluation mutation (change one value, plan must change) catch rigid plans? | Mutation check in S4 | G3, S4 | K21; c16. Single-source, GPT-4 era | With vs without mutation check; 50 planning items. Metric: plan changes when relevant value changes; false switch on irrelevant change | Catch rate 70%+ and false switch under 10% | Med |
| B02.04-U6 | Do open plans ("check first, switch if bad") fail when no feedback exists at decision time, and does forcing explicit plans help? | Rule in S5: no conditional plan without a feedback path | S5, memory | c08. Observational, Claude Code only | Open-plan vs explicit-avoid-plan agent in no-feedback tests. 40 items. Metric: switch rate | Explicit beats open by 15+ points | Med |
| B02.04-U7 | Does a token cap produce old-default slips that long reasoning removes, at matched tokens? | Per-mode cap plus default-check step | G11 | K05, K31; d07, a20. Human only; paradigms diverge | Caps 0, 1k, 4k vs short-multi-sample arm at same total tokens. 80 items with old default plus new rule. Metric: slip rate | Slip rate differs 10+ points between caps in a stable direction | Med |
| B02.04-U8 | Does restating the old default as serving the stated goal reduce default-keeping? | Reframe line for default conflicts | O8 | K14; b10. Contested, human only | Reframe vs plain, 60 items. Metric: default-keeping | Drop of 10+ points | Low |
| B02.04-U9 | Does a fresh context or surprise flag weaken a cached lesson? | Context-reset or surprise flag on memory lessons | memory, S0 | K10; a16, b13. Rodent only | Lesson in long context vs fresh context vs surprise flag. 60 items. Metric: default-keeping | Drop 10+ points without accuracy loss | Low |
| B02.04-U10 | Does our model's stated reason match its choice on probe items? | Nothing; reconfirm G10 | G10 | K20; c14. Contested, open-weight only | Compare reasoning text and choice on rare-transition probes. 100 trials. Metric: disagreement | Disagreement above 20% reconfirms G10; no addition | Low |
| B02.04-U11 | Does rule-then-reversal rigidity appear in our model, and does a check signal fix it? | Check signal on stated rules | G1 | K23; c25. Single-source, numbers unverified | Rule vs no rule, reversal at trial 40; with and without check signal. Metric: trials to switch | Check signal cuts lag 30%+ | Low |
| B02.04-U12 | Do two probes (default-keeping, budget slip) give a stable agent profile? | Logged profile used by S0 | S0, logs | K06; b07, d17, d18. Human: no cross-task correlation | Both probes on 5 prompts; test-retest and cross-correlation. Metric: r across prompts | r above .5 and predicts failure on held-out items | Low |

## Open questions we cannot test on our bench yet
- Whether Barlow's devaluation result holds across model families and memory formats. Needs the Barlow harness; the paper is a single-author preprint with no replication.
- Exact N and lesion extents in Yin 2004/2005 and Killcross 2003. Full texts are paywalled. Not needed for the schema.
- Whether stress moderates human habit (Pool). No confirmatory test exists; human-only.
- Whether the Giannone Egger p=0.012 is a real bias signal. Supplement funnel plots not opened; off-bench.
- Whether SwiftSage, GEMS or Voyager keep stale answers. Needs their code and a changed-world version of their benchmarks.
- Whether devaluation quality explains the human nulls. Only a preprint abstract exists.

## Order to run
1. B02.04-U1: forced revision by code. Largest expected gain and cheap. It targets the record-versus-act gap seen in four settings (c07, d12, d08, d09).
2. B02.04-U2: conflict pre-resolution in code. Cheapest, and the strongest published effect (near ceiling at four model sizes).
3. B02.04-U3: pin changed facts at the prompt top. One line of code; tests the told-versus-experienced gap.
