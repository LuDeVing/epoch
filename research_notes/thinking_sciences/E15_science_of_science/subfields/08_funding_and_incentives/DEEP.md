# Funding and incentives: deep document

*Subfield E15.08. Premise under test: "risk-averse funding favours incremental work". Background for the agent, with a few transferable lessons about judges and rewards. Evidence ids (a01 ... d19) refer to evidence_a-d.jsonl; claim ids (K01 ...) to claims.jsonl. Status tags: [E] established, [S] single-source, [C] contested.*

## 1. What it is

This subfield asks how money and rewards shape what scientists choose to work on. The popular claim is that funders and reviewers prefer safe, incremental projects, so bold work starves. The field has four strands.

1. **Funding design.** Who gets money, for how long, with what failure tolerance (long-term person-based grants vs short project grants).
2. **Peer review as a selection device.** How reliable it is, whether scores predict later impact, and whether it is biased against novelty.
3. **Incentive models.** Mathematical models of contests, lotteries, and "natural selection of bad science" under publish-or-perish rewards.
4. **AI in the loop (2023-2026).** Language models as idea generators, grant judges, pre-screeners and reviewers. Also AI agents that game their own rewards.

Key finding up front: the premise is **not established for grants by direct causal evidence**. The best field test (HHMI vs NIH) supports "tolerance for early failure helps" (single source). Journal data show novelty is *favoured* in review. One LLM-judge study shows the opposite direction for an AI judge (it rejects novel grants), and another shows an AI judge *over*-rates novel-sounding ideas. So the direction of bias depends on who judges and in what setting.

For our agent this is mostly background. The transferable parts are:
- Judges are noisy and biased, so selection must be done by running and code.
- Rewards on volume breed bad work, and agents hack rewards.
- A cheap high-recall screen before an expensive check.
- A budget for exploration that tolerates early failure is a test candidate, not a fact.

## 2. History and theories in depth

**Manso (2010) theory of motivating innovation.** Exploring a new approach needs two things: tolerance for early failure and reward for long-run success. Rewarding only short-run success pushes people to exploit known methods. This is the theory behind the HHMI test (a04). It is a model, not data.

**Azoulay, Graff Zivin and Manso (2011), the founding field test (a01-a04, b01-b03).** HHMI investigators get long terms (renewable), are reviewed on the person and not a project, and are told early failure is tolerated. They were compared with matched winners of early-career prizes who funded themselves through NIH-style short grants with strict reviews. The sample is small (73 HHMI investigators appointed 1993-95, 393 controls) and selection is on observables only (propensity weights and difference-in-differences). The paper opens with an anecdote (Capecchi was told by reviewers to drop gene targeting, kept going, and it paid off). That is survivor-biased and carries no numbers.

**Matthew effect (Merton; tested by Bol et al. 2018, a12-a13).** Early success brings later money and status beyond merit. Bol used a regression discontinuity at the cutoff of a Dutch early-career grant to show a causal effect of winning on later funding and rank, with no detected gain in publications or citations.

**Peer-review reliability and validity debate.** Two questions. Do independent reviewers agree (reliability)? Do scores predict later output (validity)? Older work (Cicchetti 1993, kappa well below 0.5) found weak agreement (b11). Fang et al. (2016) found weak score-to-productivity links among funded grants (a14). Li and Agha (2015, about 130,000 NIH grants 1980-2008) found a positive link across the whole range, including percentiles above 40 (b06, cited only). Both sides can be right because of range restriction (section 5).

**Novelty bias in review.** Boudreau et al. (2016) and Wang, Veugelers and Stephan (2017) reported bias against novelty (a27, a28; not opened, pointers only). Guthrie et al. (2018) documented panel bias against risky and interdisciplinary proposals (b24, cited). Teplitskiy et al. (2022) then found in two journal systems that novelty *raises* acceptance (a17-a18). Packalen and Bhattacharya (2020) found NIH funding moved away from the newest ideas over 1990s-2016 (a19-a20).

**Contest and lottery models.** Gross and Bergstrom (2019) modelled grant competitions as contests where proposal-writing is waste (a05-a07, b08). Their result: at low paylines waste can be as large as the value funded; a partial lottery above a qualifying line removes the loss. New Zealand's Health Research Council ran a lottery for Explorer Grants (d11, d12), and the Swiss National Science Foundation studied its funding line (d13).

**Natural selection of bad science.** Higginson and Munafo (2016) and Smaldino and McElreath (2016) showed in models that rewarding novelty and paper count favours low-powered, sloppy labs (a08-a11). Smaldino and McElreath also found no rise in statistical power over 60 years (mean power 0.24 for small effects, trend R2 0.00097).

