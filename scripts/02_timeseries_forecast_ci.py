#!/usr/bin/env python3
"""Template 02: Time-Series Forecasting with Confidence Band & Zoom-In Error Inset.

Best for: Financial forecasting, supply chain demand, energy load, sports trajectory,
or any temporal prediction task where trajectory fit + uncertainty matter.
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.axes_grid1.inset_locator import inset_axes, mark_inset
from pub_style import apply_pub_style, save_pub_figure


def plot_timeseries_forecast(
    t: np.ndarray,
    ground_truth: np.ndarray,
    ours_mean: np.ndarray,
    ours_std: np.ndarray,
    baselines: dict[str, np.ndarray],
    zoom_slice: tuple[int, int] = None,
    xlabel: str = "Time Step (Days)",
    ylabel: str = "Target Demand Index",
    title: str = "Multi-Horizon Forecasting Performance with 95% Confidence Band",
    palette_name: str = "morandi_soft",
    out_prefix: str = "timeseries_forecast",
):
    pal = apply_pub_style(palette_name, base_font_size=10)
    fig, ax = plt.subplots(figsize=(8.2, 4.0))

    # Ground truth: solid dark charcoal line (clear anchor)
    ax.plot(t, ground_truth, color="#1E293B", linewidth=1.8, label="Ground Truth", zorder=4)

    # Baselines: thinner muted dashed/dotted lines so they don't compete
    b_colors = [pal["neutral"], pal["warm"], pal["purple"], pal["secondary"]]
    b_styles = ["--", ":", "-.", "--"]
    for idx, (name, y) in enumerate(baselines.items()):
        ax.plot(t, y, color=b_colors[idx % len(b_colors)], linestyle=b_styles[idx % len(b_styles)],
                linewidth=1.35, alpha=0.85, label=name, zorder=3)

    # Ours: primary color bold line + soft 95% CI shaded band
    ax.plot(t, ours_mean, color=pal["primary"], linewidth=2.3, label="Ours (Mean)", zorder=5)
    ax.fill_between(
        t, ours_mean - 1.96 * ours_std, ours_mean + 1.96 * ours_std,
        color=pal["primary"], alpha=0.16, linewidth=0, label="Ours (95% CI)", zorder=2
    )

    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.legend(loc="upper left", ncol=3, frameon=True)

    ymin, ymax = ax.get_ylim()
    ax.set_ylim(ymin - 0.16 * (ymax - ymin), ymax + 0.08 * (ymax - ymin))

    # Optional zoom-in inset to highlight turning points
    if zoom_slice is not None:
        i0, i1 = zoom_slice
        axins = inset_axes(ax, width="33%", height="38%", loc="lower right", borderpad=1.4)
        axins.set_facecolor("#FFFFFF")
        axins.patch.set_alpha(0.96)
        axins.plot(t[i0:i1], ground_truth[i0:i1], color="#1E293B", linewidth=1.5)
        for idx, (name, y) in enumerate(baselines.items()):
            axins.plot(t[i0:i1], y[i0:i1], color=b_colors[idx % len(b_colors)],
                       linestyle=b_styles[idx % len(b_styles)], linewidth=1.1, alpha=0.85)
        axins.plot(t[i0:i1], ours_mean[i0:i1], color=pal["primary"], linewidth=2.0)
        axins.fill_between(
            t[i0:i1],
            (ours_mean - 1.96 * ours_std)[i0:i1],
            (ours_mean + 1.96 * ours_std)[i0:i1],
            color=pal["primary"], alpha=0.18, linewidth=0,
        )
        axins.tick_params(labelsize=7.5)
        axins.spines["top"].set_visible(True)
        axins.spines["right"].set_visible(True)
        for sp in axins.spines.values():
            sp.set_edgecolor("#64748B")
            sp.set_linewidth(0.8)
        mark_inset(ax, axins, loc1=2, loc2=1, fc="none", ec="#64748B", linestyle=":", linewidth=0.9)

    save_pub_figure(fig, out_prefix)


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    t = np.arange(120)
    gt = 50 + 12 * np.sin(t / 11) + 0.15 * t + rng.normal(0, 1.4, size=len(t))
    ours = gt + rng.normal(0, 0.9, size=len(t))
    std = np.full_like(t, 1.3, dtype=float)
    base1 = gt + 3.2 * np.cos(t / 15) + rng.normal(0, 1.8, size=len(t))
    base2 = gt - 2.5 * np.sin(t / 9) + rng.normal(0, 2.0, size=len(t))
    plot_timeseries_forecast(t, gt, ours, std, {"PatchTST": base1, "DLinear": base2},
                             zoom_slice=(55, 85), out_prefix="/tmp/demo_ts")
