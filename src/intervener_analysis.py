"""
Empirical Distribution of Intervener Complexity in Natural Language Dependencies
================================================================================
CGS410: Language in the Mind and Machines
Authors  : Rohit Kumar (220912), Diwakar Prajapati (220382)
Reference: Yadav, H., Mittal, S., & Husain, S. (2022). A Reappraisal of
           Dependency Length Minimization as a Linguistic Universal.
           Open Mind, 6, 147-168. https://doi.org/10.1162/opmi_a_00060
GitHub   : https://github.com/yadavhimanshu059/Intervener-type-minimization

This script implements the core methodology described in the project proposal.
For every non-root dependency edge (head, dependent) in a sentence, we identify
all INTERVENING NODES (words that lie linearly between head and dependent) and
quantify them by:
    (a) Universal Part-of-Speech (UPOS)
    (b) Arity (out-degree, i.e. number of own dependents)
    (c) Phrase length (projection size of the intervener)
    (d) Modification target (does it modify the head, the dependent, or
        something external?)

USAGE
-----
    1.  Place 10 ``.conllu`` files (one per language) in ``data/UD/``.
        File names are the language label, e.g. ``English.conllu``,
        ``Hindi.conllu`` etc.  We use the Parallel UD (PUD) test set
        which contains 1,000 parallel sentences per language.

    2.  Run::

            python src/intervener_analysis.py

    3.  Outputs (written to ``results/``):
            interveners.csv   --  one row per (edge, intervener) pair
            edges.csv         --  one row per non-adjacent edge
            table_*.csv       --  pre-aggregated summary tables
"""
from __future__ import annotations

import argparse
import os
import sys
from collections import Counter
from pathlib import Path

import networkx as nx
import numpy as np
import pandas as pd
from conllu import parse_incr

# ---------------------------------------------------------------------------
# 1. TREE CONSTRUCTION
# ---------------------------------------------------------------------------

def build_tree(sentence) -> nx.DiGraph:
    """
    Build a directed graph T = (V, E) representing a dependency tree.

    Adapted from yadavhimanshu059/Intervener-type-minimization
    (Practice-measures/Compute-measures.py).  Punctuation tokens and
    multi-word/empty tokens are excluded, in line with the reference
    implementation.  An abstract ROOT node (id = 0) is added.
    """
    tree = nx.DiGraph()
    for tok in sentence:
        if not isinstance(tok["id"], int):       # skip mwt and empty nodes
            continue
        if tok["deprel"] == "punct":
            continue
        tree.add_node(
            tok["id"],
            form=tok["form"],
            lemma=tok["lemma"] or "_",
            upos=tok["upos"] or "X",
            head=tok["head"],
            deprel=tok["deprel"],
        )
    tree.add_node(0, upos="ROOT", deprel="root", head=-1, form="ROOT")
    for n in list(tree.nodes):
        if n == 0:
            continue
        h = tree.nodes[n]["head"]
        if tree.has_node(h):
            tree.add_edge(h, n, drel=tree.nodes[n]["deprel"])
    return tree


# ---------------------------------------------------------------------------
# 2. INTERVENER IDENTIFICATION
# ---------------------------------------------------------------------------

def get_interveners(tree: nx.DiGraph, edge: tuple[int, int]) -> list[int]:
    """Return list of node ids that lie linearly between head and dependent."""
    h, d = edge
    lo, hi = (d, h) if d < h else (h, d)
    return [n for n in tree.nodes
            if isinstance(n, int) and lo < n < hi and n != 0]


# ---------------------------------------------------------------------------
# 3. NODE-LEVEL FEATURES
# ---------------------------------------------------------------------------

def arity(tree: nx.DiGraph, node: int) -> int:
    """Out-degree of a node (number of direct dependents)."""
    return tree.out_degree(node) if tree.has_node(node) else 0


def phrase_length(tree: nx.DiGraph, node: int) -> int:
    """Size of the projection rooted at *node* (node + all descendants)."""
    if not tree.has_node(node):
        return 0
    return 1 + len(nx.descendants(tree, node))


def modification_target(tree: nx.DiGraph,
                        intervener: int,
                        head: int,
                        dep: int) -> str:
    """
    Returns 'modifies_head' if the intervener attaches directly to *head*,
    'modifies_dependent' if it attaches to *dep*, otherwise 'external'.
    """
    ih = tree.nodes[intervener]["head"]
    if ih == head:
        return "modifies_head"
    if ih == dep:
        return "modifies_dependent"
    return "external"


# ---------------------------------------------------------------------------
# 4. PER-FILE ANALYSIS
# ---------------------------------------------------------------------------

