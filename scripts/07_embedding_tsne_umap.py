#!/usr/bin/env python3
"""Template 07: Representation Learning Side-by-Side t-SNE / UMAP Embedding Comparison.

Best for: Showing discriminative feature clusters learned by Ours vs. Baseline (e.g., before/after
contrastive alignment, domain adaptation, or latent risk-regime clustering).
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from pub_style import apply_pub_style, save_pub_figure


def _draw_cov_ellipse(ax, pts, color):
    cov = np.cov(pts.T)
    vals, vecs = np.linalg.eigh(cov)
    order = vals.argsort()[::-1]
    vals, vecs = vals[order], vecs[:, order]
    angle = np.degrees(np.arctan2(*vecs[:, 0][::-1]))
    w, h = 2 * 1.8 * np.sqrt(np.maximum(vals, 1e-6))
    ell = Ellipse(xy=pts.mean(axis=0), width=w, height=h, angle=angle,
                  facecolor=color, edgecolor=color, alpha=0.10, linewidth=1.1, linestyle="--", zorder=1)
    ax.add_patch(ell)
    ell_edge = Ellipse(xy=pts.mean(axis=0), width=w, height=h, angle=angle,
                       facecolor="none", edgecolor=color, alpha=0.55, linewidth=1.0, linestyle="--", zorder=2)
    ax.add_patch(ell_edge)


def plot_embedding_comparison(
    emb_left: np.ndarray,
    emb_right: np.ndarray,
    labels: np.ndarray,
    class_names: list[str],
    left_title: str = "(a) Baseline Representation (Silhouette = 0.31)",
    right_title: str = "(b) Ours Representation (Silhouette = 0.74)",
    palette_name: str = "morandi_soft",
    out_prefix: str = "embedding_comparison",
):
    pal = apply_pub_style(palette_name, base_font_size=10)
    colors = pal["series"]
    fig, axes = plt.subplots(1, 2, figsize=(9.8, 4.2), gridspec_kw={"wspace": 0.24})

    for ax, emb, ttl in zip(axes, [emb_left, emb_right], [left_title, right_title]):
        for cls_idx, cname in enumerate(class_names):
            pts = emb[labels == cls_idx]
            c = colors[cls_idx % len(colors)]
            _draw_cov_ellipse(ax, pts, c)
            ax.scatter(pts[:, 0], pts[:, 1], c=c, s=18, alpha=0.78, edgecolors="#FFFFFF", linewidth=0.35, label=cname, zorder=3)
            # Subtle centroid marker
            ctr = pts.mean(axis=0)
            ax.scatter([ctr[0]], [ctr[1]], c=c, marker="X", s=65, edgecolors="#1E293B", linewidth=0.7, zorder=5)
        ax.set_xlabel("UMAP-1")
        ax.set_ylabel("UMAP-2")
        ax.set_title(ttl, loc="left", fontsize=9.8)
        ax.grid(True, alpha=0.45)

    handles, lbls = axes[0].get_legend_handles_labels()
    fig.legend(handles, lbls, loc="lower center", bbox_to_anchor=(0.5, -0.10), ncol=len(class_names), frameon=True)
    save_pub_figure(fig, out_prefix)


if __name__ == "__main__":
    rng = np.random.default_rng(12)
    cnames = ["Low Risk", "Medium Risk", "High Risk", "Anomaly"]
    n_per = 70
    lbls = np.repeat(np.arange(4), n_per)
    centers_l = np.array([[0, 0], [1.4, 0.8], [-1.0, 1.1], [0.5, -1.2]])
    centers_r = np.array([[-3.0, -2.0], [3.0, -2.0], [-2.5, 2.8], [2.8, 2.6]])
    emb_l = np.vstack([rng.normal(c, 1.15, size=(n_per, 2)) for c in centers_l])
    emb_r = np.vstack([rng.normal(c, 0.65, size=(n_per, 2)) for c in centers_r])
    plot_embedding_comparison(emb_l, emb_r, lbls, cnames, out_prefix="/tmp/demo_umap")
