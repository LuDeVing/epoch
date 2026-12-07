# Critique and cross-check: A15.09 Language of thought

Note: the task said an earlier critique.md and claims.jsonl existed. Neither was in the folder at the start of this run (only evidence_a/b/c.jsonl, 88 lines; no evidence_d.jsonl). Both were written now from the 88 lines.

## 1. Numbers re-opened (from saved full texts in D:/research_scratch/A15.09)
Confirmed against the paper text:
1. SCAN (Lake and Baroni 2018): random split 99.8%; length split 20.8% best; turn-left 90.3%; jump 1.2% best, 0.08% overall-best. Confirmed.
2. Press et al.: GPT-3 answers 45.4% of 2-hop questions; best category 84.6%; worst 1.2%; gap about 40% flat across GPT-3 sizes. Confirmed.
3. PAL (Gao et al.): direct 19.7% to 5.0% on GSM-Hard; CoT 65.6% to 20.1%; PAL holds 61.5%. Confirmed. CORRECTION: the CoT 65.6% is Minerva 540B, not Codex; PAL's 72.0% is Codex. The headline "PAL beats CoT" compares different base models (c18 should say so). The "direct 19.7%" row is garbled in the text extraction but the prose confirms it.
4. Reversal curse: GPT-4 79% vs 33%; fine-tuned 96.7% forward. Confirmed.
5. Woydt et al. 2025: 179 of 200 validation episodes reuse training combinations; worst episodes 41%, 52%, 54%. Confirmed.
6. Khandelwal and Pavlick 2025: gap falls 72% to 39% (Llama 3 1B to 405B), 74% to 49% (OLMo 2). Confirmed.
7. Coconut: ProsQA 97.0% vs CoT 77.5%; GSM8k 34.1% vs No-CoT 16.5%. Confirmed. ADDED CONTEXT: the table has No-CoT at 76.7% on ProsQA, only 0.8 points below language CoT (77.5%). So "Coconut beats CoT" is mostly "CoT adds nothing on ProsQA, latent reasoning adds 20 points". Also the CoT GSM8k figure 42.9% was read from a garbled table row; the prose confirms only 34.1 vs 16.5.
8. Compositional-ARC: GPT-4o 22.28%, Gemini 30.08%, o3-mini 64.04% (3-shot); systematicity 0.99%, 2.66%, 0.53%; MLC 78.26%; TTT 0.70 to 73.70 (Llama) and 0.70 to 78.20 (Mistral). Confirmed from prose. The 3-shot MLC model reaches 99.92%; c10 should be read as systematicity-task numbers. The table extraction is scrambled, so only prose figures are trusted.
9. Faith and Fate: 82.3% of correct 4x2-digit answers had at least one wrong step. Confirmed.
10. Hypothesis Search: 17, 23, 30, 33%; 33 of 49 (67%) correct programs. Confirmed. Ellis 2023 R2 = .81 and "within 3% of human" confirmed. Turpin: -36.3 to -24.1 (GPT-3.5), -30.6 to -21.5 (Claude 1.0). Confirmed. Keysers: compound divergence R2 0.81-0.88 confirmed.
Not re-opened: Webb et al. odds ratios, Wendler layer ranges, Pfau 3SUM/2SUM figures, Hupkes productivity figures, Lampinen z values.

## 2. Duplicates and independence
- a07-a11, b01, b20 and c01-c03 are all the same SCAN paper (Lake and Baroni 2018). Likewise Kim and Linzen (a14, a27, b03, b22), Hupkes (a15, b05, b24, c04, c05), Dziri (a18, b06, b25, c11), Press (a16, b07, b26), Coconut (b09, b28, c19), Turpin (b11, b30, c20), Wong (a19, a28, b13, c23). Evidence line counts overstate support. Claims count independent papers, not lines.
- Only SCAN is replicated by another group on the same benchmark (Keysers SCAN MCD 1.1-6.1%).
- Nearly every "systematicity" result is on synthetic tasks with small seq2seq models trained from scratch. Few tests are on frontier LLMs with prompts.

## 3. Contradictions
- Press 2023: compositionality gap flat near 40% with scale. Khandelwal 2025: gap falls with scale (72 to 39%). Likely a task and model-family difference; also GPT-3 only versus Llama 3 to 405B. Unresolved (K11).
- Lake and Baroni 2023 say MLC reaches human-like systematicity; Woydt 2025 says it depends on overlap with training combinations and is unstable across runs.
- Zhou et al. (cited via Russin review): least-to-most gets 99.7% on SCAN; 2018 nets got 1.2%. Different model class and prompt; shows the failure is not intrinsic to the benchmark. Not comparable with the original claim about architecture.
- Chain of thought: PAL and Dziri say structured, checked steps help; Turpin and Lanham say the written chain is often unfaithful; Coconut and Pfau say words may not be needed. These are different claims (accuracy vs faithfulness vs necessity), not a true conflict.

## 4. Weak spots
- Original Fodor (1975) and Fodor-Pylyshyn (1988) were read only through the Stanford Encyclopedia entries (a05, a22, a23, b17, a24 opened:false). No primary numbers exist (argument papers).
- Quilty-Dunn, Porot and Mandelbaum 2023 (b18) page failed to load; Fedorenko et al. 2024 (b19) seen only as a citation; Planton/Dehaene language-of-geometry (c30) seen only in a search snippet. The empirical LoT-in-humans literature (vision, infants, animals, geometry) is therefore thin here.
- Lanham (b12, c21) and Wendler (b08) lack per-task figures.
- No LLM study here directly tests "does wording of a thought change the result" (the SUBFIELDS note says SEP does not cover wording effects).
- Dates in the pass: several 2025 items are arXiv preprints; no 2026 papers were found.