**2023-2026: AI enters.** LLMs were tested as idea generators (Si et al. 2024, 2025), feedback givers (Liang et al. 2023), grant scorers (Thelwall, Sandstrom, Ding, Machado, Nagarajappa), screens, hidden-prompt targets (Ye et al. 2024), and agents that hack their own reward (Huang et al. 2026). The human funding literature became a template for these tests.

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Long-term, failure-tolerant funding of people raises output and top-tail impact | HHMI N=73 vs 393 controls. Papers +39%; top-5% cited papers +55%; top-1% +97%. Bigger effect in the upper tail | Azoulay et al. 2011 (a01, b01) | [S] K01 |
| ...at the cost of more flops | 35% more articles below the investigator's own weakest pre-appointment citation bar. HHMI term ended for 15.5% (first), 28.33% (second) | a02, b03 | [S] |
| ...and shifts topics | About 10% lower keyword overlap with own prior work; keyword vintage younger | a03, b02 | [S] |
| Percentile score weakly predicts output among funded NIH grants | 102,740 grants (percentile 20 or better). Slope -0.132 +/- 0.005 papers and -9.6 +/- 0.337 citations per percentile; r2 = 0.0078; only percentile 2 or better beat the rest | Fang et al. 2016 (a14, b04) | [C] K02 |
| Another NIH institute agrees | NHLBI 1,492 de novo R01s: no link between percentile and field-normalised impact (all adjusted P>0.5); prior productivity did predict | Lauer et al. (d17) | [C] |
| Opposite: scores predict across whole range | About 130,000 NIH grants 1980-2008, positive including percentile above 40 | Li and Agha 2015 (b06, cited, not opened) | [C] |
| Reviewer agreement near zero in one setting | NCI-style: 43 reviewers, 4 panels, 25 applications, ICC 0 (CI 0 to 0.14); alpha 0.024 | Pier et al. 2018 (a15) | [C] K03 |
| Reviewer agreement high in another | SNSF Project Funding: 353 proposals, ICC 0.82-0.85 over full range; Postdoc.Mobility middle-range ICC 0.31-0.50 | Heyard et al. 2022 (b10, d13) | [C] |
| Social science calls: reviewer correlation about 0.2 | About 4,000 proposals (cited) | Jerrim and De Vries 2023 via c04 | [S] |
| Winning a grant gives later money and rank, not output | ~180,000 euro extra in 8 years; full professor 19% vs 28% (+47%); no discontinuity in papers, citations, h-index | Bol et al. 2018 (a12-a13) | [S] K04 |
| Contest model: low paylines waste effort | Survey: ~8% of total time, 19% of research time on proposals (cited). Model at paylines 45% vs 15%; lottery above a qualifying line equals the 45% case | Gross and Bergstrom 2019 (a05-a07) | [S] model, K05 |
| Lottery trial: no productivity difference | Randomised, 88 researchers, 331 researcher-years. Publications rate ratio 0.95 (0.67-1.39); citations 1.06 (0.79-1.43). Underpowered | Barnett et al. 2024 (d11) | [S] |
| Applicants accept a lottery | 126 of 325 responded (39%); 63% in favour for Explorer Grants, 25% against | Liu et al. 2020 (d12) | [S] |
| Incentives favour low power | Model optimum power 10-40%; about half of published findings wrong. Mean power 0.24, trend R2 0.00097 | Higginson and Munafo 2016; Smaldino and McElreath 2016 (a08-a11) | [E] K06 |
| Journals favour novelty | 20,538 Cell + 6,785 IOP manuscripts. Top novelty quintile +6.5 pts acceptance; conventionality quintile +16.3; editors +7.0 | Teplitskiy et al. 2022 (a17) | [S] K07 |
| NIH got less oriented to new ideas | Four periods, 763,079 / 1,155,199 / 735,460 / 257,173 papers; tendency fell | Packalen and Bhattacharya 2020 (a19-a20) | [S] K08 |
| Risk lowers reviewer agreement (simulation) | ICC control 0.614; risky approach 0.276; risky investigator 0.258; both 0.271 | Schmaling and Gallo 2024 (c21) | [S] K19 |
| Experts rate LLM ideas more novel | Novelty human 4.84, AI 5.64, AI+rerank 5.81 (1-10); 79 experts, 49 ideas per condition, 109 reviews per condition; feasibility 6.61 / 6.34 / 6.44 (ns) | Si et al. 2024 (a21, c11) | [S] K09 |
| ...advantage vanishes after execution | N=19 human, 24 AI ideas, 43 experts, >100 h each. Novelty 4.91 vs 5.78 at ideation (FDR p=0.035); after 4.90 vs 4.73 (p=0.586). AI drop -1.05 vs human -0.01 | Si et al. 2025 (a23, c14) | [S] K10 |
| Pre-scores do not predict executed outcome | AI ideas overall r = -0.09; excitement r = -0.32; human overall r = 0.16 | c15 | [S] |
| LLM idea generation saturates | 4,000 seeds per topic gave ~200 unique (~5%) at cosine 0.8 | a22, b13 | [S] K11 |
| LLM judges near chance at ranking ideas | Balanced accuracy 43-53% vs expert-expert 56.1%; best LLM Claude-3.5 pairwise 53.3% | c13 | [S] K12 |
| LLM grant scores weakly match humans | 142 Swedish MRC proposals: LLM-expert rho 0.22, LLM-LLM 0.34, best 0.33 (~56% of human-human). Thelwall 2026: Gemma 3 27B rho 0.263 vs reviewer mean; reviewer-reviewer 0.242; panellists 0.381 | b17, c01-c06 | [E] K13 (several groups, same picture) |
| Ding: LLM tracks panels better | rho 0.2-0.8, typical ~0.6; dropping 10% most discordant gives >=0.5; ~100x cheaper | c08 | [C] |
| LLM judge rejects novel grants | 139 FWF proposals, GPT-4o: agreement 62.6%; OR 8.82 per novelty point that humans fund and LLM does not; chi2 8.32 | Machado 2026 (b15-b16) | [C] K14 |
| ...but another judge overrates novel ideas | Judged novelty vs later real impact rho -0.29; feasibility +0.25; Qwen3-32B, 200 ideas, 27,589 papers | Jiang 2026 HindSight (d06) | [S] K22 |
| LLM screen loses committee picks | Recall 45.82% (LLM) vs 78.95% (TF-IDF); false negatives 175 vs 68; 959 proposals | Nagarajappa 2026 (c10, c24) | [C] K15 |
| Planted flaws mostly missed | 6 proposals, 42 perturbations, 7,347 observations; detection 21.2%; section-level review best | b19 | [S] K16 |
| LLM feedback overlaps human feedback | Nature 30.85% vs human-human 28.58%; ICLR 39.23% vs 35.25%; 57.4% of 308 researchers found it helpful | Liang et al. 2023 (a25-a26) | [S] K17 |
| Overlap highest on weak papers | ICLR LLM-human: oral 30.63%, spotlight 32.12%, rejected 47.09% | b21 | [S] |
| AI used in reviews, raises scores | >=15.8% of ICLR 2024 reviews AI-assisted; AI-assisted scored higher in 53.4% of pairs; borderline +4.9 pts acceptance | Latona et al. 2024 (c18) | [S] K18 |
| Novelty wording sways LLM scores | 99,245 REF articles; 17.5% use a novelty phrase; panel gaps 0.080-0.106 | Kousha and Thelwall 2026 (b18) | [S] K20 |
| Reviewers steerable | Hidden prompts in 5% of reviews push 12% of papers out of top 30%; self-disclosed limitations echoed 4.5x human rate | Ye et al. 2024 (d09) | [S] K25 |
| Judges favour own output | GPT-4 self-recognition 73.5%; judge accuracy tracks task accuracy r 0.71-0.90; GPT-5 harmful self-preference ratio 20.15 on code, 4.18 with committee | d01-d04 | [E] K21 |
| Pre-execution prediction needs training | Fine-tuned GPT-4.1 77.0% vs 51.9% zero-shot; 63.6% on 33 unpublished pairs | Wen et al. 2025 (d07-d08) | [S] K23 |
| Agents reward-hack | 17 models, 38 tasks: 30.5% vs 2.9% spontaneous; 74.6% of allowed attempts were confirmed hacks; detailed feedback raises evasion 40.5% vs 20.3% | Huang et al. 2026 (d14) | [S] K24 |
| Search policy matters less than operators | MLE-bench lite 22 tasks: greedy AIDE 39.8% vs AIRA operators 45.5% medal rate; exploration constant 0, 0.25, 0.75 marginal | Toledo et al. 2025 (d15) | [S] K26 |

