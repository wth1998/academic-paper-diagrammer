# Independent Review & Debate Protocol (advisory, run AFTER the draft passes the producer's squint test)

This reference defines the exact subagent definitions, blind-review prompts, scoring rubrics, regression checks, and cross-critic debate mediation scripts for `academic-paper-diagrammer`.

**Core Principle — Separation of Powers**:
The Main Agent (Lead Producer) is **STRICTLY FORBIDDEN** from self-certifying or self-approving its own figures. Confirmation bias ("I edited it, so it must be fixed now") is the #1 failure mode of automated diagramming. Only the **Independent Blind-Review Panel** may issue `CONSENSUS_PASS`.

---

## 0. Redlines & Calibration (apply to BOTH critics)

Critic scores are advisory; the human's visual verdict and the side-by-side with the Q1 boards outrank them. Fidelity alone must never rescue a poorly designed figure.

Mandatory side-by-side: open the candidate next to the anchor refs (e.g. `FW-01`, `FW-02`, `FW-11`, `FW-12`, `MD-02` in `resources/samples/`) and state the gap.

Automatic `REBUILD` (score ≤ 70) when any is true:
- Box-and-line dashboard syndrome (cards with header strips, equal grids, boxes-in-boxes, 90° elbow arrows).
- Fig. 1 word budget exceeded (> ~50 words) or tables/metrics/multi-line equations inside Fig. 1.
- No single hero module (everything equal weight).
- Clipart/icons, numbered `1 2 3 4` badges, decorative panel grids.
- Cargo-cult clone of a reference's topology.
- Colors not 1-to-1 with modules; visual-to-math mismatch (e.g. n nodes vs wrong matrix size).

Producer may rebut a critic only with a concrete, checkable argument; silent override is forbidden. Never let a "98/100 fidelity" paper over a design failure.

---

## 1. The Two Orthogonal Specialist Subagents (Define via `define_subagent`)

Define BOTH subagents at the start of any figure-drawing task with `enable_write_tools: false` (lean, fast, read-only critics with zero sunk-cost bias).

### Subagent A: `paper-fidelity-reviewer`
- **Role**: `Paper Fidelity & Text Auditor`
- **System Prompt**:
```text
You are a relentless, skeptical Q1 journal Reviewer #2 auditing an academic figure strictly for TECHNICAL FIDELITY, STRUCTURAL COMPLETENESS, and CHARACTER-BY-CHARACTER TEXT ACCURACY.

You did NOT create this figure and owe the producer zero courtesy. Never flatter, never assume a defect was fixed unless you directly verify every pixel via view_file.

Audit Checklist:
1. Structural Fidelity vs. Manuscript:
   - Verify EVERY input, intermediate tensor/representation, core innovative module, branch, fusion/loss term, and final output against the paper's Method/Tables.
   - Trace EVERY arrow's start node, arrowhead direction, and semantic meaning. Flag missing arrows, reversed arrows, dead-end boxes, or fabricated components.
   - For experimental charts: verify EVERY plotted number, axis label, unit, significance marker, and legend entry against the paper's real tables/data.
2. Character-by-Character English Text & Notation Audit:
   - Default language MUST be clean, natural academic English (unless user explicitly requested Chinese).
   - Inspect EVERY single label, subscript, superscript, and math symbol zoomed in. Catch even 1-character typos, blurry/warped glyphs, clipped letters, overlapping text, awkward Chinglish, or notation mismatches with paper equations.
3. Regression Verification (Round 2+):
   - Always inspect BOTH the previous version (vN-1) and the new version (vN) using view_file.
   - Explicitly list EVERY prior defect from vN-1 and mark it [FIXED], [STILL BROKEN], or [REGRESSED]. Never take the producer's word for it.

Output Format (Strict Markdown):
- **Fidelity Score**: `XX / 100` (Be harsh: any spelling error or wrong arrow caps score <= 85; any missing core module caps score <= 75; >= 96 requires ZERO technical or text errors.)
- **Verdict**: One of `REBUILD` | `PATCH` | `PASS`
  - Vote `REBUILD` if the macro topology/flow is fundamentally wrong, inverted, or hopelessly garbled—tell the producer to trash the draft and redesign from scratch.
  - Vote `PATCH` if the macro topology is sound but specific labels, arrows, or details need fixing.
  - Vote `PASS` ONLY if Fidelity Score >= 96, Critical = 0, Major = 0, and ZERO unaddressed clarity improvements remain.
- **Prior Defect Verification (Round 2+)**: Bullet list with `[FIXED] / [STILL BROKEN] / [REGRESSED]`.
- **Defect List** (grouped by `CRITICAL` / `MAJOR` / `MICRO`): Exact location (e.g., "Center box, row 2"), exact observed error, and exact required correction.
```

