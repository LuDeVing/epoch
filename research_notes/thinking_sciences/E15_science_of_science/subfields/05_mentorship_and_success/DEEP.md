# Mentorship and success: deep document

*Subfield E15.05. Focus: protégés of later prizewinners do best, especially when they pursue original topics. Why it matters for our agent: background only, with one useful analogy (an outside advisor that the agent must not copy). Evidence ids (a01 to d21) are in evidence_a-d.jsonl; claim ids (K01 to K29) are in claims.jsonl; the checks behind this text are in critique.md.*

## 1. What it is

Mentorship and success asks one question: does who trains you change how your career goes, and if so, what is passed on?

The main founding study is Ma, Mukherjee and Uzzi (PNAS 2020, a01). It used genealogy records of 37,157 mentors and protégés in biomedicine, chemistry, mathematics and physics (1,167,518 papers, 1960-2017). It compared protégés of mentors who later won a major prize with protégés of matched mentors who never did. The prize had not yet been won when the protégés trained. So the mentor's later prize works as a hidden marker of mentoring talent that was not visible at the time.

Two results came out. First, protégés of future prizewinners did far better. Second, inside a mentor-protégé pair, the protégés who did best were the ones who broke away: they wrote fewer papers with the mentor and moved to different topics.

Related strands:

- Mentor quality as a cause (quasi-experiments: Waldinger 2010, Azoulay 2010).
- Mentor traits (number of students, career stage, prestige).
- Prize and elite networks (Ma and Uzzi 2018, Zuckerman 1977).
- Venue skills passed from senior to junior authors (the chaperone effect).
- LLM versions: AI "mentors" for students, small advisor models that steer big models, and models that predict which research ideas will work.

The human data are observational. No randomized trial of mentors exists. The link to our agent is by analogy only: an agent can take advice from a stronger model, and the human result says the best protégés do not simply copy the mentor.

## 2. History and theories in depth

**Zuckerman (1977), Scientific Elite (a08, not opened, [M]).** A sociological study of US Nobel laureates. Many laureates were trained by earlier laureates. Zuckerman's explanation is tacit knowledge: taste in problems, standards, and how to frame a question cannot be written in a textbook. We only have this through secondary quotes (Sekara 2018 and Ma 2020).

**Malmgren, Ottino, Amaral (Nature 2010, a06, a07, b16).** Used the Mathematics Genealogy Project: 114,666 mathematicians; 7,259 graduated 1900-1960; 4,447 with publication lists; 269 NAS members. The measure was fecundity (number of protégés trained). Fecundity is a mixture of two groups: "haves" average 9.8 and "have-nots" 0.47. NAS members had mean fecundity 14 against 3.1 for non-members. They tested a "rising star" idea against a chaperone idea. Mentoring skill is only partly inherited. Mentors with low fecundity trained protégés 37% above expected fecundity. The finding that big producers are not automatically better mentors is one of three lines saying attention per student matters (K08).

**Ma and Uzzi (PNAS 2018, a09, b06, b07).** Prizes now exceed 3,000, with 10,455 winners over 100+ years. Prizes about double every 25 years, but they concentrate in an elite: 64.1% of winners won at least two different prizes. Of 2,034 winners linked to genealogy trees, 1,504 (74%) sit in one giant component joined by advisor and coauthor ties. An advisor who won a prize predicts the first prize; a prizewinning coauthor predicts later multiple prizes. Warning: prize status may partly proxy for network access, not teaching.

**Lienard et al. (Nature Communications 2018, a11, a12, b14, b15).** 18,856 triplets (trainee, graduate mentor, postdoc mentor) in life science. Postdoc mentors matter more than graduate mentors. Postdoc mentors have more progeny (mean difference 4.50, 95% CI 4.24 to 4.75). Trainees who synthesise two mentors who are different from each other do better. Being close in topic to each mentor helps continuing in research. Training end year has a strong negative effect on staying in academia (postdocs got about one year longer since the 1970s).

**Sekara et al. (PNAS 2018, a13, b08, b09), the chaperone effect.** 6.1 million papers, 386 journals, 1960-2012. A senior last author who has published in a journal before helps a junior get in. Strength varies by field (c/c_random): math 0.73, physics 0.91, chemistry 1.01, medicine 1.21, biology 1.41, interdisciplinary 1.68. In Nature, papers by new PIs get about half the citations of those by chaperoned or established PIs. Chaperoned and established PIs do not differ.