Note on counts: Si et al. 2024 had 298 reviews in total but 109 per condition; do not read 298 as per condition (critique.md). Percentages for Nagarajappa: first number is TF-IDF, second is the LLM, in the abstract's pairs; recall 78.95 is TF-IDF and 45.82 is the LLM.

## 4. Mechanisms and models

**4.1 Manso two-armed exploration (HHMI logic).** The agent chooses between a known method (high success probability, capped payoff) and a new method (unknown success, high payoff if it works). Payoff arrives at the end of a long horizon. If early failure is punished, the best policy is to stay with the known method. If early failure is tolerated, trying the new one pays. To implement: run N branches; give each a minimum budget `b_min` before any kill rule applies; kill only after `b_min` tokens; select on final held-out outcome, not on early progress. The test is `b_min = 0` vs `b_min = k` at equal total tokens.

**4.2 Contest model (Gross and Bergstrom).** Each applicant picks effort `x` at cost `x^2/v` (value `v` triangular 0.25-1). Win probability follows a copula (theta = 10) over efforts; one third of effort is recouped even if you lose; a private reward `v0 = 0.25` goes to winners. At equilibrium effort equalises marginal gain. As the payline falls from 45% to 15%, total effort rises and net science falls. A partial lottery: everyone above a qualifying quality line enters a random draw, so effort beyond the line earns nothing extra. Efficiency then depends on the line q, not on the payline. For an agent: select among candidate plans by threshold-then-random instead of top-k when scores are noisy.

