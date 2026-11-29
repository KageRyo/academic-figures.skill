# Flowchart Conventions

Use these shapes for processes with steps and decisions. For system, model, or method architecture, see [Architecture and method diagrams](architecture-diagrams.md).

| Shape | Meaning | How to label it |
| --- | --- | --- |
| Oval | Start or end | Write "Start", "End", or a clear end state. |
| Rectangle | Action or processing step | Start with a verb that describes the action. |
| Diamond | Decision | Write the decision question inside the shape. Label the two branches "Yes" and "No". |
| Parallelogram | Input data | Name the input data. |
| Cylinder | Database | Name the database or table. |
| Document shape with a wavy bottom | Output file | Give the file name or identify the output. |

Run the main path from left to right or top to bottom. For loops or exception paths, show which step they return to and when they end. Put each branch label beside its outgoing line. Write all labels, including branch labels, in the language of the deliverable. Leave room for lines to avoid text and unrelated boxes.

Use connectors that attach to shapes at both ends. Point each arrow at the shape that receives the data or runs next. If the chart shows both data flow and control flow, use line styles or short labels to tell them apart. Move the shape at either end while editing and check that the connector follows it. Check arrow directions and endpoints in the export.

## Decision Branch Example

This fictional fragment answers "Where does the data go after the field check?"

- Write "Are all required fields present?" in the diamond.
- Point the "Yes" arrow at the "Clean fields" rectangle.
- Point the "No" arrow at the "List missing fields" rectangle. If the source confirms that the step produces a file, connect the rectangle to a wavy-bottom document shape labeled "Missing fields list".
