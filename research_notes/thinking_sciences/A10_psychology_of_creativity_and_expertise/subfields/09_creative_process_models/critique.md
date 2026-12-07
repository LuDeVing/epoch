# Critique, A10.09 Creative process models (cross-check)

## Re-opened numbers (confirmed from source text this session)
1. Sio and Ormerod (2009): d=0.29, CI 0.21-0.39, 117 effects, 3,606 people. Confirmed (a07).
2. Nieuwenstein et al. (2015): 55.17 vs 55.61 percent; trim-and-fill g=0.018. Confirmed (a16, a17).
3. Nguyen et al. (2026): about 13 distinct tasks (12 high-utility) vs 8; interestingness 0.81 vs 0.50; 96.67 percent. Confirmed. Correction: the "1.6x" holds for 13 vs 8 only; 12 vs 8 is 1.5x. Claims use "1.5 to 1.6".
4. Saghi et al. (2026): distance down 44.9 percent (0.361 to 0.231; 0.223 to 0.112), F(1,57)=37.59, p=4.39e-7. Confirmed (a25, b20, c01).
5. Sleep-time compute (2025): up to +13 percent and +18 percent. Confirmed (c06).
6. Baird et al. (2012): F(1,144)=4.99, p<.01 printed. Correction: F=4.99 with 1 and 144 df gives p about .03, so the printed "p<.01" is likely a typo or a different test. The eta squared .10 is also doubtful for that F (partial eta squared would be about .03). Treat the exact effect size as unreliable (a10).

## Not re-opened
Vul and Pashler (2007) numbers, Haase et al. (2025) numbers, Park et al. ReDNA counts, Jiang et al. similarity figures, Alavi Naeini counts. They stay as recorded, from first-pass reading. Haase's arXiv lookup returned no usable result.

## Contradictions and tensions
- Sio and Ormerod say incubation helps (d=.29, no bias found); Vul and Pashler and Nieuwenstein find nothing or only conditional effects. These do not clash fully: different tasks, and the meta-analysis was pre-2009, before replication-era checks. Nobody has re-run the meta-analysis with modern bias tests.
- Sio and Ormerod: low-load fillers beat rest, supporting covert work; Baird agrees. Wallas said hard tasks need full relaxation. Data point the other way (a06).
- Gilhooly rules out intermittent work; Yuan and Shen say insight needs conscious control. Different task types, same data.
- Wallas four vs five stages: Sadler-Smith, Wikipedia say five; textbooks four.
- Two copies of the same studies (a24/b23/c08, a25/b19-21/c01-02, a26/b22/c22) are one source each; independent counts above reflect that.

## Weak spots
- Csikszentmihalyi (1996) five phases (a19) were never opened; phase names and the 91-creator count are from memory. Do not use as established. Only Wikipedia and Glaveanu secondary mention.
- Eindhoven and Vinacke (1952) failure (a18) unopened, secondary via Gabora.
- Dodds et al. (2003) 29 of 39 is second hand.
- Dijksterhuis and Meurs (2006), Helie and Sun (2010), Kohn and Smith (2009) unopened.
- LLM evidence is mostly framing or coding scheme; no direct test of Wallas stages or incubation. Saghi is N=20.
- Several 2026 arXiv items (Chen and Zhang, Lin et al. hallucinations, Hu et al.) have no extracted numbers.
- c27 (sleep for memory) snippet only.

## GAPS
1. Does a delay, distractor, or fresh-context step improve an LLM on RAT or insight problems at equal tokens, and only after fixation? (No study found; our own test.)
2. Does a trigger-based divergence step (after a failed attempt) beat an unconditional one at equal tokens across models?
3. What are Csikszentmihalyi's five phases and his evidence (read the 1996 book or a chapter excerpt)?
4. Has the Sio and Ormerod meta-analysis been updated or re-tested for bias since 2015, and what do large preregistered incubation replications (Vul and Pashler follow-ups, many-labs) show?
5. Does explore-then-constrain (CreativeDC) replicate on other models and measure at equal tokens against best-of-N sampling?
6. Does sleep-time (offline) precomputation help creative or open-ended tasks, not only predictable-query reasoning?
7. Do LLM judges and humans agree on idea creativity across the stages (Tutone, CreativityPrism), so which metric to trust in our tests?
8. Do multiple-sample diversity methods (stratification, "be different") give more benefit than staged prompts at equal tokens (Ibrahim et al.)?
9. Eindhoven and Vinacke (1952), Dodds et al. (2003): what exactly did they find?

## Gap search results (gap searcher, 2026-12-07)
Evidence in evidence_d.jsonl (d01-d21). Rate limits (arXiv API 429, OpenAlex 429) and a 6-call WebSearch cap limited breadth.

1. LLM delay, distractor or fresh-context on RAT or insight at equal tokens: OPEN. Two searches and database queries found no study (d21). Nearest: Deng et al. 2026 (d11, d12) show LLM fixation and that a title-first, revise-to-differ format cuts it (slope 1.023 to 1.354, N=99 per arm). Our own test is still needed.
2. Triggered vs unconditional divergence: OPEN. ReDNA's divergence fires after repeated failure, but no run compares it with always-on divergence (d15, d16).
3. Csikszentmihalyi's five phases: CLOSED for names (preparation, incubation, insight, evaluation, elaboration; d01, d04); evidence base is 91 interviews with a self-selected sample (d02 secondary, d03 read). The book text was not obtainable (lending-only); the 91 and 14-Nobel figures remain secondary.
4. Meta-analysis update or large preregistered replication: OPEN (negative search, d10). Nothing found after 2015 that re-tests Sio and Ormerod for bias.
5. CreativeDC replication or best-of-N at equal tokens: OPEN (d14). Only two baselines, one model. Partial indirect support from Deng et al. (d12) on another staged format across models.
6. Sleep-time compute on creative tasks: OPEN (d17). Authors state it needs predictable queries.
7. LLM judge vs human agreement: PARTLY CLOSED. Moderate agreement, r=0.50 aggregate, 0.41 to 0.52 by judge (d18); pairwise novelty judging Spearman 0.80 on 30 items (d19). Practical rule recorded in K26. Agreement "across stages" was not tested by anyone.
8. Diversity methods vs staged prompts at equal tokens: PARTLY CLOSED (d13). Among diversity methods, a stand-out instruction and one-call stratification win on diversity per token; the study has no staged-prompt or best-of-N arm, so the head-to-head with staging remains open.
9. Eindhoven and Vinacke (1952), Dodds et al. (2003): PARTLY CLOSED. 1952: observation of painters, no support for discrete stages, loops; N and statistics not obtained (d07, d08). Dodds: 29 of 39 experiments significant, qualitative vote count; Sio and Ormerod say that review found findings too divergent (d05, d06). Primary texts not opened.

New claims K19-K26 added; K01, K03, K04, K06, K11, K12, K13, K15, K16, K18 got extra evidence ids; K04 and K11 text corrected. Correction to earlier note: the arXiv paper "Enhancing Diversity of LLM-Generated Educational Tasks" (2512.23601) is CreativeDC itself.
