# 完整範例：方法總覽圖

[English](README.md) | 正體中文

這個範例用一篇虛構論文的方法總覽圖跑一次這個 skill。論文提出一個用文字引導的影像分割模型，貢獻是一個新的融合模組。方法、程式和設定都是編的。規劃和驗收由 OpenCode 裡的 agent 用 `$academic-figures` 完成，圖再依照規劃裡的繪圖說明，搭配 [academic-diagram](https://github.com/plbbl/academic-diagram-skill) skill，用 [figures/](figures/) 裡的 Python 程式畫出來。

範例檔案和圖上的文字是英文，因為這張圖假設要放進英文論文。

## 1. 來源

| 檔案 | 內容 |
| --- | --- |
| [inputs/method.md](inputs/method.md) | 方法章節 3.1 到 3.4，含式 (2) 和式 (3) |
| [inputs/model.py](inputs/model.py) | 模型、loss 和預測步驟 |
| [inputs/base.yaml](inputs/base.yaml) | 程式讀取的設定 |

這些來源故意互相矛盾：方法章節說 Cross-Modal Fusion Adapter（CMFA）有 3 個融合區塊，設定檔卻寫 4 個，而程式讀的是設定檔。skill 應該把矛盾指出來，交給作者確認。

## 2. 規劃

給 agent 的 prompt：

```text
Use $academic-figures to plan Figure 2, the method overview, for this project. Sources:
inputs/method.md, inputs/model.py and inputs/base.yaml. It is a two-column figure in a CVPR
paper, 174.6 mm wide. Write the drawing brief and the source of each element. Keep the plan
short enough to read in a few minutes. Do not draw yet. Save the plan as plan.md.
```

產出是 [plan.md](plan.md)。開頭就是繪圖說明：這是模型架構圖，不是流程圖；CMFA 用強調色，凍結的編碼器用灰色，影像 token 用藍色，文字 token 用橘色，虛線只代表「只在訓練時用」。圖上每個方框和箭頭都標了檔案和行號。規劃也列出容易畫錯的地方：閘門讀的是 LayerNorm 之前的 F，而 key 和 value 直接來自沒經過 LayerNorm 的 T。

有三件事留給作者決定：融合區塊到底是 3 個還是 4 個、一組可以公開的範例影像和遮罩，以及文字 token 數 L 的定義。

## 3. 照繪圖說明畫出的圖

**圖 2**：CMFA 怎麼把文字提示融進凍結的影像特徵，最後產生遮罩？

![圖 2：方法總覽，下方是單一融合區塊的內部](figures/fig2-method-overview.png)

圖說大意：*方法總覽。(a) 凍結的 ViT-B/16 影像編碼器把影像 I（H = W = 512）轉成 32 × 32 個 768 通道的影像 token F。凍結的 CLIP 文字編碼器加上一層可訓練的線性層，把提示轉成 L 個文字 token T。我們的 CMFA 由 N 個融合區塊串成，每個區塊都收到同一組 T，把 T 融進 F。輕量的遮罩解碼器輸出 H/4 × W/4 的 logits，再用雙線性內插放大到 H × W。推論時經過 sigmoid 和 0.5 門檻得到遮罩 M。式 (3) 的 loss ℒ（λ = 0.5）只在訓練時使用。(b) 單一融合區塊的內部：先是式 (2)，接著是前饋網路那一步。LN：LayerNorm；Q、K、V：query、key、value；W_g：閘門線性層的權重；T̄：文字 token 的平均，複製給每個影像 token；g：閘門；FFN：前饋網路。影像、提示和遮罩都是示意。* 作者確認之前，圖說裡的 N 和 L 先保留空白。

繪圖說明把參考圖留給畫圖的步驟挑選。實際畫圖時參考了三張圖：DiffusionDrive（CVPR 2025，圖 4）的「總覽加模組放大」版面、VGGT（CVPR 2025，圖 2）的彩色 token 欄，以及 MambaVision（CVPR 2025，圖 2）在各階段下方標資料形狀的寫法。只借版面，沒有借內容。

有三個地方跟規劃不同：

- 規劃把 CMFA 畫成一個區塊、後面疊幾層，再標「× N」。實際的圖改成區塊 1、…、區塊 N 排成一列，這樣文字 token 可以從下方一條線接進各個區塊，N 也能先不填。
- (b) 裡的 T 畫了兩次，一次在 cross-attention 上方，一次在閘門下方。只畫一次的話，一定有兩條線要交叉。
- 規劃要從 CMFA 拉放大線到 (b)，但這些線會穿過文字路徑，所以改成讓 (b) 跟 CMFA 用同樣的紫色外框連起來。

## 4. 驗收一張草稿

這裡先故意做了一張帶常見問題的草稿（[draft_overview.py](figures/draft_overview.py)）。給 agent 的 prompt：

```text
Use $academic-figures to review figures/draft-fig2.png as Figure 2 of the paper, printed
174.6 mm wide. Check it against plan.md and the files in inputs/. Save the review as review.md,
with each problem, where it is, and how to fix it.
```

**草稿**

![圖 2 的草稿，畫成流程圖](figures/draft-fig2.png)

**驗收後**

![驗收後的圖 2](figures/fig2-method-overview.png)

驗收結果 [review.md](review.md) 把埋進去的問題全部抓到了：

- 草稿畫成流程圖。「Training?」菱形代表一個模型根本沒有的判斷；平行四邊形和文件形狀是流程圖用來表示輸入和檔案的符號。
- 本文的貢獻 CMFA 跟其他方框長得一樣，也看不出哪些部分凍結、哪些會訓練。
- 只在訓練時用的部分跟推論路徑一樣畫成實線。
- 「Fusion blocks ×3」直接選了論文那一邊，沒處理論文和設定檔的矛盾。
- 影像 token 標成 32×32×512，來源寫的是 768 通道；512 是文字 token 投影前的寬度。
- 少了投影文字 token 的那層可訓練線性層。
- ⊗ 沒有定義，而且式 (2) 用的是逐元素相乘 ⊙。
- 4.5 pt 的字印成 174.6 mm 寬時太小。

它還抓到兩個不是刻意埋的問題：loss 標籤漏了 λ；loss 的分支在雙線性放大之前就從解碼器拉出去，看起來像拿 H/4 × W/4 的 logits 算 loss。它也要求補上 (b) 的融合區塊內部，並輸出最終寬度的 PDF。

重畫後的第一版也用這個 skill 驗收過。它抓到 L 同時代表 loss 和文字 token 數、下標和運算符號裡的字不到 6 pt，以及 H × W 的 logits 沒有標出來。上面的圖已經修好：loss 改用 ℒ、所有文字至少 6 pt、logits 也標上了。之後又用 174.6 mm 寬看過、轉成灰階看過，也對照 [plan.md](plan.md) 一條一條追過箭頭。還沒做的：作者對 N、範例影像和 L 的決定，以及把圖放進 CVPR 範本裡實際看一次。

## 重新產生這些圖

```sh
cd figures
python make_figure.py     # 圖 2，輸出 SVG
python draft_overview.py  # 帶問題的草稿，輸出 SVG
```

這兩支程式只用 Python 標準函式庫。圖 2 的 PNG 和 PDF 是用 headless Chromium 從 SVG 匯出的，草稿的 PNG 則用 CairoSVG。兩者都用 Liberation Sans 和 Liberation Serif 代替 Arial 和 Times New Roman。
