# Architecture and Method Diagrams

Read this before planning a figure that shows how a system, model, or method works. [Flowchart conventions](flowchart-conventions.md) suit step-by-step processes with decisions. Most architecture and method figures in papers use a different visual language, described here.

## Pick the Diagram Type

| Type | What the reader should learn | Main visual parts |
| --- | --- | --- |
| Flowchart | Which steps run, in what order, and where the path branches. | Standard flowchart shapes and labeled branches. |
| System architecture | Which components exist, how they connect, and where data is stored. | Components grouped by layer or machine, data stores, and labeled interfaces. |
| Model architecture | How inputs become outputs through modules, and what changes along the way. | Inputs, token rows or feature maps, modules, stacked layers, operators, and outputs. |
| Method overview | How the stages of a method fit together, often in training and in inference. | Stages in labeled groups, the model inside them, losses, and data paths. |
| Mechanism schematic | One idea, difference, or effect, often compared with a baseline. | Side-by-side or before-and-after panels with the same layout. |

Give each panel one type. Do not draw a model as a flowchart. In a flowchart a diamond means a decision and a parallelogram means input data, and most models have neither. If the source does describe a decision, such as an early exit, draw it as one.

## Visual Vocabulary

Draw the objects instead of writing sentences in boxes. Draw only what the source supports.

| Object | How to draw it | Keep it accurate |
| --- | --- | --- |
| Input sample | A small image, text snippet, waveform, or table crop. | Use samples you are allowed to show. Say in the caption when they are only examples. |
| Tokens or a sequence | A row of small squares, with one color per token type. | The number of squares is only an illustration unless the source gives it. |
| Feature map or tensor | A flat grid or a thin block, with its shape (such as H × W × C) beside it. | Write the shape only when the source gives it. |
| Module | A box with a short name. Modules of the same kind share one color. | Use the name the paper uses. |
| Repeated layers | One block with copies stacked behind it and a "× N" label. | Take N from the source, or define N in the caption. |
| Operation | A small circle with a symbol, such as ⊕ for addition, ⊗ for multiplication, and Ⓒ for concatenation. | Papers use ⊗ for different products. Define every symbol in a legend or the caption. |
| Frozen or trained parameters | A small snowflake or flame icon, or a hatched or solid fill, explained in a legend. | Check which parameters the code actually updates. |
| Parts used only in training | Dashed lines, or a pale band labeled "Training", for losses, targets, and teacher models. | Keep the inference path in solid lines. |
| Loss | The loss name, with a line from each thing it compares. | Cite the equation number or the code that computes it. |
| Skip or residual connection | A thinner line that runs around the block it skips. | Draw it only where the source has one. |
| State or memory | A row of slots that carries over between steps, with a line back to where it is read. | Show where it is written and where it is read. |

Set math as math, with LaTeX, the PowerPoint equation editor, or SVG text in a math font. Do not type `x_t` as plain text.

## Layout

- Pick one main direction. Left to right fits most pipelines, and top to bottom fits deep stacks. Keep the main path on a straight line, and bring side inputs such as conditions, prompts, or queries in from above or below.
- Group stages with pale background bands or thin dashed outlines, and label each group. If dashed lines already mark training-only parts, group with pale bands so a dash keeps one meaning. Align objects of the same kind and space them evenly.
- In a paper, an overview and its details often share one figure: the overview as panel (a) across the full width, and zoomed-in modules as (b) and (c). Link each zoomed-in panel to its module with the same color and a thin callout or dashed lines.
- Show training and inference as two rows that keep shared modules in the same position, or as one diagram with the training-only parts dashed.
- For a comparison, such as this work against a baseline or a teacher against a student, mirror the layout so that the same position means the same part.
- Use one font family and two or three text sizes. Check them at the final size.

## Color and Emphasis

- Color by role: one color per kind of part, such as encoder, decoder, condition, or data type. Use pale fills with a darker border in the same color and dark text. Three to five role colors are usually enough.
- Make the contribution the first thing a reader sees. Give the new module or step the strongest color or a dark fill, and draw reused or pretrained parts in neutral gray.
- Keep each color's meaning the same across the paper figures and the slides. Pair each color difference with a label, line style, or shape so it still reads in grayscale.

## How Much Detail

A good paper figure looks full because every shape means something, not because the boxes hold long text.

- Label with short noun phrases. Move definitions, settings, and implementation details to the caption or the main text.
- Replace repeated boxes with a stack, an array, or "× N".
- Every small shape stands for something in the source. If an area looks empty, rearrange or tighten the layout instead of adding parts.
- If text or symbols get too small at the final size, split the figure into panels or move a module to a detail figure.

## Drawing Brief

Fill this in before drawing, and give it to whoever draws the figure, whether a person or a drawing skill. Mark unknown items as open instead of guessing.

| Field | What to write |
| --- | --- |
| Question | The one sentence the figure answers. |
| Type and size | The diagram type, where the figure goes, and its final width, for example 178 mm across two columns. |
| Direction and panels | The reading direction and what each panel, (a), (b), and so on, shows. |
| Contribution | Which parts are new in this work and which are reused or pretrained. |
| Inputs and outputs | What enters and what leaves, with the data shapes the source gives. |
| Repeated parts | Which parts repeat, how many times, and the source of that number. |
| Training and inference | Paths used only in training, frozen and trained modules, and each loss. |
| Colors, lines, and symbols | What each color, line style, and operator symbol means. |
| Reference figures | One main reference figure and, if needed, a second one for a detail. Name only figures you have opened and looked at, and say what to borrow, such as proportions, colors, or spacing. Otherwise leave this field to the drawing skill or the author. |
| Open items | Missing or conflicting sources that block part of the figure, and who decides. |

## Example Brief

In this fictional example, a segmentation method adds a fusion module between a pretrained image encoder and a pretrained text encoder, and trains only the new parts.

| Field | Entry |
| --- | --- |
| Question | How does the fusion module combine image and text features into a mask? |
| Type and size | Method overview, Figure 2 of the paper, 178 mm wide. |
| Direction and panels | (a) Left to right: the image and the text prompt, the two encoders, the fusion module, the mask decoder, and the mask. (b) The inside of one fusion block. |
| Contribution | The fusion module, in the accent color. Both encoders in gray with a snowflake icon. |
| Inputs and outputs | An image and a text prompt in, a mask out. Image tokens on a 32 × 32 grid (method §3.1). |
| Repeated parts | The fusion block repeats. The method text says 3 and `configs/base.yaml` says 4. |
| Training and inference | A dashed path from the predicted mask and the ground-truth mask to the Dice loss, used only in training. |
| Colors, lines, and symbols | Blue for image features, orange for text features, and the accent color for fusion. ⊕ for residual addition. Dashed lines for training only. |
| Reference figures | A method overview whose zoomed-in panel (b) sits under the main row. Borrow its panel layout and the size ratio between the two rows. |
| Open items | The number of fusion blocks. The author confirms which value produced the reported results before panel (b) shows "× N". |
