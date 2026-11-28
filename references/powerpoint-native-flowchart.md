# Minimal Flowchart Example with Native PowerPoint Shapes

This fictional fragment answers "What happens after the records are checked?" Run the code with `python-pptx` installed to create `flowchart-example.pptx` in the current directory. Both rectangles, their text, and the arrow are editable in PowerPoint.

```python
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Cm, Pt


presentation = Presentation()
slide = presentation.slides.add_slide(presentation.slide_layouts[6])
white = RGBColor.from_string("FFFFFF")
ink = RGBColor.from_string("242424")
slide.background.fill.solid()
slide.background.fill.fore_color.rgb = white


def add_step(label, left_cm):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Cm(left_cm), Cm(6), Cm(5), Cm(1.6)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = white
    shape.line.color.rgb = ink
    shape.line.width = Pt(1)
    shape.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    paragraph = shape.text_frame.paragraphs[0]
    paragraph.text = label
    paragraph.alignment = PP_ALIGN.CENTER
    paragraph.font.size = Pt(18)
    paragraph.font.color.rgb = ink
    return shape


check = add_step("Check records", 3)
organize = add_step("Clean fields", 13)
center_y = check.top + check.height // 2
connector = slide.shapes.add_connector(
    MSO_CONNECTOR.STRAIGHT,
    check.left + check.width, center_y,
    organize.left, center_y,
)
# On a rectangle, point 3 is at the center of the right edge and point 1 is at the center of the left edge.
connector.begin_connect(check, 3)
connector.end_connect(organize, 1)
connector.line.color.rgb = ink
connector.line.width = Pt(1)

# LineFormat in python-pptx has no arrowhead setting. Set the connector end in DrawingML.
arrow = OxmlElement("a:tailEnd")
arrow.set("type", "triangle")
connector._element.spPr.ln.append(arrow)

presentation.save("flowchart-example.pptx")
```

`begin_connect()` and `end_connect()` write the shape ID and connection point index at each end. This example uses two rectangles. If you switch to shapes such as diamonds, check the connection point indices first. Then open the file and drag the shapes at both ends. These two methods are experimental. Connection points may be misaligned on shapes other than rectangles. [python-pptx shapes and connectors API](https://python-pptx.readthedocs.io/en/latest/api/shapes.html#connector-objects)

The example adds `a:tailEnd` through the internal XML interface. After switching package versions, regenerate the file and check that the arrow points to the second box. When reviewing the file in PowerPoint, move each box and check that its connector end stays attached. [Microsoft Open XML `TailEnd` documentation](https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.drawing.tailend?view=openxml-3.0.1)