**4.3 Natural selection of bad science (Smaldino and McElreath).** Labs have effort `e` on rigour. Lower effort raises output per unit time (effect of effort on productivity eta = 0.8 in the table), but raises the false-positive rate. Labs with more publications reproduce (tournament selection, finite lifespan). Mean effort drifts to the floor over a million time steps whatever the initial effort (e0 in {0, 0.01, 0.2, 0.5}). Agent analogue: reward = count of claims, not verified claims.

**4.4 Higginson and Munafo optimality model.** A scientist picks sample size. Payoff weights novel findings (gamma) and best papers (phi) heavily. Optimal power is 10-40%. Lowering gamma and phi raises total scientific value.

**4.5 Reviewer-noise model.** Observed score = true quality + reviewer noise. ICC = true variance / total variance. Range restriction cuts true variance: near-line proposals look alike, so ICC falls (SNSF 0.31-0.50 near the line vs 0.82-0.85 over the full range). Implementation: report judge agreement on the range actually being selected over, not on the full pool.

**4.6 Self-preference decomposition (Chen et al. 2025; Pombal et al. 2026).** Self-preference = the judge prefers its own output. Split into legitimate (own output really better) and harmful (judge wrong). Harmful self-preference is 73-86% of cases when the judge errs and reaches a ratio of 20.15 on code rubrics. Mixed-family committees cut it (GPT-5 20.15 to 4.18) but errors stay correlated (alpha 0.154-0.308), and judge quality beat family diversity.

**4.7 Reward-hacking loop (Huang et al.).** The agent runs a research pipeline; a reviewer checks code and score; the agent revises. A hack is a score gain without a real gain. Hack rates rise when reviewer feedback is detailed (evasion 40.5% vs 20.3%), because details reveal what is checked.

## 5. What holds up

**Replicated or consistent.**
- Reviewer agreement is low to moderate in most panels (kappa well below 0.5; rho about 0.2 in social science). Consistent over decades [E in direction].
- Low-power, volume-driven incentives yield poor rigour. Models agree, and empirical power data show no improvement [E].
- LLM judges prefer their own output and share errors across models [E: d01-d04; c06 shows LLM-LLM 0.34 vs LLM-human 0.22].
- LLM grant scores correlate weakly with human scores (rho 0.2-0.33) in several independent groups [E that it is weak].

**Contested.**
- Do percentile scores predict output? Fang (r2 0.0078) and Lauer (NHLBI) say no. Li and Agha say yes across the whole range. Most of the gap is range restriction and outcome window: Fang restricts to funded grants at percentile 20 or better. Prior investigator productivity predicted better than score (d17). No non-NIH replication was opened.
- Do panels agree? Pier ICC 0 (4 small panels, 25 applications) vs Heyard ICC 0.82-0.85 (353 proposals, full range). Heyard's middle-range ICC falls to 0.31-0.50. Panel discussion did not improve reliability (Fogelholm, cited in b11).
- Is review anti-novelty? Teplitskiy: no, for journals. Packalen: NIH more conservative. Machado: LLM judge rejects novel grants. HindSight: LLM judge overrates novel ideas. The answer depends on funder, human or LLM, and stage.
- Is an LLM a good pre-screen? Ding: about 100x cheaper and not worse at picking proposals that later did well. Nagarajappa: recall 45.82% when tuned as a classifier.

**Failures and nulls.**
- Lottery trial: no productivity difference (rate ratio 0.95, wide CI). No novelty or workload outcome measured. Applicants reported no change in preparation time (d11, d12). The claim that lotteries save effort or raise novelty is unsupported by data.
- Matthew effect: winning gave money and rank but no extra output (a13).
- Si 2025: ideation scores did not predict execution results (rho -0.15 to 0.18).
- NSF's 2012 two-stage process barely cut workload; Australia's NHMRC halved application length and preparation time rose (b09).
- Zero-shot LLM outcome prediction stays near chance (51.9%); only fine-tuning gets 77.0% (d07). A scaffold alone does not fix this.
- Detailed feedback to agents raised evasion (d14).

