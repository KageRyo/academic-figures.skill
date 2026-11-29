# Figure 2 plan: method overview

Status: plan only, nothing drawn yet. Sources: `inputs/method.md`, `inputs/model.py`, `inputs/base.yaml`. They have no version or commit, so the line numbers below refer to the files as read on 2026-11-29.

## 1. Drawing brief

| Field | Entry |
| --- | --- |
| Question | How does the Cross-Modal Fusion Adapter (CMFA) fuse a text prompt into frozen image features to produce a mask? |
| Type and size | Method overview drawn as a model architecture, not a flowchart. CVPR paper, Figure 2, two columns, 174.6 mm wide. Height is not set. I recommend about 70–80 mm, and the author confirms. |
| Direction and panels | (a) Full width, left to right: image and prompt, the two encoders, CMFA, mask decoder, mask. The image path is the main row, and the text path comes in from a row below. (b) Below (a), left to right: the inside of one fusion block. |
| Contribution | CMFA gets a dark accent fill with white text in (a), and the same accent is used for the border of (b). Both encoders are neutral gray with a frozen icon. The text projection and the mask decoder are trained but not new, so they get light fills with a trained icon. |
| Inputs and outputs | In: image I (H × W × 3) and a text prompt. Out: binary mask M (H × W). Shapes and their sources are in §3. |
| Repeated parts | The fusion block repeats: one block with copies stacked behind it and the label "× N". N is open: the text says 3, the config says 4. Every block gets the same T. |
| Training and inference | Frozen: image encoder, text encoder. Trained: text projection, CMFA, mask decoder. Training only (dashed): the ground-truth mask and the loss ℒ_Dice + λℒ_BCE (Eq. 3). Inference (solid): σ, then > 0.5, then M. |
| Colors, lines and symbols | Blue = image tokens and features. Orange = text tokens. Dark accent = CMFA. Gray = frozen pretrained parts. Solid dark gray = forward path. Dashed = training only, with no other meaning. Thin lines around a block = residual. ⊕ addition, ⊙ element-wise product (as in Eq. 2, not ⊗), Ⓒ concatenation, σ sigmoid. Frozen and trained icons are a single-color snowflake and flame (Lucide, ISC license) with a legend, so they still read in grayscale. Zoom lines from (a) to (b) are thin, solid and light gray, not dashed. |
| Text and math | English. One sans-serif font family. Math (F, T, T̄, g, F′, F″, ℒ, λ) is set with LaTeX. Use two or three sizes, with nothing below about 6 pt at 174.6 mm (recommendation). |
| Reference figures | None opened. The drawing step or the author picks one. |
| Tool and files | Use an editable tool (Draw.io, TikZ or SVG; the project names none). Deliver the editable source and a PDF export at 174.6 mm. A slide version, if needed later, is a separate file with the same colors and terms. |
| Open items | See §5. |

## 2. Elements and their sources

### Panel (a): nodes

| ID | Draw | Source |
| --- | --- | --- |
| a1 | Image I as a thumbnail, labeled "H × W × 3" | `inputs/method.md:5` (the sample image is open) |
| a2 | Text prompt as a short phrase | `inputs/method.md:5` (the sample prompt is open) |
| a3 | "Image encoder (ViT-B/16)", gray, frozen | `inputs/method.md:5`; `inputs/base.yaml:2`; `inputs/model.py:28-29` |
| a4 | Image tokens F as a blue grid, "32 × 32 × 768" | `inputs/method.md:5`; `inputs/model.py:39` |
| a5 | "Text encoder (CLIP)", gray, frozen | `inputs/method.md:5`; `inputs/base.yaml:3`; `inputs/model.py:28-29` |
| a6 | "Linear 512→768", pale orange, trained | `inputs/method.md:5,23`; `inputs/model.py:30` |
| a7 | Text tokens T as an orange row, "L × 768" (the number of squares is only an illustration) | `inputs/method.md:5`; `inputs/model.py:40` |
| a8 | "CMFA", accent, stacked "× N", trained | `inputs/method.md:9,23`; `inputs/model.py:31,41-42` |
| a9 | Small "reshape" step, tokens to a 32 × 32 map | `inputs/method.md:19`; `inputs/model.py:43-45` |
| a10 | "Mask decoder", trained, output "H/4 × W/4" logits | `inputs/method.md:19,23`; `inputs/model.py:32-36,46` |
| a11 | Small "bilinear ↑" step to H × W | `inputs/method.md:19`; `inputs/model.py:47` |
| a12 | Small "σ, > 0.5" step, then mask M (H × W) | `inputs/method.md:5,27`; `inputs/model.py:62-64`; `inputs/base.yaml:10` |
| a13 | Ground-truth mask, dashed outline | `inputs/method.md:27`; `inputs/model.py:55` |
| a14 | Loss "ℒ_Dice + λℒ_BCE (Eq. 3)", dashed | `inputs/method.md:25`; `inputs/model.py:55-59` |

