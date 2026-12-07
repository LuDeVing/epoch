# Disruption trends: deep document

*Subfield E15.06. Evidence ids (a01-d19) are in evidence_a-d.jsonl; claim ids (E15.06-K01 to K32) are in claims.jsonl; the cross-check is in critique.md. Relevance to our agent is background only: most findings are lessons about measuring novelty, not about how to think. Evidence is mostly human science-of-science plus 2025-2026 LLM preprints that nobody has replicated.*

## 1. What it is

The question: is science (and technology) producing fewer ideas that break with the past? The main tool is the CD index (consolidation-disruption index) of Funk and Owen-Smith (2017). For one focal paper, look at later papers that cite it.

- n_i: later papers that cite the focal paper but none of its references.
- n_j: later papers that cite the focal paper and at least one of its references.
- n_k: later papers that cite the focal paper's references but not the focal paper.
- CD = (n_i - n_j) / (n_i + n_j + n_k). Range -1 to +1. Near +1 means later work uses the paper instead of its sources (disruptive). Near -1 means later work cites both together (consolidating). (a03, a06, a07)

CD5 means a 5-year citation window. Variants: CD10, CD^nok (drop the n_k term), DI1 and DI5 (Bornmann, Leydesdorff: a different denominator), ND, D5, 1D (Huang and Xie), weighted mean (Bentley), knowledge independence (Yu), embedding disruptiveness EDM (Kim and others).

The headline claim (Park, Leahey, Funk 2023, Nature): the average CD of papers and patents has fallen for decades, in every field (a01, b01). The claim is debated on three separate grounds (a24):

1. Data artefacts: zero-reference records, truncated patent history, missing applications.
2. The mathematics of CD: longer reference lists and unweighted averaging push the index toward zero.
3. Meaning: does a falling index mean fewer new ideas, or a move from within-field to cross-field work?

A second thread is concentration: in large fields, citations flow to already well-cited papers, and the canon stops turning over (Chu and Evans 2021; a14, d18). A third thread, new in 2025-2026, is LLM work: LLMs used as raters of disruption or novelty, as predictors of the index, as a source of belief signals, and as objects scored by the index (Hugging Face lineage).

Why it matters for our agent: it does not tell us how to think. It tells us how not to measure novelty. Any novelty or "new idea" score we compute on agent output inherits the same traps (empty reference lists, length, truncation, metric choice).

## 2. History and theories in depth

**Origins.** Funk and Owen-Smith (2017, Management Science) proposed the index for patents and university research commercialisation. Only the abstract and the formula as restated by others were read (a03, d19). Wu, Wang and Evans (2019, Nature) brought it to science at scale: more than 65 million papers, patents and software products, 1954-2014. They found small teams disrupt and large teams develop (a02). The 2019 work is also the origin of the "small teams" policy argument.

**Concentration thread.** Chu and Evans (2021, PNAS): 90,637,277 papers and 1,821,810,360 citations, Web of Science, 1960-2014, 241 subjects. As a field grows, citations go to already well-cited papers. In Electrical and Electronic Engineering the top 0.1 percent of papers got 1.5 percent of citations at 10,000 papers a year, 3.5 percent at 50,000, and 5.7 percent at 100,000. The top 1 percent got 8.6, 11.9 and 16.7 percent. The bottom 50 percent got 43.7 percent falling to about 20 percent. The top-50 list correlates year to year at Spearman 0.25 (1,000 papers a year) to 0.74 (100,000). Median time for a paper to reach the top 0.1 percent falls from 9 years to under 1. The share of papers with D>0 falls from 49 to 27 to 13 percent at 1,000, 10,000, 100,000 papers a year (d18). This is the origin of the "citations concentrate on well-cited papers" half of our subfield row.

**Decline claim.** Park, Leahey, Funk (2023): 45 million papers and 3.9 million patents (3.5M in the arXiv text), six datasets (WoS, APS, JSTOR, MAG, PubMed, USPTO PatentsView). Paper CD5 fell 91.9 percent (social sciences, 0.52 to 0.04) to 100 percent (physical sciences, 0.36 to 0). Patent CD5 fell 78.7 percent (computers, 0.30 to 0.06) to 91.5 percent (drugs, from 0.38). They also report text-based confirmation (fewer new words, more reuse of common verbs) and link the decline to narrower use of prior work: less diverse citing, more self-citation, older cited work, more citing of the top 1 percent (a01, b01). The paper had about 1,004 citations and an Altmetric score of 4,561 when read (a26).

**Independent reproductions of the decline.** Spinellis: 50.9M Crossref papers, CD 0.134 to 0.001, rho 0.95 with Park. Sixt and Pasin: 79M Dimensions papers (79,095,524 rows computed in 4h24m on BigQuery). Li and others: 41M OpenAlex papers, share with D>0 from about 50 to under 20 percent, but the count of highly disruptive papers stayed stable. Copara: 33M PubMed papers, decline at MeSH-concept level (c09, c12). Spot checks differ by source: Baltimore 1970, Park -0.55 vs -0.44/-0.50/-0.44; Watson-Crick 0.52 vs 0.60/0.63 (c13). Dimensions mean CD was 0.17 vs -0.01 in PubMed because Dimensions has more missing references (c12).

**Rebuttals, in order.**

1. Citation inflation (Petersen, Arroyave, Pammolli, 2023 and 2024). Reference lists grew from 9 (1960s) to 23 (2000s) in MAG, a 2.6-fold rise. Citation links grow 5.1 percent a year (3.3 from more papers, 1.8 from longer lists), doubling in about 13.6 years. More references make n_j grow, so CD drifts to 0 (a06, c01).
2. Unweighted mean (Bentley and others, 2023). A paper cited twice counts as much as one cited 1,000 times, so corpus growth dilutes the mean. A citation-weighted mean stays near zero and rises modestly after 2000 (a09, b07).
3. Truncation in patents (Macher, Rutzer, Weder). Park cut backward patent citations before 1976 (a04, d15).
4. Zero-reference artefact (Holst and others, 2024). A plotting bug hid papers with CD5=1; almost all have zero recorded references (a05, d01).
5. Specification sensitivity (Leibel and Bornmann 2024). Many reasonable settings give very different averages (b09).
6. Meaning (Fang and Evans 2025). The index may fall because work shifts from foundation and extension to generalisation (a16, d04).