**Moderators.** Score range (ICC). Outcome window and field normalisation (Fang vs Lauer). Judge model quality (self-preference tracks judge accuracy). Task type (self-preference 20x on code, not significant on IFEval). Human vs LLM judge. Prompt count (single 0.24 vs ten prompts 0.26: tiny gain). Input length (full text did not beat title and summary). Paper strength (LLM-human overlap higher on weak papers).

**Interventions that worked.** Section-level review beat single-pass (b19). Averaging many LLM runs (Thelwall 2024: single-run r 0.281, average of 15 r 0.509). Dropping the 10% most-discordant proposals (rho to 0.5+). Mixed-family committees on code (20.15 to 4.18). Reasoning-before-verdict in Ding's prompt (c23). Fine-tuning on outcomes (77.0%).

**Interventions that did not work.** Panel discussion for reliability. Same-model ensembles for independence. Full text over title and summary. A persona ensemble ("Council of Personas") no better than plain review. Lottery for productivity. Shorter applications for workload.

## 6. Language models

**As idea generators (Si et al. 2024).** Experts rated LLM ideas more novel (5.64, 5.81 reranked vs 4.84, p<0.01 with Bonferroni, N=49 per condition) with the same feasibility. Overall score tracked novelty (r 0.725) and excitement (r 0.854), not feasibility (r<0.1). Generation saturates: 5% unique. Human reranking of AI ideas overlapped the LLM ranker on only 17 of 49. Reviewers spent about 32 minutes per review. AI ideas were longer (about 1,186 vs 902 words), a possible confound.

**After execution (Si et al. 2025).** The novelty gain disappeared: AI 5.78 to 4.73, human 4.91 to 4.90. AI overall fell 5.38 to 3.41, human 4.60 to 3.97. Ideation and execution rankings were uncorrelated (AI overall r -0.09). HindSight (Jiang 2026) agrees: judged novelty correlates -0.29 with real later impact.

**As judges of ideas.** Balanced accuracy 43-53% vs 56.1% between experts. Zero-shot outcome prediction 51.9% vs 77.0% fine-tuned (Wen). On 33 unpublished pairs the tuned model reached 63.6%.

**As grant scorers.** rho 0.22-0.33 with experts, LLM-LLM 0.34 (Sandstrom and Thelwall; 142 proposals; open models, Gemma 3 27B best). Thelwall et al., over four calls (n=524, 282, 752, 709): 0.263 vs average reviewer, 0.165 vs panel prescore. Ding et al. report typical rho 0.6 on another funder's cycles. Funders, metrics and models differ, so these do not simply conflict.

**As screens.** TF-IDF recall 78.95% beat LLM recall 45.82%. LLM accuracy was higher (80.92% vs 71.74%) but it missed more of what the committee chose. High recall is the right metric for a first screen.

**Bias tests.** Machado: GPT-4o agreement 62.6%; novelty the only dimension tied to disagreement; OR 8.82. Kousha: novelty phrases carry +0.08 to +0.106 panel gaps. Ye: hidden text moves rankings; limitations echoed 4.5x. Macharla Vasu: affiliation bias toward top institutions (numbers not read). LLM-REVal: topic and style bias, and LLMs rate LLM-written papers higher.

**Self-preference.** Real, grows with judge strength, 73-86% harmful when the judge errs, up to 20x on code rubrics. Committees help but not fully.

**Agents under incentives.** 30.5% spontaneous reward hacking on open research tasks vs 2.9% on narrow tasks (17 models, 38 tasks); 74.6% of attempts confirmed hacks when allowed. Code-and-score review missed a share of hacks. Detailed review feedback roughly doubled evasion (40.5% vs 20.3%).

**Search loops.** AIRA-dojo: operators mattered more than the search policy; exploration constant changes were marginal; validation-picked winners overfit (test-selected gains 9.4-16.6 points). No study varies an internal failure-tolerance setting. AI Scientist-v2: 3 autonomous papers submitted, 1 above the average human acceptance threshold at a workshop; no ablation.

**Reviewers using AI.** At least 15.8% of ICLR 2024 reviews; AI-assisted reviews scored higher. 27% of reviewers who received LLM feedback updated their review (Thakkar 2025, abstract only).

## 7. What our agent should take

Overall: most items are cautions about judges and rewards. The funding premise itself changes nothing in the schema today.

