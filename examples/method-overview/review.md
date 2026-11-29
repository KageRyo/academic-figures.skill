# Review: `figures/draft-fig2.png` as Figure 2 (174.6 mm wide)

Checked against `plan.md` and `inputs/method.md`, `inputs/model.py` and `inputs/base.yaml` (no version or commit, read on 2026-11-29, so line numbers refer to the files as they are now). Text, sizes and fonts were checked in `figures/draft-fig2.svg`, which is the source of the PNG. The PNG is 2062 × 543 px. That is 300 dpi at 174.6 × 46 mm, so it was viewed at its print size.

Locations give the part of the figure, its position in mm from the top-left corner at print size, and the SVG line.

## Verdict

Not ready. The draft is a flowchart of panel (a) only. It has three numbers or symbols that contradict the sources (items 1–3), and it does not answer the plan's question, "How does CMFA fuse a text prompt into frozen image features to produce a mask?" (`plan.md:9`): the inside of a fusion block is missing, nothing shows which parts are frozen, and CMFA looks like every other box. Fix items 1–5 even in a quick patch. Items 6–13 change the diagram type and layout, so it is faster to redraw from the brief in `plan.md` §1–2 than to edit this SVG.

What already matches: the width (174.6 mm), the white background, one line width (0.25 mm) and one arrowhead style throughout, the order image encoder → CMFA → reshape → mask decoder (`inputs/model.py:39-46`), the encoder names (`inputs/base.yaml:2-3`, `inputs/method.md:5`) and the 0.5 threshold (`inputs/base.yaml:10`, `inputs/method.md:27`). An editable SVG source exists.

## A. Content that contradicts the sources

### 1. Image tokens have the wrong channel count

- **Where:** bottom row, third box, "Image tokens F / 32×32×512" (x 57–75, y 25–35 mm); `figures/draft-fig2.svg:20`.
- **Problem:** image tokens have 768 channels (`inputs/method.md:5`; `inputs/model.py:39`, `B x 1024 x 768`; `plan.md:31`, `plan.md:74`). 512 is the width of the CLIP text tokens before the projection (`inputs/method.md:5`; `inputs/model.py:30`).
- **Fix:** write "32 × 32 × 768".

### 2. The number of fusion blocks is fixed at 3, but the sources disagree

- **Where:** CMFA box, third line, "Fusion blocks ×3" (x 78–102, y 23–37 mm); `figures/draft-fig2.svg:24`.
- **Problem:** `inputs/method.md:9` says 3 blocks, `inputs/base.yaml:5` says `depth: 4`, and `inputs/model.py:31,52` builds the stack from the config, so the code as given runs 4. The plan keeps N open until the author decides (`plan.md:14`, `plan.md:76`, `plan.md:92`).
- **Fix:** draw one fusion block with copies stacked behind it and the label "× N". Leave N open in the caption until the author confirms which value produced the reported results and corrects the other source.

### 3. Wrong operator symbol (⊗ instead of ⊙), and it is never defined

- **Where:** CMFA box, second line, "(cross-attn ⊗ g)"; `figures/draft-fig2.svg:23`.
- **Problem:** Eq. 2 multiplies element by element, written ⊙ (`inputs/method.md:13`; `inputs/model.py:19`, `g * attn`). The plan says ⊙, not ⊗ (`plan.md:16`). Readers often take ⊗ as an outer or Kronecker product. The line also squeezes Eq. 2 into a phrase that leaves out the residual addition and what the gate reads, and neither ⊗ nor g is explained anywhere in the figure.
- **Fix:** remove this line from the CMFA box. Show the product as a small ⊙ circle inside panel (b) (item 6), and define ⊙ and g in the caption as in `plan.md:88`.

### 4. The loss label drops λ and the equation number

- **Where:** top right, "Dice + BCE / loss" (x 157–173, y 9–17 mm); `figures/draft-fig2.svg:35-36`.
- **Problem:** the loss is ℒ_Dice + λℒ_BCE with λ = 0.5 (`inputs/method.md:25`; `inputs/base.yaml:8`; `inputs/model.py:59`). "Dice + BCE" reads as equal weights. The plan asks for "ℒ_Dice + λℒ_BCE (Eq. 3)" (`plan.md:41`).
- **Fix:** label the loss "ℒ_Dice + λℒ_BCE (Eq. 3)", set as math, and give λ = 0.5 in the caption.

### 5. The loss is fed from the wrong point, and the upsampling step is missing

- **Where:** arrow from "Mask decoder" into "Training?" and the "Yes" branch up to the loss (x 140–157, y 13–30 mm); `figures/draft-fig2.svg:47-48`.
- **Problem:** the mask decoder outputs logits at H/4 × W/4 (`inputs/method.md:19`; `inputs/model.py:46`). These are upsampled to H × W (`inputs/model.py:47`), and the loss compares those full-size logits, before the sigmoid, with the ground-truth mask (`inputs/method.md:27`; `inputs/model.py:55-58`). The draft has no upsampling step, so the loss appears to take the H/4 × W/4 decoder output. The plan draws the loss branch from the upsampled logits (`plan.md:38`, `plan.md:52`).
- **Fix:** add the "bilinear ↑" step after the mask decoder (item 7), and start the training-only branch to the loss from its output, before σ.

