"""Figures 2 and 3: the translate-first pilot (translate-then-draft/results/summary.csv) and agreement of the
automatic checks with the clinician panel (values of Table 4).

  python roman-urdu-soap-paper/make_extra_figures.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = HERE / "figures"
BLUE, YELLOW, RED, GREEN = "#1f5fbf", "#e3a800", "#d62728", "#5fa65a"
plt.rcParams.update({"font.size": 8.5, "axes.spines.top": False, "axes.spines.right": False})


def translate_pilot():
    d = pd.read_csv(ROOT / "translate-then-draft" / "results" / "summary.csv")
    conds = [("en-direct", "English, direct", BLUE), ("ru-direct", "Roman Urdu, direct", YELLOW),
             ("ru-translate", "Roman Urdu, translate first", RED)]
    models = ["llama3.1:8b", "qwen2.5:3b"]
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.8), dpi=200, sharey=True)
    w = 0.26
    for ax, (col, title) in zip(axes, (("facts_missing", "listed facts missing (of 42)"),
                                        ("critical_missing", "critical facts missing"))):
        for k, (c, lab, colour) in enumerate(conds):
            vals = [int(d[(d.model == m) & (d.condition == c)][col].iloc[0]) for m in models]
            xs = np.arange(len(models)) + (k - 1) * w
            ax.bar(xs, vals, w, color=colour, label=lab)
            for x, v in zip(xs, vals):
                ax.text(x, v + 0.2, str(v), ha="center", fontsize=7.5)
        ax.set_xticks(range(len(models)), models); ax.set_title(title, fontsize=8.5); ax.grid(axis="y", alpha=0.3)
    axes[0].set_ylabel("facts, 4 consultations")
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, ncol=3, fontsize=7.5, frameon=False, loc="upper center")
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    fig.savefig(OUT / "fig_translate_pilot.png"); fig.savefig(OUT / "fig_translate_pilot.pdf")


def review_agreement():
    rows = [("Side wrong or missing", 1.00, 0.90, 0.88), ("Body region wrong or missing", 0.84, 0.84, 0.75),
            ("Critical fact missing", 0.32, 0.62, 0.12), ("Gate vs. any error", 0.97, 0.90, 0.68)]
    fig, ax = plt.subplots(figsize=(7.2, 2.7), dpi=200)
    y = np.arange(len(rows)); h = 0.25
    for k, (idx, lab, c) in enumerate(((1, "precision", BLUE), (2, "recall", GREEN), (3, "Cohen's kappa", YELLOW))):
        vals = [r[idx] for r in rows]
        ax.barh(y + (k - 1) * h, vals, h, color=c, label=lab)
        for yy, v in zip(y + (k - 1) * h, vals):
            ax.text(v + 0.01, yy, f"{v:.2f}", va="center", fontsize=7)
    ax.set_yticks(y, [r[0] for r in rows]); ax.invert_yaxis(); ax.set_xlim(0, 1.1)
    ax.set_xlabel("agreement with the clinician panel (50 blinded notes)")
    ax.legend(fontsize=7.5, frameon=False, ncol=3, loc="lower center", bbox_to_anchor=(0.5, 1.0))
    ax.grid(axis="x", alpha=0.3)
    fig.tight_layout(); fig.savefig(OUT / "fig_review.png"); fig.savefig(OUT / "fig_review.pdf")


if __name__ == "__main__":
    translate_pilot(); review_agreement(); print("wrote figures")
