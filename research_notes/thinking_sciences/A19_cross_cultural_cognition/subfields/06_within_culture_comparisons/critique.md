# A19.06 Within-culture comparisons: cross-check and critique

## Corrections and confirmations (sources re-opened this session)
Confirmed against the text: Uskul 2008 F(2,140)=3.26 p=.04, t(143)=2.90, t(143)=2.47; Shenzhen t(312)=2.76 and F(1,312)=12.14 (a11); Na 2010 mean r=0.008 (orientation), 0.038 (cognition), -0.037 (within culture), 0.040 pooled (c02); Grossmann 2020 N=233 US, 433 Japan, mean r=.05/.04 (a20); Talhelm 2014 beta=0.56, r=.51 and 1162 students (b05); Jin 2023 AHS GPT-3.5 5.35 (SD .11), GPT-4 5.01, norm 4.87 N=702 (b23); Batruch 2025 N=33,536 and about 50% replicated (c04); Madhusudan 2026 515 questions, 39.4% universal agreement (c05); Suresh 2025 GPT-5 p=1.000, R2=0.0004, Claude SAT 95.54 and 91.07 (c06).
Corrections and notes:
- a25 and a26 (abstract-only, no numbers) are superseded by b23/c12 (Jin) and c16 (Sabir). Use the later lines for numbers.
- a28 (listing) is superseded by c07 (opened, numbers).
- a19, b21, b22 were unopened; c02 and c03 are the opened versions for Na 2010 and Grossmann & Varnum 2011.
- Talhelm 2014: 1162 students overall, but the holistic HLM used 1019 people in 28 provinces. Do not quote 1162 as the HLM N.
- In the Jin text dump the table row labels are shifted (GPT-4 row printed under a DSS label); the AHS values 5.35 and 5.01 are right.
- a05/b18 (Kitayama 2006 Hokkaido founding paper) was never opened: its statistics are second-hand.
- Batruch H17 coefficients were not rechecked line by line; only the 3 of 4 pattern was seen.

## Contradictions between sources
- Rice theory: Talhelm 2014 and the 2024 language study agree; Hu and Yuan 2015 say the crop coding is wrong (corn negatively related to rice, r(27)=-0.60); Dong/English follow-ups (b14, b15) were not opened. Rice-wheat creativity study (b29) finds only d=0.11 to 0.24 and no composite difference.
- Class: Grossmann & Varnum 2011 (small N, 60 per cell) found class effects; the 4-country replication found the link in 3 of 4 countries with small coefficients and about half of 35 class hypotheses replicated; Fendinger 2026 finds weak individual links. Treat class as weak.
- Group vs individual: large group gaps coexist with r near 0 inside groups (K05). This is not a contradiction but a warning against reading a persona as a coherent trait bundle.
- Hokkaido: frontier effect extended to Shenzhen, but length of stay did not predict independence (a12), against the acculturation account.

## Weak spots
- Most founding studies are small student samples, often single studies. Uskul 2008 has about 145 people in three villages (a community-level confound is unavoidable).
- No LLM study uses Hokkaido, Italy or Turkish villages. LLM work is country-level; the within-country LLM literature is about survey alignment (India regions, Egypt class), persona simulation, and class-linked speech.
- LLM numbers come from different instruments, temperatures and prompts; they are not comparable across papers.

## Only seen in snippets or search summaries
b14, b15, b16, b17, b22, c18 to c24, a05, b27 (b27 is opened as c10), the Italy north-south literature (only a17 review mention; no Italian primary study read).

## GAPS (most decision-relevant first)
1. Does a persona prompt (class, region, rural-urban) change an LLM's holistic/analytic style at equal tokens, and is the shift larger than the human within-country gap (Talhelm triad: beta 0.56 across provinces)?
2. Is persona flattening (K09) strong enough that region-conditioned prompting should be banned from the scaffold, or is a neutral solver plus persona critic (Jekyll and Hyde variant) better at equal cost?
3. What are the primary numbers of Kitayama et al. 2006 (Hokkaido founding study), including N and effect sizes, and of the Italian north-south studies (Varnum 2010 mentions; Knight/Nisbett Italy honour or analytic work)?
4. Do the Dong 2019 teen replication and English 2025 migration studies confirm rice-wheat effects, and with what sizes?
5. Does the Batruch 2025 class-holism link (3 of 4 countries) hold with exact coefficients, and does it survive in non-WEIRD samples beyond India?
6. Are there LLM studies using real within-country province data (China, Japan prefectures) as the human benchmark for style tasks? Our search found none; confirm with a targeted OpenAlex pass.
7. Does the Shenzhen-type selection effect appear in LLM training data (e.g. migrant-city text vs older-city text)? Untested.
8. How large is the within-country variance of human responses relative to between-country variance on the survey items used for LLM alignment (India 39.4% universal agreement)? Needed to set a realistic alignment ceiling.
9. Do hedging and class-style penalties (c07, c08) appear in our own agent as a judge, and does a content-only rewrite step remove them?

## Gap search results
Evidence in evidence_d.jsonl (d01-d18). Web search budget was exhausted and OpenAlex, Semantic Scholar and arXiv API were rate-limited, so coverage is partial.
1. Persona prompt vs holistic/analytic style at equal tokens: STAYED OPEN. No study found that tests class/region persona on style. Related persona evidence (d06, d09, d11) is accuracy-only; human benchmark is small (Talhelm 2024 farms r=.15; Batruch H17 betas -0.11 to -0.38).
2. Persona flattening and design: PARTLY CLOSED. Jekyll & Hyde (d08) shows neutral solver plus persona plus evaluator beats either alone (GPT-4 arithmetic 93.15 vs 91.06 base, 92.28 persona) but at about 3x calls with no token-matched control. Persona-only hurt llama3 on 7 of 12 datasets; ChatGPT-3.5 80% of socio-demographic personas biased, drops over 70% (d11). Recommend: no region/class persona in the solver; persona only as critic. Cost-equal test still to run.
3. Kitayama 2006 and Italy: PARTLY OPEN. Kitayama 2006 primary stats still unread (d14 gives the 2014 four-group N=80/68/475/59 and mostly null interactions). Knight & Nisbett 2007 (d15): abstract only, south more holistic than north, class effect only in the south; no N.
4. Dong 2019 / English 2025: STAYED OPEN (d18). Added Talhelm & Dong 2024 farms (d05) and He & Wong 2022 (d04).
5. Batruch exact coefficients: CLOSED for 4 countries (d03). H17 holds in all four incl. India (-0.11); H18 not in US. Non-WEIRD beyond India: no data; India data quality flagged.
6. LLM studies with real province data: STAYED OPEN (d17). Closest are OpinionsQA (US groups, d10) and a new China collectivism index (d16) usable as a benchmark.
7. Selection effect in training text: STAYED OPEN (untested; d01 shows selection is plausible in humans).
8. Within vs between variance: PARTLY CLOSED. India 39.4% agreement (c05) plus persona variables explain under 10% of human annotation variance (d07) and 60 US groups differ from LMs by Democrat-Republican gap (d10). No unified ceiling number.
9. Hedging/class penalty in our own agent: STAYED OPEN (needs an in-house test); d12 supports the risk for dialect.
Corrections: Hokkaido claim K03 downgraded to contested (mostly null interactions, d14). K06 and K11 raised to established.
