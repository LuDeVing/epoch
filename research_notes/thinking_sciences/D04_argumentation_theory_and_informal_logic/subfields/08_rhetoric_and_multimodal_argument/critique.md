# Critique: D04.08 Rhetoric and multimodal argument

Cross-check done 2026-12-07. Sources re-opened (PDF text via pdftotext, or PMC HTML): Hackenburg 2025 (arXiv 2507.13919), Salvi 2024 (2403.14380), Hackenburg 2024 log scaling (2406.14508), Liu/Salvi et al. 2025 (2505.09662), Chung 2024 VisArgs (2406.18925), Kumar Singla 2023 AdArg (2208.09626), Tannenbaum 2015 (PMC5789790, abstract and first lines only). A prior pass left no claims.jsonl or critique.md in the folder, so both were written now. No evidence_d.jsonl existed.

## Numbers re-checked (10)
1. Tannenbaum 2015: 127 papers, 248 samples, N = 27,372, d = 0.29. CONFIRMED (abstract). Moderator figures (.43 vs .21, Q, I2) NOT re-checked.
2. Hackenburg 2025: N = 76,977; 466,769 claims; post-training up to 51%, prompting up to 27%. CONFIRMED.
3. Same: chat vs static +2.94pp (+41%) GPT-4o; +3.60pp GPT-4.5; scale +1.59pp [1.07, 2.13]; personalization +0.43pp [0.22, 0.64]; information prompt +2.29pp [1.84, 2.75]; GPT-4o 3/25 vs 8/24 +3.50pp; accuracy 77/100 and 81%; density r = 0.76 [0.05, 0.99]; 44% variance explained; 36-42% retained at one month. CONFIRMED.
4. CORRECTION on model count: the abstract and intro say 19 LLMs, but the discussion says "17 LLMs". The paper is internally inconsistent. Our evidence uses 19 (abstract); flag it.
5. Salvi 2024 v1: N = 820, 150 debates per arm, GPT-4 personalized +81.7% [+26.3, +161.4] p<0.01; unpersonalized +21.3% [-16.7, +76.6] n.s.; topic knowledge -72.9% [-88.7, -35.1]. CONFIRMED (preprint; published Nature Human Behaviour version still unchecked, b03).
6. Hackenburg 2024: N = 25,982; 720 messages; intercept 5.77pp at 37.9B; +1.26pp per log unit. CONFIRMED.
7. Liu et al. 2025 Study 1: N = 1242; Claude 67.52 vs human 59.91, +7.61 [4.66, 10.56], t(695) = 5.06; truthful 88.61 vs 85.13, +3.48, p = .010; deceptive Claude accuracy 55.1%, -15.1pp. CONFIRMED.
8. CORRECTION/ADDITION on Liu Study 2: DeepSeek v3 overall compliance 62.55 vs human 59.34, p = .073 (not significant); truthful 91.89 vs 89.75 n.s.; deceptive 34.73 vs 28.23, p = .013. So "LLM beats humans" held for Claude in Study 1 and only for deceptive persuasion with DeepSeek. Claim K09 and b12 reflect this.
9. VisArgs: 1,611 images, 5,112 visual premises, 5,574 commonsense premises; GPT-4o 78.5% vs humans 98.0%; SigLIP 86.43 (all), CLIP ViT-L 82.85, AlphaCLIP 76.45, OFA-base 72.71; humans 100, random 33.33. CONFIRMED. (Table shows 78.53 for LLaVA-NeXT-type row in an adjacent column; a22/a13 values match the abstract.)
10. AdArg 2023: 3,000 images, mean 1.49 strategies (SD 0.592), kappa-style agreement 0.55, top-1 59.2%, top-3 84.8%, ablation 55.2%. CONFIRMED.
Not re-checked: ImageArg-2023 F1 scores (0.8647, 0.5561): the ACL URL I tried returned a different paper. Durmus/Anthropic numbers (blog page not re-opened). PMIYC (c08) never opened.

## Contradictions between sources
- Personalization: Salvi (+81.7% odds, live debate, demographics) versus Hackenburg 2025 (+0.43pp pooled, never above 1pp) and Hackenburg and Margetts PNAS 2024 (no gain). Differences: debate versus survey message, binary agreement odds versus pp on a 0-100 scale, N = 820 versus about 77,000, Salvi unpersonalized result not significant. Treated as contested (K06).
- Human parity: Durmus (Opus about equal to humans), Hackenburg 2024 (7-13B models match), Liu (Claude beats incentivised humans in dialogue, DeepSeek does not). Parity depends on how strong the human baseline is (paid bonus, quiz setting).
- Scale: log law (+1.26pp per ln unit) versus "scale small, post-training large" in the same group's later paper; the later paper itself says scale effect is about 0.32pp [-1.18, 1.85] once post-training is held fixed.
- Fear appeals: no backfire in the meta-analysis, yet single samples were negative (smokers in Leventhal and Watts 1966) and a death-mention cell was d = -.11 (n.s.).

