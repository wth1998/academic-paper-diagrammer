# Veto-First CS+X Visual Audit Protocol (`cs-sci-art-director`)

Audit every architecture/principle figure at BOTH full 2K resolution AND simulated double-column PDF width (~17 cm). Focus strictly on confirmed scientific, structural, consistency, or editorial-craft defects—never suggest "over-polishing" additions (extra boxes, brackets, or explanatory sub-labels) that degrade visual calm.

## 1. Six Macro Veto Gates (Hit ANY Gate -> Rebuild or Surgical Fix)

1. **Box Nesting or Baseline / Layout Imbalance**: Multi-layer nested containers, colored pill boxes around section headings, uneven top phase baselines, or cramped layout with < 35% white breathing room.
2. **UI-Icon-Card / Brick Monotony**: Rows of identical square cards with generic UI icons (play arrows, checklists, folders, robots), bloated >6-step micro-pipelines, or cyclic diagrams missing a clear converged output exit.
3. **Arrow Crossing, Backward Jog, or Broken Provenance / Notation**: Any interior crossing arrows, awkward backward connector jogs, broken causal/temporal boundaries, upstream-bypassed residual/decomposition math, or mismatched symbols between predictors and their outputs.
4. **Color, Border, or Cross-Figure Inconsistency**: Heavy dark-black default outlines, garish/high-saturation colors, overly bleached faint fills, identical operators in different colors, external modules colliding with core hues, OR palette/module-color/symbol drift compared to earlier figures of the same paper.
5. **Metric Leakage or Print Illegibility**: Benchmark scores/ablation numbers inside an architecture figure, unreadable small labels at 17 cm print scale, or arrow-through-text collisions.
6. **Unfinished Stage 4 Medium**: Leftover watercolor blotches, paper grain, gradients, drop shadows, or sub-2K blurry text.

## 2. Concise Audit Prompt

```text
You are a senior visual and methodological reviewer for top CS and AI+X SCI journals (IEEE TPAMI/TKDE/TNNLS, Information Fusion, NeurIPS, ICLR, ICML, KDD).

Audit this figure against the 6 Macro Veto Gates and check:
1. SCIENTIFIC & NOTATIONAL FIDELITY: Are phase/causal boundaries, data provenance (e.g., residual decomposition order, train/infer symmetry), predictor-to-output symbols, identical-operator coloring, and topological graphs exact?
2. ROUTING & ARCHITECTURAL RHYTHM: Are there zero crossing arrows, zero backward jogs, zero UI-icon cards, zero heading pills, clear line-weight hierarchy, and clean domain-native geometric primitives (plus an explicit output exit for cyclic systems)?
3. EDITORIAL CRAFT & PRINT READINESS: Is the background pure #FFFFFF with balanced Morandi matte fills, fine darker-same-hue borders (no heavy black boxes), high-contrast charcoal text, zero gradients/shadows, and crisp 2K legibility at 17 cm print width?
4. PAPER-WIDE CONSISTENCY (for multi-figure papers): Do the palette, module-to-color bijection, stroke/typography finish, and math symbols strictly match earlier figures of the same paper?
5. RESTRAINT CHECK: Are all labels concise without metric dumping or over-engineered clutter? (Do NOT suggest adding extra boxes, curly braces, or long subtitles that belong in the caption.)

OUTPUT:
- Stage: Stage 2 Draft | Stage 3 Pre-Final | Stage 4 Final 2K
- Verdict: VETO_REBUILD | SURGICAL_FIX | READY_FOR_STAGE4 | READY_FOR_SUBMISSION
- Veto Hits (Gates 1–6): None or exact list
- Minimal Surgical Fixes: Exact location + exact defect + minimal fix (never add bloat).
```