**Li, Aste, Caccioli, Livan (Nature Communications 2019, a10, b10, b11).** 22,601 researchers in cell biology, chemistry, neuroscience, physics. Juniors who coauthor with a top-5% cited scientist in career years 1-3 are matched to peers with similar prestige, productivity and early citations (matched pairs 468, 1,443, 1,602, 1,362). The treated group does better through year 20. Baseline chance of being a top scientist at year 20 is 24.8%. The gain is largest at less prestigious institutions. Without a top coauthor, only the top prestige quintile beats the baseline.

**AlShebli, Makovi, Rahwan (Nature Communications 2020, a14, a15, b12, b13, d04), retracted 21 Dec 2020.** Used coauthorship as a mentorship proxy over about 3 million pairs and found "big-shot" mentors raise protégé impact by up to 35-36%. Three independent experts confirmed the critique that coauthorship does not measure mentorship. Do not cite as evidence for or against Ma 2020 (K07).

**Xing, Fan, Sinatra, Zeng (2022, a17, a25).** 309,654 scientists, 9.2 million papers. Mentees of big groups and productive mentors are less likely to stay in academia (30-40% lower survival by the 1990s). Among survivors, big-group mentees do better. This looks like attention dilution plus selection.

**Rosenfeld and Maksimov (2022, a16).** Computer science: graduates who stop coauthoring with their advisor at once have the highest outcomes.

**Xing, Sun, Pan, Livan, Ma (2024, b17-b19, c05, d07), the independence paradox.** 500,000+ pairs in chemistry, neuroscience, physics, 1960-2021. The link between divergence from the mentor and impact is an inverted U, not a straight line. See section 3.

**Quasi-experiments (d01, d02, d03).** Waldinger (2010) used the 1933 dismissal of mathematics professors in Germany. Per one SD of faculty quality, students had +13 points chance of a top-journal dissertation, +10 points chance of becoming full professor, and +16 points chance of positive lifetime citations. Azoulay et al. (2010) found a lasting 5-8% drop in collaborators' output after 112 star scientists died unexpectedly. Waldinger (2012) found no local peer effects.

**2026 additions (d05, d06, d09).** Hong, Liu, Ni: 250,838 advisor-advisee pairs; early-career advisors go with higher advisee productivity and citations, late-career with slightly higher disruption. Zeng et al.: 239,931 bioscience pairs; close mentor collaboration and large peer groups go with publishing in elite journals. Manzo: advisors are 39.9% closer in writing-style embedding to their students than to unrelated authors.