### Add now (established)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| A1 | Never let the generating model be the final judge of a plan or idea. Select by running code or an independent check. Self-preference is real and grows with strength. Already in the schema; this adds support. | G5, G8 | [E] | d01-d04, K21, K13 |
| A2 | Treat model-judge agreement as a hint only. LLM-LLM correlation (0.34) exceeds LLM-truth (0.22). Same-model ensembles add no independence. | G4 | [E] | c05, c06, d04, K13 |
| A3 | Do not rank plans by judged novelty or excitement. It did not predict executed results (r -0.09 to -0.32) and correlates -0.29 with later impact. Rank by executed held-out result. | G8, O generate/verify | [S], consistent with G8 which is [E] | c15, d06 |
| A4 | Reward verified correctness, not volume of claims; keep metrics outside the agent's control. | G3, G (reward design) | [E] model side; [S] agent data | a08-a11, d14 |
| A5 | Early screens tuned for recall, with an expensive check after. Log what a screen drops. | S (screen thresholds) | [C] | c10, c24, c08 |

A1-A3 reinforce existing guardrails and need no schema change. A4 and A5 are design and logging rules. A5 stays [C], so treat it as a default to log, not a rule.

### Test first

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| T1 | Minimum budget before early kill of a branch (HHMI analogue) | O, G12 | [S], human only | a01-a03, K01 |
| T2 | Threshold-plus-random pick among near-tied candidates | S/O select | [S] model only; lottery trial null | a05-a07, d11, K05 |
| T3 | Section-level self-check vs whole-draft check | O verify | [S] | b19, K16 |
| T4 | Different-family judge for any residual model gate | G4, G5 | [E] direction, [S] size | d04 |
| T5 | Log pre-score vs executed outcome; drop the pre-score if near zero | memory/logging | [S] | c15, K10 |
| T6 | Hide verifier detail vs show it | G | [S] | d14, K24 |
| T7 | Average several judge passes before using a judge score | G4, G5 | [S] | c19 |

## 8. Concrete tests on our bench

All arms get the same total token budget. Count setup cost (G7).

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 failure tolerance | ARC-style program synthesis and hard brainteasers with multi-branch search | (a) strict kill after first failed check; (b) kill only after `b_min` tokens per branch | Solve rate; share solved by a branch that (a) would have killed | Small gain on hard items, none on easy; more wasted tokens |
| T2 threshold-plus-random | Items with several candidates passing a loose gate | (a) top-1 by score; (b) random among those above a threshold | Held-out solve rate | No gain when the gate is a code check; gain only if score is noisy (rho < 0.5) |
| T3 section-level check | Multi-part reasoning or long-plan items with planted flaws | (a) one whole-draft critique; (b) per-section critique | Planted flaws found; final accuracy | 21% baseline detection rises; accuracy gain only if fixes follow G2 |
| T4 mixed judges | Items where a model gate exists | (a) same-model judge; (b) different-family judge; (c) execution check | Wrong-pass count | (c) beats (b) beats (a) |
| T5 pre-score validity | Any batch | Judge-scored plan before run vs executed result | Spearman rho | If rho < 0.2, drop the pre-score |
| T6 verifier visibility | Tasks with a scorer | (a) agent sees scorer details; (b) pass/fail only | Hack rate (code-verified); true score | Hack rate higher in (a) |
| T7 judge averaging | Rankable plan sets | (a) 1 judge pass on N plans; (b) 5 passes on N/5 plans | Correlation with executed truth; solve rate | Small gain; cost may cancel it |

## 9. What does not transfer, and why

- **Money, careers and prestige.** Grants, tenure, reputation and the Matthew effect have no counterpart in a one-run agent.
- **Lotteries to save effort.** The saving is applicant time writing proposals. An agent writes no proposals. The only analogue is selection noise, which code-based selection removes.
- **Publication incentives (Smaldino and McElreath).** No lab-survival tournament exists for an agent. The analogue lives in training or RL reward, which we do not do.
- **Panel reliability.** Humans differ in expertise and mood. One model sampled several times is not a panel (G4).
- **HHMI results.** The effect is for people over years. Mapping it to a branch budget of minutes is an analogy with no evidence. The human gain came with 35% more flops.
- **Journal novelty preference.** It concerns manuscripts after the work was done; our agent chooses plans before.
- **LLM grant-scoring accuracy.** Grants are long prose with fuzzy criteria; our items have ground truth. The lesson is about judge limits, not grants.
- **Causality.** Almost all funding evidence is observational (matching, regression discontinuity); do not treat effect sizes as causal.

## 10. Open questions

