#!/usr/bin/env python3
"""Template 04: Annotated Heatmap (Correlation Matrix / Attention Weights / Confusion Matrix).

Best for: Cross-feature correlation analysis, attention weight interpretability,
domain-transfer matrices, or multi-class confusion matrices.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from pub_style import apply_pub_style, save_pub_figure


def plot_annotated_heatmap(
    matrix: np.ndarray,
    row_labels: list[str],
    col_labels: list[str],
    title: str = "Cross-Module Attention & Feature Correlation Matrix",
    cbar_label: str = "Correlation Coefficient",
    diverging: bool = True,
    fmt: str = ".2f",
    palette_name: str = "morandi_soft",
    out_prefix: str = "annotated_heatmap",
):
    pal = apply_pub_style(palette_name, base_font_size=10)
    if diverging:
        cmap = LinearSegmentedColormap.from_list("pub_div", [pal["primary"], "#F8FAFC", pal["accent"]])
        vmax = max(abs(matrix.min()), abs(matrix.max()))
        vmin = -vmax
    else:
        cmap = LinearSegmentedColormap.from_list("pub_seq", ["#F8FAFC", "#A7C4DC", pal["primary"]])
        vmin, vmax = float(matrix.min()), float(matrix.max())

    h = max(4.2, 0.55 * len(row_labels) + 1.4)
    w = max(5.2, 0.62 * len(col_labels) + 1.8)
    fig, ax = plt.subplots(figsize=(w, h))

    im = ax.imshow(matrix, cmap=cmap, vmin=vmin, vmax=vmax, aspect="auto")
    ax.grid(False)
    for sp in ax.spines.values():
        sp.set_visible(True)
        sp.set_edgecolor("#CBD5E1")
        sp.set_linewidth(0.8)

    # Crisp thin white cell borders for clean matrix separation
    ax.set_xticks(np.arange(len(col_labels) + 1) - 0.5, minor=True)
    ax.set_yticks(np.arange(len(row_labels) + 1) - 0.5, minor=True)
    ax.grid(which="minor", color="#FFFFFF", linestyle="-", linewidth=1.2)
    ax.tick_params(which="minor", bottom=False, left=False)

    ax.set_xticks(np.arange(len(col_labels)))
    ax.set_yticks(np.arange(len(row_labels)))
    ax.set_xticklabels(col_labels, rotation=32, ha="right", fontsize=9.2)
    ax.set_yticklabels(row_labels, fontsize=9.2)

    # Auto-contrast cell labels
    mid = (vmin + vmax) / 2.0
    span = max(vmax - vmin, 1e-8)
    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            val = matrix[i, j]
            norm_dist = abs(val - mid) / (span / 2.0) if diverging else (val - vmin) / span
            txt_color = "#FFFFFF" if norm_dist > 0.62 else "#1E293B"
            ax.text(j, i, format(val, fmt), ha="center", va="center", fontsize=8.5,
                    color=txt_color, fontweight="bold" if norm_dist > 0.55 else "normal")

    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label(cbar_label, fontsize=9.2)
    cbar.outline.set_linewidth(0.6)
    ax.set_title(title, pad=12)
    save_pub_figure(fig, out_prefix)


if __name__ == "__main__":
    labels = ["Price Vol.", "Lead Time", "Sentiment", "Inventory", "Macro CPI", "Risk Score"]
    rng = np.random.default_rng(5)
    m = rng.uniform(-0.85, 0.85, size=(6, 6))
    m = (m + m.T) / 2
    np.fill_diagonal(m, 1.0)
    plot_annotated_heatmap(m, labels, labels, out_prefix="/tmp/demo_heatmap")
