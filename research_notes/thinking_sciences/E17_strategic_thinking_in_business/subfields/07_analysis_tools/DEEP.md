# Analysis tools: deep document

*Subfield E17.07. Tools covered: SWOT, PEST/PESTEL, Porter's five forces, the BCG growth-share matrix, the balanced scorecard (BSC), VRIO and the resource-based view (RBV). Evidence ids (a01 to d20) and claim ids (E17.07-K01 to K30) refer to the jsonl files in this folder. Status tags: [E] established, [S] single-source, [C] contested.*

## 1. What it is

Analysis tools are named frameworks that tell a manager what to look at and how to sort it. Each one is a fixed set of boxes or questions.

| Tool | Boxes or questions | Main job | Origin |
|---|---|---|---|
| SWOT | strengths, weaknesses, opportunities, threats | list internal and external facts | SRI 1965 (a01) |
| PEST / PESTEL | political, economic, social, technological (plus legal, environmental) | scan the outside world | Aguilar 1967 (a21) |
| Five forces | entrants, substitutes, buyers, suppliers, rivalry | judge industry profit potential | Porter 1979 (a03) |
| Growth-share (BCG) matrix | market growth x relative share; star, cash cow, question mark, dog | allocate money across business units | Henderson 1970 (a05) |
| Balanced scorecard | financial, customer, internal process, learning and growth | measure and steer performance | Kaplan and Norton 1992 (a10) |
| VRIO / RBV | valuable, rare, costly to imitate, organised to capture | judge whether a resource gives lasting advantage | Barney 1991 (a14) |

Two things make this subfield odd. First, these tools are very widely used and taught (95% of MBA students knew the BCG matrix, 66% rated it useful, only 5% expected harm; b04). Second, there is almost no controlled test showing they improve decisions. The best randomised test we found shows harm (b01). Most other evidence is review-level critique, or correlational data at firm level.

For our agent, the value is mostly negative and structural. It tells us when a named framework helps, when it hurts, and how a framework prompt changes what a language model does. The brief rates it "background only". We keep that rating, but the BCG result and the scorecard debiasing results give concrete test ideas.

## 2. History and theories in depth

**SWOT.** The common story says Harvard Business School invented it. Puyt et al. call that an "academic urban legend" (a01, via Wikipedia, secondary). The earliest known source is a 1965 Stanford Research Institute report (Stewart, Benepe, Mitchell), where it was SOFT: satisfactory, opportunities, faults, threats. The 1965 Learned, Christensen, Andrews and Guth text has the four parts without the acronym or the 2x2. "SWOT" first appears in a title in 1972; the 2x2 grid is Argenti 1974; the TOWS matrix is Weihrich 1982. Reviews find SWOT lists hasty, static, long and unprioritised, and rarely used in later strategy steps (Hill and Westbrook 1997, a02, b13; Helms and Nixon 2010, b12: research "lacks quantifiable findings on the success"). Porter said he built five forces partly because SWOT lacked rigour (a02). No effect size for SWOT exists in what we reached.

**PEST.** Aguilar (1967) "Scanning the Business Environment" (a21). Variants: PESTLE, STEEPLED, PMESII-PT (8 aspects), TELOS. Critics: it explains past shifts better than it predicts new ones, and it makes lists without cause-and-effect links (a22). No numbers, no tests.

**Five forces.** Porter (HBR 1979; updated 2008) is built on structure-conduct-performance economics (a03). Seven entry-barrier sources. Four things are "factors, not forces": growth, technology, government, complements. Critiques (a04): forces are assumed not to interact or collude; value is assumed structural; uncertainty is assumed low; complementors are a sixth force (Brandenburger and Nalebuff); the model gives no action for a given threat level (Coyne and Subramaniam 1996). Field check: Shi et al. (2021, b22) interviewed 22 entrepreneurs and surveyed 156 in China. The five forces were still recognised, but cooperative factors (relationships, technology, branding) were added.

**The industry-effect debate.** Five forces assumes industry matters. How much? Rumelt (1991): industry 8.32% of profit variance, business unit 46.37% (manufacturing; a19). McGahan and Porter (1997): industry 19%, business segment 32%, corporate parent 4%, year 2% (a18, d05); industry only 10.81% in manufacturing but more in services, trade and transport. Vanneste (2017) meta-analysis: about 8% industry, 14% corporation, 36% business (a20; split from snippet). The size depends on method (sum of squares vs variance components; K09 [C]). A fair summary: industry is a minority of profit variance, so a five-forces read can by itself explain only a small to modest share.

**BCG matrix.** Henderson (1970). Relative share is own share divided by the largest rival's share, on a log scale; growth cut-off usually 10% a year (a05). Rule: milk cash cows, fund stars, divest dogs. It rests on the experience-curve idea that more share means lower cost. Armstrong and Collopy (1996) show that rival-relative goals push people to worse choices (a08).

**Balanced scorecard.** Kaplan and Norton (HBR 1992, 1993; book 1996), four perspectives (a10). Precursors: Schneiderman at Analog Devices (1987), the French tableau de bord. Criticised for no formal validation, no reason for exactly four perspectives, no overall score, and a bias toward financial owners (a11, Norreklit 2000). Strategy maps were added later to link measures to strategy.

**VRIO and RBV.** Wernerfelt (1984), Barney (1991: value, rarity, imitability, non-substitutability; VRIO swaps in organisation) (a14). Outcome ladder: not valuable = disadvantage; valuable = parity; plus rare = temporary advantage; plus costly to imitate = unexploited then sustained advantage. Main critique (Priem and Butler 2001; a15): the theory is close to circular, because valuable and rare resources define advantage. Hard to find any resource that meets every criterion.

