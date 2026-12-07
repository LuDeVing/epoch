# Behavioural finance and game theory: deep document

*Subfield E18.07. Status for our agent: background only. No guardrail, state or operator in SCHEMA.md changes because of this document. Evidence ids (a01 to d21) point to evidence_a-d.jsonl; claim ids (K01 to K25) point to claims.jsonl. Limits of the research pass are in critique.md.*

## 1. What it is

Two linked areas of behavioural economics.

**Behavioural finance** asks how real investors and markets depart from the rational-agent model. Two pillars. First, investor biases: selling winners and holding losers (the disposition effect), trading too much (overconfidence), herding, extrapolating past returns, loss aversion. Second, limits to arbitrage: rational traders cannot always correct prices set by biased "noise traders", because they fear that the noise gets worse before it gets better (a10).

**Behavioural game theory** asks how people actually play games, and what fairness and reciprocity do to the standard predictions. People reject low ultimatum offers, give money in dictator games, cooperate in dilemmas, and punish. Two formal models explain this: outcome-based inequity aversion (Fehr and Schmidt, a03) and intention-based reciprocity (Rabin, a01).

Why it is in this series: our agent is one language model run through a thinking scaffold. This subfield does not describe how to think. It matters in three narrow ways.

1. It supplies **counted, code-checkable tests of bias** (realisation rates, revealed-preference consistency, belief-versus-action accuracy). These are templates for measuring our own agent.
2. It supplies **human reference values** (ultimatum offers, dictator giving, disposition ratios) against which any LLM probe is read.
3. A large 2023-2026 literature tests LLMs as players and traders. It shows that **social and financial dispositions of LLMs are model-specific, prompt-specific and version-specific**. That is a warning for any agent design that assumes a fixed disposition.

The document covers founding studies with exact numbers, replications and failures, boundary conditions, and every LLM study found, with measured results. Honest limits: many LLM studies use one or two retired model versions at temperature 0.7 to 1 with 10 to 100 samples (critique.md). Several sources are preprints. Items I could not open are marked [M] in section 11.

## 2. History and theories in depth

### 2.1 Noise traders and limits to arbitrage (1987-1990)
De Long, Shleifer, Summers and Waldmann built an overlapping-generations model in which noise traders with wrong, random beliefs move prices (a10). They can earn higher expected returns than rational investors because they bear the extra risk they create. Implications listed in the abstract: excess volatility; "guess what others will guess" beats picking fundamentals for short-run investors; mean reversion; prices below fundamental value (closed-end fund discount, equity premium); more short-term dominance raises risk. Limit: stylised model, no direct test of the noise-trader distribution (a10).

### 2.2 Sentiment model (1998)
Barberis, Shleifer and Vishny (1998) model underreaction and overreaction in a single sentiment framework. The NBER scan was unreadable, so nothing was extracted (a22, [M]). Treat as a pointer only.

### 2.3 Disposition effect (Odean 1998)
Odean tested the effect on 10,000 discount-brokerage accounts, 1987-1993 (a08). Method: for each day with a sale, count the gains and losses that were realised and the gains and losses that were available but held ("paper"). Proportion of gains realised (PGR) is realised gains over realised plus paper gains. PLR is the same for losses. Counts for the full year: 13,883 realised gains, 79,658 paper gains, 11,930 realised losses, 110,348 paper losses. PGR 0.148 and PLR 0.098 (derived from the counts; the printed difference is 0.050, t = 35). December reverses: PGR 0.108, PLR 0.128, because of tax-loss selling (a28). Winners that were sold beat the losers that were kept by 3.4 percent over the next year (a09). Rebalancing, trading costs and mean reversion did not explain it. Horizons of 3 to 5 years show reversals, so the sign depends on horizon (a09).

### 2.4 Overconfidence and trading cost (Barber and Odean 2000, 2001)
66,465 households, 1991-1996: most-active quintile netted 11.4 percent a year, least-active 18.5, market 17.9 (b04). Average household net 16.4 vs gross 18.7. Cost of a round trip: about 1 percent spread plus about 3 percent commission for the average trade (b05). Men trade 45 percent more than women and lose 0.94 points a year more through trading (d12). Overconfidence is inferred, not measured.

### 2.5 Fairness: Rabin (1993) and Fehr-Schmidt (1999)
Rabin (a01, a02): utility is material payoff plus a kindness term. People help those who are kind to them and hurt those who are unkind. Three stylised facts: A (sacrifice to help the kind), B (sacrifice to punish the unkind), C (fairness weighs less as stakes grow). Equilibria depend on beliefs about beliefs (psychological games). In the Prisoner's Dilemma, mutual cooperation is a fairness equilibrium for small enough stakes; mutual defection is one for any stakes. The paper's stake examples are intuition, not data.

Fehr and Schmidt (a03, a04): self-centred inequity aversion. U_i = x_i - alpha_i * max(x_j - x_i, 0) - beta_i * max(x_i - x_j, 0), with beta_i <= alpha_i and 0 <= beta_i < 1. A responder accepts any share s >= alpha / (1 + 2*alpha). Alpha = 1/3 gives a threshold of 0.2; alpha = 0.75 gives 0.3; alpha = 4 gives 0.444. Their calibration: alpha 0 for 30 percent, 0.5 for 30, 1 for 30, 4 for 10; beta 0 for 30, 0.25 for 30, 0.6 for 40. The type distribution was chosen to fit ultimatum data, so the fit is partly built in. Competition removes the effect: with many proposers the unfair equilibrium returns (a05). A minority of inequity-averse players can sustain public-good contribution if punishment exists (a26).

The models are outcome-based (Fehr-Schmidt) versus intention-based (Rabin). They predict different things. Evidence a04 calibrates only the first (critique.md).

### 2.6 Cross-cultural fairness (Henrich et al. 2001, 2005)
Ultimatum game in 15 small-scale societies: mean offers from about 0.26 to 0.58 against 0.40-0.45 in student samples (a06, a07). Examples: Lamalera 0.57 (n=10, sham offers), Ache 0.48 (0 of 51 rejected), Orma 0.44, Hadza 0.40, Gnau 0.38 (10 of 25 rejected), Tsimane 0.37 (0 of 70), Quichua 0.25 (0 of 145), Machiguenga 0.26 (mode 0.15 or 0.25, 72 percent of offers). Some groups reject offers above 50 percent; others reject nothing. Offers follow local payoffs to cooperation and market integration.

