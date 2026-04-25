"""
Generate publication-quality figures and run statistical inference for the
Intervener-Complexity analysis.

Reads:
    results/interveners.csv
    results/edges.csv
Writes:
    figures/fig1_upos_heatmap.png
    figures/fig2_arity.png
    figures/fig3_phrase_length.png
    figures/fig4_deplength_relationship.png
    figures/fig5_modtarget.png
    results/statistical_tests.txt
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats

# ---------------------------------------------------------------------------
# Plot styling
# ---------------------------------------------------------------------------
plt.rcParams.update({
    "font.size":        11,
    "axes.titlesize":   12,
    "axes.labelsize":   11,
    "xtick.labelsize":  10,
    "ytick.labelsize":  10,
    "legend.fontsize":  9,
    "figure.dpi":       120,
    "savefig.dpi":      200,
    "savefig.bbox":     "tight",
    "font.family":      "DejaVu Sans",
})

LANG_ORDER = ["English", "French", "German", "Spanish", "Russian",
              "Arabic", "Hindi", "Turkish", "Chinese", "Japanese"]

UPOS_ORDER = ["NOUN", "ADP", "DET", "ADJ", "VERB", "ADV", "PRON",
              "PROPN", "AUX", "CCONJ", "NUM", "PART", "SCONJ"]

FAMILY = {
    "English": "Germanic", "German": "Germanic",
    "French":  "Romance",  "Spanish": "Romance",
    "Russian": "Slavic",   "Hindi":   "Indo-Aryan",
    "Arabic":  "Semitic",  "Turkish": "Turkic",
    "Chinese": "Sino-Tibetan", "Japanese": "Japonic",
}

FAM_ORDER = ["Germanic", "Romance", "Slavic", "Indo-Aryan",
             "Semitic", "Turkic", "Sino-Tibetan", "Japonic"]


# ---------------------------------------------------------------------------
def figure1_upos_heatmap(df_iv, out_dir):
    counts = df_iv.groupby(["lang", "upos"]).size().unstack(fill_value=0)
    pivot = counts.div(counts.sum(axis=1), axis=0) * 100
    pivot = pivot.reindex(index=LANG_ORDER, columns=UPOS_ORDER).fillna(0)

    fig, ax = plt.subplots(figsize=(11, 5))
    sns.heatmap(pivot, annot=True, fmt=".1f", cmap="YlOrRd",
                cbar_kws={"label": "% of interveners"},
                linewidths=0.5, linecolor="white", ax=ax,
                vmin=0, vmax=40)
    ax.set_title("Figure 1. UPOS distribution of intervening nodes "
                 "across 10 typologically diverse languages",
                 pad=12, fontweight="bold")
    ax.set_xlabel("Universal Part-of-Speech (UPOS) of the intervening node")
    ax.set_ylabel("Language")
    plt.savefig(out_dir / "fig1_upos_heatmap.png")
    plt.close()


def figure2_arity(df_iv, out_dir):
    summ = df_iv.groupby("lang").agg(
        mean_arity=("arity", "mean"),
        sem_arity=("arity", lambda x: x.std() / np.sqrt(len(x))),
        pct_zero=("arity", lambda s: 100 * (s == 0).mean()),
        pct_leq1=("arity", lambda s: 100 * (s <= 1).mean()),
    ).reindex(LANG_ORDER)

    fam_colors = dict(zip(FAM_ORDER, sns.color_palette("Set2", len(FAM_ORDER))))
    colors = [fam_colors[FAMILY[l]] for l in LANG_ORDER]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5))

    ax1.bar(LANG_ORDER, summ["mean_arity"],
            yerr=summ["sem_arity"], color=colors,
            edgecolor="black", linewidth=0.6)
    ax1.axhline(1.0, color="red", linestyle="--", lw=1,
                label="arity = 1 (low-arity threshold)")
    ax1.set_ylabel("Mean arity of interveners")
    ax1.set_title("(a) Mean arity across languages", fontweight="bold")
    ax1.set_xticks(range(len(LANG_ORDER)))
    ax1.set_xticklabels(LANG_ORDER, rotation=30, ha="right")
    ax1.legend(loc="upper left")
    ax1.set_ylim(0, 1.0)

    ax2.bar(LANG_ORDER, summ["pct_leq1"], color=colors,
            edgecolor="black", linewidth=0.6, alpha=0.85)
    ax2.bar(LANG_ORDER, summ["pct_zero"], color=colors,
            edgecolor="black", linewidth=0.6, hatch="///")
    for i, l in enumerate(LANG_ORDER):
        ax2.text(i, summ["pct_leq1"][l] + 0.5,
                 f"{summ['pct_leq1'][l]:.0f}", ha="center", fontsize=9)
    ax2.set_ylabel("% of interveners")
    ax2.set_title("(b) % interveners with arity = 0 (hatched) "
                  "and arity ≤ 1 (solid)", fontweight="bold")
    ax2.set_xticks(range(len(LANG_ORDER)))
    ax2.set_xticklabels(LANG_ORDER, rotation=30, ha="right")
    ax2.set_ylim(0, 100)

    plt.suptitle("Figure 2. Arity distribution of intervening nodes",
                 fontweight="bold", y=1.02)
    plt.savefig(out_dir / "fig2_arity.png")
    plt.close()


def figure3_phrase_length(df_iv, out_dir):
    fam_colors = dict(zip(FAM_ORDER, sns.color_palette("Set2", len(FAM_ORDER))))
    palette = [fam_colors[FAMILY[l]] for l in LANG_ORDER]

    df_capped = df_iv.copy()
    df_capped["phrase_len_capped"] = df_capped["phrase_len"].clip(upper=8)

    means = df_iv.groupby("lang")["phrase_len"].mean().reindex(LANG_ORDER)

    fig, ax = plt.subplots(figsize=(11, 4.5))
    sns.violinplot(data=df_capped, x="lang", y="phrase_len_capped",
                   order=LANG_ORDER, hue="lang", palette=palette,
                   inner="quartile", cut=0, ax=ax, legend=False)
    for i, l in enumerate(LANG_ORDER):
        ax.text(i, 7.4, f"μ={means[l]:.2f}",
                ha="center", fontsize=9,
                bbox=dict(facecolor="white", edgecolor="grey", boxstyle="round,pad=0.2"))
    ax.set_ylabel("Phrase length of intervener (# words, capped at 8)")
    ax.set_xlabel("Language")
    ax.set_title("Figure 3. Distribution of intervener phrase length "
                 "across languages", fontweight="bold")
    ax.set_xticks(range(len(LANG_ORDER)))
    ax.set_xticklabels(LANG_ORDER, rotation=30, ha="right")
    ax.axhline(1, color="red", linestyle="--", lw=1, alpha=0.6,
               label="length = 1 (single word)")
    ax.legend(loc="upper right")
    plt.savefig(out_dir / "fig3_phrase_length.png")
    plt.close()


def figure4_scaling(df_eg, out_dir):
    fam_colors = dict(zip(FAM_ORDER, sns.color_palette("Set2", len(FAM_ORDER))))

    binned = (df_eg[df_eg["dep_length"] <= 10]
              .groupby(["lang", "dep_length"])
              .agg(mean_arity=("mean_intervener_arity", "mean"),
                   mean_phrlen=("mean_intervener_phrlen", "mean"))
              .reset_index())

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

    for lang in LANG_ORDER:
        sub = binned[binned["lang"] == lang]
        axes[0].plot(sub["dep_length"], sub["mean_arity"],
                     marker="o", color=fam_colors[FAMILY[lang]],
                     alpha=0.85, lw=1.4, markersize=4, label=lang)
    axes[0].set_xlabel("Dependency length (# intervening words)")
    axes[0].set_ylabel("Mean arity of interveners")
    axes[0].set_title("(a) Arity grows with dependency length",
                      fontweight="bold")
    axes[0].grid(alpha=0.3)

    for lang in LANG_ORDER:
        sub = binned[binned["lang"] == lang]
        axes[1].plot(sub["dep_length"], sub["mean_phrlen"],
                     marker="s", color=fam_colors[FAMILY[lang]],
                     alpha=0.85, lw=1.4, markersize=4, label=lang)
    axes[1].set_xlabel("Dependency length (# intervening words)")
    axes[1].set_ylabel("Mean phrase length of interveners")
    axes[1].set_title("(b) Phrase length grows with dependency length",
                      fontweight="bold")
    axes[1].grid(alpha=0.3)
    axes[1].legend(bbox_to_anchor=(1.02, 1), loc="upper left",
                   fontsize=8, frameon=False)

    plt.suptitle("Figure 4. Intervener complexity scales sub-linearly "
                 "with dependency length", fontweight="bold", y=1.02)
    plt.savefig(out_dir / "fig4_deplength_relationship.png")
    plt.close()


def figure5_modtarget(df_iv, out_dir):
    counts = df_iv.groupby(["lang", "mod_target"]).size().unstack(fill_value=0)
    tab = (counts.div(counts.sum(axis=1), axis=0) * 100).reindex(LANG_ORDER)

    fig, ax = plt.subplots(figsize=(10, 4.5))
    cols = ["modifies_head", "modifies_dependent", "external"]
    palette = ["#4C72B0", "#55A868", "#C44E52"]

    bottom = np.zeros(len(LANG_ORDER))
    for c, col in enumerate(cols):
        ax.bar(LANG_ORDER, tab[col], bottom=bottom,
               label=col.replace("_", " "),
               color=palette[c], edgecolor="white")
        for i, l in enumerate(LANG_ORDER):
            v = tab[col][l]
            if v > 5:
                ax.text(i, bottom[i] + v / 2, f"{v:.0f}%",
                        ha="center", va="center",
                        color="white", fontweight="bold", fontsize=9)
        bottom += tab[col].values

    ax.set_ylabel("% of interveners")
    ax.set_title("Figure 5. Modification target of intervening nodes",
                 fontweight="bold")
    ax.legend(loc="upper right", bbox_to_anchor=(1.18, 1))
    ax.set_xticks(range(len(LANG_ORDER)))
    ax.set_xticklabels(LANG_ORDER, rotation=30, ha="right")
    ax.set_ylim(0, 100)
    plt.savefig(out_dir / "fig5_modtarget.png")
    plt.close()


# ---------------------------------------------------------------------------
def run_statistical_tests(df_iv, df_eg, out_path: Path) -> None:
    lines: list[str] = []
    lines.append("=" * 70)
    lines.append("STATISTICAL INFERENCE — Intervener Complexity")
    lines.append("=" * 70)

    # --- H1: chi-square against uniform UPOS distribution ----
    lines.append("\n[Test 1] Chi-square: NOUN+ADP+ADV share vs uniform "
                 "baseline (3/13 = 23.08%)")
    lines.append("-" * 70)
    for lang in LANG_ORDER:
        sub = df_iv[df_iv["lang"] == lang]
        observed = sub["upos"].value_counts()
        obs = observed.reindex(["NOUN", "ADP", "ADV"]).fillna(0).sum()
        total = observed.sum()
        share = 100 * obs / total
        expected = total * (3 / 13)
        chi2 = ((obs - expected) ** 2 / expected
                + ((total - obs) - (total - expected)) ** 2
                / (total - expected))
        pval = 1 - stats.chi2.cdf(chi2, df=1)
        lines.append(f"  {lang:<10}: NOUN+ADP+ADV = {share:>5.1f}%   "
                     f"χ² = {chi2:>9.1f}   p = {pval:.2e}")

    # --- H4: Spearman dep length ↔ mean intervener arity ----
    lines.append("\n[Test 2] Spearman correlation: dep length ↔ "
                 "mean intervener arity")
    lines.append("-" * 70)
    for lang in LANG_ORDER:
        sub = df_eg[df_eg["lang"] == lang]
        rho, p = stats.spearmanr(sub["dep_length"],
                                 sub["mean_intervener_arity"])
        lines.append(f"  {lang:<10}: ρ = {rho:+.3f}   "
                     f"p = {p:.2e}   n = {len(sub):,}")

    # --- H3: P(phrase_len = 1) per language ----
    lines.append("\n[Test 3] P(phrase_len = 1) — single-word interveners")
    lines.append("-" * 70)
    for lang in LANG_ORDER:
        sub = df_iv[df_iv["lang"] == lang]
        p1 = (sub["phrase_len"] == 1).mean()
        lines.append(f"  {lang:<10}: P(phrase_len = 1) = {p1:.3f}   "
                     f"median = {sub['phrase_len'].median():.0f}")

    # --- H2: P(arity ≤ 1) per language ----
    lines.append("\n[Test 4] P(arity ≤ 1) — low-arity interveners")
    lines.append("-" * 70)
    for lang in LANG_ORDER:
        sub = df_iv[df_iv["lang"] == lang]
        p1 = (sub["arity"] <= 1).mean()
        lines.append(f"  {lang:<10}: P(arity ≤ 1) = {p1:.3f}   "
                     f"mean arity = {sub['arity'].mean():.3f}")

    out_path.write_text("\n".join(lines))
    print("\n".join(lines))
    print(f"\n✓ Statistical-test report written to {out_path.resolve()}")


# ---------------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results-dir", default="results")
    parser.add_argument("--figures-dir", default="figures")
    args = parser.parse_args()

    res_dir = Path(args.results_dir)
    fig_dir = Path(args.figures_dir)
    fig_dir.mkdir(parents=True, exist_ok=True)

    df_iv = pd.read_csv(res_dir / "interveners.csv")
    df_eg = pd.read_csv(res_dir / "edges.csv")
    print(f"Loaded {len(df_iv):,} intervener rows and "
          f"{len(df_eg):,} edge rows")

    print("\n→ Figure 1 (UPOS heatmap)")
    figure1_upos_heatmap(df_iv, fig_dir)
    print("→ Figure 2 (arity)")
    figure2_arity(df_iv, fig_dir)
    print("→ Figure 3 (phrase length)")
    figure3_phrase_length(df_iv, fig_dir)
    print("→ Figure 4 (scaling)")
    figure4_scaling(df_eg, fig_dir)
    print("→ Figure 5 (modification target)")
    figure5_modtarget(df_iv, fig_dir)

    run_statistical_tests(df_iv, df_eg,
                          res_dir / "statistical_tests.txt")
    print(f"\n✓ All figures saved to {fig_dir.resolve()}/")


if __name__ == "__main__":
    main()