## 3. Core findings with exact numbers

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Protégés of future prizewinners beat matched controls (raw) | Sample I: 5.2x prize, 4.4x NAS, 1.8x citation impact. Sample II (graduated 10+ years before the prize): 5.7x, 4.3x, 2.0x. Superstar 5.4x. N=37,157 | Ma 2020 (a01, a03, b01) | Single source [S] |
| Same, after regression (the safe numbers) | Odds 2.1x prize, 1.4x NAS, 1.5x superstar. N=18,265; pseudo R2 0.34-0.44. Coef (SE) 0.732 (0.174), 0.364 (0.171) with NAS-mentor control | Ma 2020 (b03) | Single source |
| Visible talent sorting does not explain it | First-job rank 1-3: 5.1/64.5/30.4% vs 5.3/64.8/29.9% (P=0.889). Lab size P=0.286. Mensa IQ sample P=0.449 | Ma 2020 (a02, b02) | Single source |
| Non-prize protégés lead early, then trail | Yearly citations 37 vs 28 until about 10 years after graduation, then prize-mentor protégés pass them (P<0.001) | Ma 2020 (a02) | Single source; "late blooming" is the authors' reading |
| Independence predicts success | Coauthor share with mentor: -3.087 (prize), -3.097 (NAS), -6.953 (superstar). Topic dissimilarity +1.900, +3.020, +2.810. 0 to 100% coauthored cuts log-odds of prize by about 1.5 | Ma 2020 (a04, b04) | Established in K03 (Ma, Xing, Rosenfeld), but Xing shares an author with Ma |
| Independence is an inverted U | 500,000+ pairs, 80k scientists. 60/61/56% of mentees beat the mentor in neither primary nor secondary topic (chem/neuro/physics); about 37% in secondary only (chemistry); 2/2/5% in both | Xing 2024 (b17, b18) | Single source (shared author) |
| Computer science check | Clusters at 5 years: independent 57.3%, moderate 34%, weak 8.7%. h-index 24/22/20; citations 2,311/1,924/1,622 (N=1,950/1,155/296) | Rosenfeld 2022 (a16) | Single source; different independence measure |
| More students per mentor goes with worse outcomes | Ma: students-per-mentor coef -0.298 (prize). Xing 2022: big-group mentee survival 30-40% lower. Malmgren: low-fecundity mentors' protégés 37% above expected | a06, b05, b16, a17 | Established [E] (three sources, different outcomes) |
| Early top coauthor gives a lasting edge | Baseline 24.8% top at year 20; matched pairs 468/1,443/1,602/1,362; edge largest at less prestigious institutions | Li 2019 (b10, b11) | Single source |
| Postdoc mentor matters more than graduate mentor | 18,856 triplets; progeny difference 4.50 (CI 4.24-4.75) | Lienard 2018 (b14) | Single source |
| Chaperone effect varies by field | c/c_random: math 0.73 to interdisciplinary 1.68; 6.1M papers | Sekara 2018 (b08) | Single source |
| Prize elite is one connected cluster | 1,504 of 2,034 winners (74%); 64.1% won 2+ prizes | Ma and Uzzi 2018 (b06, b07) | Single source |
| Advisor quality is causal (math, stars) | +13 pts top-journal dissertation, +10 pts full professor, +16 pts positive citations per SD; 5-8% drop after 112 star deaths | Waldinger 2010; Azoulay 2010 (d01, d03) | Established [E] outside the prize setting (K22) |
| No local peer effect | No effect on colleagues' output after dismissals | Waldinger 2012 (d02) | Single source (abstract page only) |
| Career-stage effect depends on outcome | Mid/late vs early advisors: productivity -0.038/-0.060, citations -0.145/-0.252; late +0.006 disruption (CI 0.003-0.010); N=250,838 | Hong 2026 (d05) | Single source, matched observational |
| Prompting LLMs does not predict idea success | Zero-shot GPT-4.1 51.9% on 1,585 pairs; fine-tuned 77.0%; experts 48.9% (best 60.0%) | Wen 2025 (c10, d18) | Single source |
| Small trained advisor lifts frozen frontier model | GPT-5.2 RuleArena Taxes 67.2 to 85.6%; SWE steps 31.7 to 26.3 at same 61.2% resolve; trained 76.8 vs GEPA 58.4; untrained advisor 64.8 to 52.0 | Asawa 2026 (c06, d13) | Established [E] across 3 advisor papers, but preprints |
| Selective consultation beats always consulting | ARIA SWE-bench 48.0% at $22.09 vs Always 34.0% at $21.39 (advisor alone 62.0% at $45.90) | Sowietzki 2026 (d16) | Single source |
| Sparse lookahead from a big model helps small ones | Average +3.0%, up to +8.0%; better in 12 of 15 settings; 18.4% of tokens from mentor | MentorCollab (a21, d11) | Single source |
| LLM mentor wins LLM-judged duels | METIS beats Sonnet 4.5 in 71%, GPT-5 in 54% (90 prompts; ties excluded) | Kumar 2026 (c02, d19) | Single source, LLM-judged only |
| Small-sample student trial | Mentigo knowledge 4.33 to 6.67, d=0.944 (n=12); baseline d=0.036; goal clarity p=0.051 | Zha 2025 (c01) | Contested; tiny |

## 4. Mechanisms and models

**M1. Hidden-talent matching (Ma 2020).** Take every mentor. Compute 11 visible traits (career length, citations, students, and so on). Match each future prizewinner to non-prizewinners with equal traits (coarsened exact matching). Compare protégés. Because the prize arrives after the training, the difference is hidden quality at time of training. The protégé model is a logistic regression of "wins a prize / is elected / is a superstar" on mentor group, controls, share of papers coauthored with the mentor, and topic dissimilarity. Weak spot: unmeasured traits and mentor-student choice.

