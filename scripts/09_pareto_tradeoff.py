#!/usr/bin/env python3
"""Template 09: Pareto Frontier & Accuracy-vs-Efficiency Trade-Off Bubble Plot.

Best for: Multi-objective optimization, supply chain cost-vs-service-level trade-offs,
or ML accuracy-vs-inference-latency/parameter-budget comparisons.
"""

import numpy as np
import matplotlib.pyplot as plt
from pub_style import apply_pub_style, save_pub_figure


def plot_pareto_tradeoff(
    items: list[dict],  # each: {"name", "x" (cost/latency), "y" (accuracy/score), "size" (params/scale), "group", "is_ours"}
    xlabel: str = "Inference Latency (ms, lower is better)",
    ylabel: str = "Macro-F1 Score (%, higher is better)",
    size_label: str = "Model Size (M Params)",
    title: str = "Performance–Efficiency Pareto Trade-Off",
    palette_name: str = "morandi_soft",
    out_prefix: str = "pareto_tradeoff",
):
    pal = apply_pub_style(palette_name, base_font_size=10)
    fig, ax = plt.subplots(figsize=(7.4, 4.6))

    # Compute Pareto-optimal frontier (minimize x, maximize y)
    pts = sorted(items, key=lambda d: d["x"])
    frontier = []
    best_y = -1e18
    for p in pts:
        if p["y"] > best_y:
            frontier.append(p)
            best_y = p["y"]

    if len(frontier) >= 2:
        ax.plot([p["x"] for p in frontier], [p["y"] for p in frontier],
                color=pal["primary"], linestyle="--", linewidth=1.4, alpha=0.75, label="Pareto Frontier", zorder=2)

    groups = list(dict.fromkeys(d["group"] for d in items if not d.get("is_ours")))
    g_colors = {g: pal["series"][(i + 1) % len(pal["series"])] for i, g in enumerate(groups)}

    for p in items:
        is_ours = p.get("is_ours", False)
        c = pal["primary"] if is_ours else g_colors.get(p["group"], pal["neutral"])
        s = max(45, p["size"] * 12)
        ax.scatter(
            p["x"], p["y"], s=s, c=c, alpha=0.88 if is_ours else 0.70,
            marker="*" if is_ours else "o",
            edgecolors="#1E293B" if is_ours else "#FFFFFF",
            linewidth=1.1 if is_ours else 0.7, zorder=5 if is_ours else 3,
        )
        dx = p.get("dx", 6)
        dy = p.get("dy", 5)
        ax.annotate(
            p["name"], (p["x"], p["y"]), xytext=(dx, dy), textcoords="offset points",
            fontsize=8.8, fontweight="bold" if is_ours else "normal",
            color=pal["primary"] if is_ours else "#334155",
        )

    # Subtle "Better" corner indicator
    ax.annotate("Better\n(Higher & Faster)", xy=(0.04, 0.94), xycoords="axes fraction",
                fontsize=8.5, color="#475569", style="italic", va="top")

    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.margins(x=0.14, y=0.14)
    ax.legend(loc="lower right", frameon=True)
    save_pub_figure(fig, out_prefix)


if __name__ == "__main__":
    demo_items = [
        {"name": "LightGBM", "x": 4.2, "y": 82.1, "size": 5, "group": "Tree", "is_ours": False},
        {"name": "LSTM", "x": 12.5, "y": 84.3, "size": 10, "group": "RNN", "is_ours": False},
        {"name": "GraphSAGE", "x": 18.0, "y": 86.2, "size": 16, "group": "GNN", "is_ours": False},
        {"name": "Transformer-L", "x": 42.0, "y": 89.4, "size": 38, "group": "Trans", "is_ours": False, "dx": -42, "dy": -24},
        {"name": "Ours-Lite", "x": 9.8, "y": 88.6, "size": 14, "group": "Ours", "is_ours": True},
        {"name": "Ours-Full", "x": 19.5, "y": 91.5, "size": 24, "group": "Ours", "is_ours": True},
    ]
    plot_pareto_tradeoff(demo_items, out_prefix="/tmp/demo_pareto")
