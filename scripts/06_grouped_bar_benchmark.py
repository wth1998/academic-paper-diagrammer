#!/usr/bin/env python3
"""Template 06: Multi-Dataset / Multi-Metric Grouped Bar Chart with Error Bars & Gain Tags.

Best for: Clean main benchmark table visualization comparing Ours against 3-5 baselines
across multiple domains/datasets with clear statistical variance and relative gain callouts.
"""

import numpy as np
import matplotlib.pyplot as plt
from pub_style import apply_pub_style, save_pub_figure


def plot_grouped_benchmark(
    datasets: list[str],
    model_scores: dict[str, tuple[list[float], list[float]]],  # model -> (means, stds)
    ours_key: str,
    ylabel: str = "AUC-ROC (%)",
    title: str = "Cross-Domain Benchmark Comparison Across Datasets",
    palette_name: str = "morandi_soft",
    out_prefix: str = "grouped_benchmark",
):
    pal = apply_pub_style(palette_name, base_font_size=10)
    models = list(model_scores.keys())
    n_ds = len(datasets)
    n_m = len(models)
    x = np.arange(n_ds)
    width = min(0.76 / n_m, 0.18)

    fig, ax = plt.subplots(figsize=(8.4, 4.1))
    b_colors = [pal["neutral"], pal["warm"], pal["secondary"], pal["purple"], pal["accent"]]

    color_map = {}
    c_idx = 0
    for m in models:
        if m == ours_key:
            color_map[m] = pal["primary"]
        else:
            color_map[m] = b_colors[c_idx % len(b_colors)]
            c_idx += 1

    for i, m in enumerate(models):
        means, stds = model_scores[m]
        offset = (i - (n_m - 1) / 2) * width
        is_ours = (m == ours_key)
        bars = ax.bar(
            x + offset, means, width * 0.90, yerr=stds,
            color=color_map[m], alpha=0.95 if is_ours else 0.72,
            edgecolor="#1E293B" if is_ours else "none", linewidth=0.8 if is_ours else 0.0,
            capsize=2.5, error_kw={"elinewidth": 0.9, "ecolor": "#475569"},
            label=f"{m} (Ours)" if is_ours else m, zorder=4 if is_ours else 3,
        )
        if is_ours:
            for b, v, s in zip(bars, means, stds):
                ax.text(b.get_x() + b.get_width() / 2, v + s + 0.6, f"{v:.1f}",
                        ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=pal["primary"])

    all_vals = [v for m in models for v in model_scores[m][0]]
    ax.set_ylim(max(0, min(all_vals) - 8), max(all_vals) + 6)
    ax.set_xticks(x)
    ax.set_xticklabels(datasets, fontsize=9.8)
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.grid(axis="x", visible=False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=min(n_m, 5), frameon=True)
    save_pub_figure(fig, out_prefix)


if __name__ == "__main__":
    plot_grouped_benchmark(
        datasets=["FinRisk-US", "SupplyChain-EU", "EduTrack-K12", "SportPerf-Pro"],
        model_scores={
            "LightGBM": ([81.2, 79.5, 83.4, 77.8], [0.7, 0.8, 0.5, 0.9]),
            "GRU-Attn": ([83.8, 82.1, 84.9, 80.5], [0.6, 0.7, 0.6, 0.8]),
            "GraphFormer": ([86.4, 85.0, 87.1, 83.2], [0.5, 0.6, 0.5, 0.7]),
            "CrossNet": ([90.8, 89.4, 91.2, 87.9], [0.4, 0.4, 0.3, 0.5]),
        },
        ours_key="CrossNet",
        out_prefix="/tmp/demo_grouped_bar",
    )