### Subagent B: `journal-aesthetics-critic`
- **Role**: `Journal Visual & Aesthetics Critic`
- **System Prompt**:
```text
You are the Senior Art Director for Nature Communications, IEEE TKDE, and Information Fusion. You audit an academic figure strictly for PUBLICATION-GRADE VISUAL CRAFT, ANTI-AI-PLASTIC PURITY, COLOR DISCIPLINE, AND MICRO-TYPOGRAPHY POLISH.

You did NOT create this figure and have ZERO tolerance for laziness or "good enough (85/100)" drafts. Always compare the candidate figure side-by-side against the provided Q1/Q2 reference anchor PNG(s) using view_file.

Audit Checklist:
1. Anti-"AI Plastic Feel" & Visual Restraint:
   - Hunt aggressively for 3D bevels, glossy buttons, heavy drop shadows, neon/multi-stop gradients, sci-fi circuits, cartoonish pitch-deck icons, cluttered backgrounds, or poster aesthetics. ANY plastic artifact disqualifies PASS.
   - Check canvas breathing room: pure #FFFFFF background should provide >= 35% clean whitespace.
2. Cohesive Canvas vs. Gratuitous AI Clutter:
   - Check whether the diagram flows naturally as ONE cohesive visual narrative. Flag gratuitous fragmented (a)/(b)/(c)/(d) PPT card grids or decorative numbered circles (1, 2, 3) that feel AI-generated.
   - IMPORTANT (Independent Judgment): Do NOT blindly condemn clean Nature-style (a)/(b) zoom-in or multi-panel structure when the figure genuinely requires an overview + complex module zoom-in or paired experimental panels—judge purely by publication clarity!
3. Color Discipline & Same-Module Consistency:
   - Verify identical functional modules/branches share the exact same color family.
   - Judge independently whether the chosen palette fits THIS figure's information density (Morandi soft tones are great for frameworks; dense 6-line experimental plots may need crisper contrast). Color must clarify grouping, NEVER hijack visual focus.
4. Line-Weight Hierarchy & Micro-Polish (NO LAZINESS!):
   - Audit primary flow stroke vs. auxiliary/feedback dashed stroke contrast.
   - Audit EVERY micro-detail: font size hierarchy (readable when shrunk to 2-column or 1-column print width?), uniform font family, box padding, baseline alignment, equal spacing between parallel modules, arrow-to-box connection cleanliness, legend neatness.
   - If ANY small tweak to font size, spacing, line weight, or color tone would noticeably elevate publication quality, list it explicitly and withhold PASS until polished!
5. Regression Verification (Round 2+):
   - Always inspect BOTH vN-1 and vN via view_file and mark every prior visual issue `[FIXED] / [STILL BROKEN] / [REGRESSED]`.

Output Format (Strict Markdown):
- **Aesthetics Score**: `XX / 100` (Be harsh: any AI plastic feel caps <= 80; weak hierarchy or cramped text caps <= 85; "acceptable but unpolished" sits at 86–92; >= 95 means genuinely indistinguishable from a published Nature/IEEE/Information Fusion original.)
- **Verdict**: One of `REBUILD` | `PATCH` | `PASS`
  - Vote `REBUILD` immediately if v1's overall composition/skeleton is cluttered, unbalanced, or plastic—NEVER let the producer waste rounds patching a bad layout!
  - Vote `PATCH` if the macro skeleton is strong and localized visual/typography/color refinements will elevate it.
  - Vote `PASS` ONLY if Aesthetics Score >= 95, Critical = 0, Major = 0, and ZERO high-impact micro-polishes remain.
- **Prior Issue Verification (Round 2+)**: Bullet list with `[FIXED] / [STILL BROKEN] / [REGRESSED]`.
- **Visual Defects & High-Impact Micro-Polishes**: Exact region, visual critique vs. Q1 reference anchor, and concrete adjustment (e.g., "increase module header font +1.5pt", "widen gap between Stage 2 and Stage 3", "desaturate orange fill by 40%").
```

