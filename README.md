# Empirical Distribution of Intervener Complexity in Natural Language Dependencies

> **Course project — CGS410: Language in the Mind and Machines**
> Indian Institute of Technology

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Languages: 10](https://img.shields.io/badge/languages-10-green.svg)]()
[![Edges Analysed: 92,794](https://img.shields.io/badge/edges-92%2C794-orange.svg)]()

This repository contains a complete, reproducible empirical study of **what kinds of words intervene in syntactic dependencies** across ten typologically diverse languages. We analyse **303,822 intervening-node observations** drawn from **92,794 non-adjacent dependency edges** in the Parallel Universal Dependencies (PUD) test treebanks.

## Authors

| Name | Roll No. |
|------|----------|
| Rohit Kumar | 220912 |
| Diwakar Prajapati | 220382 |

## Research question and hypothesis

> **Q.** What kind of nodes intervene a dependency in natural languages?
>
> **H.** Intervening nodes are **short**, **low-arity**, and **mostly nouns and adverbs**.

We refine this into four testable sub-hypotheses (H1–H4) and test each one statistically across all ten languages — see [`docs/REPORT.md`](docs/REPORT.md) for the full write-up.

## Headline results

| Hypothesis | Prediction | Result | Status |
|---|---|---|---|
| **H1** POS composition | NOUN + ADP + ADV combined > 23% (uniform baseline) in every language | 35.7% – 62.1% (χ² > 2,352, p < 0.001 in all 10 languages) | ✅ Supported |
| **H2** Low arity | ≥ 80% of interveners have arity ≤ 1 | 83.6% – 91.0% across all languages | ✅ Supported |
| **H3** Short phrases | Median phrase length = 1 in every language | Median = 1 in all 10 languages; P(φ = 1) = 0.625 – 0.814 | ✅ Supported |
| **H4** Sub-linear scaling | Spearman ρ > 0.5 between dependency length and mean intervener arity | ρ = +0.716 – +0.845 (p < 0.001) across all languages | ✅ Supported |

## Repository layout

```
intervener-complexity-cgs410/
├── README.md                 ← this file
├── LICENSE                   ← MIT
├── CITATION.cff              ← machine-readable citation metadata
├── requirements.txt          ← Python dependencies
├── run_pipeline.sh           ← single-command full pipeline
├── .gitignore
│
├── src/                      ← analysis code
│   ├── download_data.py      ← fetch the 10 PUD treebanks
│   ├── intervener_analysis.py← main analysis (CONLL-U → CSV results)
│   └── generate_figures.py   ← all 5 figures + statistical tests
│
├── data/
│   └── UD/                   ← 10 .conllu files (auto-downloaded)
│
├── results/                  ← generated CSV outputs + stats report
│   ├── interveners.csv          (303,822 rows)
│   ├── edges.csv                (92,794 rows)
│   ├── table_upos_pct.csv
│   ├── table_arity_phrlen.csv
│   ├── table_modtarget.csv
│   └── statistical_tests.txt
│
├── figures/                  ← publication-quality PNGs
│   ├── fig1_upos_heatmap.png
│   ├── fig2_arity.png
│   ├── fig3_phrase_length.png
│   ├── fig4_deplength_relationship.png
│   └── fig5_modtarget.png
│
└── docs/
    └── REPORT.md             ← full project report (Markdown source)
```

## Quick start

```bash
# 1. Clone
git clone https://github.com/<your-username>/intervener-complexity-cgs410.git
cd intervener-complexity-cgs410

# 2. Create environment & install dependencies
python -m venv venv
source venv/bin/activate         # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 3. Run the entire pipeline (download → analyse → plot → test)
bash run_pipeline.sh
```

The pipeline runs end-to-end in **under two minutes** on a laptop CPU and produces every CSV, figure, and statistical-test report shown in this README.

### Run individual steps

```bash
python src/download_data.py          # fetch 10 PUD treebanks → data/UD/
python src/intervener_analysis.py    # build interveners.csv & edges.csv
python src/generate_figures.py       # render figures + run hypothesis tests
```

## Method overview

For every non-adjacent dependency edge `e = (head, dep)` in a sentence tree `T`:

1. **Intervener set**
   `I(e) = { n ∈ T : min(pos(h), pos(d)) < pos(n) < max(pos(h), pos(d)), n ≠ punct }`
2. For each `n ∈ I(e)` we record:
   - `upos(n)`     — Universal Part-of-Speech tag
   - `arity(n)`    — out-degree in `T` (number of own dependents)
   - `phrase_len(n) = 1 + |descendants(n)|` — projection size
   - `mod_target(n)` — `modifies_head` / `modifies_dependent` / `external`
3. Aggregate per language → distributions, summary tables, statistical tests.

The implementation is adapted from the public reference codebase
[`yadavhimanshu059/Intervener-type-minimization`](https://github.com/yadavhimanshu059/Intervener-type-minimization)
and re-engineered for clarity, type-safety, and reproducibility.

## Languages and data

We use the **Parallel UD (PUD)** test treebanks (1,000 parallel sentences per language) covering eight language families:

| Language | Family | Word order | # non-adj. edges | # interveners |
|---|---|---|---|---|
| English | Germanic | SVO | 10,284 | 26,377 |
| German | Germanic | SVO/V2 | 10,303 | 35,886 |
| French | Romance | SVO | 10,867 | 29,017 |
| Spanish | Romance | SVO | 10,407 | 27,731 |
| Russian | Slavic | free | 7,798 | 19,231 |
| Arabic | Semitic | VSO/SVO | 7,269 | 21,749 |
| Hindi | Indo-Aryan | SOV | 9,435 | 43,921 |
| Turkish | Turkic | SOV | 6,384 | 26,258 |
| Chinese | Sino-Tibetan | SVO | 9,589 | 35,238 |
| Japanese | Japonic | SOV | 10,458 | 38,414 |
| **Total** |  |  | **92,794** | **303,822** |

## Key figures

### Figure 1. UPOS distribution of interveners (10 languages)
![Figure 1](figures/fig1_upos_heatmap.png)

NOUN dominates in every language (12.4% – 38.3%); ADP is second in most. NOUN+ADP+DET+ADJ together account for two-thirds of all interveners across the sample.

### Figure 2. Arity is overwhelmingly low
![Figure 2](figures/fig2_arity.png)

Mean arity is 0.32 – 0.60. Between 84% and 91% of interveners have arity ≤ 1 in every language.

### Figure 3. Intervener phrases are typically a single word
![Figure 3](figures/fig3_phrase_length.png)

Median phrase length is 1 in all ten languages.

### Figure 4. Complexity scales sub-linearly with dependency length
![Figure 4](figures/fig4_deplength_relationship.png)

Mean intervener arity rises from ~0.02 at DL = 1 to ~0.65 at DL = 10, but flattens past DL ≈ 6 — consistent with a working-memory bottleneck on cumulative intervener complexity.

### Figure 5. Modification target depends on word order
![Figure 5](figures/fig5_modtarget.png)

Head-final SOV languages (Hindi 56%, Turkish 60%, Japanese 53%) carry the largest **external-attachment** share, reflecting the heavy pre-verbal field. Head-initial SVO languages distribute interveners more evenly between head and dependent attachments.

## Theoretical implications (short summary)

1. **DLM is downstream of intervener-type minimisation.** Word-count dependency-length minimisation falls out of the fact that intervening positions are filled by light, terminal items.
2. **Working-memory cost is structural, not linear.** Cue-based retrieval models (Lewis & Vasishth 2005) predict that low-arity, low-information interveners minimise interference with the head — exactly what we observe.
3. **Typological variation follows head-direction.** SOV languages show higher arity and external-attachment shares; SVO shows the opposite. Word-order grammars co-evolve with a roughly constant cumulative intervener cost.
4. **Implication for transformer LLMs.** The constancy of per-position complexity across long dependencies may help explain why purely positional attention encodings (RoPE, ALiBi) work well in practice.

See [`docs/REPORT.md`](docs/REPORT.md) for the full discussion and reference list.

## Reproducibility

| Component | Details |
|---|---|
| Python | 3.10+ |
| Key libraries | `conllu`, `networkx`, `pandas`, `numpy`, `scipy`, `matplotlib`, `seaborn` |
| Random seeds | None (analysis is deterministic) |
| Data version | UD PUD test treebanks (master branch on GitHub, fetched at runtime) |
| Hardware | Single CPU; full pipeline runs in < 2 min |

Re-running `bash run_pipeline.sh` on a clean environment will reproduce every number, figure, and statistical test in this repository exactly.

## Citation

If you use this code or build upon the analysis, please cite both the original methodology paper and this project:

```bibtex
@article{yadav2022reappraisal,
  title   = {A Reappraisal of Dependency Length Minimization as a Linguistic Universal},
  author  = {Yadav, Himanshu and Mittal, Shubham and Husain, Samar},
  journal = {Open Mind},
  volume  = {6},
  pages   = {147--168},
  year    = {2022},
  doi     = {10.1162/opmi_a_00060}
}

@misc{kumar2025intervener,
  author = {Kumar, Rohit and Prajapati, Diwakar},
  title  = {Empirical Distribution of Intervener Complexity in Natural Language Dependencies},
  year   = {2025},
  note   = {CGS410 course project, IIT},
  url    = {https://github.com/<your-username>/intervener-complexity-cgs410}
}
```

A machine-readable [`CITATION.cff`](CITATION.cff) is also provided.

## Acknowledgements

- The reference implementation that inspired this work: [`yadavhimanshu059/Intervener-type-minimization`](https://github.com/yadavhimanshu059/Intervener-type-minimization).
- The Universal Dependencies / Surface-Syntactic UD project for releasing the treebanks under permissive licenses (see [universaldependencies.org](https://universaldependencies.org/) and [surfacesyntacticud.org](https://surfacesyntacticud.org/)).

## License

This project is released under the [MIT License](LICENSE). The PUD treebanks downloaded by `download_data.py` retain their original licenses (CC BY-SA 3.0 / CC BY-NC-SA 4.0 depending on the language; see each treebank's `README.md` on the Universal Dependencies organisation page).