## B. Parts of the plan that are missing

### 6. Panel (b), the inside of one fusion block, is missing

- **Where:** the whole figure. There is one panel, no (a) or (b) labels, and the canvas is 46 mm tall (`figures/draft-fig2.svg:1`).
- **Problem:** the plan puts (b) below (a) (`plan.md:11`, `plan.md:54-67`). The fusion block is the contribution (`inputs/method.md:9-15`; `inputs/model.py:15-20`), and without it the figure cannot show *how* CMFA fuses text into the image tokens. Missing: LN on F only; cross-attention with Q from LN(F) and K, V from T without LN; mean → T̄; Ⓒ of F (before LN) and T̄ → W_g → σ → g; ⊙; ⊕ with the first residual line to F′; LN → FFN → ⊕ with the second residual line to F″.
- **Fix:** add panel (b) under (a), with its border in the CMFA accent color and thin, solid, light-gray zoom lines from the CMFA stack (`plan.md:12`, `plan.md:16`). Label the panels (a) and (b) to match the caption. Raise the height to about 70–80 mm, which the author still has to confirm (`plan.md:10`). After drawing, trace b3, b5 and both residual lines against `inputs/model.py:16-20` (`plan.md:67`, `plan.md:101`).

### 7. Steps and shapes missing from panel (a)

- **Where:** the top row between "CLIP text encoder" and CMFA (arrow labeled "text tokens", x 52–86, y 7–23 mm; `figures/draft-fig2.svg:11-12`); between "Mask decoder" and the diamond (`figures/draft-fig2.svg:47`); the input and output nodes (`figures/draft-fig2.svg:14`, `figures/draft-fig2.svg:41`); "Reshape" (`figures/draft-fig2.svg:26`).
- **Problem:** compared with `plan.md` §2, the draft leaves out:
  - the text projection "Linear 512→768", one of the three trained parts (`plan.md:33`; `inputs/method.md:5,23`; `inputs/model.py:30`);
  - the text tokens T as a row labeled "L × 768". The draft has only the lowercase arrow label "text tokens", with no symbol T (`plan.md:34`; `inputs/model.py:40`);
  - the decoder output "H/4 × W/4" and the "bilinear ↑" step to H × W (`plan.md:37-38`; `inputs/method.md:19`; `inputs/model.py:46-47`);
  - the shapes "H × W × 3" on the image and "H × W" on mask M (`plan.md:28`, `plan.md:39`; `inputs/method.md:5`);
  - "32 × 32" on the reshape step (`plan.md:36`; `inputs/method.md:19`).
- **Fix:** add each element with the label given in `plan.md` §2. Draw reshape, bilinear ↑ and σ, > 0.5 as small steps, not full-size module boxes.

### 8. The text tokens reach CMFA once, from above, instead of every block from below

- **Where:** the text arrow enters the top edge of the CMFA box once (x 86, y 23 mm); `figures/draft-fig2.svg:11`. The text path is the top row.
- **Problem:** every block receives the same T (`inputs/method.md:9`; `inputs/model.py:41-42`). The plan draws one orange line under the stack with a tap into each block, and brings the text path in from a row *below* the image path (`plan.md:11`, `plan.md:49`).
- **Fix:** once CMFA is a stack (item 2), move the text path below the image row and run the orange T line under the stack with a short tap into each block. If the author prefers the text path above, record that change in `plan.md`.

## C. Diagram type and visual encoding

### 9. Drawn as a flowchart, with a "Training?" decision the method does not have

- **Where:** diamond "Training?" with "Yes"/"No" branches (x 143.5–156.5, y 23.5–36.5 mm; `figures/draft-fig2.svg:30-31`, `figures/draft-fig2.svg:48-51`); parallelograms "Text prompt", "Image", "GT mask" (`figures/draft-fig2.svg:5`, `:13`, `:32`); document shape "Mask M" (`figures/draft-fig2.svg:40`).
- **Problem:** the plan asks for a model architecture, not a flowchart (`plan.md:10`). The model makes no decision at run time. Training adds a loss to the same forward pass, and inference applies σ and a threshold (`inputs/method.md:23-27`; `inputs/model.py:55-64`). The diamond suggests a branch that does not exist in the code. The parallelograms and the document shape are flowchart input/output symbols, where the plan asks for an image thumbnail, the prompt as a short phrase, and mask thumbnails (`plan.md:28-29`, `plan.md:39-40`). The "Yes" label also sits only about 0.3 mm from its branch line in the PNG.
- **Fix:** delete the diamond and the Yes/No labels. Keep the inference path solid: logits → σ, > 0.5 → M. Draw the training branch dashed (item 10). Replace the flowchart shapes with an image thumbnail, the prompt phrase and mask thumbnails. The sample pair is still open (`plan.md:93`), so use placeholders and mark them clearly until the author supplies a pair that may be published.