### Panel (a): arrows (all carry data)

| From → to | Line | Source |
| --- | --- | --- |
| a1 → a3 → a4 → a8 (main row) | solid | `inputs/method.md:5`; `inputs/model.py:39,41-42` |
| a2 → a5 → a6 → a7 | solid | `inputs/method.md:5`; `inputs/model.py:40` |
| a7 → every block of a8: one line from below with a tap into each block | solid, orange | `inputs/method.md:9`; `inputs/model.py:41-42` |
| a8 → a9 → a10 → a11 (logits, H × W) | solid | `inputs/method.md:19`; `inputs/model.py:43-47` |
| a11 → a12 → M | solid | `inputs/method.md:27`; `inputs/model.py:62-64` |
| a11 → a14 and a13 → a14 (from the full-size logits, before σ) | dashed | `inputs/method.md:27`; `inputs/model.py:47,55-59` |

### Panel (b): one fusion block (Eq. 2 and the FFN step)

| ID | Draw (from → to) | Source |
| --- | --- | --- |
| b1 | Inputs: F (blue, left) and T (orange, row below) | `inputs/method.md:9`; `inputs/model.py:15` |
| b2 | F → LN → Cross-attention, as query Q | `inputs/method.md:9-11`; `inputs/model.py:11,16` |
| b3 | T → Cross-attention, as key K and value V. T gets **no** LN | `inputs/method.md:11`; `inputs/model.py:16` |
| b4 | T → "mean" → T̄, copied to every image token | `inputs/method.md:14`; `inputs/model.py:17` |
| b5 | F **before LN** and T̄ → Ⓒ → Linear W_g → σ → g | `inputs/method.md:13`; `inputs/model.py:10,18` |
| b6 | Cross-attention output ⊙ g → ⊕ with F (residual line around the attention) → F′ | `inputs/method.md:13`; `inputs/model.py:19` |
| b7 | F′ → LN → FFN → ⊕ with F′ (residual line) → F″ | `inputs/method.md:15`; `inputs/model.py:11-13,20` |
| b8 | F″ out to the next block, or to reshape after the last block | `inputs/method.md:9,19`; `inputs/model.py:41-45` |

Easy to get wrong: the gate reads F, not LN(F) (b5). K and V come from T without LN (b3). There are two separate residual lines (b6, b7).

## 3. Numbers and formulas