def analyze_file(lang: str, path: Path,
                 max_sent: int | None = None,
                 min_n: int = 2,
                 max_n: int = 40) -> tuple[list[dict], list[dict]]:
    """
    Process a single ``.conllu`` file.  Returns (intervener_rows, edge_rows).

    Parameters
    ----------
    lang     : language label used in output rows
    path     : path to the .conllu file
    max_sent : optional hard cap on number of sentences (for debugging)
    min_n,
    max_n    : sentence length filter (in content tokens)
    """
    intervener_rows: list[dict] = []
    edge_rows: list[dict] = []

    with open(path, "r", encoding="utf-8") as fh:
        sent_id = 0
        for sentence in parse_incr(fh):
            sent_id += 1
            if max_sent and sent_id > max_sent:
                break

            tree = build_tree(sentence)
            n_tokens = len([n for n in tree.nodes if n != 0])
            if not (min_n <= n_tokens <= max_n):
                continue

            for edge in list(tree.edges):
                h, d = edge
                if h == 0:                          # skip root attachment
                    continue
                dep_len = abs(h - d) - 1            # # words between
                if dep_len == 0:                    # adjacent => no interveners
                    continue

                interveners = get_interveners(tree, edge)
                ar = [arity(tree, i) for i in interveners]
                pl = [phrase_length(tree, i) for i in interveners]

                edge_rows.append(dict(
                    lang=lang, sent_id=sent_id,
                    head_upos=tree.nodes[h]["upos"],
                    dep_upos=tree.nodes[d]["upos"],
                    deprel=tree.nodes[d]["deprel"],
                    dep_length=dep_len,
                    n_interveners=len(interveners),
                    mean_intervener_arity=float(np.mean(ar)) if ar else 0.0,
                    mean_intervener_phrlen=float(np.mean(pl)) if pl else 0.0,
                    max_intervener_arity=max(ar) if ar else 0,
                ))

                for iv in interveners:
                    intervener_rows.append(dict(
                        lang=lang, sent_id=sent_id,
                        head=h, dep=d, intervener=iv,
                        upos=tree.nodes[iv]["upos"],
                        arity=arity(tree, iv),
                        phrase_len=phrase_length(tree, iv),
                        mod_target=modification_target(tree, iv, h, d),
                        dep_length=dep_len,
                    ))

    return intervener_rows, edge_rows


# ---------------------------------------------------------------------------
# 5. AGGREGATION HELPERS
# ---------------------------------------------------------------------------

def upos_share_table(df_iv: pd.DataFrame) -> pd.DataFrame:
    """% of interveners falling into each UPOS, by language."""
    counts = df_iv.groupby(["lang", "upos"]).size().unstack(fill_value=0)
    return (counts.div(counts.sum(axis=1), axis=0) * 100).round(2)


def arity_summary(df_iv: pd.DataFrame) -> pd.DataFrame:
    return df_iv.groupby("lang").agg(
        mean_arity=("arity", "mean"),
        median_arity=("arity", "median"),
        pct_arity_zero=("arity", lambda s: 100 * (s == 0).mean()),
        pct_arity_leq1=("arity", lambda s: 100 * (s <= 1).mean()),
        mean_phrase_len=("phrase_len", "mean"),
        median_phrase_len=("phrase_len", "median"),
        pct_phrlen_one=("phrase_len", lambda s: 100 * (s == 1).mean()),
    ).round(3)


def modtarget_table(df_iv: pd.DataFrame) -> pd.DataFrame:
    counts = (df_iv.groupby(["lang", "mod_target"]).size()
                    .unstack(fill_value=0))
    return (counts.div(counts.sum(axis=1), axis=0) * 100).round(2)


# ---------------------------------------------------------------------------
# 6. DRIVER
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", default="data/UD",
                        help="Directory containing language .conllu files")
    parser.add_argument("--out-dir", default="results",
                        help="Output directory for CSV results")
    args = parser.parse_args()

    data_dir = Path(args.data_dir)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    files = sorted([f for f in data_dir.iterdir() if f.suffix == ".conllu"])
    if not files:
        sys.exit(f"No .conllu files found in {data_dir.resolve()}")

    print(f"Found {len(files)} language files in {data_dir.resolve()}\n")

    all_iv: list[dict] = []
    all_eg: list[dict] = []

    for f in files:
        lang = f.stem
        print(f"[Processing] {lang:<10} ... ", end="", flush=True)
        iv, eg = analyze_file(lang, f)
        print(f"{len(eg):>6} non-adjacent edges, {len(iv):>7} interveners")
        all_iv.extend(iv)
        all_eg.extend(eg)

    df_iv = pd.DataFrame(all_iv)
    df_eg = pd.DataFrame(all_eg)

    df_iv.to_csv(out_dir / "interveners.csv", index=False)
    df_eg.to_csv(out_dir / "edges.csv", index=False)
    print(f"\n✓ Saved {len(df_iv):,} intervener rows and "
          f"{len(df_eg):,} edge rows to {out_dir.resolve()}/")

    # ---------- aggregated tables ----------
    upos_share_table(df_iv).to_csv(out_dir / "table_upos_pct.csv")
    arity_summary(df_iv).to_csv(out_dir / "table_arity_phrlen.csv")
    modtarget_table(df_iv).to_csv(out_dir / "table_modtarget.csv")

    print("\n" + "=" * 70)
    print("UPOS DISTRIBUTION (% of interveners) — TOP CATEGORIES")
    print("=" * 70)
    print(upos_share_table(df_iv).iloc[:, :8].to_string())

    print("\n" + "=" * 70)
    print("ARITY & PHRASE-LENGTH SUMMARY")
    print("=" * 70)
    print(arity_summary(df_iv).to_string())

    print("\n" + "=" * 70)
    print("MODIFICATION TARGET (% of interveners)")
    print("=" * 70)
    print(modtarget_table(df_iv).to_string())

    print("\n✓ All summary tables written.")


if __name__ == "__main__":
    main()
