# Sleep and insight: what we don't know and should test

*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding

| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| B04.06-U1 | Does a pre-query rethink over stored context beat plain reasoning at equal total tokens on our items? | Offline "sleep pass" between context load and query | S2 / memory | K14, K20; a25, c05, d06; single-source, math only, older models | Plain vs offline pass + small query budget vs plain with same total tokens as more samples; multi-query items on one context; accuracy per predictability bin | Offline arm beats the equal-token plain arm by 5 points or more on the top two predictability bins, no loss below | High |
| B04.06-U2 | Does an offline rethink raise discovery of a hidden rule at equal tokens versus an idle pass? | Rethink pass at the end of a failed attempt batch | S6 | K01, K23; a03, d15; human single-lab, no LLM test | NRT-like hidden-shortcut items, baseline tuned to about 25%; arms: no pass, idle filler pass, rethink pass; share finding the rule | Rethink beats idle by 15 points or more over 3 seeds | High |
| B04.06-U3 | Which operation matters: replay, recombine, or pause? | Only the operation that wins, as a named step | O6 / O7 / S6 | K04, K18, K22; a18, c19, d11; contested, theory | Replay-only, recombine-only, both cycled twice, idle; hidden-rule plus ARC-style items | One arm beats idle by 10 points or more and beats "both" or ties it at lower cost | High |
| B04.06-U4 | Is the benefit just predictability, or does it also help restructuring tasks? | Gate the offline pass on a predictability score | S0 | K20; d06; single-source, confounded with simplicity | Score items by base-model log-probability of question given context; offline gain per bin, plus a restructuring task set | Gain is positive on restructuring tasks too, or the gate saves at least 20% of tokens at equal accuracy | High |
| B04.06-U5 | Do "rules may exist" instructions remove the offline gain (human moderator)? | Cheap instruction in place of an offline pass | S1 | K09; b08, b29; human only, untested in LLMs | U2 items; neutral vs hint prompt, each with and without offline pass | Hint alone gets 80% or more of the offline gain at near-zero tokens | High |
| B04.06-U6 | Does a quiet low-load pause explain part of the gain? | Short summary-only pause instead of a structured rethink | S6 | K08; a11, a24; human, small | Structured rethink vs summary-only pause vs none at equal tokens; impasse items | Pause reaches 70% or more of the rethink gain at half the tokens | Med |
| B04.06-U7 | Does a cue-tagged retry beat plain retry on unsolved items? | Tag unsolved problems with a retrieved cue | S6 / memory | K11; a17, d02, d03, d05; contested, one positive study | Plain retry vs retry with a one-line cue vs cue plus offline pass; tagged vs untagged inside one run | Cue arm beats plain retry by 8 points or more on two item types | Med |
| B04.06-U8 | Is partial prior knowledge (speed-up, shorter solutions) a prerequisite for gain? | A probe that gates the offline pass | S0 / S6 | K03; a06, a10; human, single lab | Always-run vs probe-gated vs never; accuracy per token | Probe-gated matches always-run within 2 points at 30% fewer tokens | Med |
| B04.06-U9 | Does difficulty gate the benefit for LLM scaffolds? | Run offline pass only on hard classes | S0 / G12 | K09, K21; a14, d07; human plus trained architecture | Split items by plain pass rate; offline gain per tercile | Gain concentrated in the hardest tercile (2x the average gain) | Med |
| B04.06-U10 | Does forced reconsideration help beyond spontaneous revision at impasse on hidden-rule items? | A forced reconsider cue at S6 | S5 / S6 | K17; c21, d09; math +8.41 pp, crosswords +0.45 pp, Llama -4.19 pp | None vs forced "reconsider" vs spontaneous only; math, crosswords, hidden-rule | Gain of 5 points or more on hidden-rule items and no model loses more than 2 points | Med |
| B04.06-U11 | Does a clean rewrite store beat dedup-only memory for later transfer? | Rewrite step with "keep exact values and dates" rule | memory | K22, K15; d12, c11, a26; single-source | Raw log vs dedup vs rewrite, with and without date/value-preservation line; transfer questions | Rewrite beats dedup by 3 points or more with no recall loss | Med |
| B04.06-U12 | Does a named theme seeded before an offline generation step widen output? | Theme seeding step in open mode | O | K12; a21, b18; human creativity measures | Seeded vs unseeded offline generation; semantic distance; executed novelty (G8) | Distance up and executed novelty up by 10% or more; distance alone does not count | Low |
| B04.06-U13 | Does noise help when the rewriter is weak and cannot filter it? | Noise only in weak-model rewriting | memory | K15, K18; a26, c18; null on strong model | Strong vs weak rewriter; corrupted vs clean replay; transfer questions | Weak-rewriter noise arm beats clean by 3 points or more on transfer | Low |

## Open questions we cannot test on our bench yet

- Human effect size. We need a preregistered NRT replication with more than 100 per cell and a pooled estimate. Only an outside lab can supply it. Until then, treat all human numbers as a prior.
- Stage conflict (Lacaux N1 vs Lowe N2). Needs EEG and the same task in one study. We cannot run this; it matters for a scaffold only if a stage story ever proves real.
- NRT base rate for LLMs. Needs an NRT-like item generator with tunable difficulty; building it is part of U2.
- Training-based sleep (Behrouz, Sleep-Time Training, fast-weight offline passes). Needs weight updates, which the scaffold-only agent excludes. Unblock only if the project ever allows fine-tuning.
- Listing-only papers (SCM 90.9%, LightMem, ReMIND, Reasoning Theater). Need full-text reads before any number is used.
- Wagner 2004 original, Sio 2013 and Lerner and Gluck 2019 full text were not opened; the 3-group chi2=8.54 is unverified.
- Interference at 10 or more problems. Our agent can use separate contexts; test whether sharing one context reproduces the human drop.

## Order to run

1. U2 (hidden rule, rethink vs idle at equal tokens): the direct test the literature lacks; a null here closes most of this subfield for the agent.
2. U1 (sleep-time pass, equal total tokens): the only design with measured LLM gains, cheap to run on items we already have.
3. U5 (rules-may-exist hint): near-zero cost, and if the hint matches the offline gain it replaces a whole pass.