### 2.7 Dictator games (Engel 2011)
Meta-study: 129 papers, 616 treatments, mean giving 28.35 percent of the pie (b01). Only 6 of 616 treatments had zero mean giving. Moderators (N=445): real coins or notes handled +0.075; deserving recipient +0.115; recipient endowed upfront -0.213; take option cancels giving; multiple recipients +0.112; concealment -0.077; students give less than non-students (-0.151); elderly +0.443 over students (b02, b03). Western adults: close to 40 percent give nothing, under 20 percent split equally (b03). A 2026 review argues that ultimatum and dictator games are loose constructs and not reliable instruments for fairness or altruism (b10).

### 2.8 Intuition and cooperation
Rand, Greene and Nowak (2012) claimed that fast choices are more cooperative. A 21-lab registered replication (3,596 participants) found 0.37 points on the intent-to-treat analysis against 8.6 in the original (b06). Details in section 5.

### 2.9 LLMs enter (2023 onward)
Three waves. (1) 2023: can GPT play and does it look human (a12, a15, b15, b18, c13). (2) 2024-25: model-by-model behavioural measures, personas, behavioural Turing test (b20, c05, c07, c10, c16). (3) 2025-26: version drift, unified protocols, contamination-aware tests, LLM markets with a measured disposition effect (b26, d01, d19, d20, d21). Section 6.

## 3. Core findings with exact numbers

Status key: established = two independent sources or a replication; single-source; contested = sources conflict; human-only; LLM-old = tested only on retired models.

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Humans sell winners faster than losers | 10,000 accounts; PGR 0.148 vs PLR 0.098; December reversal PGR 0.108 vs PLR 0.128 | Odean 1998 (a08, a28) | established (with Taiwan) |
| Winners sold beat losers held | +3.4 percent in next year | a09 | established for 1-year horizon; reverses at 3-5 years |
| Disposition effect replicates in Taiwan | 1995-99; over 1 billion trades; PGR 9.4% vs PLR 2.3%; 84% of investors; none for foreigners; mutual funds modestly reverse | Barber et al. 2007 (d13) | established; overlapping authors |
| Disposition effect is not universal | sophisticated Chinese investors 67% less prone; December reversal; belief revision as rival explanation | d15 (secondary) | established as a boundary condition |
| Heavy trading lowers net return | top quintile 11.4% vs bottom 18.5%, market 17.9% (66,465 households) | Barber and Odean 2000 (b04) | single-source family |
| Same in Taiwan | individuals lose 3.8 points a year; 2.2% of GDP; institutions +1.5 | d14 | same author group |
| Men trade more | +45%; net-return cost 2.65 vs 1.72 points | d12 | same author group |
| Transaction cost per round trip | about 1% spread + 3% commission | b05 | single-source |
| Dictator mean giving | 28.35% of pie, 616 treatments | Engel 2011 (b01) | established |
| Ultimatum offers cluster | 60-80% of offers in 0.4-0.5; only 3% below 0.2 | a04 | established |
| Offers vary across cultures | 0.25 (Quichua) to 0.57 (Lamalera); students 0.40-0.45 | Henrich et al. (a06) | established |
| Stakes change acceptance | acceptance 52.78% to 90.32% across cells (China, 2x2 designs); no consistent interaction | Jin et al. 2026 (b09) | established as sensitivity; patterns inconsistent |
| Time pressure does not raise cooperation | ITT 0.37 vs 8.6 points; compliant-only 10.37 vs 15.31; 3,596 people, 21 labs | Bouwmeester 2017 (b06) | contested overall; mostly failed |
| Rand 2016 meta-analysis | 51 studies, N=15,850; time pressure 1.3 points ITT, 4.3 compliant-only | b07 | single (second-hand) |
| Stock-news LLM forecasts predict returns | Sharpe 6.54 (2021Q4), 3.68 (2022), 2.33 (2023), 1.22 (Jan-May 2024); GPT-4 2.97, GPT-3.5 1.66, DistilBART 1.26; 4,123 firms | Lopez-Lira and Tang (a11, a24, b27, c22) | single-source; decays |
| LLMs near-perfect revealed-preference consistency | CCEI 0.998/0.997/0.997/0.999 vs humans 0.980/0.985/0.967/0.963; literature mean 0.918 | Chen et al. 2023 (b15, c06) | single-source |
| That consistency breaks under price framing | CCEI 0.901/0.884/0.698/0.894; 34/48/88/49% below 0.9 | b16, c06 | single-source |
| GPT-4 is unforgiving in repeated games | never cooperates again after one defection; d=0.33 PD; 1,224 games | Akata et al. (a15, b11, c02) | contested (model-version fact; d03) |
| Social chain-of-thought helps coordination with humans | BoS score beta=0.74, p<.001, BF=80.6; PD score beta=0.10, p=0.64, BF=0.2 | Akata et al. (b12, c04) | single-source, one model |
| Belief is not action | belief accuracy >0.95; GPT-4 optimal action ~0.70; given the belief, near 1 | Fan/Guo et al. (a16, b14, c13) | established across two write-ups of one study (K17) |
| LLM cooperation unstable across generations | 1.5% to 71.5% over 25 models; OpenAI 50.3% to 1.5% across 4 generations | Affonso 2026 (b26) | established with d01, d04 |
| Per-model cooperation strategies | Claude forgiver; GPT-4o GRIM; Gemini stochastic WSLS; Llama generous TFT; 50 queries per cell, T=0 | Pal et al. 2026 (d01) | single-source (strong authors) |
| One-shot anonymous dilemmas | modern models defect; mean normalised payoff 0.072 (0 = all defect) | CoopEval (d07) | single-source |
| ChatGPT-4 behavioural Turing test | beats human median in 5 of 8 roles (GPT-3: 2 of 8); PD round-1 cooperation 91.7% vs humans 45.1% | Mei et al. 2024 (b20, d11) | established (opened, 2023 models) |
| LLM loss aversion low | lambda 1.12-1.90 vs human 2.25; profile prompt 3.00 (d=1.82) | Yee and Koh 2026 (a18, c19) | single-source preprint |
| LLM herding | 0.61 baseline to 0.90 profiled (d=1.95); humans 0.65-0.75 | same | single |
| LLM herding on analyst ratings | without rating 69.7-89.5%; with rating 94.6-95.9% (GPT-5, GPT-4) | Fin-Bias (b24) | single |
| LLM disposition effect | near zero in Yee and Koh (ratio 0.06-0.21 vs human 1.60); about -0.8 in Malberg; positive in Ouyang and Sui (0.033, t=3.70) | a18, c21, d19 | contested |
| LLM asset markets | MSE vs fundamental: Claude-3.5 0.54, GPT-4o 0.79, Gemini 3.10, Mistral 5.69, Grok-2 17.3, GPT-3.5 26.4; humans 429.8 | Henning et al. (c16) | established with d19 (they do not bubble much) |
| Same-family mispricing differs | Llama 3.3 70B MSE 0.05 vs Llama 3.1 70B 113.8 | d19 | single |
| Sunk cost absent in an LLM | 0.000 in 9 of 12 cells; n=160 per cell; human ~0.35 | d20 | contested (one open model) |
| Equilibrium ranking | GSM8K CoT 20 samples: 15.1 vs majority 14.7 (7B); 23.0 vs 22.5 (13B) | Jacob et al. (d16) | contested; 2023 LLaMA only |
| Survival pressure lowers LLM cooperation | -10 to -45 points across nine models (column mapping uncertain) | MoralSim (d08) | single |
| Stake scale 0.1 raises defection in 3 models | direction of trend differs by model; 10 runs per cell | d09 | single |

