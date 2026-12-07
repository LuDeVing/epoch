# Critique: F01.09 Cognitive grammar and construction grammar

## Corrections made (sources re-opened this session as arXiv PDFs)
Confirmed exactly: Scivetti 2025 Exp 1/2 accuracies (GPT-4o 0.88/0.58, o1 0.90/0.46, human 0.90/0.83), 435 items, Bayes factors 4.31 (humans), 2,684 (Llama), 3.6e8 (GPT-4o), 8.2e16 (o1). Mackintosh 2025 (88% vs 64%; Llama 57 to 66 and 33 to 39, 33 = chance). Misra and Mahowald 2024 (70%, 47%, 27 points, 36.5%, 2,448 AANNs, 0.02%). Rozner 2025 (272/277 = 98.2% at 0.78). Weissweiler 2024 (69.75% Mixtral, 57.07% GPT-4, 765 and 127,955 sentences). Zhou 2024 (below 10% CEC, 90% AAP/EAP). Weissweiler 2022 (9710 positive, 533 negative, 80%+ from middle layers). Li 2022 (only 1M MiniBERTa prefers verb sorting, p < .001). Mahowald 2023 (84%, MCC 0.63, 3,420 ratings, beta .04 vs -.513). Hawkins 2020 (50K judgments, 5K pairs, 200 verbs, r = 0.73).

Corrections:
1. c19 says "500 inoculation examples about 89%". The CxGBERT Table 4 "All" row gives 89.3 at 5,000 examples, 87.1 at 1,000, 85.8 at 500, 64.1 at 100. The paper text says "close to 90% after 500", which is loose; the 85-86% figure (Weissweiler 2023 quotes about 85%) is the true 500-example value. Use 85.8 for 500.
2. a17 and c20 read per-frequency-bin numbers from a table whose pdftotext layout is garbled (rows interleaved, 2-50 bin shows 95.05 or 93.66 depending on alignment). Treat bin-level numbers as approximate. Direction (specific constructions easier than very general ones, over 10,000 sentences about 72.5%) holds.
3. c14/c15 attribute the macro average 75.7 to GPT-BERT100M. In the extracted Rozner BabyLM table, 75.7 sits on the LTG-BERT100M line and row labels are interleaved. Row assignment between GPT-BERT100M and LTG-BERT100M is unverified; do not quote a per-model BabyLM figure.
4. a23 (Zhou 2024 table) has column labels not recovered; c10 trained-probe figures (79.3, 86.5, 68.5) are confirmed in Rozner, not in a primary read of the Zhou table.
5. Duplicates: a12/b07/c21 and a22/b19/b20/c01-c05 are the same papers. Independent source counts in claims.jsonl count papers or groups, not lines.

## Contradictions between sources
- Human sorting: English natives and German learners prefer constructions, German natives (N=40) mostly verb, Spanish (N=16) split. The founding result is not uniform across languages or instructions.
- Zhou 2024 says trained probes reach only 68-87% on causal excess while Rozner 2025 gets 98.2% with an untrained affinity score: the failure was in the method, not necessarily in the model's knowledge.
- Weissweiler 2022 (encoders at chance on comparative correlative meaning) versus Rozner 2025 (CC slots follow category constraints) and Scivetti (comparative correlative among the weakest in 2025 chat models): form-level success and meaning-level failure coexist.
- Mahowald 2023: one linguistics-literature claim (adjective order) did not replicate in humans, so the "ground truth" for some construction tests is itself weak.

## Weak spots
- Founding human studies (Bencini and Goldberg 2000, Kaschak and Glenberg 2000, Johnson and Goldberg 2013, Ziegler 2019, Gries and Wulff, Liang, Kirsch) were only seen second-hand through Li et al. 2022 and have no exact effect sizes here (a06-a11 opened:false).
- Langacker's own Cognitive Grammar (construal, profiling, image schemas) was not opened at all. Nothing here tests it on LLMs.
- Goldberg 1995 and Croft not opened. Hawkins 2020 and Nakai 2026 re-checked only for headline numbers.
- No study tests a scaffold or prompt step built on construction grammar at equal tokens. All agent_test entries are proposals.
- Constructions tested are famous, strong-meaning ones (Weissweiler 2023), so results may overstate or understate general ability.
- Chain-of-thought harm (c04) comes from one paper's appendix.
- Model coverage is dated: o1 and GPT-4o dominate; no 2026 frontier model on CxNLI-Distinction.
- No evidence_d.jsonl exists in this folder; nothing further to continue.

