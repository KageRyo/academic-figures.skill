# 完整範例：野外調查紀錄

[English](README.md) | 正體中文

這個範例用一個虛構的小專案，從頭到尾跑一次這個 skill。方法、程式和數字都是編的。規劃和驗收由 Codex 用 `$academic-figures` 完成，圖再依照規劃，用 [figures/](figures/) 裡的 Python 程式畫出來。

範例檔案和圖上的文字是英文，因為這些圖假設要放進英文論文。用中文寫的論文，圖上的文字就會是中文。

## 1. 來源

| 檔案 | 內容 |
| --- | --- |
| [inputs/method.md](inputs/method.md) | 方法章節 3.2 和 3.3 |
| [inputs/pipeline.py](inputs/pipeline.py) | 資料處理程式，版本 0.3.1 |
| [inputs/results/metrics.csv](inputs/results/metrics.csv) | A 到 D 四個批次的完整率 |

這些來源故意互相矛盾：方法章節列了四個必填欄位，包含 `observer`，程式卻只檢查三個。skill 應該把矛盾指出來，而不是自己挑一邊。

## 2. 規劃

給 Codex 的 prompt：

```text
Use $academic-figures to plan the figures for sections 3.2 and 3.3 of this project. Sources:
inputs/method.md, inputs/pipeline.py and inputs/results/metrics.csv. The figures go into a thesis
chapter (text width 150 mm) and one 16:9 defense slide. For each figure, write the question it
answers, what goes on it, and the source of each element. Do not draw yet. Save the plan as plan.md.
```

產出是 [plan.md](plan.md)：三張論文圖和一張簡報。每張圖先寫出它要回答的問題，圖上每個元素都標了檔案和行號。`observer` 的矛盾被列成待確認事項；在有人確認規則之前，欄位檢查的細部圖會標成「v0.3.1 的實作」。

## 3. 照規劃畫出的圖

**圖 1**：一批調查紀錄怎麼變成輸出檔和評估結果？

![圖 1：紀錄處理與評估總圖](figures/fig1-overview.png)

圖說大意：*一個調查批次的紀錄處理與評估流程。一個批次是一次野外調查的觀測紀錄，存成 `data/raw/<batch>.csv`。通過欄位檢查的紀錄會先清理（去掉多餘空白、日期轉成 ISO 8601、物種名稱轉成代碼），再寫到 `data/clean/<batch>.csv`；沒通過的寫到 `data/missing/<batch>.csv`。評估步驟替每個批次在 `results/metrics.csv` 寫一列。*

規劃原本把檔案路徑寫在圖形裡。為了在 150 mm 寬時還看得清楚，路徑改寫進圖說。

**圖 2**：一筆讀進來的紀錄，要送去清理還是缺漏清單，由什麼決定？

![圖 2：欄位檢查細部圖，右上角是圖 1 的縮圖](figures/fig2-field-check.png)

右上角的縮圖用紅框標出這張細部圖在圖 1 的位置。虛線框把欄位清單的矛盾留在草稿上，等確認後再拿掉。

**圖 3**：A 到 D 四個批次的完整率差多少？

![圖 3：各批次完整率](figures/fig3-completeness.png)

圖說大意：*各調查批次的完整率，來自圖 1 的「Evaluation」步驟。完整率＝通過欄位檢查的紀錄數 ÷ 同一批次的全部輸入紀錄數，以百分比表示。括號內是通過筆數／輸入筆數。*

**圖 4**：圖 3 的簡報版。字放大，定義直接寫在投影片上，最高和最低的批次用粗體標出來。

![圖 4：口試投影片](figures/fig4-slide.png)

## 4. 驗收一張草稿

這裡先故意做了一張帶常見問題的圖 3 草稿（[draft_completeness.py](figures/draft_completeness.py)）。給 Codex 的 prompt：

```text
Use $academic-figures to review figures/draft-fig3.png as Figure 3 of the thesis, printed
150 mm wide. Check it against plan.md and inputs/results/metrics.csv. Save the review as
review.md, with each problem, where it is, and how to fix it.
```

| 草稿 | 驗收後 |
| --- | --- |
| ![圖 3 草稿](figures/draft-fig3.png) | ![驗收後的圖 3](figures/fig3-completeness.png) |

驗收結果 [review.md](review.md) 把埋進去的問題全部抓到了：

- D 批次打成 86.3%，CSV 寫的是 83.6%（92/110）。
- 座標軸從 0.8 開始，讓差距看起來比實際大。
- 90% 目標線沒有來源，紅綠配色又是照這條線分的。
- 標題「Data quality」比實際的指標範圍大，座標軸也沒有名稱和單位。
- 標籤沒有列出筆數。
- 5 pt 的字印成 150 mm 寬時太小。

它也提醒圖說要定義完整率、對回圖 1 的「Evaluation」步驟，並把 `observer` 的矛盾維持在待確認。

## 重新產生這些圖

```sh
pip install matplotlib
cd figures
python make_diagrams.py       # 圖 1、圖 2，輸出 SVG
python plot_completeness.py   # 圖 3、圖 4，輸出 SVG 和 PNG
python draft_completeness.py  # 帶問題的草稿
```

圖 1、圖 2 的 PNG 預覽是用 CairoSVG 從 SVG 轉出來的。