**Replies and inventory.** Park, Leahey, Funk replied (arXiv 2503.00184): with research articles only and zero-reference works excluded, the decline persists (b03, d02). A 105-study inventory by Wu, Wu, Park, Leahey, Funk (2026) says the direction is largely consistent across papers, patents, products, legal cases, music, art, with exceptions (a11, c09). Note: its authors include the original claimants.

**Validity thread.** Is CD measuring disruption at all? Wu, Wang, Evans report Nobel papers with mean D 0.10 (top 2 percent of WoS). Other tests give mixed results (d14). Third-party award tests give total citations a better score than any disruption index (d13). See sections 3 and 5.

**LLM thread (2024-2026).** See section 6.

## 3. Core findings with exact numbers

Status: E = established, S = single source, C = contested (claims.jsonl wording).

| Finding | Numbers | Source | Status |
|---|---|---|---|
| Average CD falls in papers and patents (Park) | WoS paper CD5 down 91.9 to 100 percent by field, 1945-2010; patents down 78.7 to 91.5 percent, 1976-2010; 45M papers, 3.5-3.9M patents | a01, b01 | E that it appears, C as to size (K01) |
| Decline reproduced on other databases | Crossref 50.9M papers CD 0.134 to 0.001; Dimensions 79M; OpenAlex 41M, D>0 share about 50 to under 20 percent; PubMed 33M | c09, c12, a10 | E (K02) |
| Zero-reference artefact | 972,161 hidden WoS papers and 142,362 hidden patents with CD5=1; 8,861,343 hidden SciSciNet papers; 97 percent (SciSciNet) and 78 percent (PatentsView) have zero references; year effect -0.16 to -0.18 falls to about -0.04 with a zero-reference dummy; adjusted R2 0.15 to 0.95 | a05, c05, d01 | C (K03) |
| Zero-reference records are false zeros | Of 100 sampled each: 93 percent of papers and 98 percent of patents do cite in the source PDF | b02 | S |
| Park reply: decline survives exclusion | Research articles, zero-reference removed: -15.53 percentile points 1945-2010; team size +27.96, older references 13.21, female share 13.56, international collaboration 7.08; beta -0.082 (papers), -0.155 (patents), p<0.001; non-research share of Holst data fell 40 to 8 percent; 80.73 percent of 45,251,912 papers matched | b03, c07, d02 | C (K04) |
| Size depends on metric (WoS 1945-2010 percentile drops) | CD5 15.53; CYG5 36; CD55 23; CDn5oK 16; ID5 7.5. SciSciNet: 22, nearly 10, 17, about 4 | d02 | C (K24) |
| Rewiring null is not independent | Degree-preserving rewiring keeps zero-reference records, so random networks also show a decline; Park reply says CD^noK declines in real but not rewired networks | a25, c06, c08 | C |
| Patent decline from truncation | 88 percent of 1980-2010 decline (0.3 of 0.34) explained; percentile Park 69.5 to 52.5 (17 points), corrected 54.5 to 52.5 (2 points); average CD5 0.39 to 0.05 vs corrected 0.09 to 0.05; about 3.66M USPTO patents; rebound after 2008, esp. IT | a04, b06, d15 | S (K05) |
| Citation inflation | Refs per paper 9 to 23 (2.6x); links grow 5.1 percent a year; CD shifts about -0.06 as refs go 5 to 50 (3M papers 1990-2009); capping refs at 25 in simulation reverses the trend; ref-length coefficient b_r = -0.0033, year trend 0.00045 CD units = 0.06 sigma (7,768,207 papers, 1995-2015); Nature mean refs 7 (1970), 24 (2000), 51 (2020) | a06, c01, c03 | C (K06) |
| PNAS Plus natural experiment | 18,644 PNAS articles 2011-2015, 12.6 percent Plus; 57 vs 41 references (+39 percent); b_r = -0.0039 (CI -0.0055 to -0.0023); whole mean gap explained by reference count; adj R2 0.165 | a07, c04 | S (K07) |
| Unweighted mean diluted | Weighted mean mCD5 = (1/C_t) sum cit_i CD5(i) stays near zero, rises modestly after 2000; publications grow about 4 percent a year for a century | a09, b07 | S (K08) |
| Specification sensitivity | 45 specifications (5x3x3): average disruption of 77 papers from -0.034 to 0.123 | b09 | E (K09) |
| Citations beat disruption indices at finding award papers | Average AUC: citations 0.9529; 1D 0.8780; ND 0.8338; D5 0.8123; Dnk 0.5757; Dns 0.5849; Dn5k 0.5018; D 0.4677; Dlink 0.3411; 10,731,740 papers; 35 Turing, 196 Lasker, 63 Nobel, 51 PR Milestones, 247 Science Breakthroughs; D below 0.5 for Lasker (0.3051) and Breakthroughs (0.2482); Nobel D 0.5320, 1D 0.9770, citations 0.9986 | b12, d13 | E (K10) |
| 1D on six benchmarks | 1D AUC 0.94-0.98; standard DI 0.26-0.79 (Turing 0.79, Nobel 0.73, Lasker 0.60, Test of Time 0.55, PR Milestones 0.40, Science Breakthrough 0.26) | d12 | S (authors' own index) |
| Time dependence | AUC(5,10) above 0.6 for D, Dnk, D5nk, Dns, Dlink (later paper scores higher at 10 than at 5 years in over 60 percent of cases); none for D5, ND, 1D | b25 | S |
| Reviews confound | 8,939,083 research articles (83.3 percent) vs 1,792,657 reviews (16.7 percent) in 10.7M papers; reviews score as consolidating | b26 | S |
| Expert agreement with D | 20 scholars, 190 responses: disruptive papers mean D 0.21 (top 1 percent), consolidating -0.011; AUC 0.83; 49M OpenAlex articles, 38 percent D>0; Watson-Crick D 0.96; Human Genome paper -0.017; written by index originators | b13 | S |
| Nobel papers and D, mixed | Wu 2019 mean D 0.10; Wei 2023 +0.071 (164 vs 9,034, p<0.001); Wei 2020 0.236 vs 0.239 (p=0.898); Wang 2023 coefficient -6.777 (p=0.125); Bornmann 2020: 157,020 papers, DI5 six of eight coefficients in expected direction | d14 | C (K29) |
| Small teams disrupt | 65M projects 1954-2014, 13 controls (original). Lin 2025 on MAG: negative at 10+ year windows, positive at 5; cohorts 47,129 to 536,463 papers. Huang and Xie 2026, 60M OpenAlex papers: balancing reference counts flips sign at every window (2, 5, 10, 20, 30 years); NF and NB shares cross at about 11 references; 1D rises 0.19 (one author) to 0.25 (ten or more) | a02, b10, b11, d10, d11 | C (K11, K30) |
| Reference-count turning point for team size | Petersen: team-size link flips from negative to positive at 8 or more coauthors | b05 | S |
| Remote teams less disruptive | P(D>0) 28 to 22 percent (papers, n=14,485,326) and 67 to 55 percent (patents, n=3,411,366) as distance grows; remote share 2 to 15 percent (papers), 3 to 9 percent (patents) | a15, b16 | S (K12) |
| Knowledge independence also falls | 73,256,108 OpenAlex papers with at least 2 references, 1950-2024; needs no forward citations; not reproduced by random rewiring | d03 | S (K25) |
| Generalisation rises | Generalisation 0.218 (1991) to 0.382 (2024), +75.2 percent; extension 0.757 to 0.596 (-21.3 percent); foundation 0.025 to 0.022; 1950-1990 foundation 0.059 to 0.025; correlation with disruption r=0.37 (generalisation), -0.37 (extension) | a16, b17 | S (K13) |
| Zero-reference share is large in OpenAlex | 60.3 percent of 191,457,232 works have zero references; share fell 86.7 (1945) to 31.4 percent (2022), then 41.0 (2024); WoS 10.2 percent; turning point moves from about 1990 to about 2010-2012 when zero-reference works are included | d04 | S (K26) |
| Concentration | See section 2 numbers; D>0 share 49, 27, 13 percent at 1,000, 10,000, 100,000 papers a year; top-5-percentile disruption share 8.8, 3.6, 0.6 percent | a14, d18 | E (K23) |
| Exceptions | AI and ML rising after about 2010-2014; fetal surgery up; patents rebound after 2008 | a11, c11, c27, d15 | E (K22) |
| Patent rebound robust to truncation | Counts of very highly disruptive patents more than double to 2016; 2010 counts under Park's method were 84, 71, 47 percent of 1980 counts by CD5 band | d15 | S (K31) |
| Hugging Face lineage | 2,556,240 models; 29,286 intermediate models scored; mean model disruption index -0.53; giant component 299,490 nodes (43.70 percent); median -0.9636 (under 1B), -0.9259 (1-10B), -0.8000 (over 10B); zero crossing near in-degree 149 | a18, b20 | S (K15) |
| Conceptual vs empirical papers | GPT-4o mini labels: 89.3 percent (25 of 28) and 96.7 percent (207 of 214) correct on JAMS; sample 82,992 articles (13,072 conceptual); conceptual papers score higher CD but share falls | a19, b21 | S (K21) |
| Novelty vs disruption | 41M papers 1965-2024: atypicality and disruption negatively correlated; theories novelty A-index -39.9 vs D 0.013; methods D 0.032 (snippet-level numbers) | c18 | C (K20) |
| Isolation beats atypicality | 52,766 economics papers 1996-2015: citation MSE baseline 1.7044, + atypicality 1.7110 (-0.39 percent), + isolation 1.5352 (9.93 percent), all features 1.1092 (34.92 percent); disruption precision 0.3140 baseline to 0.4517 | c19, c20 | C (K20) |

Further numbers for LLM work are in section 6.

## 4. Mechanisms and models

Each mechanism is written so an engineer can code it.

**4.1 CD from a citation graph.**
For focal paper p with reference set R(p) and a window of w years after publication:
1. C = set of papers published in the window that cite p or any paper in R(p).
2. For each c in C: a = c cites p; b = c cites any member of R(p).
3. n_i = count(a and not b); n_j = count(a and b); n_k = count(b and not a).
4. CD = (n_i - n_j) / (n_i + n_j + n_k). If the denominator is 0, CD is undefined (see 4.2).
Variants: CD^nok drops n_k from the denominator. DI_l (Bornmann) changes the denominator. DI5 means n_j counts only citing papers that cite at least 5 of p's references. ND and D5 are further variants (b12). 1D (Huang and Xie) counts one reference at a time; details are in b11 and d10 (not read in depth).

**4.2 The zero-reference trap.** A record with no listed references has n_j = 0 and n_k = 0 for any later citer, so CD = +1 if anything cites it. These records pile up at the maximum score. Their share of the corpus depends on database quality, not on science. Holst recommends setting CD undefined (a05, d01). In OpenAlex 60.3 percent of works have no listed references (d04).

**4.3 Why long reference lists push CD to 0.** The more references p lists, the more likely a later paper cites at least one of them as well as p, so n_j grows and n_i shrinks. With more references, CD tends to 0. Shares of NF and NB cross at about 11 references (d10). Simulation: layered network where each new node cites m older nodes; parameter g_r = 0.018 for reference growth, redirection rate t/400 for triadic closure (self-citation). Four networks per scenario over 150 periods. Capping references at 25 reverses the decline (a08, c01).

**4.4 Truncation (left censoring).** If the database drops backward citations before a year (Park cut patents before 1976), early-period patents have artificially few references and look disruptive. Fix: only analyse works whose full reference history is inside the data, or count all applications (a04).

**4.5 Window and time dependence.** A paper needs time to accumulate citers. The 5-year CD of a 2008 paper is not the same as the 5-year CD of a 1980 paper unless the citation field is stable. Scores change as the window lengthens (b25), and the team-size sign flips at windows of 5 vs 10+ years (d11).

**4.6 Weighted mean.** mCD5(t) = (1/C_t) * sum over i of cit_i * CD5(i). It stops tiny rarely cited papers swamping the average (a09).

**4.7 Balancing references (Huang and Xie).** To compare teams of different size, randomly delete references from focal papers until each team size has the same reference-count distribution, then recompute. This is an intervention on the measure, not matched real papers (d10).

**4.8 Knowledge independence (Yu, Rahwan, Jia).** KI = share of a paper's references that do not cite other references in the same list. Needs at least 2 references. No forward citations needed. Compare with null models and match on reference count, novelty and interdisciplinarity (d03).

**4.9 Foundation, extension, generalisation (Fang and Evans).** Split the roles of citing relations into three indices and track each year. Keep papers with at least one reference; check by including zero-reference papers (d04).

**4.10 Embedding disruptiveness (EDM), embedding isolation.** Embed papers (title and abstract text or a walk over the citation graph with node2vec-style walks). EDM is direction-aware: it asks whether later papers sit closer to the focal paper than to its references. Isolation is the distance of a paper's embedding from its neighbours. In economics, isolation features cut citation MSE 9.93 percent while atypicality did not (c19, c20). EDM per paper is unstable: cross-seed Spearman 0.55 +/- 0.05, top-10 percent Jaccard 0.27, cross-pipeline -0.18 to -0.10 (d07). Walk count matters: R=20 gives AUC 0.59-0.61, R=80 gives 0.827.

**4.11 Belief-signal detection (Citations Are Late).** An LLM (gpt-4o-mini, temperature 0) reads each abstract and extracts belief signals (contestation, surprise, applicability stress). A time series of signal rates per quarter is tested against a rule of mean + 2 sigma. First crossing is the early warning date. Compare to the CD5 wall (when CD finally moves). In NLP, content signal 2016-Q1 vs CD5 wall 2022-Q2 (25 quarters); cs.CV contestation 2013-Q1 (19 quarters), surprise 2014-Q1 (15), applicability stress 2014-Q2 (14), CD5 wall 2017-Q4 (c24, d09).

**4.12 Perplexity as a surprise signal.** Compute the perplexity of an abstract under a reference language model. High perplexity predicts peer-review disagreement and extreme outcomes (b19).

**4.13 Difference-in-differences with detector-based treatment.** Treatment date is the first paper whose AI-detection score exceeds a threshold (0.1; 0.05 and 0.2 for robustness). Controls get a random pseudo-treatment date between 1 January 2023 and 1 June 2024. Outcome: generalisation of later references (d05).

**4.14 Canonical concentration (Chu and Evans).** Within each field-year, rank papers by citations, compute the share going to the top 0.1, 1, 10 percent and the year-to-year Spearman of the top-50 list. Fields grow, share concentrates (d18).

## 5. What holds up

**Holds (several sources).**
- CD of the average paper falls in the published data on several databases (K02), but the size depends on cleaning and metric (K24). A decline survives exclusion of zero-reference works at 4 to 36 percentile points depending on metric (d02). The raw headline of near 90-100 percent drop in some fields does not survive.
- CD is sensitive to specification (K09): 45 settings give an average of -0.034 to 0.123.
- Citation count beats every disruption index at picking award papers (K10; one third-party study, 10.7M papers). No index adds accuracy once citations are known.
- Field exceptions exist (K22): AI and ML up after about 2010-2014, patents rebound after 2008.
- Concentration in large fields (K23): robust citation-share result; the disruption leg inherits the artefacts of the original D.
- Zero-shot LLM judges are poor at novelty (K27): accuracy 43.3 to 53.3 percent against expert idea rankings (expert inter-rater 56.1), and LLM ideas rated novel before execution lose 1.0 to 1.9 points after execution while human ideas do not move (d16, d17).

**Failed or contested replications.**
- Holst and others fail to replicate the paper decline once zero-reference records are shown (SciSciNet: share of hidden CD5=1 papers 97 percent zero-reference). Park and others reply that these are non-research items (about 20 percent of the matched sample, falling 40 to 8 percent) and that the decline persists after exclusion. Both sides agree CD5=1 records need handling; they disagree on size (b02, b03, d01, d02).
- Macher: patent decline is 88 percent truncation (single source, but Park's own data and method; rebound after 2008).
- Petersen: year trend drops to 0.06 sigma with reference length controlled (a single author group; independent_sources = 1 in K06). The published version reports stable disruption after controls in a 1995-2015 sample (a22).
- Team size: Wu 2019 and Lin 2025 vs Huang and Xie 2026. Sign depends on how reference length is handled (linear controls vs balancing). No study uses both methods on the same data (K30).
- Peer review does not predict EDM (|rho| at most 0.005; accepted mean 0.7597 vs rejected 0.7624, p = 0.11; c16), yet EDM predicts later citations (AUC 0.827). Disruption and citations are related but different.

**Moderators and boundary conditions.**
- Reference count (strongest covariate), citation window length, document type (research vs review vs editorial), zero-reference handling, truncation, database coverage, field size, author count, and the choice of variant.
- The artefact fixes interact. The turning point for foundation/extension decline moves from about 1990 to about 2010-2012 under different zero-reference rules (d04).
- Original D was never validated across fields against expert judgement outside award sets. DI5 is best supported on biomedical expert tags (d14).

**Interventions that worked (measurement fixes).**
- Mark zero-reference records as undefined (Holst).
- Correct for left truncation (Macher).
- Control for or balance reference length (Petersen; Huang and Xie).
- Use a citation-weighted mean (Bentley).
- Use variants such as DI5, D5, ND, 1D, and report several (K29).
- Use a reference-only measure (knowledge independence) as an artefact-light cross-check (d03).

**Interventions that did not work.**
- Original D and Dlink for award detection (AUC 0.4677 and 0.3411).
- Zero-shot LLM rating of disruption potential (AUC 0.424 against top-cited ICLR papers; one model, one corpus).
- Atypicality as a novelty measure for predicting citations (-0.39 percent MSE change).
- Seeding EDM per paper (rank unstable).
- LLM generation of ideas at scale: of 4,000 seed ideas only about 200 (5 percent) were non-duplicates (d16).

## 6. Language models

Almost every number below is a 2025-2026 preprint with no replication. Treat as single-source.

**6.1 LLMs as raters of disruption (Huang 2026, ICLR 2017-2025, 36,113 papers).** gpt-4o-mini, temperature 0, integer 0-10 rubric stating that disruption is not quality, novelty or citation count (c14, c15, d06).

| Measure | AUC vs top 2 percent cited (ERS; 739 positives) | AUC vs LLM-judge label (LAS; 50 papers, kappa 0.291) |
|---|---|---|
| Embedding EDM | 0.827 | 0.496 |
| CD | 0.596 | 0.566 |
| node2vec | 0.493 | not reported in the extract |
| LLM rater | 0.424 | 0.749 |

- Spearman with citation velocity: EDM +0.300, CD +0.127, node2vec -0.293, LLM +0.016 (not significant).
- Across 5 models: mean rho 0.60, mean quadratic kappa 0.28 (range 0.07 to 0.52).
- Most Best Paper winners get 7/10 (scores saturate). Coverage of 27 Best Paper winners 2021-2025: CD 14, node2vec 12, EDM 24, LLM 27. Seven of eight 2024-2025 winners fail CD and node2vec.
- CD covers only 35 percent of papers. Mean EDM is flat, 0.823 (2017) to 0.747 (2024), no monotonic decline; submissions grew 489 to 11,663.
- Reading: below-chance reflects a construct and label mismatch more than model weakness. No multi-prompt ablation was run, so the prompt effect is not isolated.

**6.2 LLMs predicting the disruption index (arXiv 2503.18865).** DBLP 14,533 papers, PubMed 96,612, patents 6,677. Zero-shot GPT-4o MSE 0.1191 on DBLP; fine-tuned Qwen-7B 0.0052 (DBLP), 0.0020 (PubMed); full retrieval framework 0.0093. Hit rate for D>0.5: Claude 3.7 17.2, 19.0, 15.6 percent vs framework 26.3, 28.1, 24.6 percent. Ablation (DBLP MSE): full 0.0093; without relevance and extraction 0.0351; without summary fine-tuning 0.0274; without deviation-aware alignment 0.0216 (c21, c22). Retrieval and extraction matter most.

**6.3 LLMs as judges of novelty (Si, Yang, Hashimoto 2024).** 79 reviewers, 298 reviews, 49 ideas per condition. Novelty: human 4.84, AI 5.64 (p<0.01), AI plus human rerank 5.81. AI ideas averaged 1186.3 words vs 901.7 (about 32 percent longer); no regression on length reported. LLM judge accuracy vs expert top/bottom 25 percent: GPT-4o direct 50.0, pairwise 45.0; Claude-3.5 direct 51.7, pairwise 53.3; AI Scientist reviewer 43.3; human inter-reviewer 56.1 (NeurIPS 2021 66.0, ICLR 2024 71.9). Only about 200 of 4,000 seed ideas were non-duplicates (d16).

**6.4 The ideation-execution gap (Si, Hashimoto, Yang 2025).** 43 expert executors, 181 execution reviews, 100+ hours each. Change after execution (1-10 scale): human novelty -0.010, excitement +0.078, effectiveness -0.052; AI novelty -1.049, excitement -1.760, effectiveness -1.879 (all p<0.05 after FDR). Execution means: excitement 3.90 (AI) vs 4.48 (human); effectiveness 4.13 vs 4.78 (not significant at N=43). Authors say they lacked power to confirm the pre-registered hypothesis (d17).

**6.5 LLM perplexity (Zhang and Evans 2025).** Over 2M papers, five open LLMs. Among 297,101 journal papers, rise in perplexity gives odds ratio 1.23 for long reviews (top 1 percent) and 1.92 for short reviews (bottom 1 percent); top-5 percent ratings OR 1.69; bottom-5 percent OR 0.56. High-perplexity papers get fewer short-term citations but show up in prestigious high-variance venues. Humanities show the opposite pattern (b19).

**6.6 LLM-extracted belief signals (Citations Are Late).** gpt-4o-mini at temperature 0 on abstracts. NLP 39,116 papers 2013-2022; cs.CV 35,265 papers 2010-2019. AUC for belief signal 0.99 vs embedding disruptiveness 0.38; text CD (SPS-BERT) 0.01; reference atypicality 0.29 (cs.CV); n-gram surprise 0.0. Human gold set 97 abstracts: LLM correct 74 percent overall, 88 percent in scope; kappa in scope 0.83 (92 percent agreement), overall about 0.55. Keyword model AUC falls 0.91 to 0.71 under drift. Keyword-blind component AUC 0.79 (n=56). Limits: n=2 shifts, both in computer science, chosen after the fact (c24, c25, d09).

**6.7 LLM labelling of paper type (Lee and Kim).** GPT-4o mini at temperature 0: 25 of 28 conceptual (89.3 percent), 207 of 214 empirical (96.7 percent) on JAMS; 105 of 115 (91.3 percent) AMS Review; 21 of 23 exemplars; human panel 29 of 30. Regression sample 82,992 articles (a19, b21).

**6.8 LLM use and generalisation (Fang and Evans, DiD).** Effects on later generalising references: +0.050 SD arXiv (CI 0.030 to 0.071), +0.117 bioRxiv (0.060 to 0.174), +0.081 SSRN (0.005 to 0.157). Online access: +0.043 SD (0.004 to 0.081); 30,000+ venues. Observational; authors say association (a17, d05).

**6.9 LLM models as objects.** Applying the disruption index to Hugging Face lineage: most models consolidating; large models and finetunes more likely disruptive; adapters lowest, finetunes highest (a18).

**6.10 LLM and novelty in IS journals (2026).** Snippet only: no aggregate novelty decline after LLMs; heavy LLM writing-assistance group shows a relative decline (c28). No numbers seen.

**6.11 AI research and disruption.** Scopus: AI for Science papers started at or slightly below average CD and rose above average as ML, deep learning and LLMs spread (numbers only in a figure; c27). Tang 2024: 646,100 AI papers decline to 2014 then rise (reported via inventory; paper not located). ICLR embedding trend is flat (d08).

**What changed LLM performance and by how much.** Fine-tuning plus retrieval changed index prediction MSE from 0.1191 to 0.0093 (13x lower; c21). Changing the label changed LLM rater AUC from 0.424 to 0.749. Executing the idea changed LLM idea scores by -1.0 to -1.9 points. Multi-seed ensembling changed EDM per-paper rank stability but cut AUC from 0.827 to 0.61 (d07).

## 7. What our agent should take

Relevance is background only. Nothing here changes the structure of the schema. The useful part is measurement hygiene for any novelty or "idea quality" score the agent or the bench uses. Status marks: [E] established, [S] single source, [C] contested.

### Add now (established)

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| 1 | Never let the model self-score novelty. Keep G8 as written: novelty is judged by running or an external check, not by an LLM opinion. New data point: LLM judges 43.3 to 53.3 percent vs expert rank; LLM ideas lose 1.0 to 1.9 points once executed. | G8 (strengthens evidence) | [E] | d16, d17, K27 |
| 2 | Any score built on citations or references must state how empty cases are handled (zero references, no sources). Empty cases silently take the maximum score in CD. In logging, add "n/a" instead of a default value. | Logging (section 6 of SCHEMA) and G5 | [E] as measurement rule (K03 is contested on size, but both sides agree records must be handled) | d01, d02, a05 |
| 3 | Report metric variants, not one number, when comparing arms on a score with arbitrary specification (window, denominator). Average spread across 45 reasonable specifications was -0.034 to 0.123. | G7 and bench reporting | [E] | b09, K09, K29 |
| 4 | Normalise any score by length (output length, reference count) before comparing arms. Reference length is the strongest confound for CD; AI ideas were 32 percent longer than human ideas. | G5 (length-normalised) | [E] for the principle; the exact size for LLM text is untested | a07, c03, d16, K06 |
| 5 | Prefer groups over single items for noisy embedding measures. EDM per paper has cross-seed rho 0.55. Do not use a per-item embedding novelty rank as a gate. | O evaluation, G5 | [S] stated as a caution; counted here because it only restricts use | d07, K28 |
| 6 | Do not use team or ensemble size to justify the number of attempts: the team-size sign flips with reference handling. Keep G4, G9 and G12. | G4, G9, G12 | [C] so no new element | d10, d11, K30 |

### Test first

| # | Item | Schema part | Status | Evidence |
|---|---|---|---|---|
| 7 | Retrieval-grounded novelty check: for an open-mode output, retrieve nearest prior items and score distance (isolation) rather than ask the model. Compare to plain self-rating at equal tokens. | S7 (open mode), O evaluation | [S] | c19, c20, c21, c22, K17, K20 |
| 8 | Belief-adoption tracker: share of the agent's stated assumptions that rely on the incumbent method or first answer; a rising or falling share as an early impasse flag. Could feed the S6 impasse detector. | S6 | [S] only two shifts, both in CS | c24, d09, K19, K32 |
| 9 | Perplexity under a reference model as a surprise flag in S-states (candidate rule: unusually high perplexity of the draft triggers a check, not a rewrite). | S4 or S6 trigger (G1 requires a signal) | [S] | b19, K18 |
| 10 | Knowledge-independence check on cited sources in a draft: do the sources cite each other (dependent) or stand apart? Used to detect a single-lineage argument. | S8 or memory | [S] | d03, K25 |
| 11 | Execution step before crediting "novel": require a test or run before accepting an idea as new (reinforces G8). | S4, S8 | [E] direction, [S] size | d17, K27 |
| 12 | Metric-drift log: lessons store which score variant was used, so scores from different configurations are not mixed. | Memory (lessons and class record) | [D] | b09, b25 |

Not to add (to be copied into 4b if desired): "disruption index of agent attempts as a selector" (original D has award AUC 0.4677 and is time-dependent); "zero-shot LLM novelty rating as a selector" (AUC 0.424 in one test, near chance in idea ranking).

## 8. Concrete tests on our bench

All arms at equal tokens, setup cost counted (G7). Items from the existing open-mode (NoveltyBench) and checked-mode sets.

| Test | Item type | Arms | Metric | Expected effect |
|---|---|---|---|---|
| T1 Self-rating vs retrieval novelty | NoveltyBench prompts, 100 items | A: model rates its own outputs; B: code computes nearest-neighbour distance to a retrieval set of prior answers; select top by each | Human or execution-checked novelty of the selected output; Spearman of each score with human rating | B above A by at least 0.10 Spearman |
| T2 Length control | Same items | Score = LLM rating vs score residualised on token length | Agreement with human ranking; share of top picks that are the longest | Residualised score cuts length-correlation to near 0 without losing more than 0.05 agreement |
| T3 Perplexity flag | Checked-mode items with known answers | A: S4 as designed; B: S4 plus a rule that high-perplexity attempts (top 10 percent) go to an extra test | Pass rate at equal tokens | B at least +2 points; otherwise discard |
| T4 Belief tracker | Impasse-prone items (ARC, BRAINTEASER subsets) | A: impasse fires on current rules; B: impasse also fires when the share of assumptions repeating the first attempt's method stays above threshold for 2 rounds | Pass rate; number of rounds to success | B reaches impasse earlier and keeps pass rate |
| T5 Ensemble stability of embedding novelty | 50 items, 5 seeds | Rank agreement of per-item embedding novelty across seeds | Spearman | If under 0.7, use only as group statistic (expected, from rho 0.55) |
| T6 Zero-evidence handling | Items where retrieval returns nothing | A: default score; B: n/a | Rate of false novelty picks | B lowers false picks; trivial to check |
| T7 Execution gap | 30 open-mode ideas from the scaffold vs plain | Pre-run rating vs post-run result | Mean change after running | Scaffold ideas lose less than plain ideas (expected: both lose; test if gap shrinks) |

## 9. What does not transfer, and why

- **Citation networks.** CD needs forward citations over years. An agent has one run and no citing papers. The only analogue is retrieval from a fixed corpus.
- **Population-level trends.** The decline question is about millions of papers over decades. An agent decision concerns one problem.
- **Team size and remote work.** Team results concern human coordination. Agent samples from one model are not independent (G4), so "more people, more disruption" does not map to more samples.
- **Peer review.** Review scores do not predict EDM (|rho| at most 0.005), but our agent has no peer review.
- **Disruption as a goal.** The finding that disruptive work is cited less in the short term and later is of no use when the bench grades the answer by a check.
- **LLM rater result.** One model (gpt-4o-mini), one corpus (ICLR), a prompt that defines disruption as not equal to quality. The AUC 0.424 is a construct mismatch and cannot be read as "LLMs are bad at novelty" in general.
- **Concentration (Matthew effect).** Interesting for retrieval (an agent that retrieves by popularity concentrates on well-known sources), but there is no measured agent result.
- **Retirement or career policy arguments** (Cui et al. 2026; Larregue and Gingras) are social-policy claims with no agent counterpart.

## 10. Open questions

1. Does any measure free of zero-reference, truncation and reference-length artefacts still show a decline? Partly closed: yes but small and metric dependent (K24). No metric is immune to both artefacts.
2. Does any LLM-judged novelty score survive length and reference controls on agent outputs? Open (K27).
3. Is EDM stable enough for equal-token novelty checks? Closed: group level only (K28).
4. Why do zero-shot raters fall below chance on ICLR? Most likely construct and label; no multi-prompt ablation.
5. Does LLM use causally raise cross-field generalisation? Not causal as designed (d05).
6. Do belief signals lead citation-based disruption outside computer science? Open (K32).
7. Which disruption variant is best validated against expert judgement across fields? Open (K29).
8. Does the team-size finding hold in OpenAlex with reference-length matching across fields? Methods disagree (K30).
9. Are rising AI disruption after 2014 and the patent rebound after 2008 robust to reference-length and zero-reference artefacts? Open (K31). The Tang 2024 AI study was not located.
10. Funk and Owen-Smith 2017 and Bornmann 2020 and Leydesdorff 2021 were not opened. Their exact claims are unchecked.
11. Is the real driver a change in what science does (generalisation) or in how it is cited? Competing explanations; Park's own inventory and Fang and Evans give different readings (K13).
12. The inventory of 105 studies was written by the original claimants; an independent count is missing.

## 11. Sources

[V] = opened and read this session (opened:true in the evidence files); [M] = snippet or secondary description only.

| Ref | Source | Mark | URL |
|---|---|---|---|
| a01, b01 | Park, Leahey, Funk (2023) Papers and patents are becoming less disruptive over time | [V] | https://www.nature.com/articles/s41586-022-05543-x ; https://arxiv.org/abs/2106.11184 |
| a02, b15 | Wu, Wang, Evans (2019) Large teams develop and small teams disrupt | [V] (b15 as summarised in b10) | https://www.nature.com/articles/s41586-019-0941-9 |
| a03, d19 | Funk, Owen-Smith (2017) A dynamic network measure of technological change | [M] abstract and formula as restated | https://doi.org/10.1287/mnsc.2015.2366 |
| a04, b06, d15 | Macher, Rutzer, Weder, Is there a secular decline in disruptive patents? | [V] | https://arxiv.org/abs/2306.10774 |
| a05, b02, c05, c06, d01, a25 | Holst and others (2024) Dataset artefacts are the hidden drivers of the declining disruptiveness | [V] | https://arxiv.org/abs/2402.14583 |
| a06, a08, b04, c01, c02 | Petersen, Arroyave, Pammolli (2023) The disruption index is biased by citation inflation | [V] | https://arxiv.org/abs/2306.01949 |
| a07, b05, c03, c04 | Petersen, Arroyave, Pammolli (2024) The disruption index suffers from citation inflation | [V] | https://arxiv.org/abs/2406.15311 |
| a09, b07 | Bentley and others (2023) Is disruption decreasing, or is it accelerating? | [V] | https://arxiv.org/abs/2306.14364 |
| a10, c12, c13 | Sixt and Pasin; Pasin and Sixt, Dimensions: calculating disruption indices at scale | [V] arXiv; a10 journal version [M] | https://arxiv.org/abs/2309.06120 ; https://doi.org/10.1162/qss_a_00328 |
| a11, a12, a22, a23, a24, c09, c10, c11 | Wu, Wu, Park, Leahey, Funk (2026) Is innovation becoming less disruptive? An inventory | [V] (entries a12, a13, a22, a23 are catalogued descriptions) | https://arxiv.org/abs/2602.05140 |
| a13 | Yang (2025) Research Policy text-based breakthrough measure | [M] via inventory | https://arxiv.org/abs/2602.05140 |
| a14, d18 | Chu, Evans (2021) Slowed canonical progress in large fields of science | [V] (full text in PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC8522281/ ; https://doi.org/10.1073/pnas.2021636118 |
| a15, b16 | Lin, Frey, Wu (2023) Remote collaboration fuses fewer breakthrough ideas | [V] | https://arxiv.org/abs/2206.01878 ; https://www.nature.com/articles/s41586-023-06767-1 |
| a16, a17, b17, d04, d05 | Fang, Evans (2025/2026) Generalization and the rise of system-level creativity in science | [V] | https://arxiv.org/abs/2510.03240 |
| a18, b20, c23 | Wei, Kang, Pan, Yang (2026) Identifying disruptive models in the open-source LLM community | [V] | https://arxiv.org/abs/2604.11618 |
| a19, b21 | Lee, Kim (2023, rev. 2025) Disruptiveness of conceptual papers in marketing | [V] | https://arxiv.org/abs/2308.14724 |
| a20, b24 | Bornmann and others (2020) Convergent validity of disruption indicators with milestone papers | [M] not opened | https://doi.org/10.1162/qss_a_00068 ; https://arxiv.org/abs/2006.10606 |
| a21 | Leydesdorff, Tekles, Bornmann (2021) A proposal to revise the disruption index | [M] | https://doi.org/10.3145/epi.2021.ene.21 |
| a26 | Nature page metrics for Park et al. | [V] | https://www.nature.com/articles/s41586-022-05543-x |
| b03, c07, c08, d02 | Park, Leahey, Funk (2025/2026) Robust evidence for declining disruptiveness | [V] | https://arxiv.org/abs/2503.00184 |
| b08, d14 | Leibel, Bornmann (2024) What do we know about the disruption index in scientometrics? | [V] | https://arxiv.org/abs/2308.02383 |
| b09 | Leibel, Bornmann (2024) Specification uncertainty | [V] | https://arxiv.org/abs/2406.13367 |
| b10, d11 | Lin, Li, Wu (2025) Team size and its negative impact on the disruption index | [V] | https://arxiv.org/abs/2502.00219 |
| b11, d10, d12 | Huang, Xie (2026) Large scientific teams are more, not less, disruptive | [V] | https://arxiv.org/abs/2610.07329 |
| b12, b25, b26, d13 | Zhou, Zhang, Bi (2026) Towards a framework for evaluating scientific disruption indices | [V] (critique: AUC figures not re-opened) | https://arxiv.org/abs/2611.41401 |
| b13 | Lin, Li, Wu (2025) The disruption index measures displacement | [V] | https://arxiv.org/abs/2504.04677 |
| b14, b23, c26 | Larregue, Gingras (2026) The disruption index does not measure scientific innovation | [V]; Cui et al. 2026 only as described there [M] | https://arxiv.org/abs/2606.07332 |
| b18, b22, c14-c17, d06-d08 | Huang (2026) Catalyst papers in AI research: ICLR 2017-2025 | [V] | https://arxiv.org/abs/2607.05401 |
| b19 | Zhang, Evans (2025) Language model perplexity predicts scientific surprise | [V] | https://arxiv.org/abs/2509.05591 |
| c18 | Li, Lin, Wu (2025) Innovation by displacement | [V] with numbers from a search snippet | https://arxiv.org/abs/2512.03723 |
| c19, c20 | Novelty and impact of economics papers | [V] | https://arxiv.org/abs/2511.01211 |
| c21, c22 | Structuring scientific innovation | [V] | https://arxiv.org/abs/2503.18865 |
| c24, c25, d09 | Ustyuzhanin and others (2026) Citations are late | [V] | https://arxiv.org/abs/2610.07397 |
| c27 | Innovation journal commentary (2026) More papers, fewer breakthroughs | [V] | https://pmc.ncbi.nlm.nih.gov/articles/PMC13147985/ |
| c28 | Do LLMs reduce research novelty? Evidence from IS journals | [M] | https://www.researchgate.net/publication/403111978 |
| d03 | Yu, Rahwan, Jia (2025) Knowledge independence breeds disruption but limits recognition | [V] | https://arxiv.org/abs/2504.09589 |
| d16 | Si, Yang, Hashimoto (2024) Can LLMs generate novel research ideas? | [V] | https://arxiv.org/abs/2409.04109 |
| d17 | Si, Hashimoto, Yang (2025) The ideation-execution gap | [V] | https://arxiv.org/abs/2506.20803 |

## Source audit (2026-12-07)

Fresh auditors re-opened the sources of 5 established claims: 2 confirmed as written, 3 changed. Where a row in sections 3 or 7 cites a claim below, the wording here wins. Current wording and status are in `claims.jsonl`.

- **E15.06-K01** (reworded: the sources support less). The 91.9 to 100 percent figures check out, but the post-exclusion decline is reported by Park et al. as large and significant (15.53 percentile points, comparable to the shift to older cited work); 'much smaller' compares relative percent change with percentile points, and 4 to 36 points is the range across four alternative metrics (WoS 36/16/23/7.5; SciSciNet 22/~10/17/~4), not zero-reference-excluded CD5. Corrected claim: The CD index of average papers and patents falls over time in Park et al. data (WoS CD5 down 91.9 to 100 percent by field, 1945-2010). After excluding zero-backward-citation works the decline survives (-15.53 percentile points on the main CD5 measure, 1945-2010, per Park et al.'s reply) and four alternative measures also decline by different amounts (about 4 to 36 percentile points depending on metric and dataset); the size of the decline depends on the metric, and Park et al. contest the claim that it is an artifact.
- **E15.06-K09** (now single-source: the sources are not independent). Numbers verified (45 specifications, 77 Nobel papers, -0.034 to 0.123; review says convergent validity not entirely conclusive and DI5 higher), but both the specification study and the review are by the same authors (Leibel & Bornmann), so the specification-sensitivity finding rests on one lab; only the DI5-does-better point has independent support (Zhou et al. AUC D5 0.81 vs D 0.47).
- **E15.06-K10** (reworded: the sources support less). AUC numbers match (0.9529, 0.8780, 0.8338, 0.8123, 0.4677; 10,731,740 papers) but Table 3 shows some indices do add accuracy beyond citations for Turing Award papers (D5nk +0.0625, Dnk +0.034, Dlink +0.035, D +0.025, Dns +0.023), so 'no index adds accuracy' is too strong; four of the five listed evidence lines are the same paper. Corrected claim: In one third-party test (Zhou et al., 10.7M papers, five honored-paper sets), total citation count had higher average AUC (0.953) than every disruption index (1D 0.878, ND 0.834, D5 0.812, original D 0.468); adding a disruption index to citations gave no gain in most categories, and gains of more than 1 point appeared only for Turing Award papers (up to +0.0625 for D5nk).
- **E15.06-K23** (now single-source: only one opened source, code check).
- **E15.06-K27** (now single-source: only one opened source, code check).
