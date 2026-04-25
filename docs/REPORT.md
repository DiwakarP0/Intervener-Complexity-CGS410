# Empirical Distribution of Intervener Complexity in Natural Language Dependencies

**Course:** CGS410 — Language in the Mind and Machines
**Authors:** Rohit Kumar (220912) · Diwakar Prajapati (220382)
**Institution:** Indian Institute of Technology

---

## 1. Motivation

Dependency length minimization (DLM) — the cross-linguistic tendency for syntactically related words to occur close to each other — is one of the most robust quantitative regularities in natural language. It has been documented from typological surveys (Hawkins 1994, 2004; Liu 2008) to large-scale corpus studies covering dozens of languages (Futrell, Mahowald, & Gibson 2015; Temperley 2008), and it underlies influential processing accounts such as the Dependency Locality Theory (Gibson 1998, 2000).

A typical operationalisation of dependency length is the **number of words** between a head and its dependent. This is convenient but, as Yadav, Mittal & Husain (2022) point out, syntactically blind: it treats every intervening word as an equal cost. Intuitively, this is wrong. The subject-verb dependency in *"the woman who works at the store kicked the basket"* has the same word-count length as in *"the woman from the nearby grocery store kicked the basket"*, yet the first contains an embedded relative clause with its own verb, and the second contains a flat string of low-arity modifiers. A psycholinguistically realistic measure of dependency length should reflect that difference.

The present study makes that intuition empirical. We ask **what kind of nodes typically intervene in dependencies** across ten typologically diverse languages, and whether the resulting profile generalises.

**Objective.** Quantitatively characterise the empirical distribution of intervener complexity — by part-of-speech, arity, phrase length, and modification target — across ten languages using the Universal Dependencies framework.

## 2. Hypotheses and predictions

The proposal hypothesis was: *"Intervening nodes are short, low-arity, and mostly nouns and adverbs."* We refine this into four testable sub-hypotheses.

- **H1 (POS composition).** Interveners are concentrated in a small set of lexical and closed-class categories dominated by NOUN, ADP, and ADV.
  *Prediction:* The combined NOUN+ADP+ADV share will exceed the uniform-POS baseline of 23.1% (3 / 13) in every language (one-sample chi-square, α = 0.001).

- **H2 (Low arity).** The modal intervener takes zero or one dependent of its own.
  *Prediction:* P(arity ≤ 1) ≥ 0.80 in every language.

- **H3 (Short phrasal span).** The projection rooted at an intervener is typically a single word.
  *Prediction:* Median phrase length = 1, and P(phrase_len = 1) > 0.60, in every language.

- **H4 (Sub-linear scaling).** As dependency length grows, interveners become more complex but sub-linearly.
  *Prediction:* Spearman ρ between dependency length and mean intervener arity is positive (ρ > 0.5, p < 0.001) within each language; the curves flatten at high dependency length.

## 3. Methods

### 3.1 Data

We use the **Parallel Universal Dependencies (PUD)** test treebanks for ten typologically diverse languages: English (Germanic), German (Germanic), French (Romance), Spanish (Romance), Russian (Slavic), Hindi (Indo-Aryan), Arabic (Semitic), Turkish (Turkic), Chinese (Sino-Tibetan), and Japanese (Japonic). Each PUD treebank contains the same 1,000 parallel sentences, providing a genre-controlled, comparable sample.

After excluding punctuation tokens and sentences outside the 2–40 content-token range, the final corpus contains **92,794 non-adjacent dependency edges** and **303,822 intervening-node observations**.

### 3.2 Formal definitions

For a sentence dependency tree `T = (V, E)` with linear order `pos(·)`:

- **Edge.** `e = (h, d) ∈ E` where `h` is the head and `d` the dependent.
- **Dependency length.** `DL(e) = |pos(h) − pos(d)| − 1`.
- **Intervener set.**
  `I(e) = { n ∈ V : min(pos(h), pos(d)) < pos(n) < max(pos(h), pos(d)), n ≠ punct }` *(Eq. 1)*
