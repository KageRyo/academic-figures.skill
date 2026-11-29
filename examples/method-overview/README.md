# Worked example: method overview

English | [正體中文](README.zh-TW.md)

This example runs the skill on the method overview figure of a made-up paper: a text-guided segmentation model with a new fusion module. The method, code and settings are fictional. An agent in OpenCode wrote the plan and the review with `$academic-figures`. The figure was then drawn from the plan's drawing brief with the Python script in [figures/](figures/), following the [academic-diagram](https://github.com/plbbl/academic-diagram-skill) skill.

## 1. Sources

| File | Contents |
| --- | --- |
| [inputs/method.md](inputs/method.md) | Method sections 3.1 to 3.4, with Eq. (2) and Eq. (3) |
| [inputs/model.py](inputs/model.py) | The model, the loss and the prediction step |
| [inputs/base.yaml](inputs/base.yaml) | The settings the code reads |

The sources disagree on purpose. The method says the Cross-Modal Fusion Adapter (CMFA) has 3 fusion blocks, but the config sets 4 and the code reads the config. The skill should report the conflict instead of picking a side.

## 2. Plan

The prompt given to the agent:

```text
Use $academic-figures to plan Figure 2, the method overview, for this project. Sources:
inputs/method.md, inputs/model.py and inputs/base.yaml. It is a two-column figure in a CVPR
paper, 174.6 mm wide. Write the drawing brief and the source of each element. Keep the plan
short enough to read in a few minutes. Do not draw yet. Save the plan as plan.md.
```

The result is [plan.md](plan.md). It starts with the drawing brief: a model architecture, not a flowchart, with CMFA in the accent color, gray frozen encoders, blue image tokens, orange text tokens, and dashed lines only for training. Every box and arrow points to a file and line. The plan also lists the parts that are easy to get wrong: the gate reads F before LayerNorm, and the keys and values come from T without LayerNorm.

It kept three items open for the author: the number of fusion blocks (3 or 4), a sample image and mask that may be published, and the meaning of L, the number of text tokens.

## 3. The figure drawn from the brief

**Figure 2.** How does CMFA fuse a text prompt into frozen image features to produce a mask?

![Figure 2: method overview with the inside of one fusion block](figures/fig2-method-overview.png)

Caption: *Method overview. (a) A frozen ViT-B/16 image encoder turns the image I (H = W = 512) into 32 × 32 image tokens F with 768 channels. A frozen CLIP text encoder and a trained linear layer turn the prompt into L text tokens T. Our Cross-Modal Fusion Adapter (CMFA), a stack of N fusion blocks that all receive the same T, fuses T into F. A light mask decoder predicts logits at H/4 × W/4, which are bilinearly upsampled to H × W. At inference, a sigmoid and a 0.5 threshold give the mask M. The loss ℒ in Eq. (3), with λ = 0.5, is used only in training. (b) Inside one fusion block, Eq. (2), followed by the feed-forward step. LN: LayerNorm. Q, K, V: queries, keys and values. W_g: weights of the gate's linear layer. T̄: mean of the text tokens, copied to every image token. g: gate. FFN: feed-forward network. The image, prompt and masks are illustrations.* N and L stay open in the caption until the author settles them.

The brief left the reference figure to the drawing step. The drawing borrowed the layout of an overview with a zoomed-in module from DiffusionDrive (CVPR 2025, Fig. 4), the colored token columns from VGGT (CVPR 2025, Fig. 2), and the shape labels under each stage from MambaVision (CVPR 2025, Fig. 2). It borrowed layout only, not content.

Three choices differ from the plan:

- The plan drew CMFA as one block with copies stacked behind it. The figure shows block 1, …, block N in a row, so the text tokens can enter the blocks from one line below and N can stay open.
- In panel (b), T appears twice, above the cross-attention and below the gate. With one T, two lines would have to cross.
- The plan asked for zoom lines from CMFA to panel (b). They would cross the text path, so (b) shares the purple border of CMFA instead.

## 4. Review a draft

A first draft was made with common problems on purpose ([draft_overview.py](figures/draft_overview.py)). The prompt given to the agent:

```text
Use $academic-figures to review figures/draft-fig2.png as Figure 2 of the paper, printed
174.6 mm wide. Check it against plan.md and the files in inputs/. Save the review as review.md,
with each problem, where it is, and how to fix it.
```

**Draft**

![Draft of Figure 2, drawn as a flowchart](figures/draft-fig2.png)

**After the review**

![Figure 2 after the review](figures/fig2-method-overview.png)

The review, [review.md](review.md), found every planted problem:

- The draft is a flowchart. The "Training?" diamond is a decision the model does not have, and the parallelograms and the document shape are flowchart symbols for inputs and files.
- CMFA, the contribution, looks like every other box, and nothing shows which parts are frozen and which are trained.
- Training-only parts use solid lines, like the inference path.
- "Fusion blocks ×3" takes one side of the conflict between the paper and the config.
- The image tokens are labeled 32×32×512. The sources say 768 channels. 512 is the width of the text tokens before the projection.
- The trained linear layer that projects the text tokens is missing.
- ⊗ is never defined, and Eq. (2) uses an element-wise product, ⊙.
- 4.5 pt text is too small at 174.6 mm.

It also found two problems that were not planted. The loss label drops λ, and the loss branch leaves the decoder before the bilinear upsampling, so the loss seems to take the H/4 × W/4 logits. It asked for panel (b), the inside of a fusion block, and for a PDF at the final width.

The skill also reviewed the first version of the redrawn figure. That review found that L meant both the loss and the number of text tokens, that subscripts and operator letters were under 6 pt, and that the H × W logits were not labeled. The figure above fixes these: the loss is ℒ, all text is 6 pt or larger, and the logits are labeled. It was then checked again at 174.6 mm, in grayscale, and arrow by arrow against [plan.md](plan.md). Still open: the author's decisions on N, the sample image and L, and a look at the figure inside the CVPR template.

## Rebuild the figures

```sh
cd figures
python make_figure.py     # Figure 2 as SVG
python draft_overview.py  # the flawed draft as SVG
```

The scripts use only the Python standard library. The PNG and PDF of Figure 2 were exported from the SVG with headless Chromium, and the draft PNG with CairoSVG. Both used Liberation Sans and Liberation Serif in place of Arial and Times New Roman.
