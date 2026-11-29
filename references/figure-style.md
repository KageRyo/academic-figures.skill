# Figure Style for Papers

## Layout and Color

- Use a white background by default. In flowcharts, give shapes white fills and thin gray borders, use thin gray connectors with small arrowheads, and keep standard shapes such as ovals and diamonds where their meanings apply. In architecture, model, and method figures, pale fills that show each module's role are common. See [Architecture and method diagrams](architecture-diagrams.md). Use consistent font sizes, line widths, and spacing for objects of the same type.
- To separate groups in one figure, such as training, deployment, and evaluation, use very pale backgrounds or thin dashed outlines. Label them `(a)`, `(b)`, and `(c)` in reading order. Use the same labels in the caption. This layout is common in methods overviews for conference papers.
- Make the part the figure is about stand out the most, such as the new method or the step in focus. Give it the strongest color, or a dark fill with white text, and keep reused or background parts neutral. Wherever the same module appears again, use the same color or a lighter shade of it so readers can match it at a glance.
- Use color to show categories, states, or the part in focus. Give each color the same meaning across the set of figures. Also mark key differences with text, line styles, marker shapes, or position so they remain clear in grayscale.
- Remove gradients, shadows, emoji, and decorative animations. Avoid using the same pastel card with rounded corners for every block in a slide deck. Animate slides only when a complex process needs a step-by-step explanation. Make the complete state viewable as a static figure.
- Use small icons only where they help identify an object. Choose single-color icons with an open license, such as Lucide. Lucide mainly uses the ISC license. Icons that come from Feather use the MIT license. Check the terms for the chosen icons and keep the required license information. [Lucide license](https://lucide.dev/license)

## Tables and Data Figures

- Use a table when readers need to look up exact values. To show a trend, distribution, or difference, choose a plot that shows that relation directly.
- Use a three-line table (`booktabs`). Place horizontal rules at the top, below the column headings, and at the bottom. Leave out vertical grid lines. Put units in the column headings or a table note. Align numbers within each column and choose precision based on the source and purpose.
- Keep variable names, units, and any conditions needed for comparison in the axes, legend, or caption. If the plot shows an interval, explain what it represents.

## Versions of the Same Figure

| Use | Details to keep |
| --- | --- |
| Thesis or paper | Lay out the figure at the target column width. Use the caption to explain the terms, conditions, and interval definitions needed to read it. |
| Academic slides | Enlarge the labels you will use. Omit implementation details you can explain aloud. Keep axes, units, and comparison conditions readable. |
| Research meeting (lab or advisor meeting) | Keep the nodes for discussion, any sticking points, and decisions still open. Mark information that needs checking directly on the draft. |

Export the thesis or paper version and the slide version as separate files. Keep color meanings, symbols, fonts, and terms consistent. If the figure is hard to read at a smaller size, adjust the layout or split it so the text and lines stay clear at the target size.
