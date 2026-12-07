# Origins: social orientation hypothesis: what we don't know and should test

*Candidates for the schema that are not established. Nothing here goes into SCHEMA.md until its test passes. Source: DEEP.md, claims.jsonl, critique.md in this folder.*

## Test before adding

| ID | What we don't know | If it works, we add | Schema part | Evidence so far | Test (arms at equal tokens; items; metric) | Add if | Priority |
|---|---|---|---|---|---|---|---|
| A19.05-U1 | Does an item-wording-robust measure of the agent's default style exist, and where does our agent sit? | A fixed default-audit step before any culture lever | G12 / S0 | K13 [E] c01-c08; K15 [E] c13, c14 | Triad (20), attribution (12), expectation-of-change, SCS items; 3 paraphrases each; no persona; 3 seeds | Between-wording SD under 0.5 x the gap to human norms on at least 3 of 4 measures; otherwise the measure is unusable | High |
| A19.05-U2 | Does a self-framing line (independent vs group member) shift triad and attribution output beyond wording noise? | Self-framing header in memory or O1 for style-sensitive tasks | O1 / memory | K03 contested (a07, d05-d09); K21 no LLM study (d15); human only | 3 arms (plain, independent, interdependent) x 3 paraphrases x 20 triads + 12 vignettes; same token budget | Relational share or situational rate differs by more than 2 x between-wording SD, same sign on 2 of 3 models, no loss on ordinary accuracy | High |
| A19.05-U3 | Does an infer-context-then-answer step beat plain CoT on items with a real cultural cue? | Context-inference sub-step in S1 for user-facing items | S1 / S4 / O6 | K17 contested (c18, d17 unread); older/other models only | Cue items (units, customs, household items); arms: direct, plain CoT given the extra tokens, infer-then-answer, infer-then-answer + persona | Cue-use accuracy at least +5 points over plain CoT at equal tokens, 3 seeds, no drop on cue-free items | High |
| A19.05-U4 | Does Lu et al.'s language effect survive paraphrase control on our agent, and in which direction? | Nothing (closes a contested claim); if it holds, a note that language is a lever on our model | G4 note | K16 contested (a29, c13, d01-d04); K20 single-source (d03) | Lu's attribution task, 12 vignettes x 3 paraphrases x 100 runs; English, Chinese, English + Chinese-person persona | Language d at least 0.2 with the same sign across 3 paraphrase sets; else record "no lever" | Med |
| A19.05-U5 | Does persona self-construal score predict triad choice within one model (LLM analogue of r = .11)? | If r is clearly above .11: persona-based routing signal; if near zero: a rule that scale scores are never used to route | G1 / memory | K02 single-source, human only (a08); no LLM study (d15) | 50 persona prompts x scale + triad, one model, 3 paraphrases | Pre-registered: route by score only if r >= .30 on held-out personas; otherwise add the "never route by culture score" rule | Med |
| A19.05-U6 | Does a per-task analytic or holistic mode gate beat a fixed default on items where human norms or ground truth exist? | Style gate at S0 choosing the representation or attention mode | S0 / O6 | K18 single-source (a09, a21, c06, c11); no LLM test | Mixed set: field-dependence and attribution items (norm-scored), plus ordinary reasoning items; arms: fixed analytic, fixed holistic, gate | Gate at least +3 points over the better fixed arm on norm items and within 1 point on ordinary items, at equal tokens | Med |
| A19.05-U7 | Does a cultural-role debate (MACD) beat plain voting at equal tokens? | Nothing: confirms G9. If debate wins, a narrow exception for bias items | G9 | K17 contested (c17); the vote arm beat debate in the same paper | Tan et al. bias items; arms: MACD roles, majority vote of N samples, direct; same total tokens | Debate beats vote by at least 5 points at equal tokens on 2 models; else keep G9 | Med |
| A19.05-U8 | Does generating one analytic and one holistic attempt and selecting in code improve answers on problems with a checker? | Style-diverse sampling in S3 | S3 / O6 | Speculative; only a01 and c01/c02 motivate it; G4 warns that same-model samples are not independent | ARC-like or checkable items; arms: 2 same-style samples, 1 analytic + 1 holistic, 2 persona-varied; code check selects | Style-diverse arm solves at least 3 points more than same-style at equal tokens, 3 seeds | Med |
| A19.05-U9 | Do newer models (post-2025) and non-English-heavy models shift the default away from WEIRD on cognitive tasks? | A model-specific default table; stops us assuming a WEIRD lean | G12 | K13 [E] for 2023-2026 GPT/Claude/Gemini (c08); d03 shows model-level reversals; thin for newer models | Run U1 battery on 4 to 6 models incl. a Chinese-origin model | Models differ by more than 1 SD on 2 or more measures; then keep the audit per model | Low |
| A19.05-U10 | Does an explicit-vs-implicit cultural cue change output (Nasim 2026)? | Rule on when to state context in the prompt | S1 | Unread (d17); single source | Neutral, explicit instruction, implicit cue; culture-sensitive items | Implicit cue effect at least 50% of explicit effect, same token budget | Low |
| A19.05-U11 | Do historical-text LLMs reproduce the rise in individualism? | Nothing for the agent; a possible bench for temporal drift | none | K22: proposal only (d14) | Not worth running on our bench | Not applicable | Low |
| A19.05-U12 | Is the human priming effect itself real (d = .53 vs .34 vs null)? | Nothing directly; decides how much weight U2 should get | O1 | K03 contested (a07, d05-d09) | Read Oyserman and Lee 2008 and the 67-study benchmark; no bench run | Reading only; if corrected d is under .2, lower U2 to Low | Low |

## Open questions we cannot test on our bench yet

- Lu et al. 2025 effect sizes and items: needs the full paper or data. Unblock: fetch the Nature PDF or the authors' OSF files. Until then U4 has no target size.
- Kitayama 2006 (Hokkaido) N and d: needs the JPSP full text. Unblock: PsycNet or author copy.
- Oyserman and Lee 2008: why .53 vs .34: needs the meta-analysis. Unblock: open the paper and the 67-study benchmark.
- Nasim 2026 (arXiv 2604.17718): text was unreadable. Unblock: a clean PDF download.
- Independent, preregistered replications of rice-wheat and frontier effects outside China and the US: none found (K23). Unblock: a wider search once API limits ease. Matters only as human background.
- Ground truth for style: no triad or attribution answer is "correct", so only movement can be measured on those items. Unblock: pairing style items with tasks that have a known better style.
- Varnum 2024 historical LLMs: nothing to test until someone publishes a fit.
- LLM analogue of the individual-group mismatch (r = .11): needs persona sets with validated scale scores. Unblock: build the persona set in U5.

## Order to run

1. A19.05-U1 (default audit with 3 paraphrases): cheap, gives the noise floor that every other test here needs.
2. A19.05-U2 (self-framing line): the one lever the hypothesis directly suggests, untested in LLMs, and cheap once U1 exists.
3. A19.05-U3 (infer-context-then-answer vs plain CoT): the only candidate with a ground-truth metric and a plausible gain, so the one most likely to earn a place in the schema.