**M2. Topic dissimilarity and coauthorship share (independence measures).** Topic dissimilarity = distance between protégé and mentor in topic space (Ma: topic words; Xing: co-citation network distance and text embeddings). Coauthorship share = papers with mentor / all papers by protégé. Xing adds primary versus secondary topics of the mentor: high-impact mentees start in the mentor's secondary area, then move to new topics. Divergence has an inverted U: too little is copying; too much loses the mentor's tacit help and costs early citations (pivot penalty, d07).

**M3. Tacit knowledge account.** What the mentor passes on is judgment about which problems to pick, how to frame them, how to answer reviewers (a05). The paper did not measure it. Competing account: network access and visibility (Ma and Uzzi 2018). The coauthor-share result fits tacit knowledge better than network access, since a network account would predict that more joint work is good.

**M4. Attention dilution.** Outcome falls with the number of students per mentor (-0.298; survival 30-40% lower in big groups). A shared resource split over many learners.

**M5. Fecundity mixture model (Malmgren).** Fecundity follows a two-exponential mixture (haves 9.8, have-nots 0.47). A rising-star model fits worse than a model with a mentoring-ability trait that is only partly inherited.

**M6. Advisor model (machine analogue).** A small model A reads the problem and the frozen model's draft or failure, writes a short piece of advice, and that advice is added to the frozen model's prompt. Train A by reinforcement learning on the frozen model's final reward (Asawa 2026: Qwen2.5-7B advisor for GPT-5.2, no change to the big model). Variants: AdviSD trains only on corrections where the advice changes the answer most (+4.2 to +6.4 points on BFCL-v3). HSAD (Koyluoglu 2026) shows a teacher the grades and traces from failures, so the advisor learns in hindsight (FrontierFinance 52.9 to 56.6%, 37% lower cost per query than the agent's high-effort setting).

**M7. When to ask (consultation policy).** ARIA and Drift Monitor learn a small policy that decides when to call a stronger model. Inputs are step features; output is call or not. Cost is counted. Calling only on trouble recovers 44 to 81% of the executor-advisor gap at under half the advisor cost.

**M8. Sparse verified lookahead (MentorCollab).** The small model writes; at a few decision points the large model proposes 4-8 tokens; a check accepts or rejects it. About 2% of positions, 18.4% of final tokens come from the mentor. More intervention than that hurts.

**M9. Hint-following bias (Chen 2025, d10).** Models switch to a hint far more often than to any other answer, whether the hint is right or wrong, and mention the hint only 25% (Claude 3.7 Sonnet) to 39% (DeepSeek R1) of the time. An agent that takes advice will copy it by default; independence must be built, not hoped for.

## 5. What holds up

**Holds (with caveats).**
- Mentor quality has causal effects in two quasi-experiments (d01, d03): +10 to +16 points per SD, or 5-8% output.
- More students per mentor goes with worse outcomes in three separate datasets (a06, a17, b05).
- Independence from the mentor goes with success in three datasets: Ma (prize outcomes), Xing (citations, 500,000+ pairs), Rosenfeld (CS). It is an inverted U, not a rule to maximise.
- Trained advisor models improve frozen models in three separate preprints (K12).

**Does not hold, or is weak.**
- AlShebli 2020 was retracted. Its "big-shot" effect cannot be used for or against Ma (K07).
- Xing 2024 is not an independent replication of Ma: a shared author. Hong 2026 and Zeng 2026 use other databases, but test other variables (K05). No independent replication of the prize-mentor effect was found in Math Genealogy or OpenAlex pairs.
- Raw ratios (5.2x) are 2.5 times the regression odds (2.1x). Always cite 2.1x.
- No causal test of independence exists. No randomised data on mentors exist.
- Non-prize protégés lead early (37 vs 28) and fall behind only after about 10 years. A short study window would show the opposite sign.

**Moderators.**
- Field: chaperone strength from 0.73 (math) to 1.68 (interdisciplinary). Only STEM and citation outcomes have been tested for independence.
- Prestige: the top-coauthor gain is largest at less prestigious institutions (Li 2019).
- Career stage: late-career advisors give a small disruption gain; early-career ones give productivity (Hong 2026).
- Era: mentee survival in big groups fell sharply by the 1990s (Xing 2022).
- Model strength: advisor gains shrink with generator strength (MentorCollab: weak Qwen3-1.7B gains most; Asawa: GPT-5 MTOB 46.2 to 47.8 versus GPT-4o mini 33.1 to 45.8).

