#!/usr/bin/env python3
"""Publication-grade Matplotlib style configuration for Q1/Q2 cross-disciplinary ML/DL papers.

Enforces:
- Pure white background, clean sans-serif English typography (Arial / DejaVu Sans)
- Restrained, low-saturation academic palettes (semantic module consistency, zero neon/plastic feel)
- Clear line-weight hierarchy (thin axes/gridlines, medium secondary curves, bold primary/ours curve)
- Export-ready 600 DPI lossless PNG (PDF/TIF only on request)
"""

import matplotlib as mpl
import matplotlib.pyplot as plt

# 5 curated Q1/Q2 academic palettes (colorblind-aware, low-glare, semantic grouping)
PALETTES = {
    # 1. Nature Communications / NMI signature clean palette (cool slate-blue + teal + muted coral + warm ochre)
    "nature_clean": {
        "primary": "#2B5B84",      # Deep academic steel blue (Ours / Main module)
        "secondary": "#4E9A9A",    # Muted teal (Secondary / Fusion module)
        "accent": "#D96B43",       # Restrained terracotta coral (Highlight / Key metric)
        "warm": "#E0A458",         # Soft amber ochre (Auxiliary / Baseline B)
        "purple": "#7B6EA8",       # Muted slate violet (Context / Graph module)
        "neutral": "#7F8C9A",      # Cool neutral gray (Baselines / Reference)
        "fill_light": "#EDF3F8",   # Soft container tint
        "series": ["#2B5B84", "#D96B43", "#4E9A9A", "#E0A458", "#7B6EA8", "#7F8C9A"],
    },
    # 2. Morandi Soft Academic (Information Fusion / KBS / Decision Support Systems)
    "morandi_soft": {
        "primary": "#4A6B82",      # Dusty denim blue
        "secondary": "#6E9887",    # Sage green
        "accent": "#C97A63",       # Dusty rose-terracotta
        "warm": "#D4A76A",         # Muted sand gold
        "purple": "#8E7CA6",       # Dusty lavender
        "neutral": "#959CA6",      # Warm stone gray
        "fill_light": "#F2F4F7",
        "series": ["#4A6B82", "#C97A63", "#6E9887", "#D4A76A", "#8E7CA6", "#959CA6"],
    },
    # 3. Finance / Management / Operations Research (Financial Innovation / DSS / EJOR)
    "finance_exec": {
        "primary": "#1F4E79",      # Classic navy blue
        "secondary": "#3D7A6E",    # Forest teal
        "accent": "#C85A32",       # Burnt sienna
        "warm": "#C79B3B",         # Editorial gold
        "purple": "#5C6B8A",       # Slate blue-gray
        "neutral": "#8C96A0",      # Muted pewter
        "fill_light": "#F0F3F6",
        "series": ["#1F4E79", "#C85A32", "#3D7A6E", "#C79B3B", "#5C6B8A", "#8C96A0"],
    },
    # 4. IEEE Transactions Crisp Technical (TKDE / TNNLS / TCSS / TII)
    "ieee_crisp": {
        "primary": "#26547C",      # Deep cobalt
        "secondary": "#2A9D8F",    # Clean cyan-teal
        "accent": "#E06D53",       # Muted vermilion
        "warm": "#E9B44C",         # Soft mustard
        "purple": "#6D597A",       # Plum slate
        "neutral": "#6C757D",      # Technical gray
        "fill_light": "#EEF3F7",
        "series": ["#26547C", "#E06D53", "#2A9D8F", "#E9B44C", "#6D597A", "#6C757D"],
    },
    # 5. Colorblind-Safe Okabe-Ito Softened (High distinguishability for 5-7 models)
    "okabe_soft": {
        "primary": "#0072B2",      # Blue
        "secondary": "#009E73",    # Bluish green
        "accent": "#D55E00",       # Vermilion
        "warm": "#E69F00",         # Orange
        "purple": "#CC79A7",       # Reddish purple
        "neutral": "#56B4E9",      # Sky blue
        "fill_light": "#F3F6FA",
        "series": ["#0072B2", "#D55E00", "#009E73", "#E69F00", "#CC79A7", "#56B4E9", "#7F8C9A"],
    },
}


def apply_pub_style(palette_name: str = "morandi_soft", base_font_size: float = 10.0):
    """Apply clean Q1/Q2 journal typography, spines, grid, and stroke hierarchy."""
    pal = PALETTES.get(palette_name, PALETTES["morandi_soft"])
    mpl.rcParams.update(
        {
            "figure.facecolor": "#FFFFFF",
            "axes.facecolor": "#FFFFFF",
            "savefig.facecolor": "#FFFFFF",
            "savefig.dpi": 600,
            "savefig.bbox": "tight",
            "savefig.pad_inches": 0.08,
            # Typography (clean English sans-serif)
            "font.family": "sans-serif",
            "mathtext.fontset": "stixsans",
            "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans", "DejaVu Sans"],
            "font.size": base_font_size,
            "axes.titlesize": base_font_size + 1.5,
            "axes.titleweight": "bold",
            "axes.titlepad": 10,
            "axes.labelsize": base_font_size + 0.5,
            "axes.labelweight": "normal",
            "axes.labelcolor": "#1E293B",
            "xtick.labelsize": base_font_size - 0.5,
            "ytick.labelsize": base_font_size - 0.5,
            "xtick.color": "#334155",
            "ytick.color": "#334155",
            "text.color": "#1E293B",
            # Spine & grid hierarchy (thin, unobtrusive)
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.edgecolor": "#475569",
            "axes.linewidth": 0.9,
            "axes.grid": True,
            "axes.axisbelow": True,
            "grid.color": "#E2E8F0",
            "grid.linestyle": "--",
            "grid.linewidth": 0.65,
            "grid.alpha": 0.85,
            # Legend
            "legend.frameon": True,
            "legend.facecolor": "#FFFFFF",
            "legend.edgecolor": "#CBD5E1",
            "legend.framealpha": 0.92,
            "legend.fontsize": base_font_size - 0.8,
            # Lines & markers
            "lines.linewidth": 1.8,
            "lines.markersize": 5.5,
            "axes.prop_cycle": mpl.cycler(color=pal["series"]),
            # Vector font embedding
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )
    return pal


def save_pub_figure(fig, out_prefix: str, formats=("png",), dpi: int = 600):
    """Save figure in a single lossless high-DPI PNG by default (pass ('pdf',) or ('tif',) only if requested)."""
    for fmt in formats:
        fig.savefig(f"{out_prefix}.{fmt}", dpi=dpi, bbox_inches="tight", facecolor="#FFFFFF")
    plt.close(fig)