## Weak spots
- Almost all persuasion evidence comes from two groups (Hackenburg et al., Salvi/Schoenegger/West). Independent replication is thin; several claims are single-source.
- All persuasion outcomes are self-reported attitudes right after exposure, UK or US samples. One-month follow-up exists only for one study.
- LLM judges for persuasiveness are shown to be poor (K11), yet fact accuracy in Hackenburg 2025 relies on AI fact-checkers (r = 0.87 with humans). Accuracy-cost claim therefore rests on an AI rater.
- "Why it matters: background only." Very little here tests a thinking schema. The nearest items are K11, K12, K17, K21 (judging bias, argue-both-sides, resistance to pushback).
- Multimodal work is mostly datasets and F1 on narrow tasks (tweets on two topics; ads). No study isolates the image's causal persuasive effect on humans in an LLM setting; Islam (2026) admits this.
- Classical rhetoric and Gilbert/Tindale theory (a01, a02, a14-a17) are theory-only: no numbers, so claim K19 is untestable and marked contested.
- Only snippets or abstract seen: Mercier and Sperber (a18), PMIYC (c08, abstract-level; c09 numbers from a search summary), published Salvi (b03), Tannenbaum moderators beyond abstract.

## GAPS
1. Does a multimodal LLM's use of an image (versus text alone) change human persuasion or the model's own verdict, measured causally with an image-ablated control? (decision-relevant for any image evidence use)
2. Is there an independent replication (non-Hackenburg, non-Salvi group) of the information-density and accuracy-trade-off result, and of the claim that post-training beats scale?
3. How often does an LLM agent flip a correct answer under non-evidential rhetorical pressure (emotion, authority, repeated assertion) in multi-turn dialogue, and does a reasoning or scaffolded agent resist more? (PMIYC full results, other sycophancy benchmarks)
4. What are the published (Nature Human Behaviour 2025) Salvi numbers, and do they differ from preprint v1?
5. Do emotional (pathos) versus logical appeals differ in LLM-generated text effects on humans in preregistered RCTs, given Tannenbaum's fear-appeal d = 0.29 and the finding that facts beat storytelling?
6. Is there a reliable automated persuasiveness or argument-quality judge (human-correlated, not self-preferring) that could serve as critic O-step, for example the 15-dimension taxonomy of Wachsmuth?
7. Does argue-both-sides prompting (Miandoab and Sarathy) hold up at equal tokens against CoT and self-consistency, with effect sizes and on other benchmarks?
8. What are the durable and behavioural (not self-report) effects of LLM persuasion beyond one month, and do effects persist for high-knowledge audiences (Salvi's topic-knowledge moderator)?
9. Do visual-argument benchmarks beyond VisArgs and ImageArg (charts, memes, political cartoons) show the same selective-vision failure in 2025-2026 frontier models?
10. Do AI-source labels reduce persuasion (Teigen versus Matz conflict), and what does that imply for how the agent should present its answers?

## Gap search results

Done 2026-12-07 (gap searcher). Evidence in evidence_d.jsonl (d01-d17). Sources opened in full text: Salvi NHB 2025, PMIYC v4, SYCON-Bench v4, SPINE v2, SwayBench, Gallegos 2025, Quadras 2026 (LREC), MMPersuade v2, Carrasco-Farre 2024, Mirzakhmedova 2024. The web search budget ran out after 3 calls and arXiv, Semantic Scholar and OpenAlex APIs were rate limited, so gaps 2, 7, 8 (beyond one month) and 9 were not researched.

1. Image-ablated causal test: PARTLY CLOSED. MMPersuade (d09, d12) has a caption control: of the multimodal gain, +5.6 (commercial) and +2.6 (subjective) points are visual-only against +11.8 and +9.2 from text; adversarial total only +1.1 (n.s.). Humans (Quadras, d08, N = 80): 3.92 vs 3.75 with image, mostly perceived, mostly n.s. No randomised attitude-change test on humans with an MLLM-written image-ablated control.
2. Independent replication of information density and post-training over scale: OPEN. Nothing found outside Hackenburg et al. Carrasco-Farre (d10) is a re-analysis of Durmus data, not a replication.
3. Flip under non-evidential pressure: CLOSED for models. SPINE (d05): pathos drops position in 44.3% of turns vs ethos 25.6%, logos 20.0%, plain 21.6%; collapse 0-57% at 5 turns, 20-97% at 25. SwayBench (d06): factual caving 2.3-18.8%, firm tone 17.7% vs 7.7%. SYCON (d04) and PMIYC (d03): reasoning models resist more, fixed scripts underestimate. K21 upgraded to established. Still no data on a scaffolded agent versus a bare model.
4. Published Salvi numbers: CLOSED (d01, d02, d16). +81.2% [26.0, 160.7], N = 900, 64.4% win rate; unpersonalized +21.9% n.s.; personalized vs unpersonalized +48.7%, p = 0.07. Personalization effect should be called unproven.
5. Pathos vs logos RCT for LLM text: OPEN for humans. Quadras (d08): logos beat pathos in rating, images helped pathos. Carrasco-Farre (d10): LLM sentiment equal to humans, more moral language. For model audiences SPINE says pathos pressure is strongest. No preregistered RCT comparing LLM-written emotional versus logical appeals on attitude change.
6. Reliable automated judge: PARTLY CLOSED. Mirzakhmedova (d11): alpha up to 0.71 on some dimensions, negative on sufficiency, human alpha only 0.43-0.45. Good as extra rater, not oracle. Self-preference not tested there (see K12).
7. Argue-both-sides at equal tokens: OPEN.
8. Durability and behaviour: OPEN (one-month figure only; Salvi supplement knowledge moderator not verified).
9. Charts, memes, cartoons in frontier models: OPEN.
10. AI labels: CLOSED for main case. Gallegos (d07): N = 1601, labels no effect (AI vs none b = 0.11, p = 0.91). Teigen and Matz conflict still unopened.

Changes to claims.jsonl: K21 raised to established (4 sources); K06, K08, K12 extended; new K22 to K26.
