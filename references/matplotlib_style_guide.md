# 600 DPI Publication Matplotlib Style Guide (Track P)

Use this specification directly inside Python (`google:ds_python_interpreter`) for all real-data experimental plots so every quantitative figure matches Q1 CS+X SCI print typography, contrast, and color discipline with zero fabricated numbers.

## 1. Curated Low-Glare Academic Palettes

- **`morandi_soft`** *(Information Fusion / KBS / DSS / ESWA)*:
  `["#4A6B82", "#C97A63", "#6E9887", "#D4A76A", "#8E7CA6", "#959CA6"]` (fill tint `#F2F4F7`)
- **`ieee_crisp`** *(IEEE TPAMI / TKDE / TNNLS / TII / Access)*:
  `["#26547C", "#E06D53", "#2A9D8F", "#E9B44C", "#6D597A", "#6C757D"]` (fill tint `#EEF3F7`)
- **`nature_clean`** *(Scientific Reports / Nature MI / PeerJ CS)*:
  `["#2B5B84", "#D96B43", "#4E9A9A", "#E0A458", "#7B6EA8", "#7F8C9A"]` (fill tint `#EDF3F8`)
- **`finance_exec`** *(Financial Innovation / EJOR / AI+Finance)*:
  `["#1F4E79", "#C85A32", "#3D7A6E", "#C79B3B", "#5C6B8A", "#8C96A0"]` (fill tint `#F0F3F6`)
- **`okabe_soft`** *(Colorblind-safe for 5–7 series)*:
  `["#0072B2", "#D55E00", "#009E73", "#E69F00", "#CC79A7", "#56B4E9", "#7F8C9A"]` (fill tint `#F3F6FA`)

## 2. Standard rcParams Template

```python
import matplotlib as mpl
import matplotlib.pyplot as plt

def apply_pub_style(series_colors, base_font_size=10.0):
    mpl.rcParams.update({
        "figure.facecolor": "#FFFFFF",
        "axes.facecolor": "#FFFFFF",
        "savefig.facecolor": "#FFFFFF",
        "savefig.dpi": 600,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.08,
        "font.family": "sans-serif",
        "mathtext.fontset": "stixsans",
        "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans", "DejaVu Sans"],
        "font.size": base_font_size,
        "axes.titlesize": base_font_size + 1.5,
        "axes.titleweight": "bold",
        "axes.titlepad": 10,
        "axes.labelsize": base_font_size + 0.5,
        "axes.labelcolor": "#1E293B",
        "xtick.labelsize": base_font_size - 0.5,
        "ytick.labelsize": base_font_size - 0.5,
        "xtick.color": "#334155",
        "ytick.color": "#334155",
        "text.color": "#1E293B",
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
        "axes.unicode_minus": True,
        "legend.frameon": False,
        "legend.fontsize": base_font_size - 0.8,
        "lines.linewidth": 1.8,
        "lines.markersize": 5.5,
        "axes.prop_cycle": mpl.cycler(color=series_colors),
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    })
```

## 3. Chart-Type Engineering Rules

- **Single vs. Double Column Sizing**: Single-column width = `3.5 in` (8.9 cm); double-column width = `7.0 in` (17.8 cm). Keep aspect ratios tight so no empty whitespace wastes journal page height.
- **Line & Marker Hierarchy**: Proposed method (`Ours`) uses primary color, slightly thicker line (`2.2pt`), solid stroke, and high zorder; baselines use lighter/neutral colors, thinner lines (`1.3–1.6pt`), and distinct markers/linestyles for monochrome print readability.
- **Direct Annotations & Zero Collisions**: Use `alpha=0.16` for +/-1 SD / 95% CI bands; place legends horizontally above the top axis (`bbox_to_anchor=(0.5, 1.02)`, `loc="lower center"`, `frameon=False`); verify zero value-label overlap with bars or error caps.
- **Export Standard**: Always save lossless 600 DPI PNG (`fig.savefig("out.png", dpi=600, bbox_inches="tight", facecolor="#FFFFFF")`); add `.pdf` vector export only when requested.