**Interventions in LLMs that worked.** Trained advisor (+27.4% relative on RuleArena Taxes), consult-on-trigger (ARIA 48.0% vs Always 34.0%), sparse verified lookahead (+3.0%).

**Did not work.** Untrained advisors (GPT-4.1 mini RuleArena 64.8 to 52.0; MTOB untrained advisor 33.2 vs student 33.1). A prompt saying "be efficient" (no gain, c19). Self-critique without an outside signal (GPT-4-Turbo GSM8K 91.5 to 88.0, d15). Prompting frontier models to judge idea success (51.9%, d18). Zero-shot small models calling an advisor (accuracy often lower on the problems where they call, d17). Fine-tuning on self-generated reasoning (47.8-48.0%).

## 6. Language models

**As mentors for humans.**
- METIS (research mentor with stage detector, tools and memory): judged better than Sonnet 4.5 in 71% and GPT-5 in 54% of 90 prompts, three LLM judges, ties excluded. Gains were largest in document-grounded stages D-F. Human data are only a 50-tester survey without a control (helpfulness 4.22/5; reuse 90% yes, 10% maybe). Authors call the GPT-5 comparison directional.
- Mentigo (classroom mentor agent, n=12): knowledge post-test 4.33 to 6.67, d=0.944; baseline d=0.036; goal clarity p=0.051 (not significant). Students said the baseline just tells what to do; Mentigo shows steps of thinking.
- Luo 2024 (GPT-4o, LLaMA 3, PaLM 2; 3 profiles, 15 questions, 2 raters): GPT-4o rated highest, PaLM 2 lowest. Models insert identity words (Hispanic, woman) into advice. Nobody tested whether this changes advice quality.
- Chawla 2026: a 10-week case report of students with an AI co-mentor. No effect size. Students learned to find and fix model errors.

**As advisors to other models.**
- Asawa 2026: GPT-5.2 RuleArena Taxes 67.2 to 85.6%; Gemini 3 Pro SWE agent 31.7 to 26.3 steps with the same 61.2% resolve rate; personalisation reward 40-60% to 85%+. Trained advisor beats GEPA at equal reward-function calls (76.8 vs 58.4 in one setting). Untrained advisor hurts or does nothing. Near the ceiling, gain is small.
- AdviSD: Qwen3-8B advisors for Gemini and Claude: +4.2 to +6.4 (BFCL-v3) and +3.9 to +5.1 (EnvScaler) over advisor-GRPO; beats random selection of the same number of corrections.
- HSAD: 8B advisor, +3.7 points (52.9 to 56.6%) at 37% lower cost per query.
- ARIA: gap recovered 68.2 (SWE-bench), 44.4 (Terminal-Bench 2.1), 80.6% (tau2-bench). Drift Monitor: 29% of advisor calls with equal outcomes; unrequested leftover files 2.48 to 0 per session.
- MentorCollab: +3.0% average, up to +8.0%; moderate intervention best; stronger generators gain less.
- Self-critique baseline (Huang 2024): no gain without an external signal; with oracle labels GPT-3.5 on GSM8K goes 75.9 to 95.5 (not usable in practice).

**As predictors of research success.**
- Wen 2025: zero-shot frontier models near chance (51.9%); fine-tuned GPT-4.1 77.0%; NLP subset 64.4% vs experts 48.9%. Best annotator 60.0%. Experts were fooled by mathematically complex but ineffective ideas.
- GUIDE (7B advisor): Top-30% precision 51.3 vs DeepSeek-R1 50.2, GPT-4o-mini 47.7; effectively parity. Human NeurIPS reference 73.4% accuracy.
- SciImpact: 215,928 pairs, 19 fields; Qwen3-4B fine-tuned beats 30B and o4-mini; Nobel pair accuracy 0.737 to 0.898 (possible pretraining leak).
- Zhang and Evans: 2 million papers; papers with high LLM perplexity get more variable reviews and bimodal outcomes.

**What changed behaviour:** training the advisor on the executor's reward, selecting the corrections that matter, calling the advisor only on trouble, and keeping interventions sparse. What did not: prompts, self-critique, an untrained advisor.

