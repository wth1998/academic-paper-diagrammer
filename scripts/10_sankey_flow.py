#!/usr/bin/env python3
"""Template 10 (Optional Niche): Publication-Grade Slim Morandi Alluvial / Sankey Flow Diagram.

Use ONLY when the paper has conserved quantitative flows across stages (e.g., supply-chain
material routing, capital allocation, energy distribution, or error-path transitions).
Restyled after EX-09 (Nature Communications): slim bars + serene analogous Morandi gray-blue-sage
gradient so ribbons never look boxy or garish.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.path import Path as MplPath
from matplotlib.patches import PathPatch, FancyBboxPatch
from pub_style import apply_pub_style, save_pub_figure


def _draw_ribbon(ax, x0, y0_bot, y0_top, x1, y1_bot, y1_top, color, alpha=0.30):
    cx = (x0 + x1) / 2.0
    verts = [
        (x0, y0_bot), (cx, y0_bot), (cx, y1_bot), (x1, y1_bot),
        (x1, y1_top), (cx, y1_top), (cx, y0_top), (x0, y0_top),
        (x0, y0_bot),
    ]
    codes = [
        MplPath.MOVETO, MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4,
        MplPath.LINETO, MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4,
        MplPath.CLOSEPOLY,
    ]
    ax.add_patch(PathPatch(MplPath(verts, codes), facecolor=color, edgecolor="none", alpha=alpha, zorder=2))


def plot_alluvial_sankey(
    stage_titles: list[str],
    nodes_per_stage: list[list[str]],
    flows: list[tuple[int, str, str, float]],
    title: str = "Resource & Routing Allocation Flow (Optional Flow Chart)",
    palette_name: str = "morandi_soft",
    out_prefix: str = "sankey_flow",
):
    apply_pub_style(palette_name, base_font_size=10)
    n_stages = len(stage_titles)
    fig, ax = plt.subplots(figsize=(9.0, 4.4))

    # Serene analogous Morandi progression per stage (inspired by EX-09 Nature Communications)
    stage_palettes = [
        ["#8C96A0", "#9EA8B2", "#AEB7C0", "#7D8894"],  # Stage 0: calm warm slate gray
        ["#68899F", "#7A9BB0", "#8EADBE", "#5B7B91"],  # Stage 1: muted Morandi steel blue
        ["#5D8B7E", "#4A6B82", "#7E9D90", "#8E7CA6"],  # Stage 2: serene sage & denim
    ]

    node_totals = [{n: 0.0 for n in st} for st in nodes_per_stage]
    for s_idx, src, dst, w in flows:
        node_totals[s_idx][src] = node_totals[s_idx].get(src, 0.0) + w
    for s_idx, src, dst, w in flows:
        if s_idx + 1 == n_stages - 1:
            node_totals[s_idx + 1][dst] = node_totals[s_idx + 1].get(dst, 0.0) + w
    for s in range(1, n_stages - 1):
        inc = {}
        for s_idx, src, dst, w in flows:
            if s_idx == s - 1:
                inc[dst] = inc.get(dst, 0.0) + w
        for n in nodes_per_stage[s]:
            node_totals[s][n] = max(node_totals[s].get(n, 0.0), inc.get(n, 0.0))

    gap = 0.05
    x_positions = np.linspace(0.14, 0.86, n_stages)
    box_w = 0.022  # Sleek slim bars instead of clunky thick blocks
    node_coords = {}
    node_colors = {}

    for s, nodes in enumerate(nodes_per_stage):
        tot = sum(node_totals[s].values()) or 1.0
        usable_h = 1.0 - gap * (len(nodes) - 1)
        y_cur = 1.0
        spal = stage_palettes[min(s, len(stage_palettes) - 1)]
        for idx, n in enumerate(nodes):
            h = (node_totals[s][n] / tot) * usable_h
            y_bot = y_cur - h
            node_coords[(s, n)] = (y_bot, y_cur)
            c = spal[idx % len(spal)]
            node_colors[(s, n)] = c
            rect = FancyBboxPatch(
                (x_positions[s] - box_w / 2, y_bot), box_w, h,
                boxstyle="round,pad=0.001,rounding_size=0.004",
                facecolor=c, edgecolor="#FFFFFF", linewidth=0.8, zorder=4
            )
            ax.add_patch(rect)
            ym = (y_bot + y_cur) / 2
            if s == 0:
                ax.text(x_positions[s] - box_w / 2 - 0.015, ym,
                        f"{n} ({node_totals[s][n]:.0f})", ha="right", va="center", fontsize=8.8, color="#334155")
            elif s == n_stages - 1:
                ax.text(x_positions[s] + box_w / 2 + 0.015, ym,
                        f"{n} ({node_totals[s][n]:.0f})", ha="left", va="center", fontsize=8.8, color="#334155")
            else:
                ax.text(x_positions[s], ym, n, ha="center", va="center", fontsize=8.2, fontweight="bold",
                        color="#1E293B", bbox={"facecolor": "#FFFFFF", "edgecolor": "#E2E8F0", "alpha": 0.90, "pad": 2.0, "boxstyle": "round,pad=0.22"}, zorder=6)
            y_cur = y_bot - gap
        ax.text(x_positions[s], 1.06, stage_titles[s], ha="center", va="bottom",
                fontsize=10.0, fontweight="bold", color="#1E293B")

    out_off = {k: v[1] for k, v in node_coords.items()}
    in_off = {k: v[1] for k, v in node_coords.items()}
    for s_idx, src, dst, w in flows:
        tot_s = sum(node_totals[s_idx].values()) or 1.0
        tot_d = sum(node_totals[s_idx + 1].values()) or 1.0
        usable_s = 1.0 - gap * (len(nodes_per_stage[s_idx]) - 1)
        usable_d = 1.0 - gap * (len(nodes_per_stage[s_idx + 1]) - 1)
        hs = (w / tot_s) * usable_s
        hd = (w / tot_d) * usable_d
        y0_top = out_off[(s_idx, src)]
        y0_bot = y0_top - hs
        out_off[(s_idx, src)] = y0_bot

        y1_top = in_off[(s_idx + 1, dst)]
        y1_bot = y1_top - hd
        in_off[(s_idx + 1, dst)] = y1_bot

        # Use destination hue for right-half flows and source/mid steel hue for left-half flows
        rib_color = node_colors[(s_idx + 1, dst)] if s_idx > 0 else node_colors[(s_idx, src)]
        _draw_ribbon(
            ax,
            x_positions[s_idx] + box_w / 2, y0_bot, y0_top,
            x_positions[s_idx + 1] - box_w / 2, y1_bot, y1_top,
            color=rib_color, alpha=0.28
        )

    ax.set_xlim(-0.08, 1.08)
    ax.set_ylim(-0.03, 1.14)
    ax.axis("off")
    ax.set_title(title, pad=10, fontsize=11.0, fontweight="bold")
    save_pub_figure(fig, out_prefix)


if __name__ == "__main__":
    plot_alluvial_sankey(
        stage_titles=["Supply Source", "Routing Strategy", "Service Outcome"],
        nodes_per_stage=[
            ["Tier-1 Hub", "Regional Depot", "Direct Vendor", "Spot Market"],
            ["Dynamic Buffer", "Priority Dispatch", "Adaptive Reroute", "Consolidation"],
            ["On-Time Delivery", "Low Cost", "Risk Mitigated"],
        ],
        flows=[
            (0, "Tier-1 Hub", "Dynamic Buffer", 28),
            (0, "Tier-1 Hub", "Priority Dispatch", 14),
            (0, "Regional Depot", "Dynamic Buffer", 12),
            (0, "Regional Depot", "Consolidation", 20),
            (0, "Direct Vendor", "Priority Dispatch", 18),
            (0, "Direct Vendor", "Adaptive Reroute", 10),
            (0, "Spot Market", "Adaptive Reroute", 16),
            (1, "Dynamic Buffer", "On-Time Delivery", 24),
            (1, "Dynamic Buffer", "Risk Mitigated", 16),
            (1, "Priority Dispatch", "On-Time Delivery", 26),
            (1, "Priority Dispatch", "Risk Mitigated", 6),
            (1, "Adaptive Reroute", "Risk Mitigated", 18),
            (1, "Adaptive Reroute", "Low Cost", 8),
            (1, "Consolidation", "Low Cost", 16),
            (1, "Consolidation", "On-Time Delivery", 4),
        ],
        out_prefix="/tmp/demo_sankey",
    )
