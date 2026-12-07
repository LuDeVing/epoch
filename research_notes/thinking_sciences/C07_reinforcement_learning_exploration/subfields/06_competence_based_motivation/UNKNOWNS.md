# Competence-based motivation: what we don't know and should test
*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding
| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| C07.06-U1 | Does agreement among 2-3 samples gate effort better than uniform effort? | Agreement-gated effort tiers in S0 | G12 / S0 | K19, K21, K20; d04 training-free; d01, d03 need a probe | Uniform vs agreement-gated; 100+ ARC/BrainTeaser items; accuracy and tokens per correct | Tokens per correct 10% or more lower, accuracy not lower by over 1 point | High |
| C07.06-U2 | Does a prompted challenge-skill controller beat a fixed decomposition? | Controller that sets subtask depth from a success window | S6 / O3 | K01, K17; a02-a04; no direct test (d20) | Fixed O3 split vs controller; multi-step items; accuracy at equal tokens | Gain of 3 points or more, paired p<0.05, no token overrun | High |
| C07.06-U3 | Does a fixed band (p about 0.5) or a progress slope pick subtasks better with 5-8 attempts per type? | The better rule as subtask selector | O3 | K05; a12, a17; none opened (d20); single-source | Band vs slope vs random; same pool; accuracy and wasted tokens | Winner beats random by 3 points or more and the other arm by 2 or more | Med |
| C07.06-U4 | Does a state-conditioned next-subtask proposer beat a fixed order? | Proposer step in O3 | O3 | K10; a26, d10; 3 runs per arm, single-source | Fixed order vs proposer; chains of 4+ steps; solve rate | Gain of 3 points or more over 100 items | Med |
| C07.06-U5 | Does a blind LLM "worth it" filter before subgoal expansion cut waste at equal accuracy? | Worth-it filter with code cut | G7 / O3 | K07; a21, b16; Crafter only, single-source | Expand all vs filtered; items with many subgoals; tokens and accuracy | Tokens 15% or more lower and accuracy loss under 1 point | Med |
| C07.06-U6 | Can prompt-only per-type success estimates rank which type to try first? | Running per-type success memory | memory | K12, K22; d05, d06, d16; contested, MAGELLAN uses a learned head | Random type order vs estimate-ordered; mixed batches; accuracy at fixed budget; calibration error | Order beats random by 3 points and calibration error under 0.15 | Med |
| C07.06-U7 | Is a give-up-and-switch rule after N failed rounds better than continuing? | Fail-count switch in S6 | S6 | d11; Voyager N=4 only, single-source | N in 2, 3, 4, 6 vs never; accuracy and tokens | Some N gains 2 points or cuts tokens 10% at equal accuracy | Med |
| C07.06-U8 | Do exhortation or futility prefixes change accuracy at a fixed token cap? | Nothing, or a neutral-prefix rule | G | K16, K23; b21, d07-d09; contested, judge scores not accuracy | Neutral vs exhortation vs futility; 100 items; accuracy and length | Exhortation gains 2 points or more at equal tokens | Low |
| C07.06-U9 | Is competence-seeking subtask choice better than novelty-seeking? | Competence-first selection rule | O3 | K18; a27, a28; RL only | Novelty-ranked vs competence-ranked subtasks; accuracy | Competence arm wins by 3 points or more | Low |
| C07.06-U10 | Do self-generated practice or subtask loops drift, and does a content check stop it? | Task-proposer content check | G | K24; d11-d13; one trace, no rate | 200 proposer rounds with and without check; count degenerate or harmful items | Check cuts bad rate by half or more at under 5% token cost | Low |
| C07.06-U11 | Does stated confidence lead accuracy or only follow it? | A confidence log, only if it leads | G | K03, K15; a08, b13; human-only | Log stated confidence before and after answers; lead-lag check | Confidence at t predicts accuracy at t+1 beyond past accuracy (partial r above 0.2) | Low |
| C07.06-U12 | Can an agreement-based boredom detector justify skipping verification of agreed sub-steps? | Skip rule for trivial sub-steps | G11 | K20; d02, d01; waste shown, saving in a scaffold untested | Verify all vs skip when 2 of 2 agree and the check passes; accuracy and tokens | Tokens 10% or more lower, accuracy loss under 1 point | High |

## Open questions we cannot test on our bench yet
- Weight-based curricula (50 percent band, AZR, MAGELLAN head) need training access. Unblock: a small open model we can fine-tune, or a simulation on a logged item pool.
- Voyager-style long-horizon persistence needs an environment with a persistent skill library; our bench is one-shot items. Unblock: a multi-episode benchmark with carry-over memory.
- Exact flow meta-analysis values (Fong 2015, Stajkovic and Luthans 1998) need paper access; they do not change the schema.
- Safety of self-proposed task loops at scale needs a large run with human review.
- Whether LLMs have anything like a flow state is not measurable with accuracy tests; only self-report proxies exist.

## Order to run
1. C07.06-U1 (agreement-gated effort): cheapest, can reuse logged samples, and tied directly to G12 and the overthinking waste.
2. C07.06-U12 (skip verification on agreed sub-steps): shares the samples from U1 and tests the boredom analogue directly.
3. C07.06-U2 (prompted challenge-skill controller): the real gap in the literature; informative even if null.
