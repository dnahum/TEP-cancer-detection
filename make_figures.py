# Report figures 1, 3, 4, 5 and 6.
# The numbers are copied from the printed outputs of the notebook.
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

INK, MUTED, GRID = "#222222", "#666666", "#dddddd"
BLUE, ORANGE, GREEN = "#2a6fdb", "#d97a1e", "#1d9e8a"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15})


def tidy(ax, axis="y"):
    for side in ["top", "right"]:
        ax.spines[side].set_visible(False)
    ax.grid(axis=axis, color=GRID, lw=0.8)
    ax.set_axisbelow(True)


def fig1_reproduction(path):
    # LOOCV AUC on the training cohort (notebook: reproduction summary table)
    names = ["Pan-cancer", "Breast", "Colorectal", "Glioblastoma", "Hepatobiliary", "Lung", "Pancreas"]
    auc = [0.964, 0.986, 0.984, 0.959, 0.934, 0.969, 0.985]
    fig, ax = plt.subplots(figsize=(9, 5.4), dpi=200)
    y = np.arange(len(names))[::-1]
    ax.barh(y, auc, 0.6, color=BLUE)
    for yy, v in zip(y, auc):
        ax.text(v + 0.005, yy, f"{v:.3f}", va="center", color=INK, fontsize=13)
    ax.set_yticks(y)
    ax.set_yticklabels([n + " vs healthy" for n in names])
    ax.set_xlim(0.5, 1.05)
    ax.set_xlabel("LOOCV AUC (0.5 = chance)")
    tidy(ax, "x")
    fig.tight_layout(); fig.savefig(path); plt.close(fig)


def fig3_panel(path):
    # 5x5 repeated CV (notebook: gene panel experiment)
    k = [3472, 1000, 500, 200, 100, 50, 20, 10, 5]
    auc = [0.981, 0.975, 0.969, 0.968, 0.950, 0.934, 0.924, 0.904, 0.893]
    bal = [0.906, 0.892, 0.887, 0.901, 0.889, 0.867, 0.857, 0.853, 0.853]
    fig, ax = plt.subplots(figsize=(8, 5.2), dpi=200)
    ax.plot(k, auc, "o-", color=BLUE, lw=2, ms=8, label="AUC")
    ax.plot(k, bal, "s-", color=ORANGE, lw=2, ms=8, label="Balanced accuracy")
    ax.set_xscale("log"); ax.invert_xaxis()
    ax.set_xticks(k); ax.set_xticklabels([str(v) for v in k])
    ax.minorticks_off()
    ax.set_ylim(0.8, 1.0)
    ax.annotate("20 genes: AUC 0.924", xy=(20, 0.924), xytext=(60, 0.955), fontsize=13, color=INK,
                arrowprops=dict(arrowstyle="-", color=MUTED))
    ax.set_xlabel("Number of genes in panel (log scale)")
    ax.set_ylabel("Score (5×5 repeated CV)")
    ax.legend(frameon=False, loc="lower left")
    tidy(ax)
    fig.tight_layout(); fig.savefig(path); plt.close(fig)


def grouped_bars(path, groups, series, ylabel, xlabel=None):
    fig, ax = plt.subplots(figsize=(9, 5.4), dpi=200)
    x = np.arange(len(groups)); n = len(series); w = 0.8 / n
    for i, (name, vals, col) in enumerate(series):
        xs = x + (i - (n - 1) / 2) * w
        ax.bar(xs, vals, w * 0.95, color=col, label=name)
        for xx, v in zip(xs, vals):
            ax.text(xx, v + 0.012, f"{v:.3f}", ha="center", color=INK, fontsize=11)
    ax.axhline(0.5, color=MUTED, ls="--", lw=1.2)
    right = x[-1] + 0.75
    ax.set_xlim(-0.55, right)
    ax.text(right - 0.02, 0.505, "chance", color=MUTED, ha="right", va="bottom", fontsize=12)
    ax.set_xticks(x); ax.set_xticklabels(groups)
    ax.set_ylim(0.3, 1.05); ax.set_ylabel(ylabel)
    if xlabel:
        ax.set_xlabel(xlabel)
    ax.legend(frameon=False, loc="upper center", ncol=n, fontsize=12, bbox_to_anchor=(0.5, 1.08))
    tidy(ax)
    fig.tight_layout(); fig.savefig(path); plt.close(fig)


def fig4_cohorts(path):
    # notebook: GSE207586 cell, GSE89843/GSE183635 cell and simple score cell
    groups = ["GSE207586\n(NSCLC)", "GSE89843\n(NSCLC)", "GSE183635\n(pan-cancer)"]
    series = [("Trained SVM from GSE68086", [0.516, 0.517, 0.542], ORANGE),
              ("Simple 20-gene score", [0.417, 0.536, 0.566], GREEN),
              ("Retrained inside the cohort", [0.899, 0.869, 0.764], BLUE)]
    grouped_bars(path, groups, series, "AUC (cancer vs control)")


def fig5_platform(path):
    # notebook: GSE207586 classification cell
    names = ["Train GSE68086, test GSE207586", "Retrain within GSE207586",
             "GPL16791 platform only", "GPL20301 platform only", "Platform label alone"]
    auc = [0.516, 0.899, 0.935, 0.517, 0.782]
    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=200)
    y = np.arange(len(names))[::-1]
    ax.barh(y, auc, 0.6, color=BLUE)
    for yy, v in zip(y, auc):
        ax.text(v + 0.008, yy, f"{v:.3f}", va="center", color=INK, fontsize=13)
    ax.axvline(0.5, color=MUTED, ls="--", lw=1.2)
    ax.set_yticks(y); ax.set_yticklabels(names)
    ax.set_xlim(0.3, 1.05); ax.set_xlabel("AUC (NSCLC vs control)")
    tidy(ax, "x")
    fig.tight_layout(); fig.savefig(path); plt.close(fig)


def fig6_loco(path, original, new):
    # notebook: shared-sample check cell (leave-one-cohort-out without shared samples)
    groups = ["GSE68086\n(pan-cancer)", "GSE207586\n(NSCLC)", "GSE89843\n(NSCLC)", "GSE183635\n(pan-cancer)"]
    series = [("Original 20-gene panel", original, ORANGE),
              ("New 20 genes chosen on 3 cohorts", new, BLUE)]
    grouped_bars(path, groups, series, "AUC on held-out cohort", "Held-out cohort (trained on the other three)")


if __name__ == "__main__":
    fig1_reproduction("Fig_repro.png")
    fig3_panel("Fig_panel.png")
    fig4_cohorts("Fig_cohorts.png")
    fig5_platform("Fig_platform.png")
    fig6_loco("Fig_loco.png", original=[0.466, 0.758, 0.730, 0.591], new=[0.825, 0.827, 0.886, 0.822])