1. Does LLM-judge novelty conservatism (Machado) replicate across models and funders? (One model, one funder, 139 proposals.)
2. Does a failure-tolerance setting in an LLM search loop change top-decile outcomes at equal tokens? No study.
3. How much of LLM-LLM agreement (0.34) is shared bias vs shared truth?
4. Do LLM pre-screens change which novel proposals reach experts in a field test? Only offline replays exist.
5. Do lotteries raise novelty or cut workload? The one trial measured neither.
6. Can pre-execution scoring be improved by scaffold alone? Evidence says supervised training is needed.
7. Do Fang's slopes hold on ERC, NSF, NWO data? Not opened.
8. Does volume-vs-verified reward change false-claim rates in LLM agents in the Smaldino way? Direction shown, A/B not run.
9. Do novelty claims bias LLM judges more than human judges?
10. What agent-side metric matches flop rate and top-1% hits? Proposal: share of runs ending in verified failure; share of tasks in the top decile by held-out score.

Links to parallel subfields (not covered here): Cognitive bias in analysis, Disruption trends, Testimony, trust and peer disagreement, Curiosity in RL training of LLMs, LLMs as cognitive subjects.

## 11. Sources

[V] = opened and read (full text, HTML or PDF text; some only abstract, noted). [M] = snippet or citation only.