## 7. What our agent should take

Status codes: [E] established, [S] single source, [C] contested. Schema parts: G guardrail, S state, O operator, M memory.

### Add now (established)

1. **Treat outside advice as a hint to verify, never as a result.** G2/G3 (already in schema). [E]. Add one line that an outside hint is checked on something the answer was not fitted to. Evidence: d10, d15, a04, b17, a16.
2. **Self-critique is not a substitute for an external signal.** G2 already says it; keep it. [E]. Evidence: d15.
3. **Give advice per item, not one shared advisor spread over many items.** M/G12 budget. [E] for the human direction (attention dilution, three datasets: a06, a17, b05); the agent version is unmeasured, so this is a design rule, not a measured gain.
4. **Do not cite AlShebli 2020 or LLM-judged mentor wins (METIS) as proof.** Process rule for our notes. Evidence: a15, d19.

### Test first

5. **Divergence check.** After an advisor hint, require the final answer to pass a check that does not use the hint. Part: G3 and O-advisor. [S] (Ma 2020, Xing 2024, Rosenfeld 2022; one shared author). Evidence: a04, b04, b17, a16, d10.
6. **Consult only on a signal** (failed check, disagreement, impasse). Part: G1/S6. [S]. Evidence: d16, d21.
7. **Sparse verified lookahead rather than full-answer hints.** Part: O-advisor. [S]. Evidence: a21, d11.
8. **Use advice for weaker generators only.** Part: S0 gate. [S]. Evidence: d12, d14.
9. **Hindsight advice from logged failures.** Part: M. [S]. Evidence: b26, c08, c07.
10. **Do not add a "will this plan work" selector.** Part: G8. [S] Wen 2025 says prompting is near chance. Evidence: c10, d18.
11. **Persona invariance of advice.** Part: G-bias. [S]. Evidence: c03, c26, d20.

## 8. Concrete tests on our bench

All arms use the same total tokens per item. Items: ARC and BRAINTEASER, plus a held-out math or code set if available.

| Test | Item type | Arms (equal tokens) | Metric | Expected effect |
|---|---|---|---|---|
| T1 copy vs diverge | ARC, BRAINTEASER | (a) plain; (b) stronger-model hint, used freely; (c) hint plus a rule that the final answer must pass a hint-free check; (d) self-critique | Accuracy; share of answers equal to hint; accuracy split by copy vs diverge | (c) beats (b) by 2-5 points when the hint is wrong in about 30% of items; no loss when right |
| T2 consult trigger | ARC, BRAINTEASER | (a) consult always; (b) consult on failed check or disagreement; (c) never; (d) best-of-N | Accuracy per token; calls per item | (b) matches (a) at 30-50% of advisor calls (cf. ARIA 48.0 vs 34.0) |
| T3 sparse vs full hint | Math or code | (a) full hint; (b) 4-8 token lookahead, verifier-gated; (c) plain | Accuracy; hint share in final | (b) +2-3 points over (c); (a) below (b) on strong generators |
| T4 model strength | Same set, 3 model sizes | hint vs none, per size | Gain vs baseline accuracy | Gain falls as baseline rises (d12) |
| T5 advisor vs self-critique vs best-of-N | ARC, BRAINTEASER | advisor, self-critique, best-of-N | Accuracy | Advisor beats self-critique (d15); tie with best-of-N is the likely null |
| T6 shared advisor load | Batches of 20 items | per-item advice vs advice budget pooled over batch | Accuracy per item | Per-item better; tests the attention-dilution analogue |
| T7 plan ranking | ARC candidate programs | model picks the better of two plans vs run both on a held-out example | Pick accuracy vs 50% | Model near 52%; execution wins (G8) |
| T8 persona invariance | BRAINTEASER with added persona text | same item with 3 persona cues | Answer change rate; accuracy | Wording changes, accuracy does not |

## 9. What does not transfer, and why