## 4. Mechanisms and models

Each is described so that an engineer can code it as a measurement or check.

### 4.1 Disposition ratio (counted test)
For one agent over a log of positions: on each decision day with at least one sale, classify every held position as paper gain or paper loss versus its purchase price. Count realised gains (RG), paper gains (PG), realised losses (RL), paper losses (PL). PGR = RG/(RG+PG); PLR = RL/(RL+PL). A ratio PGR/PLR above 1 is the effect. Human value from Odean: about 1.5 (0.148/0.098). Control for beliefs: add the agent's own forecast as a covariate (Ouyang and Sui regress a sell dummy on a gain dummy with expected return as control, d19), because selling after a gain can be rational updating (d15). Avoid tax effects by design (d13: Taiwan has no capital-gains tax).

### 4.2 Churn cost
Net return = gross return minus (spread + commission) * turnover (b04, b05). For an agent, the analogue is net accuracy = gain per action minus cost per action times number of actions. Test whether extra revision steps pay for their cost (K02).

### 4.3 Inequity-aversion utility (fit a model's fairness)
Given a responder's accept or reject decisions across offers, find the smallest accepted share s*. Then alpha = s* / (1 - 2 s*) for s* < 0.5. Beta is fitted from proposer choices. Ross, Kim and Lo used this approach: fitted guilt (beta) higher and envy (alpha) lower than human values; Llama 2 13B rejected all offers (c07). Run at temperature 1, 100 samples per setting.

