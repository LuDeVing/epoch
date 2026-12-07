# Critique: Number, space, colour across cultures (A19.11)

## Corrections and confirmations (sources re-opened this pass)
Confirmed from full text: Marjieh et al. 2023 (pitch r .92, loudness .89, colours .89 CI .87-.91, consonants .57, taste .54, timbre .42; human split-half .90 and .46; ARI English GPT-4 0.59 / GPT-3.5 0.50 / GPT-3 0.39). Abdou et al. 2021 (selectivity 0.73-0.78, 18 terms, BERT-base tau 0.162 vs mini 0.077, ELECTRA max 0.33). Li et al. 2011 (Exp 1 N=26: 76% vs 81%, F(1,24)=.25, p=.62; 96% = 100/104 utterances geocentric). Yoon et al. 2014 (72.5% / 22.5% / 90.3% / 88.9%). Pitt et al. 2022 N=30. Gordon 2004 CV about 0.15. Munduruku "five" used 28% (O'Shaughnessy review). Aweté 2026: 12 vs 12, 13 tasks, 20 terms. Zaslavsky et al. 2018: the 74% and 55% figures are C-IB vs RKK+ (74% in one measure, 55% in gNID); evidence line b14 should say "C-IB" rather than "cognitive source". 
Corrections: (1) a05 and b23 differ on RSA tau ranges (0.16-0.33 vs 0.13-0.33); the paper table supports about 0.16-0.33 max over layers for no-context. Use 0.16-0.33. (2) The earlier claim that the 81-language study shows nature words converge more was backwards; lower adjusted RSA dissimilarity is socio-cultural (.874 vs .924). Claim K13 is worded neutrally. (3) b08, a02, b06 rest on secondary summaries.
Not re-verified: Hou et al. 2025 enumeration numbers (arXiv API returned nothing; budget). Treat c12/c13 as single-source.

## Contradictions
- Pirahã: Gordon (a01) reads failure above 3 as language-driven; Frank et al. (b06, b07) and Aweté 2026 (b10) show task and training dependence. Contested.
- Space: Haun et al. 2006 (b04, abstract only) vs Li et al. 2011 (b01-b03): language frame vs non-linguistic reasoning. Different tasks; only one side opened.
- Colour: WCS efficiency work says categories are near optimal; Winawer-type discrimination results are small and task-sensitive (a20, b17-b19, none opened for numbers).
- LLM colour: Abdou finds alignment from English text alone; Marjieh finds GPT-4 below human lab ceiling; Imel and Zaslavsky find human-like categories only in few models. Not a contradiction but not one picture.

## Weak spots
- Founding colour and space papers (Berlin and Kay, Kay and Regier, Winawer, Boroditsky and Gaby, Dehaene, Pica) have no exact numbers (a16-a25 opened:false).
- Nearly all LLM colour tests are English; only one (Marjieh) has Russian human data, N=51.
- Number studies have N of 4 to 30; Bayes factors inconclusive in b10.
- No LLM study tests number words across languages, or absolute spatial frames from a language that uses them.
- Wikipedia lines (b05, b20) are tertiary.

## Only seen in snippets or abstracts
b04, b15, b16, b19 (abstract or blocked), a16-a25 (memory), b08, b09 body, b28 and b29 effect sizes.

## GAPS
1. Does an explicit external tally (write the count) close the LLM exact-counting gap at equal tokens, and how does error grow with set size (Hou et al. numbers not re-verified)?
2. Do any LLMs show the Pirahã-style pattern of approximate-only quantity handling when a prompt blocks counting, and does the cutoff move with model size?
3. What are the exact numbers (N, RTs, effect sizes) in Winawer 2007 and the replication record for the Russian blues effect, and does any LLM show a category-boundary advantage?
4. Does naming the reference frame (egocentric, allocentric, geocentric) before answering raise accuracy of current LLMs on spatial questions, and is gain larger for models given non-English frame prompts?
5. How do LLMs perform on colour naming in non-English, low-resource languages measured against WCS human data (beyond Russian)?
6. Do multilingual LLMs show different number, space or colour behaviour when the same problem is posed in languages with different number or frame systems (Mandarin vertical time, Guugu Yimithirr, Tseltal)?
7. What do the Haun et al. 2006 and Majid 2004 numbers show, and does the spatial-frame effect survive the Li et al. 2011 task controls?
8. Do SNARC and mental number line effects replicate at scale (Dehaene 1993, large replication), and does any LLM reproduce the spatial-numerical association?
9. What happens to the Imel and Zaslavsky iterated-learning result with a scaffolded agent and with matched tokens, and with open models above 70B?
10. Is the Tsimane' schooling result (3 to 4 times slower counting acquisition) in Piantadosi et al. 2014 replicated, and what are its numbers?

## Gap search results
Tools: OpenAlex and Semantic Scholar rate limited; WebSearch budget spent; used PubMed/PMC eutils and arXiv PDFs. Evidence in evidence_d.jsonl (d01-d15).
- Gap 1 CLOSED (largely): Hou et al. 2026 full text re-read. Written (explicit) counting gives NAE 0.02 (GPT-4.1) and 0.21 (Llama-70B) vs 0.69-1.32 without it; error rises with set size. Not at matched tokens. Claim K24.
- Gap 2 PARTLY CLOSED: forbid-counting runs show approximate-only behaviour (Llama-70B NAE 1.32); cutoff moves gradually with size (accuracy 0.10 to 0.24 from 3B to 70B). No Weber fraction fit, no Pirahã-specific test.
- Gap 3 OPEN: Winawer 2007 only abstract available (full text blocked); Danilova et al. 2014 is a negative case for a hue boundary. No LLM category-boundary test found.
- Gap 4 PARTLY CLOSED: frame redirection +1.7 to +3.3 points (8B VLM); forced reasoning much larger. No non-English frame prompts tested.
- Gap 5 OPEN (one Japanese association study d09; no WCS naming beyond Russian).
- Gap 6 OPEN: no multilingual-frame LLM study found.
- Gap 7 OPEN: Haun 2006 abstract only; Majid 2004 not opened.
- Gap 8 PARTLY: human SNARC shown task-dependent in 2026 studies (d13, d14); LLM number geometry log-like (d12); no LLM SNARC test found.
- Gap 9 OPEN: no scaffolded or matched-token Imel and Zaslavsky replication found.
- Gap 10 CLOSED in part: Boni et al. 2022 (N=100) replicates late counting tied to schooling; '3 to 4 times slower' figure unverified.
