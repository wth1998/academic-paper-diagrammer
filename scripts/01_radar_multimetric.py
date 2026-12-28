#!/usr/bin/env python3
"""Template 01: Publication-grade Multi-Metric Radar Chart (Single & Faceted).

Best for: Multi-dimensional model evaluation across 5-8 metrics (e.g., Accuracy, F1, AUC,
Precision, Recall, Robustness, Efficiency) comparing Ours vs. 3-5 Baselines.
Style: Restrained low-saturation fills (alpha 0.10-0.18), bold Ours contour, thin radial guides.
"""

import numpy as np
import matplotlib.pyplot as plt
from pub_style import apply_pub_style, save_pub_figure


def plot_radar_comparison(
    metrics: list[str],
    models: dict[str, list[float]],
    ours_key: str,
    title: str = "Multi-Metric Model Performance Comparison",
    value_range: tuple[float, float] = (0.5, 1.0),
    palette_name: str = "morandi_soft",
    out_prefix: str = "radar_comparison",
):
    pal = apply_pub_style(palette_name, base_font_size=10)
    n = len(metrics)
    angles = np.linspace(0, 2 * np.pi, n, endpoint=False).tolist()
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(6.2, 5.6), subplot_kw={"polar": True})
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)

    # Radial grid hierarchy (subtle, never steals focus)
    ax.set_ylim(value_range[0], value_range[1])
    ticks = np.linspace(value_range[0], value_range[1], 5)[1:]
    ax.set_yticks(ticks)
    ax.set_yticklabels([f"{t:.2f}" for t in ticks], fontsize=8.5, color="#64748B")
    ax.yaxis.grid(True, linestyle="--", linewidth=0.65, color="#CBD5E1", alpha=0.8)
    ax.xaxis.grid(True, linestyle="-", linewidth=0.6, color="#E2E8F0", alpha=0.9)
    ax.spines["polar"].set_color("#94A3B8")
    ax.spines["polar"].set_linewidth(0.85)

    # Metric labels with breathing room
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(metrics, fontsize=10, fontweight="bold", color="#1E293B")
    ax.tick_params(axis="x", pad=12)

    # Assign semantic colors: Ours always gets primary color & boldest stroke
    other_keys = [k for k in models if k != ours_key]
    baseline_colors = [pal["neutral"], pal["secondary"], pal["warm"], pal["purple"], pal["accent"]]

    for idx, k in enumerate(other_keys):
        vals = models[k] + models[k][:1]
        c = baseline_colors[idx % len(baseline_colors)]
        ax.plot(angles, vals, color=c, linewidth=1.4, linestyle="--" if idx > 1 else "-",
                marker="o", markersize=4.0, alpha=0.85, label=k, zorder=2)
        ax.fill(angles, vals, color=c, alpha=0.06, zorder=1)

    # Plot Ours on top with thick crisp stroke & restrained translucent fill
    ours_vals = models[ours_key] + models[ours_key][:1]
    ax.plot(angles, ours_vals, color=pal["primary"], linewidth=2.5, marker="D",
            markersize=5.5, label=f"{ours_key} (Ours)", zorder=5)
    ax.fill(angles, ours_vals, color=pal["primary"], alpha=0.16, zorder=4)

    ax.set_title(title, pad=22, fontsize=11.5, fontweight="bold")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.10), ncol=3, frameon=True)
    save_pub_figure(fig, out_prefix)


if __name__ == "__main__":
    demo_metrics = ["Accuracy", "Macro-F1", "AUC-ROC", "Calibration", "Robustness", "Efficiency"]
    demo_models = {
        "XGBoost": [0.83, 0.80, 0.86, 0.79, 0.76, 0.88],
        "LSTM-Attn": [0.85, 0.82, 0.88, 0.77, 0.78, 0.80],
        "GraphTrans": [0.88, 0.86, 0.90, 0.82, 0.83, 0.75],
        "CrossFusion": [0.93, 0.92, 0.95, 0.90, 0.91, 0.86],
    }
    plot_radar_comparison(demo_metrics, demo_models, ours_key="CrossFusion", out_prefix="/tmp/demo_radar")