- **Arity.** `a(n) = out_degree(n)` *(Eq. 2)*
- **Phrase length.** `φ(n) = 1 + |descendants(n)|` *(Eq. 3)*
- **Modification target.**
  `M(n, h, d) = modifies_head` if `head(n) = h`,
  `modifies_dependent` if `head(n) = d`,
  else `external` *(Eq. 4)*

### 3.3 Worked example

Take the English sentence *"The woman who works at the store kicked the basket."* (from the reference repository's README). The subject-verb dependency is `kicked → woman` with five intervening tokens: *who, works, at, the, store*. Their UPOS / arity / phrase-length triples are: PRON / 0 / 1, VERB / 3 / 5, ADP / 1 / 2, DET / 0 / 1, NOUN / 0 / 1. The relative-clause verb *works* is the only heavy intervener (arity 3, phrase length 5). Compare with the minimal pair *"The woman from the nearby grocery store kicked the basket."*, where the same dependency has interveners *from, the, nearby, grocery, store* — every one of arity 0 and phrase length 1. Word-count DLM rates these two dependencies identically; intervener-type analysis correctly recognises the second as much cheaper.

### 3.4 Inference

Descriptive statistics give per-language empirical distributions. Statistical tests:

- **H1.** One-sample chi-square against the uniform-POS baseline (3/13).
- **H2.** Empirical estimate of P(arity ≤ 1) per language.
- **H3.** Empirical estimate of P(phrase_len = 1) and median phrase length per language.
- **H4.** Spearman rank correlation between edge-level `DL(e)` and mean intervener arity, computed within each language.

All code is in `src/intervener_analysis.py` and `src/generate_figures.py`. Pipeline executes in under two minutes on a laptop CPU.

## 4. Results

### 4.1 UPOS distribution (H1)

![Figure 1](../figures/fig1_upos_heatmap.png)

NOUN dominates in every language (12.4% in French to 38.3% in Turkish). ADP is second in seven of ten languages, and reaches 34.8% in Japanese (post-positional particles). Together, NOUN+ADP+DET+ADJ account for two-thirds of all interveners across the sample.

The chi-square test rejects the uniform-POS null at p < 0.001 in every language:

| Language | NOUN+ADP+ADV (%) | χ² (df = 1) | p |
|---|---|---|---|
| English | 35.7 | 2,352.6 | < 0.001 |
| French  | 39.9 | 4,617.2 | < 0.001 |
| German  | 41.2 | 6,645.9 | < 0.001 |
| Spanish | 42.8 | 6,101.6 | < 0.001 |
| Russian | 43.6 | 4,568.3 | < 0.001 |
| Arabic  | 51.1 | 9,603.2 | < 0.001 |
| Chinese | 44.0 | 8,730.9 | < 0.001 |
| Hindi   | 57.5 | 29,339.2 | < 0.001 |
| Turkish | 51.4 | 11,835.4 | < 0.001 |
| Japanese | 62.1 | 32,974.8 | < 0.001 |

**H1 is supported.** Typological variation is interpretable: Turkish is noun-heavy because of its rich suffixal case morphology stored on nouns; Japanese ADP-dominance reflects its ubiquitous post-positional particles; Chinese has the highest VERB intervener share (10.6%) reflecting its serial-verb, analytic profile.

### 4.2 Arity distribution (H2)

![Figure 2](../figures/fig2_arity.png)

Mean intervener arity ranges from 0.32 (English) to 0.60 (Turkish). Between 62.5% (Turkish) and 81.4% (English) of interveners are terminal (arity = 0); between 83.6% (Hindi) and 91.0% (English) have arity ≤ 1. **H2 is supported in every language.** Head-final SOV languages (Hindi, Turkish, Japanese) show somewhat higher mean arity (0.53–0.60) than head-initial SVO languages (0.32–0.50), because pre-head modifiers must stack and therefore branch more.

### 4.3 Phrase-length distribution (H3)

![Figure 3](../figures/fig3_phrase_length.png)

Median phrase length is 1 in every language. P(phrase_len = 1) ranges from 0.625 (Turkish) to 0.814 (English). Mean phrase length ranges from 1.49 (English) to 2.19 (Hindi). **H3 is supported.**

### 4.4 Modification target

![Figure 5](../figures/fig5_modtarget.png)

The share of interveners that are externally attached (head outside the dependency span) is markedly higher in head-final SOV languages (Turkish 60%, Hindi 56%, Japanese 53%, Chinese 51%) than in head-initial SVO languages (English 32%, French 35%, Spanish/Russian 37%). This reflects the structure of the pre-verbal field in SOV order, where arguments and modifiers of yet-to-come verbs accumulate in front of the dependency head.

### 4.5 Scaling with dependency length (H4)

![Figure 4](../figures/fig4_deplength_relationship.png)

Within every language we observe a strong positive Spearman correlation between dependency length and mean intervener arity (ρ = +0.716 to +0.845, p < 0.001 for all 10 languages, n = 6,384–10,867). **H4 is supported.** Crucially, the curves flatten past DL ≈ 6: arity rises from ~0.02 at DL = 1 to ~0.65 at DL = 10, and phrase length from 1.0 to ~2.0, both sub-linearly. Grammars cap how much local complexity is dropped into a long dependency.

## 5. Theoretical implications

### 5.1 DLM is downstream of intervener-type minimisation

Our data reproduce, on ten languages, the central claim of Yadav, Mittal & Husain (2022): the fact that dependencies stay short in corpora is largely a consequence of the fact that intervening positions are filled by light, terminal items. If parsers and producers prefer cheap interveners, short dependencies follow as a statistical side-effect. Word-count DLM may therefore be a *descriptive regularity* rather than an independent grammatical constraint, and the more fundamental constraint operates on **per-position structural cost**.

### 5.2 Working-memory cost is structural, not linear

Cue-based retrieval models of sentence processing (Lewis & Vasishth 2005; McElree, Foraker & Dyer 2003) predict that retrieval difficulty at a head is driven by **interference from feature-similar items in the intervening span**, not by raw distance. The fact that 84–91% of interveners are arity ≤ 1 — typically determiners, adpositions, and bare nouns — fits this view: low-arity items carry weak cue signatures and interfere little with retrieving the target. The data therefore suggest that grammars are actively biased to fill intervening positions with low-interference material, an explicitly functional pressure at the level of grammar design.

### 5.3 Word-order typology and intervener profile

Head-initial Germanic and Romance languages show low intervener arity and a near-balanced modification-target distribution; head-final Hindi, Japanese, and Turkish show higher arity and a 50–60% external-attachment share. Both patterns follow from word-order. In SOV clauses, heavy pre-verbal material must be packed before the verb appears, inflating internal arity and producing many cross-cutting external attachments. Yet despite these structural differences, the *cumulative* intervener cost (arity × phrase-length, integrated over dependency span) is similar across families. This is consistent with the processing-efficiency view of typology (Hawkins 2004; Futrell 2019): different word-order grammars distribute the same cost differently.

### 5.4 Implications for machine language processing

For transformer parsers and large language models, the sub-linear scaling we observe in Figure 4 has a concrete consequence: long-range attention heads in natural language are not attending to increasingly heavy intervening chunks — they are spanning many *light* chunks. This may help explain why purely positional encodings such as RoPE and ALiBi remain effective at long context lengths: the syntactic load at intermediate positions is, in fact, nearly constant in natural text.

### Limitations

Our sample is restricted to ten languages and 1,000 parallel sentences each. Replication on the full UD/SUD v2.15 release, on genre-diverse corpora (spoken vs. written), and on dependency-parsed languages outside the eight families covered here would strengthen the typological claims. The PUD corpus is also translation-driven, which may dampen language-specific information-structural effects.

## References

- Futrell, R. (2019). Information-theoretic locality properties of natural language. *Proceedings of DepLing 2019*.
- Futrell, R., & Levy, R. (2017). Noisy-context surprisal as a human sentence processing cost model. *Proceedings of EACL 2017*.
- Futrell, R., Mahowald, K., & Gibson, E. (2015). Large-scale evidence of dependency length minimization in 37 languages. *PNAS*, 112(33), 10336–10341.
- Gerdes, K., Guibon, G., & Kahane, S. (2018). SUD or Surface-Syntactic Universal Dependencies. *UDW 2018*.
- Gibson, E. (1998). Linguistic complexity: Locality of syntactic dependencies. *Cognition*, 68(1), 1–76.
- Gibson, E. (2000). The dependency locality theory: A distance-based theory of linguistic complexity. In *Image, Language, Brain* (pp. 95–126). MIT Press.
- Hawkins, J. A. (1994). *A performance theory of order and constituency*. Cambridge University Press.
- Hawkins, J. A. (2004). *Efficiency and complexity in grammars*. Oxford University Press.
- Lewis, R. L., & Vasishth, S. (2005). An activation-based model of sentence processing as skilled memory retrieval. *Cognitive Science*, 29(3), 375–419.
- Liu, H. (2008). Dependency distance as a metric of language comprehension difficulty. *Journal of Cognitive Science*, 9(2), 159–191.
- McElree, B., Foraker, S., & Dyer, L. (2003). Memory structures that subserve sentence comprehension. *Journal of Memory and Language*, 48(1), 67–91.
- Nivre, J., et al. (2020). Universal Dependencies v2: An evergrowing multilingual treebank collection. *Proceedings of LREC 2020*.
- Temperley, D. (2008). Dependency-length minimization in natural and artificial languages. *Journal of Quantitative Linguistics*, 15(3), 256–282.
- Yadav, H., Mittal, S., & Husain, S. (2022). A Reappraisal of Dependency Length Minimization as a Linguistic Universal. *Open Mind*, 6, 147–168. https://doi.org/10.1162/opmi_a_00060
- Yadav, H. (Reference codebase). *Intervener-type-minimization*. https://github.com/yadavhimanshu059/Intervener-type-minimization

## Appendix A — Per-language summary statistics

| Language | Family | # edges | # interv. | Mean arity | % arity ≤ 1 | Median φ | % φ = 1 | % mod head | % mod dep | % external |
|---|---|---|---|---|---|---|---|---|---|---|
| English  | Germanic     | 10,284 | 26,377 | 0.32 | 91.0 | 1 | 81.4 | 35.7 | 32.3 | 31.9 |
| French   | Romance      | 10,867 | 29,017 | 0.35 | 89.2 | 1 | 81.3 | 32.1 | 33.0 | 34.9 |
| German   | Germanic     | 10,303 | 35,886 | 0.49 | 85.4 | 1 | 73.2 | 30.6 | 21.3 | 48.1 |
| Spanish  | Romance      | 10,407 | 27,731 | 0.37 | 88.5 | 1 | 80.1 | 29.1 | 33.8 | 37.0 |
| Russian  | Slavic       |  7,798 | 19,231 | 0.37 | 90.7 | 1 | 75.1 | 29.0 | 33.7 | 37.3 |
| Arabic   | Semitic      |  7,269 | 21,749 | 0.43 | 88.3 | 1 | 72.0 | 30.1 | 26.7 | 43.1 |
| Hindi    | Indo-Aryan   |  9,435 | 43,921 | 0.58 | 83.6 | 1 | 66.0 | 26.7 | 17.7 | 55.6 |
| Turkish  | Turkic       |  6,384 | 26,258 | 0.60 | 84.7 | 1 | 62.5 | 27.2 | 13.2 | 59.6 |
| Chinese  | Sino-Tibetan |  9,589 | 35,238 | 0.51 | 86.4 | 1 | 70.0 | 30.0 | 19.1 | 51.0 |
| Japanese | Japonic      | 10,458 | 38,414 | 0.53 | 83.9 | 1 | 73.1 | 27.0 | 20.0 | 52.9 |
| **Total / mean** | | **92,794** | **303,822** | **0.45** | **87.1** | **1** | **73.5** | **29.7** | **25.1** | **45.1** |

## Appendix B — Code

The complete analysis is implemented in `src/intervener_analysis.py` (≈ 280 LOC) and `src/generate_figures.py` (≈ 320 LOC). The pipeline is reproducible end-to-end via:

```bash
bash run_pipeline.sh
```

See the repository [`README.md`](../README.md) for full usage instructions.
