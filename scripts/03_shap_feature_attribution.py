#!/usr/bin/env python3
"""Template 03: Dual-Panel Explainability (SHAP Beeswarm + Mean |SHAP| Importance Bar).

Best for: AI + Finance, Supply Chain, Education, Healthcare, Management decision papers
where tabular/multimodal feature interpretability is a core contribution.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from pub_style import apply_pub_style, save_pub_figure


def plot_shap_summary_dual(
    feature_names: list[str],
    shap_values: np.ndarray,       # shape (n_samples, n_features)
    feature_values: np.ndarray,    # shape (n_samples, n_features), normalized 0..1
    title: str = "Feature Attribution and Directional Impact (SHAP Analysis)",
    palette_name: str = "morandi_soft",
    out_prefix: str = "shap_dual",
):
    pal = apply_pub_style(palette_name, base_font_size=10)
    mean_abs = np.mean(np.abs(shap_values), axis=0)
    order = np.argsort(mean_abs)  # ascending for horizontal plot
    feats = [feature_names[i] for i in order]
    mean_sorted = mean_abs[order]

    # Custom restrained diverging colormap (low=steel blue, mid=muted gray-lavender, high=muted coral)
    cmap = LinearSegmentedColormap.from_list("pub_shap", [pal["primary"], "#CBD5E1", pal["accent"]])

    fig, (ax_bar, ax_bee) = plt.subplots(
        1, 2, figsize=(9.2, 4.6), gridspec_kw={"width_ratios": [1.0, 1.55], "wspace": 0.12}, sharey=True
    )

    y_pos = np.arange(len(feats))
    # Left panel: Mean |SHAP| horizontal bars
    bars = ax_bar.barh(y_pos, mean_sorted, height=0.62, color=pal["primary"], alpha=0.82, edgecolor="none")
    for b, v in zip(bars, mean_sorted):
        ax_bar.text(v + max(mean_sorted) * 0.025, b.get_y() + b.get_height() / 2,
                    f"{v:.3f}", va="center", ha="left", fontsize=8.5, color="#334155")
    ax_bar.set_yticks(y_pos)
    ax_bar.set_yticklabels(feats, fontsize=9.5, color="#1E293B")
    ax_bar.set_xlabel("Mean |SHAP Value|")
    ax_bar.set_title("(a) Global Importance", loc="left", fontsize=10.5)
    ax_bar.set_xlim(0, max(mean_sorted) * 1.22)
    ax_bar.grid(axis="y", visible=False)

    # Right panel: Jittered SHAP beeswarm
    rng = np.random.default_rng(42)
    ax_bee.axvline(0, color="#64748B", linewidth=0.9, linestyle="-", zorder=1)
    for row_idx, feat_idx in enumerate(order):
        sv = shap_values[:, feat_idx]
        fv = feature_values[:, feat_idx]
        # Density-like vertical jitter proportional to local density
        jitter = rng.normal(0, 0.13, size=len(sv))
        jitter = np.clip(jitter, -0.32, 0.32)
        sc = ax_bee.scatter(sv, row_idx + jitter, c=fv, cmap=cmap, vmin=0, vmax=1,
                            s=14, alpha=0.78, edgecolors="none", zorder=3)
    ax_bee.set_xlabel("SHAP Value (Impact on Model Output)")
    ax_bee.set_title("(b) Directional Feature Effect", loc="left", fontsize=10.5)
    ax_bee.grid(axis="y", visible=False)

    cbar = fig.colorbar(sc, ax=ax_bee, pad=0.02, aspect=22, shrink=0.82)
    cbar.set_ticks([0.05, 0.95])
    cbar.set_ticklabels(["Low", "High"])
    cbar.set_label("Feature Value", fontsize=9, color="#334155")
    cbar.outline.set_linewidth(0.6)

    fig.suptitle(title, y=1.02, fontsize=11.5, fontweight="bold")
    save_pub_figure(fig, out_prefix)


if __name__ == "__main__":
    rng = np.random.default_rng(10)
    names = ["Volatility (30d)", "Supply Lead Time", "Sentiment Polarity", "Order Backlog",
             "Liquidity Ratio", "Macro CPI Index", "Network Centrality", "Seasonality Factor"]
    n_samples = 180
    fvals = rng.uniform(0, 1, size=(n_samples, len(names)))
    weights = np.array([0.45, 0.38, -0.32, 0.28, -0.22, 0.18, 0.14, 0.09])
    svals = (fvals - 0.5) * 2 * weights + rng.normal(0, 0.06, size=fvals.shape)
    plot_shap_summary_dual(names, svals, fvals, out_prefix="/tmp/demo_shap")