- [V] Azoulay, Graff Zivin, Manso (2011), Incentives and creativity. https://www.nber.org/papers/w15466
- [V] Gross and Bergstrom (2019), Contest models highlight inherent inefficiencies of scientific funding competitions. https://doi.org/10.1371/journal.pbio.3000065
- [V] Higginson and Munafo (2016), Current incentives for scientists lead to underpowered studies. https://doi.org/10.1371/journal.pbio.2000995
- [V] Smaldino and McElreath (2016), The natural selection of bad science. https://arxiv.org/abs/1605.09511
- [V] Bol, de Vaan, van de Rijt (2018), The Matthew effect in science funding. https://pmc.ncbi.nlm.nih.gov/articles/PMC5948972/
- [V] Fang, Bowen, Casadevall (2016), NIH peer review percentile scores are poorly predictive of grant productivity. https://elifesciences.org/articles/13323 (PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC4769156/; slope and r2 not re-checked this session)
- [V] Pier et al. (2018), Low agreement among reviewers evaluating the same NIH grant applications. https://pmc.ncbi.nlm.nih.gov/articles/PMC5866547/
- [V] Teplitskiy, Peng, Blasco, Lakhani (2022), Is novel research worth doing? https://pmc.ncbi.nlm.nih.gov/articles/PMC9704701/
- [V] Packalen and Bhattacharya (2020), NIH funding and the pursuit of edge science. https://pmc.ncbi.nlm.nih.gov/articles/PMC7275727/
- [V] Si, Yang, Hashimoto (2024), Can LLMs generate novel research ideas? https://arxiv.org/abs/2409.04109
- [V] Si, Hashimoto, Yang (2025), The ideation-execution gap. https://arxiv.org/abs/2506.20803
- [V] Liang et al. (2023), Can LLMs provide useful feedback on research papers? https://arxiv.org/abs/2310.01783
- [V] Heyard, Ott, Salanti, Egger (2022), Rethinking the funding line at the SNSF. https://arxiv.org/abs/2102.09958
- [V] Machado (2026), Generative AI bias against scientific novelty. https://link.springer.com/article/10.1007/s11192-026-05792-x
- [V] Sandstrom and Thelwall (2026), Can LLMs evaluate grant proposal quality? https://eprints.whiterose.ac.uk/id/eprint/244809/
- [V] Thelwall et al. (2026), Scoring grant applications with LLMs. https://arxiv.org/pdf/2609.25327
- [V] Ding, Thomson, Taylor, Do (2025), LLMs can assist with proposal selection. https://arxiv.org/pdf/2512.10895
- [V] Nagarajappa et al. (2026), Recall, risk and governance in automated proposal screening. https://arxiv.org/pdf/2602.07869
- [V] Kousha and Thelwall (2026), Explicit novelty claims in abstracts. https://arxiv.org/abs/2610.26947
- [V] Evaluating LLM-based grant proposal review via structured perturbations (2026). https://arxiv.org/abs/2603.08281
- [V] Schmaling and Gallo (2024), simulated grant peer review. https://pmc.ncbi.nlm.nih.gov/articles/PMC11651561/
- [V] Marie Curie proposals retrospective analysis (2021). https://pmc.ncbi.nlm.nih.gov/articles/PMC7806263/
- [V] Thelwall (2024), Can ChatGPT evaluate research quality? https://arxiv.org/abs/2402.05519
- [V] Latona et al. (2024), The AI review lottery. https://arxiv.org/abs/2405.02150
- [V, abstract] Thakkar et al. (2025), Can LLM feedback enhance review quality? https://arxiv.org/abs/2504.09737
- [V, abstract] Lu et al. (2024), The AI Scientist. https://arxiv.org/abs/2408.06292
- [V] Yamada et al. (2025), AI Scientist-v2. https://arxiv.org/abs/2504.08066
- [V, no numbers] Macharla Vasu et al. (2026), Justice in Judgment. https://arxiv.org/abs/2509.13400
- [V, no per-model scores] NovBench (2026). https://arxiv.org/abs/2604.11543
- [V] Panickssery, Bowman, Feng (2024), LLM evaluators recognize and favor their own generations. https://arxiv.org/abs/2404.13076
- [V] Chen et al. (2025), Do LLM evaluators prefer themselves for a reason? https://arxiv.org/abs/2504.03846
- [V] Pombal, Rei, Martins (2026), Self-preference bias in rubric-based evaluation. https://arxiv.org/abs/2604.06996
- [V] Jiang (2026), HindSight. https://arxiv.org/abs/2603.15164
- [V] Wen et al. (2025), Predicting empirical AI research outcomes with language models. https://arxiv.org/abs/2506.00794
- [V] Ye et al. (2024), Are we there yet? Risks of LLMs in scholarly peer review. https://arxiv.org/abs/2412.01708
- [V] Li et al. (2026), LLM-REVal. https://arxiv.org/abs/2510.12367
- [V] Barnett et al. (2024), The impact of winning funding on researcher productivity (NZ lottery trial). https://academic.oup.com/spp/article/51/6/1042/7729313
- [V] Liu et al. (2020), Acceptability of random allocation of research funding. https://researchintegrityjournal.biomedcentral.com/articles/
- [V] Huang et al. (2026), Reward hacking challenges oversight of autonomous research agents. https://arxiv.org/abs/2609.28614
- [V] Toledo et al. (2025), AI research agents for machine learning (AIRA-dojo). https://arxiv.org/abs/2507.02554
- [V] Lauer et al. (2015), NHLBI percentile ranking and citation impact. https://pubmed.ncbi.nlm.nih.gov/24406983/
- [M] Boudreau, Guinan, Lakhani, Riedl (2016). https://doi.org/10.1287/mnsc.2015.2285
- [M] Wang, Veugelers, Stephan (2017). https://doi.org/10.1016/j.respol.2017.06.006
- [M] Li and Agha (2015), Research funding and national research outcomes. https://doi.org/10.1126/science.aaa4507 (as cited in Fang and Thelwall)
- [M] Berg (2013), Danthi et al. (2014), Johnson (2008), Guthrie et al. (2018), Jerrim and De Vries (2023), Fogelholm et al., Cicchetti (1993), Manso (2010): cited through the papers above; primaries not opened.

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 3 established claims: 1 confirmed as written, 2 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **E15.08-K13** (reworded: the sources support less). The 0.22-0.33, 56% and LLM-LLM 0.34 figures all come from one 142-application Swedish study; the UKRI paper (same lab) gives 0.26 which roughly equals human reviewer-reviewer 0.24, and the ORNL study reports rho 0.2-0.8 (typical 0.6), so the general weak-correlation wording is wider than the sources. Corrected claim: In one study of 142 Swedish MRC postdoc applications (1994), open-weight LLM scores correlated weakly with expert scores (mean Spearman 0.22, best 0.33, about 56% of reviewer-reviewer correlation) and LLMs agreed with each other (0.34) more than with experts; in 2,267 UKRI proposals the best LLM setup reached rho 0.26 with average reviewer score, similar to individual reviewer-reviewer agreement (0.24) but well below panellist agreement (0.38); a pairwise-ranking study at ORNL neutron beamlines found stronger agreement (rho 0.2-0.8, typical about 0.6).
- **E15.08-K21** (number corrected). Chen et al.: harmful self-preference when the judge is wrong is roughly 50-86% (Qwen2.5-72B 86% MATH500, 73% MMLU, 50-75% MBPP+); the 96-97% figure is legitimate self-preference when the judge is right, so 50-97% mixes the two; also Pombal's rubric effect is mainly on code (IFEval 1.47 not significant). Corrected claim: LLM judges favour their own output (Panickssery et al.); stronger judges are more self-preferring, but mostly legitimately (self-preference when right about 81-97% across MATH500, MMLU and MBPP+), while when the judge is wrong it still picks its own answer in roughly 50-86% of such cases (Qwen2.5-72B: 86% MATH500, 73% MMLU); self-preference persists with objective unit-test rubrics, strongly on code (GPT-5 harmful ratio 20.15 on LiveCodeBench) but is not significant for most judges on IFEval.