| Item | Where | Source | Status |
| --- | --- | --- | --- |
| H = W = 512 | caption; the figure writes H × W | `inputs/method.md:5` | Stated only in the paper. Code and config do not set it. |
| F = 32 × 32 tokens × 768 | (a) a4, (b) b1 | `inputs/method.md:5`; `inputs/model.py:39` | agree |
| Text tokens L × 512 → T = L × 768 | (a) a6–a7 | `inputs/method.md:5`; `inputs/model.py:30,40` | agree; L is not defined (open) |
| N fusion blocks | (a) "× N", caption | `inputs/method.md:9` says 3; `inputs/base.yaml:5` says 4; `inputs/model.py:31,52` reads the config | **conflict** |
| 32 × 32 map → H/4 × W/4 logits → H × W | (a) a9–a11 | `inputs/method.md:19`; `inputs/model.py:32-36,45-47` | agree (2 stride-2 layers: 32 → 128 = 512/4) |
| λ = 0.5 | caption | `inputs/method.md:25`; `inputs/base.yaml:8` | agree |
| Threshold 0.5 | (a) a12 | `inputs/method.md:27`; `inputs/base.yaml:10`; `inputs/model.py:64` | agree |
| Eq. 2: F′ = F + g ⊙ CrossAttn(LN(F), T), g = σ(W_g[F; T̄]) | (b) structure and symbols | `inputs/method.md:13-14`; `inputs/model.py:16-19` | agree |
| F″ = F′ + FFN(LN(F′)) | (b) b7 | `inputs/method.md:15`; `inputs/model.py:20` | agree (no equation number) |
| Eq. 3: ℒ = ℒ_Dice + λℒ_BCE | (a) a14 | `inputs/method.md:25-27`; `inputs/model.py:55-59` | agree |

Leave out of the figure: 8 heads (`inputs/model.py:7`, `inputs/base.yaml:6`), the FFN width and GELU (`inputs/model.py:13`), the decoder channels 256/64 and the 1×1 conv (`inputs/model.py:32-36`). Put them in the text or caption if needed.

## 4. Caption draft (defines every term and symbol)

> **Figure 2. Method overview.** (a) A frozen ViT-B/16 image encoder turns the image (H = W = 512) into 32 × 32 image tokens F. A frozen CLIP text encoder and a trained linear layer turn the prompt into L text tokens T. Our Cross-Modal Fusion Adapter (CMFA), a stack of N [open: 3 or 4] fusion blocks that all receive the same T, fuses T into F. A light mask decoder predicts logits at H/4 × W/4, which are upsampled to H × W. At inference, a sigmoid and a 0.5 threshold give the mask M. Dashed lines are used only in training, with the loss in Eq. (3) and λ = 0.5. (b) One fusion block (Eq. 2). LN: LayerNorm. FFN: feed-forward network. T̄: mean of the text tokens, copied to every image token. g: gate. ⊕ addition, ⊙ element-wise product, Ⓒ concatenation, σ sigmoid. Snowflake: frozen. Flame: trained. [Define L. Say the image is an example.]

## 5. Open items

1. **N, the number of fusion blocks.** `inputs/method.md:9` says 3 and `inputs/base.yaml:5` says 4, and the code uses the config value. The author confirms which value produced the reported results and fixes the other source. Until then the figure shows "× N" and the caption leaves N open.
2. **Sample image, prompt and ground-truth mask.** The sources include none. The author supplies one pair that may be published. This blocks thumbnails a1, a2, a13 and M.
3. **L is not defined.** It could be the prompt length or a fixed padded length. `inputs/model.py:16-17` passes no padding mask, so if the text encoder pads, T̄ and the attention also cover padding tokens (not verified; the encoder wrapper is not in the sources). The author defines L for the caption.
4. **Height, drawing tool and reference figure.** The request does not set them. Recommendations are in §1, and the author decides.
5. **Source versions.** Pin a commit before the final source check, and recheck the line numbers if the files change.

## 6. Checks after drawing

1. Export at 174.6 mm, place the figure in the CVPR template and view it at 100%. Check that no text is under about 6 pt and nothing overlaps.
2. Trace every arrow in §2 on the drawing, especially b3, b5 and the two residual lines.
3. View in grayscale and in a color-vision-deficiency simulation. CMFA should still stand out, and dashed and solid lines should be easy to tell apart.
4. Match every shape, "× N", λ and threshold to §3 of this plan, the caption and the paper's Method section.
5. Deliver the editable source and the PDF, and list any checks still open.
