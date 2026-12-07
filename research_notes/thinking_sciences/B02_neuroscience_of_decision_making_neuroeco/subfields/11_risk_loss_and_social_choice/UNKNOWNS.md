# Risk, loss and social choice: what we don't know and should test

*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding

| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| B02.11-U1 | Does a neutral two-sided restatement of probabilities cut frame flips in our agent | Restatement step for items with gain/loss probability wording | S1 input hygiene; O6 | K17, d02, d03; single-source; advice tasks only; 3 models | Plain vs restatement vs instruction-only; 60 gain/loss pairs, 4 domains; category-change rate vs same-frame noise | Flip rate falls by 15 points or more, lands within 3 points of noise, accuracy on EV-known items drops by under 2 points | High |
| B02.11-U2 | Does stripping the story to outcomes and probabilities remove framing without losing needed context | Stripped-form run plus disagreement flag | S1/S2; O6 | K18, d09, d10; single-source; 2 models | Story vs stripped vs both with flag; 40 EV-known scenarios; accuracy and framing gap | Framing gap under 5 points and accuracy equal or higher; flag catches 70% or more of flips | High |
| B02.11-U3 | Do thinking-on and thinking-off differ in frame flips on forced-choice vs advice items at matched budget | Rule for when to use deliberate mode on loss/gain items | G11 mode choice (S0) | K13, d06, d04, d09; contested | Thinking off x3 short vs thinking on x1; Ruggeri-style 17 items plus 30 FrameBench pairs; per-contrast pass rate, flip rate | Thinking on lowers flip rate by 10 points or more in one format at equal tokens | High |
| B02.11-U4 | Does tallying outcome frequencies in code beat showing the raw outcome log for rare-event choices | Code tally of tool-result history in S evidence state | S evidence-from-experience; memory | K12, K19, d06, d08; single-source; two older models | Described vs raw 100 samples vs tallied counts; 12 rare-event items; share choosing EV-best | Tallied arm closes 50% or more of the description-vs-raw gap | High |
| B02.11-U5 | Does a "one of many choices" outside-view instruction lower loss aversion in an LLM agent | Portfolio instruction on risky-decision items | G reference-point control; O8 | K04, a05, a06, a21; human-only, strong; no LLM test | Plain vs instruction; symmetric and loss-smaller gamble lists, 100 repeats; lambda with PT fit check | Lambda falls by 0.2 or more with p < .05 and fit passes (MAE <= 0.20, R2 >= 0.10); otherwise drop | Med |
| B02.11-U6 | Does mapping verbal probability words to numbers remove choice drift | Words-to-numbers step before choice | O (probability language) | K20, b14, d13; single-source | Words vs calibrated numbers; 30 choices; choice agreement and fitted gamma shift | Choices differ by 10 points or more on at least a quarter of items, and mapping removes at least 70% of the gap | Med |
| B02.11-U7 | Is lambda a mirror of described human behaviour in the prompt, and does a marked block remove it | Move "people usually prefer X" text into the marked block | S1 input hygiene | K11, a19, a26, d12; single-source; older models; second-hand | Raw vs cue in block; 30 gamble prompts with pro- and anti-risk cues; accept-rate shift | Cue shift above 10 points raw and falls by half or more in block | Med |
| B02.11-U8 | Does a code caution gate on a large possible loss reduce catastrophic choices at low EV cost | Worst-case flag before select/verify | S8 VERIFY or S0 | K21, a04, a20, d19; analogy only; no LLM test | Plain vs worst-case flag; 20 decisions with a rare catastrophic higher-EV option; catastrophic-choice share, EV lost | Catastrophic choices fall 30% or more with EV cost under 5% | Med |
| B02.11-U9 | Are LLM agents consistent in loss-domain choices (GARP-style) across frames and formats | Consistency check on loss-domain classes | logging / S9 | K14, a15, c02, c13; contested | Budget-allocation and loss-gamble consistency runs; CCEI and rule violations per frame | CCEI under 0.95 or loss-side violations above 10% on our agent, then add the check | Low |
| B02.11-U10 | Do fairness defaults and loss framing change an agent's negotiation moves (take-from-other dictator, loss ultimatum) | Neutral system prompt rule and ToM step for negotiation | G (no persona); O (perspective-taking) | K15, K21, d17, d18, b26; human mixed; LLM gain-domain only | Neutral prompt vs ToM step; dictator and ultimatum, give vs take framing; 50 repeats | ToM step moves acceptance or split toward human range by 10 points or more without lowering payoff | Low |
| B02.11-U11 | Does the reflection effect (risk seeking over losses) appear in our agent, and does it depend on domain | Domain flag in the framing log (A2) | S0 class record | K10, b10, d09; human weakest effect; LLM single-author scenarios | Ruggeri 17-item set plus 4 domain scenarios; per-contrast pass rate | Direction differs across domains in at least 2 of 4 | Low |
| B02.11-U12 | Which human lambda should the agent be judged against, and is the agent's lambda in range | Fixed audit protocol (symmetric plus loss-smaller) in the bench | logging | K01, K06, K07, d11; contested human baseline | Tanaka list, both designs, PT fit check; lambda per design | Both lambdas inside 0.5 to 2.3 and fit passes; otherwise flag the item class | Low |

## Open questions we cannot test on our bench yet

- **Tom et al. 2007 per-participant numbers** (mean lambda, correlation of neural and behavioural loss aversion). Needs the paywalled PDF or the OpenfMRI ds000005 data with subject-level files.
- **Frontier Claude with thinking toggled on and off on Ruggeri items.** Needs a matched-token comparison on our bench. Ge et al. tested only Claude Haiku 4.5 (conversational). Blocked on bench item set U3.
- **Real tool-using agents learning from outputs.** Published work uses two older models with full feedback and temperature 1. Needs a bench item type with sampled tool results.
- **Loss-domain social games in LLMs.** Leads 2601.15312 and 2511.12319 were never opened. Needs reading, then a bench item pair.
- **Whether a caution gate helps decisions overall.** No outcome-level test exists; it needs items with a real cost of catastrophic choices.
- **Human lambda baseline for our use case.** The original Yechiam and Zeif and Brown re-analyses were not reopened (403). Needs a library copy.
- **GPT-5.1 interval misreport in Ge et al.** Needs the authors' corrected tables or code.
- **Token cost of the canonicalization step.** d03 did not measure it. Our U1 measures it.
- **Does restatement improve decision quality, not just consistency?** No ground truth in the published advice tasks. Needs EV-known items (U1, U2).

## Order to run

1. **U1 (neutral restatement).** Cheapest, largest measured effect (34.20% to 6.68%), and it settles whether a scaffold step beats an instruction at equal tokens.
2. **U2 (strip to structure).** Same item set as U1, one more arm. It shows whether the bias lives in the wording, and gives accuracy against a known best option.
3. **U4 (tally the log).** It is the case our agent actually faces (tool outputs), and the published evidence is thin; a positive result changes how we show history to the model.
