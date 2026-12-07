# Critique: D06.03 Connectionism and distributed representation

Cross-check pass, 2026-12-07. Checked against sources re-opened this session (arXiv PDFs, the Nature page, the Pinker and Prince text). Verification lines are in evidence_d.jsonl (d01-d11). Claims are in claims.jsonl (D06.03-K01 to K20).

## Corrections made

1. Kirov and Cotterell (b01, c05): "modern RNN removes most of Pinker and Prince's objections" is overstated. The 95.1% (all verbs) against the 1986 net's 67% is not like for like. A rule baseline gets 94.5% overall with 0% of irregulars. The net gets only 28.6% of held-out irregulars (train 97.6%). Gain is real but small and sits on irregulars. Recorded in K03 and d02.
2. a14 (Mikolov 2013): rows 15.5/53.1/36.1 (CBOW) and 50.0/55.9/53.3 (Skip-gram) are probably the 3-epoch rows of Table 5, not 1 epoch. The PDF table text is garbled, so this is pending a visual check (d11).
3. c25 is marked not opened, but b05 and d04 opened the Nature paper. Use b05/d04. The c25 line is superseded.
4. Lake and Baroni 2018 (a12, b04): the 1%/2%/4% coverage numbers (about 5/54/93%) come from Experiment 2 (few commands in training), not the random split. The 99.8%, 13.8%, 20.8%, 60.2%, 1.2% and 0.08% numbers are confirmed.
5. Heap et al.: b14 says 2026 and c20 says 2025. It is one paper (arXiv 2025). Numbers confirmed.

Ten numbers re-opened and confirmed: P&P 24/72 and 20/72 (d01); K&C table 3 (d02); SCAN (d03); MLC 80.7/82.4/77.8/72.5/56.3/24.4 (d04); Faith and Fate 55%/59%/82.3% (d05); Heap AUCs (d06); Linzen 93%/5%/0.11 (d07); Nanda P=113, 5 frequencies (d08); Engels 29/49, 31/49, 143/144, 125/144 (d09); Othello 0.01%/5.17%/93.29% (d10).

## Contradictions and tensions

- Systematicity: Lake and Baroni 2018 (fail) against Lake and Baroni 2023 (MLC succeeds). The nets differ in training: meta-learning on the task family. Both are true; the failure is about training distribution, not architecture. Add-jump failure also shrinks with 8 to 32 composed examples (b18).
- SAEs: Cunningham 2023 (more interpretable than neurons) against Heap 2025 (random nets score as well on the same metric) and Kantamneni 2025 (no probing gain). Different questions, but together they say the metric is weak. K16 is marked contested.
- Superposition and circles: toy-model claims (Elhage) are supported in real LLMs only by one paper (Engels) for one feature type.
- Past tense: P&P 1988 and Pinker 2002 argue dual mechanism; the same 2002 review lists patient and frequency evidence that connectionists dispute. No result settles it. Kirov and Cotterell find nets as good as a rule learner on wug words only moderately (rho 0.45-0.48).

## Weak spots

- Independence: many lines are the same paper counted two or three times (Elhage a15/b10/c08/b23; Engels a17/b11/c13; Heap b14/c20/b22; Kantamneni b13/b21/c21; Lake and Baroni 2018 a12/b04/b18/c01). Independent source counts in claims.jsonl count papers, not lines.
- The founding papers were never opened: Rumelhart and McClelland 1986 (a05), Fodor and Pylyshyn (a11, b16), McCloskey and Cohen (a20), Rumelhart, Hinton, Williams (a21; image scan), Elman 1990 (a22), Hinton 1986 (a23), Marcus 2001 (b17, c24). Their numbers rest on critics' reports.
- Almost all LLM evidence is interpretability on 7-8B open models or small models. There is no measured study of our actual setting: a frozen API model inside a scaffold. Nothing here has an equal-token test result yet.
- Models tested in 2018-2023 papers (SCAN, COGS, Faith and Fate) are not current reasoning models. Systematicity failure on frontier models with tools is untested here.
- The claim that distributed representation matters for the agent is "background" (it describes the model), so most claims have schema_part none. Only K05, K08, K09, K15, K19 map to a schema element.

## Seen only in snippets or abstracts