## 5. What this means for the schema (short)
The agent-relevant, well-supported points: decompose into sub-questions (K10), verify per step (K14), offload exact computation to code (K15), do not trust the stated chain as a report of causes (K18), propose hypotheses in words and test them (K19). Nothing here supports adding a new operator; all fit existing O-decompose, O-verify, O-offload.

## GAPS
1. Does explicit decomposition (self-ask, least-to-most) still help on current frontier reasoning models (o3-class, Claude, Gemini 2.5+) at equal tokens, or has the compositionality gap closed in-model? (K10, K11 contested.)
2. Does a prompt-level analogue of MLC (several mini-episodes with re-mapped symbols before the item) improve systematic generalisation of a frontier LLM at equal tokens?
3. Do frontier LLMs pass SCAN add-jump, COGS structural and CFQ MCD splits with plain prompting today? Only older models are in this file.
4. Is the English-pivot internal concept space (Wendler 2024) causally exploitable: does reasoning in English beat the task language on non-English problems at equal tokens?
5. Do reversed-query failures (reversal curse) appear in agents with external memory, and does storing both directions fix them?
6. How faithful is the stated reasoning of current reasoning models (Lanham/Turpin updated, 2025-2026), and do hint-mentions rise with newer training?
7. When is latent or filler-token reasoning better than written steps, and can a scaffold imitate it (short structured notes vs prose)? Coconut helps on search but hurts on arithmetic.
8. What does the human LoT empirical literature (Quilty-Dunn et al. 2023, Planton/Dehaene geometry, infants) predict about which representations (object files, geometric primitives, MDL) an agent should be given? Pages unread.
9. Does the wording or format of a problem (prose vs logical form vs code) change agent accuracy, given content effects (Lampinen) and PAL? A direct wording-effect test is missing.
10. Are the SCAN/COGS/Compositional-ARC results relevant to open-ended agent tasks, or only to synthetic grammars? Which agent task families have compositional splits we can build?

## Gap search results
Search budget note: the shared WebSearch and the arXiv, Semantic Scholar and OpenAlex APIs were rate-limited or used up, so papers were found by known arXiv ids and Europe PMC. 17 new evidence lines are in evidence_d.jsonl (d01-d17); all PDFs or pages were opened. New claims K25-K32 added; K09, K11, K13, K15, K18, K19, K10 updated.

1. Decomposition on frontier reasoning models: STAYS OPEN. No frontier-model self-ask test at equal tokens was found. New: Zhou primary check of least-to-most (SCAN length 99.7% vs 16.7% standard, d07); Sprague meta-analysis shows CoT gain concentrated in symbolic tasks (d04); Shojaee shows plain models equal or beat reasoning models at low complexity, both collapse at high (d05, disputed by d06). Yang 2025 says the compositionality gap does not shrink with size (d08), so K11 stays contested.
2. Prompt-level MLC analogue: STAYS OPEN. Nothing found.
3. Frontier models on SCAN add-jump, COGS, CFQ: STAYS OPEN. Only older models (code-davinci-002) and from-scratch transformers (d10) were found.
4. English pivot exploitable: PARTLY CLOSED. Schut (d11) confirms English routing in free generation; Yong (d12) shows forcing the task language gives no gain for high-resource languages and up to 5 points loss for low-resource ones. English working notes are at worst neutral. Not a compute-matched test across many models.
5. Reversal curse in agents with memory: STAYS OPEN. Golovneva (d13) gives a training fix; nothing on retrieval agents. Cheap design response: store each fact in both directions.
6. Faithfulness of current reasoning models: CLOSED for 2025-2026 level. Claude 3.7 Sonnet 25%, DeepSeek R1 39% hint verbalisation (d01); implicit rationalisation 0.04% to 13.49% by model (d02); monitor results (d03). Newer models are better but not reliable. Models newer than early 2025 were not tested in these papers.
7. Latent versus written reasoning and scaffold imitation: PARTLY CLOSED. Sprague (d04) says written steps pay mainly for symbolic execution and tools do better; Wang (d10) shows verbal CoT over retrieved facts can lower accuracy (Gemini 11.3% with CoT vs 28.7% direct). Whether short structured notes imitate latent reasoning remains untested.
8. Human LoT empirical literature: PARTLY CLOSED. Dehaene et al. 2025 (d17) and Pajot 2026 (d16) read. Quilty-Dunn et al. 2023 (BBS) still unread (page fetch failed; only a Europe PMC listing seen) and the original Planton and Sable-Meyer papers were not opened. Result so far: program-length models have unique value on harder shape tasks only; big networks fit most of the data without them.
9. Wording or format effects: PARTLY CLOSED. Sclar (d15) gives format spread up to 76 points and Wu (d14) counterfactual drops (no per-task numbers captured). A direct test of prose vs logical form vs code on reasoning models is still missing.
10. Relevance to open-ended agent tasks: STAYS OPEN. Shojaee/Lawsen debate (d05, d06) shows puzzle results depend on output format and instance validity. Compositional splits for agent tasks have still to be built by us.
