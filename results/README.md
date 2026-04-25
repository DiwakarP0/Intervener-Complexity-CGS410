# Results Directory

This directory holds **all generated outputs** of the analysis pipeline. They are committed so that anyone can inspect the results without re-running the pipeline.

## File listing

| File | Rows | Description |
|---|---|---|
| `interveners.csv` | 303,822 | One row per (edge, intervener) pair with `lang, sent_id, head, dep, intervener, upos, arity, phrase_len, mod_target, dep_length` |
| `edges.csv` | 92,794 | One row per non-adjacent dependency edge with `lang, sent_id, head_upos, dep_upos, deprel, dep_length, n_interveners, mean_intervener_arity, mean_intervener_phrlen, max_intervener_arity` |
| `table_upos_pct.csv` | 10 × 17 | UPOS distribution of interveners (% of all interveners), one row per language |
| `table_arity_phrlen.csv` | 10 × 7 | Per-language summary statistics for arity and phrase length |
| `table_modtarget.csv` | 10 × 3 | Per-language modification-target distribution |
| `statistical_tests.txt` | – | Full output of all four hypothesis tests (chi-square, Spearman, two empirical probability tests) |

## How to regenerate

From the repository root:

```bash
python src/intervener_analysis.py    # creates the CSVs above
python src/generate_figures.py       # creates the statistical_tests.txt and figures/
```

Or simply:

```bash
bash run_pipeline.sh
```
