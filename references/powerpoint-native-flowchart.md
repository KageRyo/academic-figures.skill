# PowerPoint 原生流程圖最小範例

這段虛構的流程片段示意「檢查資料後，接著做什麼？」在已有 `python-pptx` 的環境執行程式，會在目前目錄產生 `flowchart-example.pptx`。兩個長方形、文字和箭頭都能在 PowerPoint 裡編輯。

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


check = add_step("檢查資料", 3)
organize = add_step("整理欄位", 13)
center_y = check.top + check.height // 2
connector = slide.shapes.add_connector(
    MSO_CONNECTOR.STRAIGHT,
    check.left + check.width, center_y,
    organize.left, center_y,
)
# 長方形的連接點：3 是右側中央，1 是左側中央。
connector.begin_connect(check, 3)
connector.end_connect(organize, 1)
connector.line.color.rgb = ink
connector.line.width = Pt(1)

# python-pptx 的 LineFormat 沒有箭頭設定，直接設定連接線末端的 DrawingML。
arrow = OxmlElement("a:tailEnd")
arrow.set("type", "triangle")
connector._element.spPr.ln.append(arrow)

presentation.save("flowchart-example.pptx")
```

`begin_connect()` 和 `end_connect()` 會寫入兩端的圖形 ID 與連接點索引。範例使用兩個長方形。換成菱形等其他圖形時，先確認連接點索引，再打開檔案拖動兩端的圖形。這兩個 API 仍屬實驗性，非長方形的連接點可能對不準。[python-pptx 圖形與連接線 API](https://python-pptx.readthedocs.io/en/latest/api/shapes.html#connector-objects)

範例透過內部 XML 介面加入 `a:tailEnd`。改用其他版本的套件後，重新產檔並確認箭頭指向第二個方框。驗收時在 PowerPoint 分別移動兩個方框，確認各自的線端仍黏在圖形上。[Microsoft Open XML 的 `TailEnd` 文件](https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.drawing.tailend?view=openxml-3.0.1)
