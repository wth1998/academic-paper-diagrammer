#!/usr/bin/env python3
"""Template 08: Raincloud Distribution Plot (Half-Violin KDE + Boxplot + Raw Jitter Points).

Best for: Statistical outcome comparison across groups/models/regimes (e.g., education outcomes,
sports performance metrics, financial return distributions, error distributions across seeds).
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import gaussian_kde
from pub_style import apply_pub_style, save_pub_figure


def plot_raincloud(
    groups: dict[str, np.ndarray],
    ours_key: str = None,
    ylabel: str = "Prediction Error (RMSE)",
    title: str = "Error Distribution Across Evaluation Folds",
    palette_name: str = "morandi_soft",
    out_prefix: str = "raincloud_dist",
):
    pal = apply_pub_style(palette_name, base_font_size=10)
    names = list(groups.keys())
    fig, ax = plt.subplots(figsize=(7.6, 4.3))
    rng = np.random.default_rng(42)

    b_colors = [pal["neutral"], pal["warm"], pal["secondary"], pal["purple"], pal["accent"]]
    c_idx = 0

    for i, name in enumerate(names):
        vals = np.asarray(groups[name], dtype=float)
        if name == ours_key:
            c = pal["primary"]
        else:
            c = b_colors[c_idx % len(b_colors)]
            c_idx += 1

        # 1. Half-violin KDE on the right side of x = i
        kde = gaussian_kde(vals)
        y_grid = np.linspace(vals.min() - 0.1 * vals.std(), vals.max() + 0.1 * vals.std(), 200)
        dens = kde(y_grid)
        dens = dens / dens.max() * 0.34
        ax.fill_betweenx(y_grid, i + 0.06, i + 0.06 + dens, color=c, alpha=0.28, linewidth=0, zorder=2)
        ax.plot(i + 0.06 + dens, y_grid, color=c, linewidth=1.3, zorder=3)

        # 2. Slim boxplot in center
        q1, med, q3 = np.percentile(vals, [25, 50, 75])
        iqr = q3 - q1
        w_lo = vals[vals >= q1 - 1.5 * iqr].min()
        w_hi = vals[vals <= q3 + 1.5 * iqr].max()
        ax.plot([i, i], [w_lo, w_hi], color="#475569", linewidth=1.0, zorder=3)
        ax.add_patch(plt.Rectangle((i - 0.045, q1), 0.09, q3 - q1,
                                   facecolor=c, alpha=0.65, edgecolor="#1E293B", linewidth=0.8, zorder=4))
        ax.plot([i - 0.045, i + 0.045], [med, med], color="#FFFFFF", linewidth=1.8, zorder=5)

        # 3. Raw jittered observations on left side of x = i
        jitter = rng.uniform(-0.26, -0.09, size=len(vals))
        ax.scatter(i + jitter, vals, color=c, s=16, alpha=0.55, edgecolors="none", zorder=2)

    ax.set_xticks(range(len(names)))
    ax.set_xticklabels(names, fontsize=9.8)
    ax.set_xlim(-0.45, len(names) - 0.45)
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.grid(axis="x", visible=False)
    save_pub_figure(fig, out_prefix)


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    demo = {
        "ARIMA": rng.normal(14.2, 2.3, 60),
        "XGBoost": rng.normal(11.8, 1.9, 60),
        "PatchTST": rng.normal(10.1, 1.5, 60),
        "Ours": rng.normal(8.2, 1.1, 60),
    }
    plot_raincloud(demo, ours_key="Ours", out_prefix="/tmp/demo_raincloud")