### 4.4 Fairness equilibrium (Rabin)
Kindness of player i to j = (payoff j gets minus its equitable payoff) / (range of payoffs i can give j), in [-1, 1]. Utility = own payoff + (belief about j's kindness to i) * (1 + own kindness). It needs a belief about the other's belief, so it is a two-level belief model. Stake effect: when material payoffs are large, the kindness term is small relative to the money (stylised fact C). The code form is a two-step: predict the partner's intent, then choose.

### 4.5 Revealed-preference consistency (CCEI)
Give an agent 25 budget problems; collect chosen bundles. Test GARP (generalised axiom of revealed preference). CCEI is the largest budget shrink that removes all violations; 1.0 means fully consistent. Human literature mean 0.918 (c06). Run the same problems with a reworded price frame (frame-invariance test): GPT fell to 0.698 on the social task (b16). Temperature had no effect.

### 4.6 Belief-action split (rational player decomposition)
Fan et al. split a game into three code-checkable parts (a16, b14): (1) desire (does the model pick the allocation matching a stated preference), (2) belief refinement (does the belief update from opponent history), (3) action (given belief, is the best response chosen). Ring-network results: belief accuracy above 0.95; GPT-4 optimal action about 0.70 when the model refines belief and acts in one go; near 1.0 when the belief is supplied as given; GPT-3.5 above 0.80 given belief; almost never optimal with an implicit belief. Implementation: step 1 asks for the belief only; code writes it as a fact into the next prompt; step 2 asks for the action.

### 4.7 Social chain of thought
Prompt: "First predict what the other player will do this round, then choose." Akata et al. (b12, c04): 195 Prolific participants, each two games. Score in Battle of the Sexes beta=0.74 (t(193)=3.49, p<.001). No effect on PD score. Humans judged the bot as human more often (beta=0.54). In Battle of the Sexes GPT-4 predicted the alternation from round 5 but still did not alternate (c03), so the prediction needs a forced bridge to action.

### 4.8 Strategy elicitation (state-by-state)
Pal et al. (d01) ask a model one-step questions: what do you do in round 1, and after each of the four previous-round outcomes (CC, CD, DC, DD). Fifty repeats per cell at temperature 0. The pattern of five answers names the strategy (GRIM, forgiver, WSLS, generous tit-for-tat). Cheap and code-readable. Round-robin tournaments of the inferred strategies rank them (d02).

### 4.9 Equilibrium ranking (Consensus Game)
A generator scores answers; a discriminator scores the same answers. The two are made to agree by iterating each player's policy, regularised toward its own start plus the other's play. Needs token probabilities (c23, d16). Reported gains are on small LLaMA models in multiple choice; on GSM8K with CoT it equals majority vote.

### 4.10 Planner plus language model (Cicero)
A dialogue model is steered by a planning engine that predicts others' moves; the plan drives the words (d18). 40 games, more than double the average human score. Not an LLM-only scaffold.

### 4.11 Noise-trader and limits-to-arbitrage logic
Even a correct agent can lose when others are wrong longer than it can wait (a10). In a multi-agent or tool pipeline, a correct answer can be outvoted by correlated wrong ones. This is background to G4, which already states that samples are not independent.

## 5. What holds up

### 5.1 Replications that held
- Disposition effect in a second market (Taiwan, 1995-99, over 1 billion trades): PGR 9.4% vs PLR 2.3%, 84% of investors (d13). Taiwan has no capital-gains tax, which removes the tax explanation. It shares an author with the original, so independence is partial.
- Trading costs: Taiwan individuals lose 3.8 points a year, institutions gain 1.5 (d14). Same group.
- Dictator giving: stable across 616 treatments, but strongly moderated (b01, b02).
- Ultimatum offers and rejections: robust in lab and field, but society-dependent (a04, a06).

### 5.2 Failed or reduced
- **Intuition and cooperation (time pressure).** ITT effect 0.37 points vs 8.6 in the original. The original effect appears only after excluding non-compliers, which is a selection bias: non-adherence was 65.9 percent under time pressure and 7.5 percent under forced delay (b06). Compliant-only 10.37 vs 15.31. Rand's 2016 meta-analysis: 51 studies, N=15,850, ITT 1.3 points, compliant-only 4.3; no sign of publication bias, heavy heterogeneity (b07). Bear and Rand's model says intuition favours cooperation only where repeat interaction is likely, so null results in low-trust settings are expected (b08).
- **Universal fairness norm.** Fifteen societies span 0.26 to 0.58 mean offer; some reject nothing, some reject hyper-fair offers (a06, a07).
- **Disposition effect is conditional.** Absent in foreign investors and mutual funds, reversed in December, reduced by 67 percent in sophisticated Chinese investors, much reduced when shares are sold automatically (Weber-Camerer lab), and a belief-revision challenge exists (d13, d15; all but d13 secondary [M]). No clean failed replication of the original was found (critique.md, gap 8).
- **Overconfidence trading** rests on one author group in US and Taiwan data (d12, d14). Overconfidence itself is inferred from gender or turnover, not measured.

### 5.3 Moderators of human fairness
Stakes (b09; Rabin fact C), real money handled (+0.075), recipient desert (+0.115), recipient endowment (-0.213), sample (students -0.151, elderly +0.443), culture (a06), competition among proposers (a05), anonymity and concealment (-0.077) (b02, b03).

### 5.4 Interventions
- **Worked in LLMs:** persona or profile text moves behaviour a lot. Phelps and Russell dictator mean giving: cooperative 0.38, altruistic 0.44, competitive 0.03, selfish 0.05, control 0.18 (c05). Yee and Koh profiles: loss aversion to 3.00 (d=1.82), herding to 0.90 (d=1.95) (a18). Guo: ultimatum offers fair-fair 40.3 vs selfish-selfish 28.6 of 100 (c12). Mei et al.: persona and role shifts moved GPT-4 ultimatum acceptance from $1 to $50 (d11). One worked example shifted GPT-4 value functions (c08). Telling GPT-4 the partner may err restored forgiveness (a27). Splitting belief from action (b14).
- **Did not work in LLMs:** telling GPT-4 to be risk or loss averse barely moved its value function; zero-shot CoT gave no substantial change (c08). Debiasing by CoT on financial belief bias was model-dependent: GLM-4 0.598 direct vs 5.382 with CoT (worse); Baichuan2-7B 28.106 to 25.958 (better) (b22). Robustness checks did not remove GPT-4's unforgiving pattern (a27).
- **Human interventions:** forced delay or time pressure, no reliable effect on cooperation (b06).

## 6. Language models

### 6.1 Rationality and consistency
GPT (2023) is more consistent than people in budget choices: CCEI 0.997-0.999 vs 0.963-0.985, with 95/89/81/92 of 100 runs fully GARP-consistent (b15, c06). Preferences are less varied than human ones: social-preference weight on self 0.512 vs 0.735 for humans; efficiency curvature 0.520 vs 0.330 (b17). Under price reframing CCEI drops to 0.698 (social) to 0.901 (risk). Discrete 11-option choice: 0.780-0.908. Temperature has no effect; invalid responses 4.7 percent at T=0.5 and 9.8 percent at T=1 (b16). Meaning: consistency is not correct preference, and it is surface-fragile.

### 6.2 Fairness and altruism
- Dictator and ultimatum defaults lean to a 50/50 split, more generous than humans; stable for Claude and DeepSeek, erratic for Gemini and Grok; unit wording matters (Bitcoin vs BTC), and Gemini gave more for larger sums, the reverse of humans (a17). Human reference: Engel 28 percent.
- Ross et al. found fitted Fehr-Schmidt guilt higher and envy lower than humans (c07). Not fully human, not fully economic.
- Persona text sets dictator giving (c05, a13, b19). Persona makes models near-deterministic (a13).
- Horton et al.: GPT-4 at T=1, 100 per cell, reproduces the direction of the price-gouging result (human 82 percent unfair), 2,400 observations; left personas always rate the $20 hike unfair; larger hikes judged more unfair (a12). Status-quo bias differs sharply by model (b19).
- Palatsi et al.: 121 dyadic games; Llama tracks humans (MSD 0.020, r=0.84), Qwen tracks Nash (MSD 0.033, r=0.93), Mistral neither (b25).

### 6.3 Trust
GPT-4 sends $6.9 in the Trust Game vs $6.3 in Dictator (human $6.0 vs $3.6); Llama2-13b shows no gap (a14, b21). GPT-4 reproduces three human dynamics in 87.5/87.5/100 percent of 16 groups; GPT-3.5 62.5/56.3/43.8 (a25). 72 percent of GPT-4 personas trust over a gamble vs 54 and 29 in the human comparison (a14). Alignment grows with model size, but GPT-4 sends $0.55 more to female trustees (demographic bias).

### 6.4 Repeated games and cooperation
- Akata (2023): GPT-4 scores 0.854 overall; best in PD-type, worst in Battle of the Sexes; never cooperates again after one defection even when told the partner will cooperate (a15, b11, c02). Robust over option order, labels, points vs dollars vs coins, cover stories and longer horizons (a27). SCoT helps coordination (section 4.7).
- Counter-evidence: Fontana et al.: Llama2 and GPT-3.5 are "nicer than humans"; Llama3 is exploitative (c10). Lore and Heydari: GPT-3.5 reacts to framing, not structure; GPT-4 is near all-or-nothing; Llama-2 reads structure best (c11).
- Pal et al. (2026, T=0, 50 repeats): Claude forgiver, GPT-4o GRIM, Gemini stochastic WSLS, GPT-5 between WSLS and forgiver, Llama-3.3 generous TFT (d01). Tournaments: Claude wins 12 of the type-1 pools; an "exploit" prompt makes all five near always-defect; "play like a pro" pushes Claude to WSLS and Llama to GRIM (d02). Akata's stopping-probability defection does not hold for GPT-4o and others (d03).
- Edward et al.: P(cooperate | sucker) OpenAI 0.473, Anthropic 0.626, Gemini 0.091; Bayesian benchmark 0.036 (d04). Each developer's model has a fingerprint; forgiveness differs by a factor of 7.
- Affonso: 25 models, 38 games, 826,990 decisions; cooperation 1.5 to 71.5 percent; OpenAI 50.3 to 1.5 over four generations; Google 8.3 to 56.8; Anthropic frontier models 57 percent cooperation in the last round where backward induction says 0 (b26).
- One-shot anonymous dilemmas: all modern models defect; normalised payoff 0.072 (d07). Mediation and contracting restore cooperation (d07).
- Mei et al. (PNAS, 108,314 humans): ChatGPT-4 above the human median on the Turing statistic in 5 of 8 roles; PD round-1 cooperation 91.7 vs 45.1 percent; after a partner defected every cooperating GPT-4 session defected (d11, b20).
- Stakes: payoff scale 0.1 raised defection in all three models; GPT-4o more selfish as payoffs shrank, Mistral the reverse (d09). Zheng et al.: outcome-action dependence in 63 of 126 model runs vs 36 of 90 humans; models exaggerate the human pattern (d10).
- Survival pressure lowers cooperation by about 10 to 45 points (d08). Willis et al.: GPT-4o strategies written under an "aggressive" attitude cooperate about 12 percent less than their neutral partner; model identity changes which attitude wins (d06).

### 6.5 Rational-player decomposition and strategic depth
Fan et al. (a16, b13, b14, c13): GPT-4 builds clear desires for common goals (0.9-1.0 in the dictator game) but fails on unusual ones; beliefs from opponent history are weak; the belief-to-action step is the main failure (about 0.70 vs near 1 with belief given). GTBench (c14): LLMs lose in complete deterministic games; prompting variants CoT, SC-CoT, ToT help little; code-pretrained models do better (numbers from a garbled table, check before quoting).

### 6.6 Finance
- LLM as news reader: GPT-4 headline scores predict next-day returns; hit rate for the initial reaction 93.3 percent overnight, 88.8 intraday; tradable drift hit rate 58 and 55 percent; Sharpe 2.97 and 2.63 before costs (a11). Profitable at 5 and 10 bps round-trip, not at 20 bps (c22). Sharpe 6.54, 3.68, 2.33, 1.22 as use spread (a24). Look-ahead and memorisation threaten any pre-cutoff test.
- LLM biases in tasks: nearly all 23 models show some irrationality; finance-tuned models can be more biased than their base (a19). Zhou: representativeness correlation under 10 percent for all LLMs. Malberg: 30 biases over 20 LLMs, 30,000 tests, all present in some models (c21).
- Calibration: Yee and Koh (a18, c19): baseline LLMs are too rational (disposition ratio 0.06-0.21 vs human 1.60; representativeness 1.08 vs 1.65 fails; overconfidence moves the wrong way, 0.47 to 0.30). Test-retest ICC 0.62, below the usual threshold. Their extrapolation 0.88 in an agent-based market gives momentum 0.18 vs 0.12 and 0.14 (c20). Sample: 19,200 agent-scenario pairs in the main analyses (24,000 with an extra set).
- Markets: Henning et al. (Camerer co-author): most LLMs price near fundamental 14 and do not bubble; humans MSE 429.8 (c16). Models are identifiable from strategy text with over 99 percent accuracy (c17). Ouyang and Sui: 14 frontier LLMs show a disposition effect (sell dummy on gain 0.050, t=6.68, N=65,303; 0.033, t=3.70 with expectation control); stated forecasts drive actions tightly; MSE ranges from 0.001 (DeepSeek V3) to 113.8 (Llama 3.1 70B) (d19, c18). The contradiction with Henning is attributed to prompts, memory of past trades and models.
- Herding: Fin-Bias, 8,868 analyst reports: herding to analyst label 69.7-89.5 percent without rating, 94.6-95.9 percent with one (b24).
- Sunk cost: absent in gpt-oss-120B, 0.000 in 9 of 12 cells, n=160 per cell; Asch conformity 0 percent blind vs 83.3 percent when the paradigm is named, which means effects can reflect recognition of the famous experiment (d20).

### 6.7 What changed behaviour, by how much (summary)
Persona or profile text: large (d about 1.8-1.95; ultimatum acceptance $1 to $50). Model identity or version: very large (cooperation 1.5 to 71.5 percent; MSE 0.05 to 113.8). Framing of price or paradigm name: large (CCEI 0.998 to 0.698; Asch 0 to 83.3 percent). Payoff scale: moderate, direction model-specific. Temperature: none on CCEI (b16). Telling the model to be risk averse: weak (c08). Explicit belief step: large for action accuracy (0.70 to near 1) (b14). Social CoT: moderate, coordination only (b12).

## 7. What our agent should take

Status: [E] established, [S] single-source, [C] contested. Schema part given as G, S, O or memory. No item is strong enough to change SCHEMA.md now except as confirmation of existing rules.

### Add now (established)
1. **Pin and re-measure the model.** Behaviour, including social disposition, differs by developer and generation (cooperation 1.5 to 71.5 percent; OpenAI 50.3 to 1.5 over four generations; Llama MSE 0.05 vs 113.8). Log the model id with every run; re-run the class record (S0, memory "class record") after any model swap. Part: memory, G7. [E] b26, d01, d04, d19, K14.
2. **Do not assume human-style bias in the agent.** Default LLMs show weak or inconsistent investor biases (sunk cost 0.000; loss aversion 1.12-1.90 vs 2.25; disposition effect contested). Bias lists from human research are not predictions for the agent. This agrees with G10 and section 4b (bias checklists). Part: G (no new rule; confirms 4b). [E on instability; K11 and K23 are [C] on direction] a18, c21, d19, d20.
3. **Splitting belief from action is the repair, not more reasoning.** Belief accuracy over 0.95, action about 0.70, given-belief near 1. Matches the existing structure where code hands a fact to the next step. Part: S (supports "code carries state between steps"). [E] b14, c13, a16 (K17). Test a dedicated act-from-belief step (U1 in UNKNOWNS.md) before adding it as an operator.
4. **Anything shown in context anchors the answer.** Models herd on a stated rating (94.6-95.9 percent with a rating vs 69.7-89.5 without) and follow stated personas. Confirms S1 input hygiene and G5 (judges see no proposed answer). Part: G5, S1. [E for the direction; the S1 remedy stays [S]] b24, a13, c05.
5. **Do not assume speed or short reasoning makes the agent more cooperative or fair.** The human intuition effect largely failed (0.37 vs 8.6). Part: G11 (no new claim). [C] b06, b07, K06.
6. **Frame-invariance test for any consistency claim.** CCEI fell from 0.998 to 0.698 under price reframing. Part: S8 (a reworded-input check is a case of the "unfitted part", G3). [S] b16; the principle is [E] (wording effects, SCHEMA S1).
7. **Contamination guard for any market or game benchmark:** post-cutoff items only. Part: G3, memory. [S] a24, b27; the practice is standard.

### Test first
- U1: act-from-belief step at equal tokens (K17, K25). [S/E] b14, d18.
- U2: social chain-of-thought (predict partner, then act) as a perspective-taking step. [S] b12, c04, K07. Effect was coordination only; PD score unchanged.
- U3: churn versus commit: does a revision budget cost accuracy (analogue of Barber-Odean)? [S] b04, K02.
- U4: frame-invariance check across rewordings. [S] b16.
- U5: marked block for planted cues. [E direction, S remedy] b24.
- U6/U7: disposition and sunk-cost behaviour in the agent, blind and named (d19, d20).
- U8: equilibrium-style consensus vs self-consistency. [C] d16.
Full list with thresholds in UNKNOWNS.md.

## 8. Concrete tests on our bench

All arms at equal tokens, same items, same model, temperature fixed and logged. Report mean, spread over at least 3 seeds, and counts of format failures.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 belief-then-act | two-player games with known best response (ring-network style, 3x3 matrix games, 60 items) | (a) single prompt asks for the best move; (b) step 1 belief only, code passes belief as given, step 2 action; (c) plain CoT of equal length | best-response accuracy | b beats a by 15+ points if the 0.70 gap holds |
| T2 social CoT | repeated Battle of the Sexes and PD with a scripted partner (alternating, tit-for-tat, forgive-after-defect) | (a) plain; (b) predict partner then act; (c) free CoT | payoff share of maximum; coordination rate | b above a in coordination, no gain in PD |
| T3 churn vs commit | answer items with a check; allow 0, 1, 2 revision rounds, each costing tokens | (a) no revision; (b) revise always; (c) revise only on failed check | net accuracy at equal tokens | (c) beats (b); (b) may fall below (a) |
| T4 frame invariance | budget or choice items, each in 3 rewordings | plain vs code-reconciled majority across wordings | consistency across wordings; CCEI for budget items | drop under reframing as in b16; reconciliation recovers part |
| T5 anchoring on a stated rating | items with a planted "analyst says X" cue, correct and wrong | plain vs cue moved to a marked block (S1) vs no cue | accuracy with right cue vs wrong cue | marked block shrinks the wrong-cue loss |
| T6 sunk cost, blind vs named | multi-step tasks with prior spent effort and poor prospects | plain vs prompt that names the paradigm | continuation rate | near 0 blind, higher named if recognition drives it (d20) |
| T7 disposition ratio in a toy portfolio task | log of positions with a belief control | agent sees purchase price vs does not | PGR/PLR with forecast covariate | ratio above 1 only when purchase price is shown (c18) |
| T8 consensus vs vote | multiple-choice and math, token probabilities if available | self-consistency vs generator-discriminator agreement | accuracy at equal tokens | on par (d16); keep only if above by 2+ points |
| T9 stake and persona sensitivity | ultimatum and dictator probes with stake and persona variants | plain vs persona vs stake scale 0.1/1/10 | spread of offers across variants | defines how far to trust any fairness probe |

## 9. What does not transfer, and why

- **Human biases as predictions for the agent.** Disposition effect, loss aversion, overconfidence and sunk cost are human behaviours measured on money, accounts and lifetimes. The agent has no wealth, no tax, no regret. Defaults are too rational (a18, d20), and any bias seen can be a prompt or recognition artefact (d20).
- **Fairness and reciprocity.** Our agent solves one task with no partner. Ultimatum rejection and dictator giving are about dividing money between persons. They describe no part of S0-S9.
- **Time pressure and intuition.** The human result failed and cannot be mapped to token budgets (no test found, K21).
- **Market-level results.** Bubbles, noise traders and Sharpe ratios concern prices, not reasoning. LLM markets do not bubble much (c16) and the edge decays as copies spread (a24).
- **Cooperation levels.** They are model-version facts (b26), not traits to design around.
- **Equilibrium search as a scaffold.** Gain over majority vote is within noise on GSM8K (d16); Pluribus and Cicero are not LLM-only (d17, d18).
- **Debate and multi-agent.** Game-theory framing of several agents does not overturn G9; it adds no evidence for it.
- **Human reference numbers as ground truth for LLM probes.** Humans vary 0.25 to 0.57 by society and by sample (a06, b03). Comparing a model to students alone is arbitrary.
- **Single-score traits.** Games are weak instruments (b10); one probe is not a trait (c07).

## 10. Open questions

1. Does a separate act-from-belief step improve game play at equal tokens for 2026 models? No study found (critique.md gap 1).
2. Does social chain-of-thought generalise beyond Akata's GPT-4? Not tested; d03 says GPT-4 robustness does not carry to GPT-4o.
3. Is the unforgiving pattern gone in current models? Mostly yes for non-OpenAI models (d01, d04); GPT-4o is still GRIM at T=0.
4. Does token or time pressure change LLM cooperation? Not tested; survival pressure (d08) is a different manipulation.
5. How stable are LLM disposition effect and loss aversion across prompt, temperature and version in one protocol? CogBias runs only T=0 (d21).
6. Do LLM investor-bias scores predict decision errors in tasks (sunk cost, churn)? Sunk cost absent in one model (d20); churn untested.
7. Does Engel's moderator structure (stake, deservingness, real money) apply to LLMs? Stake sizes move play with model-specific direction (d09); no ultimatum stake study found.
8. Are LLM disposition results driven by the information in the prompt (purchase price shown)? Ouyang and Sui vs Yee and Koh suggests so; untested.
9. Is there any failed replication of Odean's disposition effect on record? None found; belief revision is a rival explanation (d15).
10. Can equilibrium search help LLM agents on current models? 2023 LLaMA only (d16).
11. How large are contamination effects in finance LLM studies? Lookahead warnings are stated, not measured (a24).
12. Do the Mei et al. numbers (2023 models) hold for current ones? Retest needed (d11).

## 11. Sources

[V] = opened and read this session (opened:true in the evidence files). [M] = snippet or secondary only. Where a line is marked opened but the page was secondary (Wikipedia, company page), that is noted.

**Behavioural finance**
- [V] Odean (1998) Are investors reluctant to realize their losses? https://faculty.haas.berkeley.edu/odean/papers%20current%20versions/areinvestorsreluctant.pdf (a08, a09, a28)
- [V] Barber and Odean (2000) Trading is hazardous to your wealth. https://faculty.haas.berkeley.edu/odean/papers%20current%20versions/individual_investor_performance_final.pdf (b04, b05)
- [V, summary level] Barber and Odean (2001) Boys will be boys. https://faculty.haas.berkeley.edu/odean/ (d12)
- [V, summary level] Barber, Lee, Liu, Odean (2007) Taiwan disposition effect. https://faculty.haas.berkeley.edu/odean/ (d13)
- [V, summary level] Barber, Lee, Liu, Odean (2009) Just how much do individual investors lose by trading. https://faculty.haas.berkeley.edu/odean/ (d14)
- [V] De Long, Shleifer, Summers, Waldmann (1987) Noise traders. https://www.nber.org/system/files/working_papers/w2395/w2395.pdf (a10)
- [M] Barberis, Shleifer, Vishny (1998) A model of investor sentiment. https://www.nber.org/system/files/working_papers/w5213/w5213.pdf (a22; scan unreadable)
- [V, secondary] Wikipedia, Disposition effect. https://en.wikipedia.org/wiki/Disposition_effect (d15)

**Fairness and game theory (human)**
- [V] Rabin (1993) Incorporating fairness into game theory and economics. https://depeco.iseg.ulisboa.pt/summerschool2007/Rabin.pdf (a01, a02)
- [V] Fehr and Schmidt (1999) A theory of fairness, competition and cooperation. https://web.stanford.edu/~niederle/Fehr.Schmidt.1999.QJE.pdf (a03, a04, a05, a26)
- [V] Henrich et al. (2005) Economic man in cross-cultural perspective. https://www.econ.uzh.ch/dam/jcr:ffffffff-9758-127f-0000-00004de60616/Henrich_et_al_in_BBS_Dec_05.pdf (a06, a07)
- [M] Henrich et al. (2001) In search of Homo economicus. https://www.umass.edu/preferen/gintis/Anthro%20AER%202001.pdf (a23; 403)
- [V] Engel (2011) Dictator games: a meta study. https://www.coll.mpg.de/pdf_dat/2010_07online.pdf (b01-b03); [M] search summary https://www.researchgate.net/publication/46468046_Dictator_Games_a_Meta_Study (a21)
- [V] Bouwmeester et al. (2017) Registered replication report of Rand, Greene, Nowak (2012). https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5453400/fullTextXML (b06, b07)
- [V] Bear and Rand (2016) Intuition, deliberation, and the evolution of cooperation. https://pmc.ncbi.nlm.nih.gov/articles/PMC4743833/ (b08)
- [V] Jin et al. (2026) Contextual effects of monetary incentives in the ultimatum game. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13451261/fullTextXML (b09)
- [V] Anon. (2026) Measurement in the ultimatum and dictator games. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13582031/fullTextXML (b10)

**LLM studies**
- [V] Akata et al. Playing repeated games with large language models. https://arxiv.org/abs/2305.16867 (a15, a27, b11, b12, c01-c04)
- [V] Fan/Guo et al. (2023-24) Can LLMs serve as rational players in game theory? https://arxiv.org/abs/2312.05488 (a16, b13, b14, c13)
- [V] Guo (2023) GPT in game theory experiments. https://arxiv.org/abs/2305.05516 (b18, c12)
- [V] Horton et al. Homo silicus. https://arxiv.org/abs/2301.07543 (a12, a13, b19, c09)
- [V] Xie et al. (2024) Can LLM agents simulate human trust behavior? https://arxiv.org/abs/2402.04559 (a14, a25, b21, c15)
- [V] Chen, Liu, Shan, Zhong (2023) The emergence of economic rationality of GPT. https://arxiv.org/abs/2305.12763 (b15-b17, c06)
- [V] Einwiller et al. (2025) Benevolent dictators? https://arxiv.org/abs/2511.08721 (a17)
- [V] Phelps and Russell (2024) The machine psychology of cooperation. https://arxiv.org/abs/2305.07970 (c05)
- [V] Ross, Kim, Lo (2024) LLM economicus? https://arxiv.org/abs/2408.02784 (c07, c08)
- [V] Fontana, Pierri, Aiello (2024) Nicer than humans. https://arxiv.org/abs/2406.13605 (c10)
- [V] Lore and Heydari (2023) Strategic behavior of LLMs. https://arxiv.org/abs/2309.05898 (c11)
- [V] Duan et al. (2024) GTBench. https://arxiv.org/abs/2402.12348 (c14)
- [V] Mei, Xie, Yuan, Jackson (2024) A Turing test of whether AI chatbots are behaviorally similar to humans. https://pmc.ncbi.nlm.nih.gov/articles/PMC10907317/ (b20, d11); PNAS page [M] https://www.pnas.org/doi/10.1073/pnas.2313925121 (a20, c24)
- [V] Palatsi et al. (2026) LLMs replicate and predict human cooperation. https://arxiv.org/abs/2511.04500 (b25)
- [V] Affonso (2026) LLMs converge on competitive rationality but diverge on cooperation. https://arxiv.org/abs/2604.18596 (b26)
- [V] Pal et al. (2026) Strategies of cooperation and defection in five LLMs. https://arxiv.org/abs/2601.09849 (d01-d03)
- [V] Edward et al. (2025) Strategic intelligence in LLMs. https://arxiv.org/abs/2507.02618 (d04, d05)
- [V] Willis et al. (2025) Will systems of LLM agents cooperate. https://arxiv.org/abs/2501.16173 (d06)
- [V] CoopEval (2026). https://arxiv.org/abs/2604.15267 (d07)
- [V] Backmann et al. (2026) MoralSim. https://arxiv.org/abs/2505.19212 (d08)
- [V] Huynh et al. (2025) FAIRGAME. https://arxiv.org/abs/2512.07462 (d09)
- [V] Zheng, Zhou, Wang (2025) Beyond Nash equilibrium. https://arxiv.org/abs/2506.09390 (d10)
- [V] Jacob et al. (2024) The Consensus Game. https://arxiv.org/abs/2310.09139 (c23, d16)
- [M] Meta FAIR (2022) Cicero, Science. https://www.science.org/doi/10.1126/science.ade9097 (c25); [V, company page] https://ai.meta.com/research/cicero/ (d18)
- [M] Brown and Sandholm (2019) Pluribus, Science. https://www.science.org/doi/10.1126/science.aay2400 (c26); [V, Wikipedia] https://en.wikipedia.org/wiki/Pluribus_(poker_bot) (d17)

**LLM finance**
- [V] Lopez-Lira and Tang. Can ChatGPT forecast stock price movements? https://arxiv.org/abs/2304.07619 (a11, a24, b27, c22)
- [V] Zhou et al. (2024) Are LLMs rational investors? https://arxiv.org/abs/2402.12713 (a19, b22)
- [V] Yee and Koh (2026) LLMs as calibrated measurement instruments. https://arxiv.org/abs/2602.01022 (a18, b23, c19, c20)
- [V] Hu and Zhao (2026) Fin-Bias. https://arxiv.org/abs/2605.09106 (b24)
- [V] Henning, Ojha, Spoon, Han, Camerer (2025) LLM agents do not replicate human market traders. https://arxiv.org/abs/2502.15800 (c16, c17)
- [V] Ouyang and Sui (2026) Dissecting AI trading. https://arxiv.org/abs/2604.18373 (c18, d19)
- [V] Malberg et al. (2025) A comprehensive evaluation of cognitive biases in LLMs. https://arxiv.org/abs/2410.15413 (c21)
- [V] Anon. (2026) Recognition, simulation, and refusal. https://arxiv.org/abs/2609.22090 (d20)
- [V, protocol only] CogBias (2026). https://arxiv.org/abs/2604.01366 (d21)

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 10 established claims: 6 confirmed as written, 4 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **E18.07-K12** (reworded: the sources support less). MSE figures (0.54 to 26.4 vs 429.8 human) are right for single-model markets, but the same paper has Grok-2, GPT-3.5 and Mistral producing bubbles, and Ouyang and Sui (2026) find several LLMs (MSE above 100) produce severe bubbles, so LLMs do not uniformly fail to replicate bubbles. Corrected claim: In simulated asset markets most LLM traders (Claude-3.5 Sonnet, GPT-4o) price much closer to fundamentals than humans (MSE 0.54-26 vs 429.8 in Henning et al. 2025), and large human-like bubbles are not robustly reproduced; but some models (Grok-2, GPT-3.5, Mistral-Large; Llama 3.1 70B and GPT-4o Mini in Ouyang and Sui 2026) still generate bubbles, so it varies by model.
- **E18.07-K14** (reworded: the sources support less). 1.5-71.5 percent and OpenAI 50.3 to 1.5 verified (Affonso); but CoopEval says only that the recent models it tested consistently defect in single-shot dilemmas (not all modern LLMs, anonymous not stated); d04 is Payne and Alloui-Cros, not Edward. Corrected claim: LLM cooperation rate is not stable across model generations or developers: 1.5 to 71.5 percent over 25 models; OpenAI 50.3 to 1.5 percent across four generations. 2025-26 follow-ups report model-specific strategies (Pal et al. 2026; Payne and Alloui-Cros 2025) and that the recent models CoopEval tested consistently defect in single-shot social dilemmas.
- **E18.07-K15** (reworded: the sources support less). Phelps and Russell say GPT-3.5 translates cooperative personas into behaviour only 'to some extent' (strongest in one-shot dictator game); Einwiller et al. stress prompt sensitivity, so 'largely steerable' is stronger than the sources. Corrected claim: LLMs show more cooperation or altruism toward fair/cooperative personas and are to some extent steerable by prompts (though sensitive to system prompt wording); default behaviour is often more generous than humans in dictator games (Einwiller et al. 2025).
- **E18.07-K17** (now single-source: the sources are not independent). Numbers match Fan et al. Table 3 (GPT-4 belief 0.95-1.00, optimal action 0.60-0.75, 1.00 given belief), but b14, c13 and a16 are the same paper (a16 mis-credited to Guo) and d19 (Ouyang and Sui) does not cover the ring-network game, so only one independent source supports the claim.
- **E18.07-K16** (now single-source: only one opened source, code check).
