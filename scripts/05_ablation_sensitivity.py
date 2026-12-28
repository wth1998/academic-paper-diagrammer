#!/usr/bin/env python3
"""Template 05: Dual-Panel Ablation Study + Hyperparameter Sensitivity Analysis.

Best for: Proving every proposed module's contribution (ablation delta bars) alongside
robustness across key hyperparameters (sensitivity curves with shaded std bands).
"""

import numpy as np
import matplotlib.pyplot as plt
from pub_style import apply_pub_style, save_pub_figure


def plot_ablation_and_sensitivity(
    variants: list[str],
    ablation_means: list[float],
    ablation_stds: list[float],
    param_name: str,
    param_values: list[float],
    sens_series: dict[str, tuple[list[float], list[float]]],
    metric_label: str = "Macro-F1 (%)",
    palette_name: str = "morandi_soft",
    out_prefix: str = "ablation_sensitivity",
):
    pal = apply_pub_style(palette_name, base_font_size=10)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.9), gridspec_kw={"wspace": 0.28})

    # Panel (a): Ablation study bars (Full Model highlighted in primary color; ablated variants muted)
    y = np.arange(len(variants))
    colors = [pal["primary"] if i == 0 else "#94A8BC" for i in range(len(variants))]
    bars = ax1.barh(y, ablation_means, xerr=ablation_stds, height=0.58, color=colors,
                    edgecolor="none", capsize=3, error_kw={"elinewidth": 1.0, "ecolor": "#475569"})
    full_val = ablation_means[0]
    for idx, (b, m, s) in enumerate(zip(bars, ablation_means, ablation_stds)):
        delta = m - full_val
        lbl = f"{m:.1f}" if idx == 0 else f"{m:.1f} ({delta:+.1f})"
        txt_c = pal["primary"] if idx == 0 else "#475569"
        ax1.text(m + s + 0.4, b.get_y() + b.get_height() / 2, lbl,
                 va="center", ha="left", fontsize=8.5, fontweight="bold" if idx == 0 else "normal", color=txt_c)

    ax1.set_yticks(y)
    ax1.set_yticklabels(variants, fontsize=9.2)
    ax1.invert_yaxis()
    min_x = max(0, min(ablation_means) - 8)
    ax1.set_xlim(min_x, max(ablation_means) + 7.5)
    ax1.set_xlabel(metric_label)
    ax1.set_title("(a) Module Ablation Study", loc="left", fontsize=10.5)
    ax1.grid(axis="y", visible=False)

    # Panel (b): Hyperparameter sensitivity curves with shaded +/- std
    x_idx = np.arange(len(param_values))
    series_colors = [pal["primary"], pal["accent"], pal["secondary"], pal["purple"]]
    markers = ["o", "s", "^", "D"]
    for idx, (label, (means, stds)) in enumerate(sens_series.items()):
        c = series_colors[idx % len(series_colors)]
        m_arr, s_arr = np.array(means), np.array(stds)
        ax2.plot(x_idx, m_arr, color=c, marker=markers[idx % len(markers)],
                 linewidth=2.0 if idx == 0 else 1.5, markersize=5.5, label=label, zorder=4 - idx)
        ax2.fill_between(x_idx, m_arr - s_arr, m_arr + s_arr, color=c, alpha=0.14, linewidth=0)

    ax2.set_xticks(x_idx)
    ax2.set_xticklabels([str(v) for v in param_values])
    ax2.set_xlabel(param_name)
    ax2.set_ylabel(metric_label)
    ax2.set_title("(b) Hyperparameter Sensitivity", loc="left", fontsize=10.5)
    ax2.legend(loc="lower right", frameon=True)

    save_pub_figure(fig, out_prefix)


if __name__ == "__main__":
    plot_ablation_and_sensitivity(
        variants=["Full Model (Ours)", "w/o Cross-Attention", "w/o Graph Prior", "w/o Causal Gate", "w/o Temporal Norm"],
        ablation_means=[91.4, 88.2, 87.6, 86.9, 89.5],
        ablation_stds=[0.4, 0.5, 0.6, 0.5, 0.4],
        param_name=r"Regularization Weight $\lambda$",
        param_values=[0.01, 0.05, 0.1, 0.5, 1.0, 2.0],
        sens_series={
            "Dataset A (Finance)": ([88.4, 90.1, 91.4, 91.1, 89.8, 88.2], [0.5, 0.4, 0.3, 0.4, 0.5, 0.6]),
            "Dataset B (Supply)": ([85.2, 87.0, 88.6, 88.3, 86.9, 85.0], [0.6, 0.5, 0.4, 0.4, 0.5, 0.7]),
        },
        out_prefix="/tmp/demo_ablation",
    )