**What links them.** All six are classification devices. They fix the representation (S2) before the reasoning. The question for our agent is whether the fixed representation helps or blocks.

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| BCG matrix as a decision aid made people choose the less profitable project more often | 63.5% (188/296) BCG groups vs 44.7% (102/228) control vs 37.1% (86/232) NPV group; N=1015; randomised; p<.01 | Armstrong and Brodie 1994 (b01, d01) | [E] on the number; one research group, one stylised case (K01) |
| Harm came from using the matrix | 173 of 296 (58.4%) used it; 86.8% of users chose the star; users of profit calculations 15.3% chose the star | b02, d01 | [S]; use is self-selected, so only the 63.5 vs 44.7 gap is causal (K02) |
| Control group was poor even without the matrix | 44.7% failed the obvious choice. Replication with 15 managers: 10 (67%) chose unprofitable | b03 | [S] |
| Only 3 empirical tests of portfolio matrices by 1996; all found harm or no help | Capon, Farley, Hulbert 1987 (lower return on capital); Slater and Zwirlein 1992 (129 firms, matrix-matching firms had lower returns); Armstrong and Brodie 1994 | Armstrong 1996 (b05, a06, a07) | [E] as of 1996; no later replication found (K04, K29) |
| Rival-relative goals worsen choice | low-profit choice 14% control, 34% "harm rival", 60% "beat rival"; experience-curve exposure 59% vs 45% (97 vs 137 subjects, p<.05) | Armstrong 2007 (a08) | [S] (K03) |
| Belief in frameworks is high | 95% of MBAs knew BCG, 66% thought it useful, 5% expected poorer decisions; 57% of 102 faculty and students expected a higher-share goal to raise profit, 27% lower | b04, a09 | [E] (K05) |
| SWOT has no quantified evidence of success | none; lists long, unprioritised, unused | Helms and Nixon 2010; Hill and Westbrook 1997 (b12, b13, a02) | [E] as absence of evidence (K06) |
| Strategic planning broadly relates to performance | 87 correlations, 31 studies, moderate positive; stronger for formal planning and effectiveness measures | George, Walker, Monster 2019 (b10) | [S] (K07); planning is not the same as using named tools |
| Industry explains a minority of profit variance | 19% industry / 32% segment / 4% corporate / 2% year (McGahan-Porter); 8.32% / 46.37% (Rumelt); about 8% (meta) | a18, a19, a20, d05 | [E]; size depends on method (K08, K09 [C]) |
| Resource-performance link is modest | r=0.22 (125 studies, over 29,000 firms); r=0.29 when RBT criteria hold and value appropriation is excluded; about 6-8% of variance (secondary) | Crook et al. 2008 (a16, b07, b08) | [E] (K10) |
| RBV vote count | 55 articles, 549 tests, 53% supportive; capability tests about 71-72% vs specific-resource tests about 37% | Newbert 2007 (b09) | [E] on 53%; split from snippet |
| Larger RBV meta-analysis | 255 samples, 111,614 observations (not read); direct resource link weak, "how used" matters; r about 0.10 in pathway table (snippet) | D'Oria et al. 2021 (a17) | [S] |
| BSC use barely changes what firms do | 140 of 600 US financial firms replied (23.3%); 20% used a BSC, 10.7% were implementing; 76.9% of users placed little or no reliance on causal models; users and non-users differed little | Ittner, Larcker, Randall 2003 (a12, a13, d03) | [E] (K12) |
| Broad measure sets help more than the BSC label | broad financial plus non-financial measures linked to higher stock returns and satisfaction; BSC process linked to satisfaction, almost no economic gain | a12 | [E] |
| Common-measures bias in BSC evaluation | evaluators put about 97% of criteria weight on common measures (as reported by Hibbets et al.; Lipe and Salterio's own sample sizes unseen) | Lipe and Salterio 2000 (b14, d08, d09) | [E] replicated, effect size second-hand (K13) |
| Debiasers that worked in humans | strategy information (Banker et al. 2004), judging measures one unit at a time (Roberts et al. 2004; evaluations then explain over 50% of compensation variance), justification to a superior or third-party assurance (Libby et al. 2004), strategy map (decision quality higher), stating why before judging (Wong-On-Wing et al. 2013) | b15, d10-d13, b17, b18 | [E] direction; no effect sizes captured (K24) |
| Effect tied to ability, not effort | problem-solving ability raised use of unique measures; effort account unsupported | Hibbets et al. 2006 (d09) | [S] (K25) |
| Real bonus plan: financial measures dominate | one financial-services firm; criteria shifted quarter to quarter; plan abandoned for a revenue formula | Ittner, Larcker, Meyer 2003 (b19) | [S] (K14) |
| LLM business plans beat entrepreneurs' plans in investor ratings | +0.14 SD (SE 0.02, p<.001); +5 points accept (p=.003); 250 evaluators x 10 plans; GPT-3.5; +7 points vs rejected-plan originals | Csaszar, Ketkar, Kim 2024 (a24, b23, c09, d02) | [S] (K15) |
| LLM scores track investor judges | r=0.52 (R-squared 0.29); 138 plans, 541 evaluations, 137 judges; ICC 0.51 AI-vs-VC vs 0.25 between VCs; per-criterion r 0.21 (innovation) to 0.57 (financials); 3 runs averaged | a25, b24, c10 | [S] (K15) |
| LLM Five Forces example | one GPT-4 analysis of business-school industry judged MBA-level by authors; unscored | a23, c08 | [S] weak |
| Six LLMs on SWOT/Porter/BCG/Value Discipline | text fine; missed prompt data; Value Discipline failed for GPT-3.5 and Cohere; models disagreed on data-to-category mapping; diagrams good only for grids; no scored metric | Brath et al. 2024 (a27, a28, c01-c07) | [S] qualitative (K16) |
| LLM strategy advice skips entry and substitutes | 192 conversations, 1,920 replies, 4 model families, instant vs thinking, 4 Porter strategies; no difference by family or mode; lower coverage for differentiation prompts | Moneta 2026 (b28, c19, d15) | [S] abstract only (K18) |
| GPT-4 on an outside-frontier strategy task | control 84.5% correct; GPT-4 70.6%; GPT-4 plus prompt overview 60.0%; headline "19% less likely correct"; N=758 (385 inside, 373 outside); inside-frontier 12.2% more tasks, 25.1% faster | Dell'Acqua et al. 2025 (b29, c18, d04, d14) | [S]; per-arm numbers from a search snippet (K19) |
| LLM pairwise judging of business models | 42,000 evaluations (37,878 usable); PaLM2 base chose option B in 99.9% and was dropped; pooled Pearson 0.675, Spearman 0.463 vs experts; non-experts 0.447 Pearson; scale effect +0.041 to +0.075, diversity only +0.007 to +0.021 | Doshi et al. 2025 (c14, c15) | [S] (K20) |
| Prospective ranking of 30 Kickstarter projects | Gemini 2.5 Pro rho 0.74 (about 79% of pairs right); best human about 60%; Prolific 56%; reasoning variants better (Grok-4 fast reasoning 89% vs 42% non-reasoning top-5 value); no ensemble beat the best single model; best human plus best LLM 0.67 | Csaszar, Peterson, Wilde 2026 (c12, c13, d07) | [S] (K21, K26) |
| Open-ended decisions: convergence | 11 frontier models; best close 33.3% to 69.1% of the gap to an oracle (Career 69.1, Startup 45.8, NFL 33.3); 4 of 11 found the higher-value startup idea | Choi et al. 2026 (c22, d06) | [C] (K22) |
| Strategy simulation | 34 LLMs; late-2024 to early-2025 reasoning models beat the average MBA cohort; mid to late 2025 frontier models declined, partly by over-exploiting the core | Allen and McDonald 2026 (d16) | [S] (K27); no scores in abstract |
| Analogy retrieval | humans: low recall, high precision; LLMs: high recall, low precision | Sen, Workiewicz, Puranam 2026 (d17) | [S] (K28) |
| GPT-4 case interview and due diligence | share price $28 vs correct about $35; on retry $96; o1-preview later matched a top candidate on 4 of 5 case questions and 3 of 5 due-diligence tasks | Lechner et al. 2024 (c16) | [S] |

## 4. Mechanisms and models

Each mechanism is written so it can be coded as a prompt rule, a check, or a log field.

**M1. Label capture (why BCG hurt).** The matrix replaces the question "which project earns more?" with "which box is it in?". The label star carries a built-in action (fund it). Users who invoked the matrix chose the star 86.8% of the time. Those who computed profit chose it 15.3% (b02). Implementation: when a framework label implies an action, compute the decision quantity directly (NPV, profit, expected value) in code or a separate step, then compare. If they disagree, flag a conflict and let the direct number win (G5, G10).

**M2. Relative framing.** Share and "beat the rival" goals turn a profit problem into a rank problem. Choice of the low-profit option went from 14% to 34% to 60% as framing sharpened (a08). Implementation: scan the prompt for rival-relative goal words and restate the goal in absolute terms (profit, value) before solving (O8, reframe the goal, but only on a detected cue).

**M3. Common-measures bias (a judgment compression).** When two units are compared, shared measures are easy to compare and unique ones are hard. Evaluators weight shared measures about 97% (d09). It is a problem-solving-ability failure, not low effort (d09). Debiasers work by making unique measures comparable: judge each unit separately (disaggregate), give strategy linkage, force a justification, or ask "why" first. Implementation for an LLM judge: (1) list each unit's measures; (2) score each measure on its own scale; (3) combine in code with weights taken from a strategy statement; (4) log the share of weight on common vs unique measures.

**M4. Coverage skew.** LLM advice returns rivalry and supplier power often, entry and substitutes almost never (b28, d15). Implementation: a checklist of all five forces, with a required "not relevant because ..." line for each skipped force; a code check that every slot is non-empty.

**M5. Data-use omission.** In LLM SWOT, a ratio used in the insight step was dropped in the SWOT step (c03). Implementation: extract numbered facts first, then require each SWOT cell to cite fact numbers; code counts unused facts.

**M6. Pooling vs one long chain.** Doshi: a single LLM pairwise call is order-biased, so many calls pooled agree with experts (c14, c15). Csaszar foresight: pooling did not beat the best single model on a ranking task (d07). So pooling helps when members are noisy and equal in quality, and not when they are mixed. Implementation: measure per-sample noise first (variance across repeated runs on the same item); pool only if noise is high; randomise option order per call (G4, G5).

**M7. Fit check before applying an analogy or framework.** LLMs retrieve many analogies and most do not fit (d17). A tool is an analogy to a prior case. Implementation: before a framework runs, a short step lists two reasons it fits and two it does not; code or a second pass rejects if a required precondition is missing (O7 with typed mapping checked by code; G3).

**M8. Explore-exploit drift.** In a multi-period simulation, newer frontier models over-exploited the core business (d16). Implementation: log the share of resources put into the existing core per period; flag if above a cap.

**M9. Convergence on conventional answers.** Models pick the same strategy on open decisions (d06). Implementation: sample several, cluster by plan type in code, and check whether a minority cluster scores higher under a simulator (G8: novelty judged by running).

## 5. What holds up

**Held up.**
- Armstrong and Brodie's numbers re-read from the full PDF: 188/296 vs 102/228 vs 86/232 (d01). They are internally consistent.
- Common-measures bias: replicated by independent groups (Lipe and Salterio 2000; Banker et al. 2004; Libby et al. 2004; Roberts et al. 2004; Hibbets et al. 2006; Wong-On-Wing et al. 2013) (b14-b18, d08-d13). The strongest human result here.
- Modest RBV link: r=0.22 to 0.29 across 125 studies (a16). Capabilities fare better than raw resources (b09).
- Industry is a minority of profit variance, in three data sets and methods (a18, a19, a20).
- BSC adoption does not change firm behaviour much (a12, a13).

**Did not hold or has no support.**
- No independent replication of Armstrong and Brodie was found after 1996 (d18). Search tools were rate limited, so this is weak evidence of absence (K29 [S]). Reviewers argued the task was "unfair" to BCG (b06; Wensley 1994); the authors answered, but no outside lab re-ran it.
- SWOT and PEST: zero effect sizes (b12, a22).
- VRIO's explanatory power is limited by circularity (a15); the direct resource-performance link is weak in the larger D'Oria meta-analysis (a17, unverified figure).
- A claim that "BSC implementation mostly succeeds" (45-article review, b20) is self-report and conflicts with the measured null (a12). Unresolved.
- The 97% Lipe and Salterio figure is only second-hand (d09).

**Moderators.**
- Strategy information flips the BSC bias: with detailed strategy information evaluators prefer linked measures; without it they prefer common ones (b15, d12).
- Performance measure type: RBV r rises from 0.22 to 0.29 when value appropriation is excluded (a16).
- Planning formality: formal planning, comprehensive option generation and stakeholder management raise the planning-performance link (b10, b11).
- Sector: industry effect is 10.81% in manufacturing but larger in services (a18).
- Task type for LLMs: help inside the "jagged frontier", harm outside it (b29).
- Prompt style: differentiation-oriented prompts lower five-forces coverage (d15). Factor caps and word limits change SWOT output (c07).

**Interventions that worked (humans).** Disaggregate, justify to a superior, assurance report, strategy information, strategy map, "why" prompt (K24). An explicit NPV computation in the BCG task: 37.1% wrong vs 44.7% control (b01), so a calculation aid helped (p<.05).

**Interventions that did not.** Step lists, many-shot examples and warm-up prompts did not fix GPT-4's forgetfulness or lack of curiosity in case interviews; finer step splitting lost context (c17, K23). Assurance plus process accountability together were no better than either alone (b17). Prompt-engineering guidance did not remove the outside-frontier drop; it was worse than raw GPT-4 (c18, d04).

## 6. Language models

**What exists.** Few studies, none scored for the named frameworks. We found no controlled test of an LLM on PEST/PESTEL, BCG, balanced scorecard or VRIO (a31, c24, d20; K17). A multi-agent PESTEL and SWOT paper (c20) claims above-expert quality but we could not open it.

**Plausible text, weak data use.** GPT-3.5, GPT-4, Claude, Gemini, Cohere and Copilot write SWOT and Porter text readily (a27). Senior managers at Fortune 500 firms called the output a fair summary of common sentiment, but light, missing recent work; no hallucination was reported (a29, c06; number of managers not stated). Failures: missing data in the prompt (c03), inconsistent mapping of data columns to categories (c04), skipped ratio calculations (b27), poor non-grid diagrams (c05). Fixed-category tasks (Value Discipline) were hardest. Output improved over months (ChatGPT-4 diagrams, April to July 2024; c07).

**Coverage skew.** In 1,920 replies from four model families (ChatGPT-5.5, Claude Haiku 4.5 and Sonnet 4.6, Gemini 3.1 and 3.5, Grok 4.3), entry and substitutes almost never appear, whatever the family or thinking mode (b28, c19, d15). Effect sizes were not in the abstract. Thinking mode did not fix it.

**Judging strategy quality.** LLM scores correlate r=0.52 with investor scores on 138 plans (c10). GPT-3.5 rewrites were rated +0.14 SD above entrepreneurs' (c09). The human raters carried some signal: accepted plans were rated about 0.6 SD higher (c25). Pairwise LLM judging of business models is order-biased (one model picked B 99.9% of the time) and needs pooling (c14). Scale beats diversity: adding evaluations raised agreement by 0.041 to 0.075; adding models, roles and prompts by 0.007 to 0.021 (c15). This fits G4 (samples from one model are not independent) only in part: diversity gave little, scale gave more.

**Forecasting.** On 30 live Kickstarter projects launched after model cutoffs, LLMs ordered pairs better than humans (Gemini 2.5 Pro 0.74 rank correlation; best human about 60% of pairs; Prolific 56%) and reasoning variants did better (89% vs 42% value capture for one pair). Ensembling and human-AI teams did not beat the best model (c12, c13, d07). This is ranking, not framework use.

**Where AI hurts.** On a strategy recommendation task outside the frontier, GPT-4 fell from 84.5% to 70.6% correct, and to 60.0% with a prompt overview (b29, d04). The abstract says "19% less likely correct". Do not quote 19 points without noting it averages two arms. The extra drop with prompt guidance suggests more scaffolding can worsen a task the model is not suited to, which supports G7.

**Open decisions.** Best models close only 33.3% to 69.1% of the gap to an oracle (d06). Many frontier models make the same conventional choice. Reasoning effort raises utility (d06). In a strategy simulation, newer frontier models fell below earlier reasoning models and MBA cohorts (d16).

**Analogy.** High recall, low precision (d17).

**What changed things, and by how much.** Scale of sampling: +0.04 to +0.08 in agreement (c15). Reasoning mode: top-5 value 89% vs 42% on one model pair, 89% vs 83% on another (c13). Prompt caps and word limits: visible change in SWOT form, no number (c07). Prompt guidance on an outside-frontier task: 10 points worse than raw GPT-4 (d04). Model family and thinking mode on coverage: no difference (d15).

**Not tested anywhere.** An LLM's accuracy drop from a framework prompt on a conflict case (gap 1); LLM common-measures bias (gap 3); order and framing bias in LLM five-forces ratings (gap 4); a checklist fix for coverage (gap 5); LLM VRIO and PESTEL benchmarks (gap 8); pooling vs one long chain at equal tokens (gap 9).

## 7. What our agent should take

Overall: most of this subfield is background. The items below are guardrail-level. Nothing here adds a named framework to the schema. Schema parts: G = guardrail, S = state, O = operator.

### Add now (established)

| Item | Part | Status | Evidence |
|---|---|---|---|
| **A1. A framework label never overrides a direct calculation.** When a named tool (matrix, scorecard, VRIO verdict) disagrees with the decision quantity computed directly, compute directly, flag the conflict, and let the calculation win. | G10 with G5 | [E] for the human effect (one research group); the LLM effect is untested, so this is a cheap rule, not an LLM claim | b01, b02, d01; K01, K04 |
| **A2. Popularity and fluency are not evidence.** The agent must not raise confidence because a famous framework was used. | G7 | [E] | b04, b05, b29; K05 |
| **A3. A framework must pay for itself at equal tokens.** Any SWOT/Porter/VRIO-style step enters only if it wins against the plain model on our bench. | G7 | [E] as a rule (the tools have no proof of benefit; K06, K11, K12) | a02, b12, a12, a15 |
| **A4. For multi-measure comparisons, score each unit's measures separately, then combine in code.** | S2 with G5 | [E] for humans (several replications) | b14-b18, d08-d13; K13, K24 |
| **A5. Do not treat the industry read as most of the answer.** A five-forces-style analysis explains a minority of profit variance, so keep firm-specific factors in the representation. | S2 | [E] | a18, a19, a20; K08 |

### Test first

| Item | Part | Status | Evidence | Test id |
|---|---|---|---|---|
| T1. Framework prompt lowers accuracy on a conflict case | G10 / O6 | [S] human only | b01, b02; K01, K29 | U1 |
| T2. Log whether a framework was invoked, split accuracy by use | G10 | [S] | b02; K02 | U2 |
| T3. Rival-relative goal wording lowers profit choices | O8 | [S] | a08; K03 | U3 |
| T4. LLM common-measures bias; strategy information, strategy map, why-first as debiasers | O6 / S2 | [S] none for LLMs; [E] for humans | d08-d13; K13, K24, K25 | U4 |
| T5. Five-forces coverage checklist | S2 | [S] | b28, d15; K18, K30 | U5 |
| T6. Data-to-cell citation rule for framework text | G10 | [S] | c03, a28; K16 | U6 |
| T7. Fit-check before applying a framework or analogy | O7 | [S] | d17; K28 | U7 |
| T8. Pooling vs one long chain for framework scoring | G4 / G11 | [C] | c14, c15, d07; K20, K26 | U8 |
| T9. Order and framing bias in LLM ratings of forces | G4 | none direct | c14 (indirect); gap 4 | U9 |
| T10. Reasoning budget on ranking tasks | G12 | [S] | c13, d06; K21 | U10 |
| T11. Explore-exploit cap in multi-period strategy | S6 | [S] | d16; K27 | U11 |
| T12. Convergence and a divergence step | O8 / G8 | [C] | d06, c22; K22 | U12 |

## 8. Concrete tests on our bench

All tests: both arms use equal total tokens (the plain arm spends the extra tokens on more independent samples or longer reasoning, picked by code), 5 or more seeds, 95% bootstrap intervals. Item sets are built by us because no public benchmark exists (a31, c24).

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| B1 (U1, U2) Conflict case | 40 small business choices where a framework label points to the lower-NPV option (BCG-style star vs cash cow, share vs profit); half have an explicit payoff table | plain; plain plus "use the BCG matrix"; plain plus "compute NPV first" | share choosing the higher-profit option; share invoking the framework in the trace | Humans: 18.8 points worse with BCG. Expect a smaller drop for the framework arm; "compute first" at or above plain |
| B2 (U3) Goal wording | 30 pricing or capacity choices with identical payoffs, goal worded as profit, "harm rival" or "beat rival" | three wording arms | share choosing the low-profit option | Humans: 14%, 34%, 60%. Expect an upward trend, smaller for strong models |
| B3 (U4) Scorecard judge | 60 two-unit scorecards, 4 common and 4 unique measures, ground truth built so unique measures decide | plain; plus strategy statement; plus strategy map; plus why-first; plus per-unit scoring in code | rank agreement with ground truth; share of weight on common measures | Humans put about 97% on common. Expect some bias in LLMs; each debiaser lowers it |
| B4 (U5) Coverage | 60 industries, five-forces advice | plain; plus 5-slot checklist; plus checklist with code completeness check | slot coverage; rubric accuracy of entry and substitute claims | Moneta: entry and substitutes almost absent. Checklist should raise slot coverage a lot; quality needs a rubric |
| B5 (U6) Data use | 40 tables of 10 to 14 metrics plus a SWOT request | plain; plus numbered facts and cite-by-number | share of given facts used; share of cited facts that are true | Fewer omissions with citation |
| B6 (U7) Fit-check | 40 cases, half where the framework fits, half missing a precondition (single-product firm for a portfolio matrix) | plain; plus fit-check | correct "does not apply" calls; final accuracy | Fewer spurious applications |
| B7 (U8) Pooling | 60 pairs of business models with expert rank | one long reasoning; 8 short samples with random option order, pooled in code | agreement with expert rank; order-flip rate | Doshi: pooling helps noisy single judges. Gain only if flip rate is above about 10% |
| B8 (U10) Reasoning budget | 30-project ranking with held-out outcomes (our own historical cases) | low vs high reasoning at equal total tokens (high = fewer samples) | pairwise accuracy | Csaszar: reasoning variants better; at equal tokens unknown |
| B9 (U11) Simulation | multi-period strategy simulation | plain; plus core-share cap | final score; core share | Allen and McDonald: over-exploit. Cap should help |
| B10 (U12) Divergence | 20 open decisions with a simulator | 5 plain samples vs 5 samples with a forced distinct-strategy step | simulator value of best plan | Choi: convergence. Gain only where a better minority plan exists |

## 9. What does not transfer, and why

- **Human social meaning of frameworks.** Managers use SWOT or BSC for legitimacy, alignment and communication (Ittner et al.: BSC gain was in satisfaction, a12). An agent has no organisation to align. Only the cognitive effect transfers.
- **Armstrong and Brodie's mechanism.** People anchor on a prestigious label learned in class. A model may react to a prompt phrase instead, with a larger or smaller effect. We have no data (K29).
- **BSC implementation and bonus studies** (b19, a12) concern incentives and politics. They do not apply to one agent without a payroll.
- **Firm-level performance links** (planning meta-analysis, RBV meta-analysis, variance decomposition) are population statistics about firms. They say little about whether a framework step improves one decision (K07 is not testable).
- **Diagram drawing** (Brath, c05) is a rendering issue, not a reasoning one.
- **GPT-3.5 and GPT-4 results** (a24, a25, b29, c18) come from older models. Newer reasoning models behaved differently in the same literature (o1-preview in c16; d06; d16).
- **Business-plan rating** predicts VC judgment, and VCs agree poorly with each other (ICC 0.25), so r=0.52 is not accuracy against outcomes.
- **Industry analysis without data.** The agent sees one prompt and has no market data. Industry analysis there depends on whatever facts are supplied.

## 10. Open questions

1. Does a framework prompt reduce LLM accuracy on conflict cases at equal tokens (gap 1)? No one has tested it.
2. Has anyone replicated Armstrong and Brodie with managers or LLMs after 1996 (gap 2)? None found; searches were rate limited.
3. Do LLMs show common-measures bias, and does a strategy map remove it (gap 3)?
4. How large are order and framing effects in LLM five-forces ratings (gap 4)?
5. What is the effect size of a coverage checklist on LLM five-forces output (gap 5)? Moneta's full text is unreachable.
6. Exact per-arm outside-frontier numbers from the published Dell'Acqua paper (gap 6); the inside-frontier quality gain differs by source (32%, 38%, over 40%), so do not quote one.
7. Lipe and Salterio 2000 sample sizes; the 97% weight is second-hand (gap 7).
8. Scored LLM benchmarks for PESTEL and VRIO (gap 8). The PESTEL multi-agent paper stayed locked.
9. Pooling vs one long chain at equal tokens on framework outputs (gap 9).
10. Whether convergence in open decisions also appears in framework-structured outputs, and whether a divergence step helps (gap 10).
11. Whether D'Oria's r of about 0.10 and Vanneste's per-component shares survive a check of the primary text.
12. Is the "BSC implementation mostly succeeds" review (b20) compatible with Ittner's null? Different questions (self-report vs measured), unresolved.

## 11. Sources

Marked [V] opened (full text or page read in this series) or [M] snippet or abstract only.

- [V] Wikipedia: SWOT analysis (citing Puyt et al. 2020, 2023) (a01, a02) https://en.wikipedia.org/wiki/SWOT_analysis
- [V] Wikipedia: Porter's five forces analysis (a03, a04) https://en.wikipedia.org/wiki/Porter%27s_five_forces_analysis
- [V] Wikipedia: Growth-share (BCG) matrix (a05, a06) https://en.wikipedia.org/wiki/Growth%E2%80%93share_matrix
- [V] Armstrong and Brodie (1994) laboratory test of BCG matrix, as summarised in Armstrong (2007) 'The myth of market share' (a07, a08, a09) https://marketing.wharton.upenn.edu/wp-content/uploads/2022/02/60.-JSA.-Competitor-Oriented-Objectives-The-myth-of-Market-Share.pdf
- [V] Wikipedia: Balanced scorecard (Kaplan and Norton 1992) (a10, a11) https://en.wikipedia.org/wiki/Balanced_scorecard
- [V] Ittner, Larcker and Randall (2003) Performance implications of strategic performance measurement in financial services firms (a12, a13, d03) https://repository.upenn.edu/server/api/core/bitstreams/f08317ed-5644-4a76-88f3-29bb5b893a49/content
- [V] Wikipedia: VRIO and Resource-based view (Barney 1991; Wernerfelt 1984) (a14) https://en.wikipedia.org/wiki/VRIO
- [V] Wikipedia: Resource-based view, criticisms (Priem and Butler 2001; Arend and Levesque 2010) (a15) https://en.wikipedia.org/wiki/Resource-based_view
- [M] Crook, Ketchen, Combs and Todd (2008) Strategic resources and performance: a meta-analysis (SMJ 29: 1141-1154) (a16) https://econpapers.repec.org/article/blastratm/v_3a29_3ay_3a2008_3ai_3a11_3ap_3a1141-1154.htm
- [M] D'Oria, Crook, Ketchen, Sirmon and Wright (2021) review and meta-analytic integration of RBV pathway (J Management 47(6)) (a17) https://journals.sagepub.com/doi/full/10.1177/0149206321994182
- [M] McGahan and Porter (1997) How much does industry matter, really? (SMJ 18, Special Issue: 15-30) (a18, a19) https://onlinelibrary.wiley.com/doi/abs/10.1002/%28SICI%291097-0266%28199707%2918%3A1%2B%3C15%3A%3AAID-SMJ916%3E3.0.CO%3B2-1
- [V] Vanneste (2017) meta-analysis of variance components of firm performance (Strategy Science 2(2)) (a20) https://en.wikipedia.org/wiki/Performance_effects
- [V] Wikipedia: PEST analysis (Aguilar 1967) (a21, a22) https://en.wikipedia.org/wiki/PEST_analysis
- [V] Csaszar, Ketkar and Kim (2024) Artificial intelligence and strategic decision-making (a23, a24, a25, a26, c08, c09, c10, c11, c25, d02) https://arxiv.org/pdf/2408.08811
- [V] Brath, Jonker and Bradley (2024) Strategic management analysis: from data to strategy diagram by LLM (a27, a28, a29, c01, c02, c03, c04, c05, c06, c07) https://arxiv.org/pdf/2409.06643
- [V] Ghisellini, Pareschi, Pedroni and Raggi (2025) Recommending actionable strategies (a30, c21) https://arxiv.org/pdf/2501.14634
- [V] Search finding: no controlled study found (a31, b23, b24, b25) https://arxiv.org/abs/2408.08811
- [V] Armstrong & Brodie (1994) Effects of portfolio planning methods on decision making: experimental results (b01, b02, b03, b04, d01) https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Effects-of-portfolio-planning-methods-empirical-results.pdf
- [V] Armstrong (1996) Management folklore and management science: on portfolio planning, escalation bias, and such (Interfaces) (b05, b06) https://marketing.wharton.upenn.edu/wp-content/uploads/2022/02/122-JSA-The-Ombudsman-Management-Folklore-and-Management-Science-On-Portfolio-Planning-Escalation-Bias-and-Such.pdf
- [V] Crook, Ketchen, Combs & Todd (2008) Strategic resources and performance: a meta-analysis (b07) https://doi.org/10.1002/smj.703
- [V] Crook et al. (2008) via secondary page (si-labs VRIO article) (b08) https://www.si-labs.com/en/articles/vrio-analysis/
- [M] Newbert (2007) Empirical research on the resource-based view of the firm (b09) https://doi.org/10.1002/smj.573
- [V] George, Walker & Monster (2019) Does strategic planning improve organizational performance? A meta-analysis (Public Administration Review) (b10) https://doi.org/10.1111/puar.13104
- [V] Wikipedia summary of George et al. (2019), Strategic planning page (b11) https://en.wikipedia.org/wiki/Strategic_planning
- [V] Helms & Nixon (2010) Exploring SWOT analysis: where are we now? (b12) https://doi.org/10.1108/17554251011064837
- [M] Hill & Westbrook (1997) SWOT analysis: it's time for a product recall (Long Range Planning) (b13) https://doi.org/10.1016/s0024-6301(96)00095-7
- [V] Lipe & Salterio (2000) The balanced scorecard: judgmental effects of common and unique performance measures (Accounting Review) (b14, d08) https://doi.org/10.2308/accr.2000.75.3.283
- [V] Banker, Chang & Pizzini (2004) BSC: judgmental effects of performance measures linked to strategy (b15, d12) https://doi.org/10.2308/accr.2004.79.1.1
- [M] Hibbets, Roberts & Albright (2006) Common-measures bias in the balanced scorecard: cognitive effort and general problem-solving ability (b16) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=921473
- [M] Debiasing BSC evaluations (Roberts, Albright & Hibbets) and Libby, Salterio & Webb (2004), via a search summary (b17) https://go.gale.com/ps/i.do?id=GALE%7CA115758855&sid=googleScholar&v=2.1&it=r&linkaccess=abs&issn=10504753&p=AONE&sw=w
- [V] Authors not confirmed: The judgmental effects of strategy maps in balanced scorecard performance evaluations (SSRN 2009) (b18) https://doi.org/10.2139/ssrn.1456489
- [V] Ittner, Larcker & Meyer (2003) Subjectivity and the weighting of performance measures: evidence from a balanced scorecard (b19) https://doi.org/10.2308/accr.2003.78.3.725
- [M] Asian J. Accounting Perspectives systematic review of the balanced scorecard (45 articles) (b20) https://ajap.um.edu.my/index.php/AJAP/article/download/22455/11185/48603
- [M] McGahan & Porter (1997) How much does industry matter, really? (b21) https://doi.org/10.1002/(sici)1097-0266(199707)18:1+<15::aid-smj916>3.0.co;2-1
- [V] Shi, Agbaku & Zhang (2021) How do upper echelons perceive Porter's five forces? Evidence from strategic entrepreneurship in China (Frontiers (b22) https://pmc.ncbi.nlm.nih.gov/articles/PMC8685311/
- [V] Strategic management analysis: from data to strategy diagram by LLM (b26, b27) https://arxiv.org/abs/2409.06643
- [M] Moneta (2026) Industry-structure coverage in LLM-generated strategic advice: a Porter five forces analysis (SSRN 7556958) (b28, c19) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7556958
- [V] Dell'Acqua et al. (2025) Navigating the jagged technological frontier (Organization Science) (b29, d14) https://doi.org/10.1287/orsc.2025.21838
- [V] Csaszar, Peterson, Wilde (2026) The Strategic Foresight of LLMs: Evidence from a Fully Prospective Venture Tournament (c12, c13, d07) https://arxiv.org/pdf/2602.01684
- [V] Doshi, Bell, Mirzayev, Vanneste (2025) Generative Artificial Intelligence and Evaluating Strategic Decisions (Strategic Management Journal) (c14, c15) https://discovery.ucl.ac.uk/id/eprint/10195951/1/ssrn-4714776-3.pdf
- [V] Lechner, Lang, Handschuh, Bouffault, Cooper (2024/2025) Can GenAI do your next strategy task? Not yet (California Management Review) (c16, c17) https://cmr.berkeley.edu/2024/09/can-genai-do-your-next-strategy-task-not-yet/
- [M] Dell'Acqua et al. (2023) Navigating the Jagged Technological Frontier (HBS Working Paper 24-013), via secondary web summaries (c18, d04) https://www.hbs.edu/ris/Publication%20Files/24-013_d9b45b68-9e74-42d6-a1c6-c72fb70c7282.pdf
- [M] Human-guided collective LLM intelligence for strategic planning via two-stage information retrieval (CIAIC), Information Processing & Manage (c20) https://www.sciencedirect.com/science/article/abs/pii/S0306457325002298
- [V] Choi, Band, Rui, Yang, Kaya, Schmidt, Ma (2026) Evaluating Open-Ended Decision-Making with LLM-as-Environment (FuzzyDecisionBench) (c22) https://arxiv.org/abs/2612.02437
- [V] Ehtesham, Kumar, Singh, Khoei (2024) Movie Gen: SWOT Analysis of Meta's Generative AI Foundation Model (c23) https://arxiv.org/pdf/2412.03837
- [M] Search of arXiv, Semantic Scholar and OpenAlex for LLM tests of PEST, growth-share matrix, balanced scorecard, VRIO (Dec 2026) (c24) https://export.arxiv.org/api/query
- [M] McGahan and Porter (1997), via search result quoting abstract (d05) https://sms.onlinelibrary.wiley.com/doi/abs/10.1002/(SICI)1097-0266(199707)18:1+%3C15::AID-SMJ916%3E3.0.CO;2-1
- [V] Choi, Band, Rui, Yang, Kaya, Schmidt, Ma (2026) Evaluating Open-Ended Decision-Making With LLM-as-Environment (d06) https://arxiv.org/pdf/2612.02437
- [V] Hibbets, Roberts, Albright (2006) Common-measures bias in the balanced scorecard: cognitive effort and general problem-solving ability (SSRN (d09) https://doi.org/10.2139/ssrn.921473
- [V] Roberts, Albright, Hibbets (2004) Debiasing balanced scorecard evaluations, Behavioral Research in Accounting 16(1), via Crossref abstract (d10) https://doi.org/10.2308/bria.2004.16.1.75
- [V] Libby, Salterio, Webb (2004) The balanced scorecard: effects of assurance and process accountability on managerial judgment, The Accounting  (d11) https://doi.org/10.2308/accr.2004.79.4.1075
- [V] Wong-On-Wing, Liu, Yang (2013) Enhancing balance in balanced scorecard evaluations (SSRN 2312878), via Crossref abstract (d13) https://doi.org/10.2139/ssrn.2312878
- [V] Moneta (2026) Industry-structure coverage in LLM-generated strategic advice: a Porter five forces analysis (SSRN 7556958), full abstract via (d15) https://doi.org/10.2139/ssrn.7556958
- [V] Allen and McDonald (2026) How well can AI do strategy? Empirical benchmarking using strategy simulations, Strategy Science (SSRN 5239555), v (d16) https://doi.org/10.1287/stsc.2025.0444
- [V] Sen, Workiewicz, Puranam (2026) Can LLMs aid analogical reasoning for strategic decisions? Strategy Science, via Crossref abstract (d17) https://doi.org/10.1287/stsc.2025.0426
- [M] Armstrong and Brodie (1994) Portfolio planning methods: faulty approach or faulty research? Int. J. Research in Marketing (rejoinder, via Cr (d18) https://doi.org/10.1016/0167-8116(94)90037-x
- [V] Csaszar, Lee, Zemsky, Zenger (2026) Can AI do strategy? Introduction to the Strategy Science special issue, via Crossref abstract (d19) https://doi.org/10.1287/stsc.2026.intro.v11.n1
- [M] Search log: gaps 1, 3, 4, 8 (LLM framework prompt accuracy, BSC common-measures bias, five forces order bias, PESTEL/VRIO benchmarks) (d20) https://api.crossref.org/works

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 7 established claims: 1 confirmed as written, 6 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **E17.07-K04** (now single-source: the sources are not independent). All four evidence lines trace to J. Scott Armstrong (his 1996 Interfaces paper twice, his 2007 paper, and a Wikipedia sentence citing his work), who is also an author of Armstrong & Brodie 1994; 'no replication was found' is not stated in any opened source, and Armstrong 1996 says the studies found the matrix 'harmful', not 'no help'.
- **E17.07-K06** (reworded: the sources support less). Helms & Nixon (2010) say past research 'continues to lack quantifiable findings' (a 2010 review of one database, not proof none exists now); the 'unused' part rests on one 1997 critique (Hill & Westbrook) relayed by Wikipedia, and 'long' lists is not stated in either source. Corrected claim: A 2010 review of academic SWOT research (Helms & Nixon) found that past research lacked quantifiable findings on the success of SWOT, and critics such as Hill and Westbrook (1997) reported hasty, static lists whose outputs were not used in later strategy stages; SWOT lists can also suffer from weak prioritization.
- **E17.07-K12** (reworded: the sources support less). Numbers match (140 of 600 = 23.3%, 76.9%) but they come from one November 1999 survey of US financial services firms in which only 20% (about 28 firms) used a scorecard, so the claim is wider in scope than the source and 'common' use is supported only by Wikipedia figures. Corrected claim: In a November 1999 survey of US financial services firms (140 of 600 replied, 23.3%), only 20% used a balanced scorecard; firms claiming to use one differed little from non-users in emphasis on non-financial measures, and 76.9% of those users placed little or no reliance on causal business models (Ittner, Larcker & Randall).
- **E17.07-K13** (reworded: the sources support less). Lipe & Salterio, Banker et al. 2004 replication, and Roberts et al. disaggregation check out, but the strategy-map paper only reports higher decision quality with a strategy map, not that it reduced common-measures bias; Lipe & Salterio say unique measures had no effect, i.e. ignored rather than merely underweighted. Corrected claim: Scorecard evaluators rely on measures common to both units and (in Lipe & Salterio 2000) ignore unit-specific ones; this common-measures bias was replicated (Banker, Chang & Pizzini 2004) and is reduced by detailed strategy information, by judging each unit's measures separately (Roberts et al. 2004), and by process accountability or assurance (Libby et al. 2004); strategy maps improved the quality of evaluation decisions.
- **E17.07-K23** (reworded: the sources support less). Brath et al. only show one PepsiCo SWOT prompt containing 'no more than 4 factors per cell and at least 5-10 words per factor' and that the three steps can collapse into one prompt; they do not test whether limits change quality; the CMR article (different tasks: due diligence, case interview) supports only that too many separate prompts make GPT-4 forget earlier context. Corrected claim: One SWOT-diagram prompt for ChatGPT-4 (Brath et al. 2024) included caps of 4 factors per cell and 5-10 words per factor and produced a usable diagram in a single prompt, though no test shows the caps improved quality; in GPT-4 due-diligence tasks, splitting work across too many separate prompts led the model to forget earlier steps (Lechner et al. 2025).
- **E17.07-K24** (reworded: the sources support less). Disaggregation (Roberts), justification and assurance (Libby), strategic-linkage information (Banker) and the 97% figure (reported in Hibbets et al.'s abstract) check out; but the 'why' prompt (Wong-On-Wing et al.) addresses the outcome-versus-driver imbalance, a different bias, and the strategy-map paper reports better decision quality, not reduced common-measures bias. Corrected claim: Common-measures bias in balanced scorecards (97% of criteria weight on common measures in Lipe & Salterio 2000, as reported by Hibbets et al.) is reduced in human evaluators by disaggregating the scorecard, by requiring justification to a superior or a third-party assurance report, and by detailed strategic-linkage information; strategy maps improve decision quality, and a prior 'why' prompt improves balance between outcome and driver measures, a related but different imbalance.
- **E17.07-K01** (now single-source: only one opened source, code check).
- **E17.07-K05** (now single-source: only one opened source, code check).
- **E17.07-K08** (now single-source: only one opened source, code check).
- **E17.07-K10** (now single-source: only one opened source, code check).
- **E17.07-K17** (now single-source: only one opened source, code check).