## GAPS
1. How do current frontier models (2026) score on CxNLI-Distinction, and does extended thinking close the 0.58/0.46 versus 0.83 human gap?
2. Does any prompt-level step (name candidate constructions, state each one's meaning, then choose) raise distinction accuracy at equal tokens, given CoT lowered it?
3. What are the exact effect sizes and sample sizes of Bencini and Goldberg 2000, Kaschak and Glenberg 2000 and Johnson and Goldberg 2013, read from the primary papers?
4. Why did German natives sort by verb (Kirsch 2019): task instructions, language typology, or failed replication? Is there a pre-registered replication?
5. Does the untrained affinity measure (Rozner 2025) generalise beyond so-that and ten constructions, and could an agent use token-probability evidence as a check?
6. Do Langacker-style construal and profiling distinctions (figure-ground, perspective in passives) have any LLM test with measured results?
7. Does constructional misreading cause real errors in reasoning tasks (instructions, legal or medical text) rather than in NLI benchmarks?
8. Is the o1 drop (0.90 to 0.46) a reasoning-model effect or a prompt-sensitivity effect (Zhou 2024 saw 4% to 84% swings by prompt wording)?
9. Does constructional bleeding (Nakai 2026) affect agent output quality in non-English tasks at a measurable rate?

## Gap search results (evidence_d.jsonl, d01-d20)
Search tools were rate-limited (web search budget exhausted, Semantic Scholar, OpenAlex and arXiv API returning 429), so most work used papers already downloaded plus a few fetches. Paywalled primary papers (Bencini and Goldberg, Kaschak and Glenberg, Johnson and Goldberg) returned 403.

1. Frontier 2026 models on CxNLI-Distinction: OPEN. No published 2026 score found. Newer work exists (Scivetti 2026 version, Oba and Sugawara 2026 CxMP) but was not located (d16, d19).
2. Prompt step at equal tokens: OPEN. Only plain CoT is tested and it lowers GPT-4o to 0.43-0.46 from 0.53-0.58 (d02). Structured step untested.
3. Exact effect sizes of Bencini and Goldberg, Kaschak and Glenberg, Johnson and Goldberg: OPEN. Only design details and secondary summaries (d11-d13). Italian replication-type study read in full (N=39, d14), but numbers lost in the PDF text layer.
4. Why German natives sorted by verb: PARTLY CLOSED. Stated explanations are instruction wording (two original runs differed significantly on wording alone) and an earlier experiment (Kirsch's own hypothesis); typology neither shown nor excluded; no pre-registered replication found (d11, d20).
5. Rozner affinity generalisation: CLOSED for generalisation, with cautions. Works on 5 of 6 partially fixed constructions, comparative correlative slot, NPN and idioms (AUC 0.71); the 98.2% rests on post-review label corrections; needs masked-LM access, so an API agent cannot use it directly (d08-d10).
6. Langacker construal and profiling tests on LLMs: OPEN. Nothing found (d17).
7. Real-task harm from constructional misreading: OPEN. Only the authors' argument (d03, d18).
8. o1 drop cause: PARTLY CLOSED. o1 is within a few points of GPT-4o on the distinction set, was run on an unstated subset in only two settings, and prompt wording swings results by tens of points in Zhou. So the drop is not shown to be a reasoning-model effect; also not ruled out (d01, d06, d07).
9. Constructional bleeding rate in agent output: OPEN. CALQUE measures probability preference only (39 models, 7 languages, 5,583 pairs) (d15).

Claims updated: K02, K03, K04, K06, K09, K14 extended; new K16-K21. Corrections to earlier lines: the Rozner 98.2% is on corrected labels; Scivetti's o1 numbers cover a subset.
