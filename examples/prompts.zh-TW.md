# 範例 prompt

[English](prompts.md) | 正體中文

複製一段，把路徑換成你自己的。範例用 Codex 的 `$academic-figures`；在 Claude Code、Cursor 和 GitHub Copilot 改成 `/academic-figures` 開頭，其他 agent 直接在句子裡寫出 skill 名稱就好。

好的 prompt 會給 agent 三樣東西：這張圖要說明什麼、它可以核對的來源，以及圖會放在哪裡、多大。

## 規劃一章要用的圖

```text
用 $academic-figures 規劃第 3 章要用的圖。來源：drafts/chapter3.md、src/ 和 results/。
這些圖會放進碩士論文（內文寬度 150 mm）。替每張圖寫出它要回答的問題、圖上要放什麼，
以及每個元素的來源。先不要畫。
```

## 規劃模型或方法架構圖

```text
用 $academic-figures 根據 paper/method.tex 和 src/model/ 規劃方法總覽圖，放進論文，寬 178 mm。
寫出繪圖說明：哪些部分是新的、哪些沿用現有的，子圖怎麼安排，哪些區塊會重複，
哪些路徑和 loss 只在訓練時用，以及每種顏色和符號代表什麼。先不要畫。
```

## 幫現有的圖找來源

```text
用 $academic-figures 拿 figures/fig4.drawio 對照 paper/method.tex 和 src/train.py。
每個方框、箭頭、數字和公式都列出來源。找不到來源，或來源寫法不一致的，另外列出來。
```

## 用最終尺寸驗收匯出的圖

```text
用 $academic-figures 把 figures/fig3.pdf 當成 88 mm 單欄圖檢查，看標籤、箭頭、單位和對比，
並把每個數字跟 results/metrics.csv 對一次。
```

## 檢查簡報裡的圖

```text
用 $academic-figures 以播放尺寸檢查 slides/defense.pptx 裡的圖。確認坐在教室後排也看得清楚、
用詞跟論文一致，而且同一種顏色在每一頁代表同一件事。
```

## 拆開太擠的圖

```text
用 $academic-figures 看 figures/overview.drawio。它在 150 mm 寬時太擠了。
請提出一張總架構圖和幾張細部圖，標出每張細部圖在總圖的位置，並讓兩邊的輸入和輸出對得起來。
```

## 同一張圖做論文版和簡報版

```text
用 $academic-figures 替 figures/pipeline.svg 規劃論文版和 16:9 簡報版。
顏色、符號和用詞保持一致，並說明兩個版本各自拿掉或放大了什麼。
```

## 準備研究會議用的圖

```text
用 $academic-figures 規劃明天跟指導教授開會要用的草圖，主題是資料清理這一步。
圖上要看得出我卡在哪裡、還有哪些事還沒決定。我還沒確認的地方都標出來。
```

## 搭配繪圖 skill

```text
用 $academic-figures 根據 paper/method.tex 規劃方法總覽圖並寫好繪圖說明，再用 $drawio-research-skill 照說明畫出來。
匯出後，用 $academic-figures 以 150 mm 寬驗收。
```