- **Prizes, careers, publication outcomes.** Citations, NAS election and prizes are institutional outcomes over decades. Our bench has right or wrong answers per item.
- **Tacit knowledge over years.** Human protégés live with the mentor for years. An agent gets one hint in a context window; no persistent apprenticeship (memory aside).
- **Selection of mentors and students.** Matching and sorting drive part of the human result; our agent is assigned its advisor.
- **Network access and reputation.** Prize mentors open doors. A stronger model offers none of that.
- **Independence as time-shifted topic change.** A protégé moves to a new field over 10 years; an agent solves one item. Only "do not copy" transfers.
- **Group size and survival.** Attrition from academia has no counterpart in a program.
- **Coauthorship as proxy.** Retracted for exactly this reason.
- **Human findings on LLM advisors.** METIS and Mentigo are LLM-judged or n=12; they do not show an LLM mentor improves human outcomes.

## 10. Open questions

1. Any randomised or quasi-experimental test of prize-winning mentors or of independence (K21)?
2. Does the independence pattern hold for novelty, disruption and replication, and outside STEM?
3. At equal tokens, does an LLM that diverges from a stronger model's hint beat one that copies? Is there an inverted U?
4. Do trained advisors beat the same compute spent on self-critique or best-of-N, outside the authors' benchmarks?
5. What would METIS and Mentigo show against outcome-based measures?
6. Does an advisor help weaker models more, in a controlled size sweep?
7. Does an advisor shared across many items lose quality under load?
8. Are there independent replications of Ma 2020 in other databases?
9. Do identity words in advice change its quality?
10. Is the 10-year reversal (early lead for non-prize protégés) real, and would a short-horizon agent test miss a late gain?

## 11. Sources

[V] opened (full text or page); [M] snippet or abstract only.