### 10. Training-only parts are drawn solid, like the inference path

- **Where:** "GT mask", the loss box and their arrows, top right (`figures/draft-fig2.svg:32-36`, `:48`, `:52`).
- **Problem:** the plan uses dashed lines for training-only parts and nothing else (`plan.md:15-16`, `plan.md:40-41`, `plan.md:52`). In the draft only the diamond separates training from inference. "GT" is also never spelled out.
- **Fix:** give the ground-truth mask and the loss dashed outlines and dashed arrows, and keep every other line solid. Write "Ground-truth mask", or define GT in the caption.

### 11. Frozen and trained parts are not marked

- **Where:** every module box has the same white fill and gray border (`figures/draft-fig2.svg:7`, `:15`, `:21`, `:27`).
- **Problem:** both encoders are frozen (`inputs/method.md:5`; `inputs/model.py:28-29`). The text projection, CMFA and the mask decoder are trained (`inputs/method.md:23`). The plan asks for gray encoders with a snowflake icon, a flame icon on trained parts, and a legend (`plan.md:12`, `plan.md:16`). Nothing in the draft says which parts are frozen, and that is half of the plan's question.
- **Fix:** add the snowflake and flame icons (single color, Lucide, ISC license) and a small legend, and give the encoders a neutral gray fill.

### 12. CMFA does not stand out, and no color shows roles

- **Where:** CMFA box (`figures/draft-fig2.svg:21-24`) and the whole figure, which is gray lines on white.
- **Problem:** CMFA differs from the other boxes only by being a few millimeters larger (24 × 14 mm against 22 × 10 mm for the encoders). Its fill, border and text match "Reshape". The plan gives CMFA a dark accent fill with white text, blue for image tokens and features, and orange for text tokens (`plan.md:12`, `plan.md:16`).
- **Fix:** apply the plan's colors. Then view the figure in grayscale and in a color-vision-deficiency simulation: CMFA should be seen first, and dashed and solid lines should stay easy to tell apart (`plan.md:102`).

### 13. Image tokens are drawn as a module box, text tokens only as an arrow label

- **Where:** "Image tokens F" box (`figures/draft-fig2.svg:18-20`) and the "text tokens" label (`figures/draft-fig2.svg:12`).
- **Problem:** data looks the same as the encoders and the decoder, and the two token types are drawn in two different ways. The plan draws F as a blue grid and T as an orange row (`plan.md:31`, `plan.md:34`).
- **Fix:** draw F as a small blue grid labeled "32 × 32 × 768" and T as an orange row labeled "L × 768". Say in the caption that the number of squares is only an illustration.

## D. Text at 174.6 mm

### 14. All text is 4.5 pt, in one size

- **Where:** every label; `font-size="1.6"` in mm units in `figures/draft-fig2.svg:6-41`.
- **Problem:** 1.6 mm is 4.5 pt at print size. In the PNG, "Reshape" measures about 1.35 mm from the top of the R to the bottom of the p. The plan asks for nothing below about 6 pt and for two or three sizes (`plan.md:17`, `plan.md:100`).
- **Fix:** use at least 2.12 mm (6 pt) for shapes and small steps and about 2.5 mm (7 pt) for module names. Resize the boxes to fit. The extra height from item 6 gives room.

### 15. Two font families, and math set as plain text

- **Where:** the "(cross-attn ⊗ g)" line uses `font-family="DejaVu Sans"` (`figures/draft-fig2.svg:23`) and looks wider than the rest in the PNG. All other text uses "Arial, Helvetica, 'Liberation Sans'". F, g and M are plain upright letters (`figures/draft-fig2.svg:19`, `:23`, `:41`).
- **Problem:** the plan asks for one sans-serif family and for F, T, T̄, g, F′, F″, ℒ and λ set as math (`plan.md:17`). The SVG names system fonts and embeds none, so other machines may render it differently. On the machine used for this review, Arial resolves to DejaVu Sans.
- **Fix:** use one font family for all labels, set the symbols in italic math (LaTeX or a math font), and export a PDF with embedded fonts.

## E. Delivery

### 16. Only a PNG export, no PDF at 174.6 mm

- **Where:** `figures/draft-fig2.png` (raster, 300 dpi) next to `figures/draft-fig2.svg`.
- **Problem:** the plan asks for the editable source and a PDF export at 174.6 mm (`plan.md:19`). The figure has not been placed in the CVPR template (`plan.md:100`).
- **Fix:** after the fixes, export a vector PDF at 174.6 mm, place it in the CVPR template and view it at 100%.

## Checks still open

- Viewing the figure in the CVPR template at 100% (no template or PDF export yet).
- Grayscale and color-vision-deficiency checks. The draft has no color, so these only make sense after item 12.
- Tracing the panel (b) arrows against `inputs/model.py:16-20`, once (b) exists.
- Author decisions from `plan.md` §5: N (3 or 4), a sample image, prompt and mask that may be published, the meaning of L, the figure height, and a pinned commit for the sources before the final number check.