a05, a20, a21, a22, a23, b17, c24, and the abstract-level claims about Marks and Tegmark, Gurnee and Tegmark, Todd, Turner, Zou, Gao, Casper (listed opened but with few numbers recorded; numbers in K12 rest on c16 only).

## GAPS

1. Do current frontier and reasoning LLMs (2025-2026) still fail SCAN add-jump, COGS and depth-generalisation splits, with and without tool use or in-context composed examples? What are the measured accuracies?
2. How much of Faith and Fate's multiplication decay is removed by letting the model write code or a scratch trace, in 2025-2026 models, at equal tokens?
3. Does placing compositional exemplars from many small tasks in the prompt (an in-context version of MLC) improve held-out composition for a frozen model? By how many points, at what token cost?
4. Does seed or sampling variance (COGS SD 6-8 points) change the ranking of scaffold arms, and how many samples per item are needed for a stable comparison?
5. Is there any measured case where a prompt-level "task vector" (short task summary) substitutes for function-vector steering, as in Todd et al. (76.2% vs 32.3%)?
6. What does the original Rumelhart and McClelland 1986 paper report for training and test performance (not secondhand), and what do Plunkett and Marchman 1991 and Hare and Elman report for the U-shape with a fixed vocabulary?
7. Does the 28.6% held-out irregular-verb accuracy (Kirov and Cotterell) improve with transformers or LLMs, i.e. is the rule/storage split visible in LLMs on nonce words?
8. Is the Mikolov Table 5 label (3-epoch versus 1-epoch) correct on visual check, and do 2022-2026 studies replicate or refute the linear-analogy structure in LLM hidden states beyond Linzen's critique?
9. Do circular and multidimensional features (Engels) occur in frontier models and affect any task a scaffold touches, such as date or calendar arithmetic?
10. Does catastrophic interference have an LLM-agent analogue (new context overwriting earlier instructions), and does an external memory store reduce it at equal tokens?

## Gap search results

Gap search, 2026-12-07. New evidence lines d12-d26 in evidence_d.jsonl; new claims K21-K26; K03 extended. Web search budget was used up and arXiv, OpenAlex and Semantic Scholar rate-limited (429), so recent-model coverage is thin.

1. Frontier LLMs on SCAN/COGS (PARTLY CLOSED). With prompt decomposition, a frozen 2022 model reaches 99.7% on SCAN length split and 99.2% on COGS (d12, d13). No 2025-2026 reasoning-model SCAN/COGS accuracies were found. Open.
2. Multiplication with code or trace (OPEN, indirect). Hanoi collapse is disputed; a program-writing prompt restores accuracy per a preliminary comment (d18, d19). Bai et al. show 4x4 failure is an optimisation trap, solved with explicit intermediate state (d17). No equal-token frontier multiplication result.
3. In-context MLC analogue (PARTLY CLOSED). Exemplars plus decomposition lift held-out composition (d12, d13). Token cost at equal budget not reported. Gains came with decomposition, not exemplars alone.
4. Variance and arm ranking (PARTLY CLOSED). Theory and rules of thumb (d21): paired items, K 4-6, clustered errors. No COGS SD study.
5. Prompt summary vs function vector (OPEN). Todd and Hendel have no prompt-text control (d15, d16).
6. Rumelhart and McClelland 1986 and Plunkett and Marchman 1991 (PARTLY CLOSED, secondary only). Training design 10/410/86 verbs and the fixed-vocabulary U-shape confirmed second-hand (d25, d26). Originals paywalled; Hare and Elman not found. Test percentages still unread.
7. Irregular accuracy in LLMs (PARTLY CLOSED). ChatGPT wug test shows real-word bias, English acc@5 58-83% vs rule learners 94-100% (d14). No irregular-only breakdown.
8. Mikolov label and linear analogies (CLOSED for the label: 3-epoch rows, d24; PARTLY for LLM structure: Merullo, one-to-one relations only, d23). a14 should be read as 3-epoch.
9. Circular features in frontier models (OPEN). Helix numbers in 6-8B models only (d22); no calendar task measured.
10. Interference analogue (PARTLY CLOSED). Multi-turn loss of about 39% with restatement recovering 15-20% (d20). No external-memory arm tested.