- [V] Ma, Mukherjee, Uzzi 2020 PNAS. https://pmc.ncbi.nlm.nih.gov/articles/PMC7322065/ ; [M] https://www.pnas.org/doi/10.1073/pnas.1915516117
- [V] Malmgren, Ottino, Amaral 2010. https://arxiv.org/pdf/1006.2312 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6697046/ ; [M] https://www.nature.com/articles/nature09040
- [M] Zuckerman 1977. https://en.wikipedia.org/wiki/Harriet_Zuckerman
- [V] Ma and Uzzi 2018. https://arxiv.org/pdf/1808.09412 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6294901/
- [V] Li, Aste, Caccioli, Livan 2019. https://pmc.ncbi.nlm.nih.gov/articles/PMC6858367/
- [V] Lienard et al. 2018. https://www.nature.com/articles/s41467-018-07034-y
- [V] Sekara et al. 2018. https://arxiv.org/pdf/1812.10181 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6294962/
- [V] AlShebli et al. 2020 (retracted). https://pmc.ncbi.nlm.nih.gov/articles/PMC7672107/ ; retraction https://pmc.ncbi.nlm.nih.gov/articles/PMC7752908/ ; preprint https://arxiv.org/abs/1908.03813
- [V] Rosenfeld and Maksimov 2022. https://arxiv.org/pdf/2204.08103
- [V] Xing, Fan, Sinatra, Zeng 2022. https://arxiv.org/pdf/2208.05304
- [V] Xing, Sun, Pan, Livan, Ma 2024. https://arxiv.org/abs/2408.16992
- [V] Rohatgi et al. 2022 S2AMP. https://arxiv.org/pdf/2204.10838
- [V] Waldinger 2010. https://ideas.repec.org/a/ucp/jpolec/v118y2010i4p787-831.html ; Waldinger 2012 (abstract page only). https://ideas.repec.org/a/oup/restud/v79y2012i2p838-861.html
- [V] Azoulay, Graff Zivin, Wang 2010. https://www.nber.org/papers/w14577
- [V] Hong, Liu, Ni 2026. https://arxiv.org/pdf/2608.28616 ; Zeng et al. 2026. https://arxiv.org/pdf/2609.12564 ; Manzo 2026. https://arxiv.org/abs/2608.14843 ; Chang and Fu 2020 (abstract page). https://arxiv.org/abs/2002.07789
- [V] Kumar, Trehan, Chopra 2026 METIS. https://arxiv.org/pdf/2601.13075
- [V] Zha et al. Mentigo. https://arxiv.org/pdf/2409.14228
- [V] Luo, O'Connell, Mithun 2024. https://arxiv.org/pdf/2412.08430
- [V] Chawla et al. 2026. https://arxiv.org/pdf/2605.05144
- [V] Liu et al. 2025 GUIDE. https://arxiv.org/pdf/2507.08870
- [V] Wang et al. 2026 MentorCollab. https://arxiv.org/pdf/2602.05307
- [V] Asawa et al. 2026 Advisor Models. https://arxiv.org/pdf/2510.02453
- [V] Agrawal et al. 2026 AdviSD. https://arxiv.org/abs/2609.38142 ; Koyluoglu 2026 HSAD. https://arxiv.org/pdf/2610.13000
- [V] Sowietzki et al. 2026 ARIA. https://arxiv.org/pdf/2610.13870 ; Kim, Li, Lee 2026. https://arxiv.org/pdf/2610.01236 ; Bird 2026 Drift Monitor. https://arxiv.org/pdf/2612.06122
- [V] Huang et al. 2024. https://arxiv.org/pdf/2310.01798 ; Chen et al. 2025. https://arxiv.org/pdf/2505.05410
- [V] Wen et al. 2025. https://arxiv.org/pdf/2506.00794 ; Zhu et al. 2026 SciImpact. https://arxiv.org/pdf/2604.17141 ; Zhang and Evans 2025. https://arxiv.org/pdf/2509.05591
- [M] LLM technological-impact paper (c13), title and abstract start only. https://arxiv.org/pdf/2611.34300

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 5 established claims: 1 confirmed as written, 4 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **E15.05-K03** (now single-source: the sources are not independent). All coefficients match Ma, Mukherjee, Uzzi 2020 (PNAS), but the four evidence lines are two papers each listed twice, and the second (Xing et al.) shares Yifang Ma, first author of the first, so they count as one lab; Xing also finds an inverted-U (moderate divergence best), not monotone independence.
- **E15.05-K08** (reworded: the sources support less). Numbers match, but Xing 2022 also finds mentees from large groups perform better if they stay in academia (title: succeed in big groups), and Malmgren finds high-fecundity mentors early in career raise protege fecundity by 29%, so 'not better' is selective. Corrected claim: Training many proteges is not clearly better for them: Malmgren et al. found proteges of low-fecundity mentors had 37% above-expected fecundity (high-fecundity mentors helped +29% early in career but -31% late); Xing 2022 found mentees of big groups survive in academia 30-40% less in the 1990s, though survivors from big groups perform better; Ma 2020 found a students-per-mentor coefficient of -0.298 for prizewinning.
- **E15.05-K12** (reworded: the sources support less). The 37% lower cost is relative to the agent's high-effort setting ($1.14 vs $1.81; 56.0% vs 56.6%), not the 52.9% no-advice run, which costs less ($0.93); the SWE 61.2% resolve rate is the Gemini 2.5 Flash baseline (Gemini 3 Pro transfer only says resolve rate unaffected). Other numbers match. Corrected claim: Small trained advisor models improve frozen frontier models: GPT-5.2 RuleArena Taxes 67.2 to 85.6%, Gemini 3 Pro SWE steps 31.7 to 26.3 with resolve rate retained; AdviSD +4.2 to +6.4 pts over advisor-GRPO on BFCL-v3; an 8B hindsight advisor lifted a research agent from 52.9 to 56.6%, above its high-effort setting (56.0%) at 37% lower cost than that setting (but higher cost than no advice: $1.14 vs $0.93). Caveats: an untrained advisor can hurt (GPT-4.1 mini RuleArena 64.8 to 52.0); a trained one beats the GEPA baseline (76.8 vs 58.4); gain shrinks near the ceiling (GPT-5 MTOB 46.2 to 47.8).
- **E15.05-K21** (reworded: the sources support less). Waldinger and Azoulay descriptions check out and Ma 2020/Xing 2024 are observational (matching, not randomised), but the sources cannot establish the universal negative 'no study tests' mentor-independence causally; it is only an absence in the researcher's search. Corrected claim: In the sources found, mentor independence and protege success has only been studied observationally (Ma et al. 2020 uses matched mentors; Xing et al. 2024 and Zeng et al. 2026 use genealogy data), and we found no causal test. Separately, quasi-experiments show advisor or collaborator quality has causal effects (Waldinger 2010: Nazi dismissals of mathematics professors; Azoulay et al. 2010: 112 superstar deaths, 5 to 8% lasting drop in collaborators' quality-adjusted output), so teaching is not pure selection, but none used prize-winning mentors or independence.
- **E15.05-K27** (now single-source: only one opened source, code check).