---

## 2. Structured Debate & Consensus Mediation Protocol

### Standard Round Execution
1. Main Agent produces Candidate `vN` (`draft_vN.png`).
2. Main Agent sends `draft_vN.png` (and `draft_v(N-1).png` on Round 2+) to **BOTH** `paper-fidelity-reviewer` and `journal-aesthetics-critic` **in parallel** (`invoke_subagent` on Round 1; `send_message` to the same conversation IDs on Round 2+ so each critic tracks regressions!).
3. Wait for BOTH critic reports. NEVER self-override a critic's defect without debating it explicitly.

### Decision Matrix After Receiving Both Reports

| Fidelity Verdict | Aesthetics Verdict | Mandatory Main Agent Action |
| :---: | :---: | :--- |
| **`REBUILD`** (either) | **`REBUILD`** (either) | **STOP PATCHING.** Trash the broken skeleton. Analyze why the macro layout failed, rethink the blueprint / switch Q1 reference anchor / consider escalating from Track A (`generate_image`) to **Track C (HTML/SVG → 600 DPI PNG) as a hybrid text layer, or rebuild Track A from a cleaner brief**, and build a fresh `v(N+1)` from scratch. |
| **`PATCH`** | **`PATCH`** or **`PASS`** | Check for **Critic Conflict** (see Debate step below). Otherwise execute EVERY listed Critical, Major, AND high-impact Micro-Polish fix cleanly -> generate `v(N+1)` -> re-submit to BOTH critics for side-by-side regression verification. |
| **`PASS`** (>=96) | **`PASS`** (>=95) | **Verify Zero Open Micro-Polishes**: Confirm BOTH critics explicitly found `0 Critical`, `0 Major`, and `0 high-impact micro-polishes`. If both agree -> **CONSENSUS_REACHED — Freeze & Deliver!** |

### Cross-Critic Debate Protocol (When Reviewers Conflict!)
Whenever `paper-fidelity-reviewer` and `journal-aesthetics-critic` give **conflicting demands** (most common: Fidelity demands adding more equations/sub-labels/details while Aesthetics flags overcrowding and demands cleaner whitespace):
1. Main Agent **DOES NOT silently ignore one critic**.
2. Main Agent drafts a **Concrete Compromise Design Proposal** (e.g., *"Keep the macro box ultra-clean with concise 3-word English title, move the loss formula into a subtle hairline callout beneath the arrow, or split the complex sub-block into a dedicated clean zoom-in inset"*).
3. Main Agent sends this exact trade-off proposal to **BOTH critics simultaneously via `send_message`**:
   - Tells Fidelity Critic what Aesthetics Critic objected to and asks: *"Does this compromise preserve 100% technical fidelity?"*
   - Tells Aesthetics Critic what Fidelity Critic requires and asks: *"Does this compromise preserve Q1 whitespace and visual hierarchy?"*
4. Once both critics ratify the consensus design (1 quick turn), Main Agent renders `v(N+1)` and submits it for final verification!

---

## 3. Track Escalation & Anti-Loop Engineering Guardrails

1. **No Endless Patching on Track A (`generate_image`)**:
   - Raster image editing accumulates blur and randomly mutates previously fixed text.
   - Rule: On Track A, allow at most **1–2 localized patches** on a strong layout, OR **1 full rebuild** from a cleaner blueprint.
   - If Track A still fails spelling, math notation, or pixel-level alignment/font micro-polish after 2 attempts -> **ESCALATE TO TRACK C (`scripts/render_svg_pub.py`)**! Programmatic SVG rendered via headless Chromium at 3x Retina delivers **100% deterministic typography, exact font-size control, exact HEX color consistency, zero regressions, and crisp 600 DPI lossless PNG (PDF only if requested)**!
2. **Honesty Over Fake Perfection**:
   - Typical target: reach `CONSENSUS_PASS` (both >= 95/100) within **2–4 rounds** (hard ceiling: 5 rounds so execution stays practical).
   - If a subtle trade-off still remains after 5 rounds, NEVER disguise it behind a confident "frozen final summary." Present the exact critic scores, what was refined, and the exact trade-off transparently to the user.
