# Academic Figures

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-6f42c1)](https://agentskills.io/)
[![Release](https://img.shields.io/github/v/release/KageRyo/academic-figures.skill)](https://github.com/KageRyo/academic-figures.skill/releases)
[![License: MIT](https://img.shields.io/github/license/KageRyo/academic-figures.skill)](LICENSE)

[English](README.md) | 正體中文

Academic Figures 是一個 Agent Skill，讓 AI agent 幫你規劃、驗收論文、學術簡報和研究會議要用的圖。Claude Code、Codex、Google Antigravity CLI（`agy`）、Cursor、GitHub Copilot、OpenCode 這類能載入 `SKILL.md` 的 agent 都能用。

這個 skill 不負責畫圖。動手畫之前，它先決定每張圖要放什麼；圖匯出後、交出去之前，它再逐張檢查。畫圖時用你平常的工具就好。

## 它會做什麼

| 階段 | agent 會做的事 |
| --- | --- |
| 規劃 | 替每張圖寫下它要回答的一個問題，確認圖放在哪裡、實際多大。先提總架構圖，再拆細部圖。 |
| 核對來源 | 每個方框、箭頭、數字和公式都找到出處。資料不足或來源互相矛盾時，標出來，不自己補。 |
| 出檔 | 保留可編輯的原始檔（`.drawio`、PowerPoint 原生圖形、TikZ、作圖程式）。論文版和簡報版分開出檔，顏色和用詞一致。 |
| 驗收 | 用最終尺寸逐張看匯出檔，檢查文字、箭頭、圖例、單位、對比和數字。沒做完的檢查會列出來。 |

## 範例

[野外調查範例](examples/field-survey/README.zh-TW.md)用一個虛構的小專案跑完整個流程：Codex 用 `$academic-figures` 規劃圖表，照規劃畫圖，再拿一張帶常見錯誤的草稿來驗收、修正。

| 總架構圖 | 細部圖，附上它在總圖的位置 |
| --- | --- |
| ![紀錄處理與評估總圖](examples/field-survey/figures/fig1-overview.png) | ![欄位檢查細部圖，附總圖縮圖](examples/field-survey/figures/fig2-field-check.png) |

| 草稿 | 驗收後 |
| --- | --- |
| ![座標軸被截斷、數字打錯的長條圖草稿](examples/field-survey/figures/draft-fig3.png) | ![改成 0 到 100% 並列出筆數的長條圖](examples/field-survey/figures/fig3-completeness.png) |

[驗收報告](examples/field-survey/review.md)抓出了打錯的數字（86.3% 應為 83.6%）、從 0.8 起跳的座標軸、沒有來源的 90% 目標線、紅綠配色、缺少的單位和筆數，以及 5 pt 的小字。[規劃](examples/field-survey/plan.md)也把方法章節和程式之間的矛盾標了出來，沒有自己挑一邊。

## 安裝

整個資料夾都要留著，`SKILL.md` 會連到 `references/` 裡的檔案。安裝後的資料夾要叫 `academic-figures`。Cursor 和 Agent Skills 標準都要求資料夾名稱跟 `SKILL.md` 裡的 `name` 一致，所以不要沿用 repo 名稱 `academic-figures.skill`。

### 貼 prompt 給 agent 安裝

打開你想使用這個 skill 的專案，再把下面的 prompt 貼給 agent。

```text
請從 https://github.com/KageRyo/academic-figures.skill 把 academic-figures 安裝到我目前的專案。
先看 README 的安裝說明，再用目前這個 agent 支援的專案 skill 路徑。
如果是 Antigravity CLI（agy），請裝在專案根目錄下的 .agents/skills/academic-figures。
把整個 skill 資料夾裝進去，包含 SKILL.md 和 references/。
如果目的地已經有檔案或連結，請保留原本的安裝並告訴我。
裝完檢查檔案是否齊全，如果 agent 有 skill 清單，也確認清單裡找得到它。
請回報安裝路徑和叫用方式。如果這裡無法直接安裝，請給我手動步驟。
```

### 用 skills CLI 安裝

[`skills`](https://github.com/vercel-labs/skills) 可以一次幫多種 agent 安裝 Agent Skills，需要 Node.js 22.20 以上。

```sh
npx skills add KageRyo/academic-figures.skill
```

它問要裝給哪些 agent 時勾選即可，也可以用 `-a` 直接指定，例如 `-a claude-code -a codex`。加 `-g` 會裝在使用者層級，所有專案都能用。

### 用 git 安裝

先 clone 一份到共用的 `~/.agents/skills`。Codex 會直接讀這裡，Cursor 和 OpenCode 也會讀。只讀自己資料夾的 agent，再用連結指到同一份：

```sh
git clone https://github.com/KageRyo/academic-figures.skill.git ~/.agents/skills/academic-figures

# Claude Code
mkdir -p ~/.claude/skills
ln -sn ~/.agents/skills/academic-figures ~/.claude/skills/academic-figures
```

如果 `~/.claude/skills/academic-figures` 已經存在，`ln -sn` 會停下來不動。這時先看它指到哪裡，再決定要不要換掉。Windows 上改用複製，不用連結。要更新就執行 `git -C ~/.agents/skills/academic-figures pull`；想固定在某個版本，執行 `git -C ~/.agents/skills/academic-figures checkout v0.1.0`。

各 agent 讀哪個資料夾、怎麼叫用：

| Agent | 使用者層級 | 單一專案 | 叫用方式 |
| --- | --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/academic-figures` | `.claude/skills/academic-figures` | `/academic-figures` |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/academic-figures` | `.agents/skills/academic-figures` | `$academic-figures`，或從 `/skills` 選 |
| [Google Antigravity CLI（`agy`）](https://antigravity.google/docs/skills/#cli-skill-locations) | `~/.gemini/config/skills/academic-figures` | `.agents/skills/academic-figures` | `/academic-figures` |
| [Cursor](https://cursor.com/docs/skills) | `~/.cursor/skills/academic-figures` 或 `~/.agents/skills/academic-figures` | `.cursor/skills/academic-figures` 或 `.agents/skills/academic-figures` | `/academic-figures` |
| [VS Code 的 GitHub Copilot](https://code.visualstudio.com/docs/copilot/customization/agent-skills) | `~/.copilot/skills/academic-figures` | `.github/skills/academic-figures` | `/academic-figures` |
| [OpenCode](https://opencode.ai/docs/skills/) | `~/.config/opencode/skills/academic-figures` 或 `~/.agents/skills/academic-figures` | `.opencode/skills/academic-figures` 或 `.agents/skills/academic-figures` | 在提示裡直接寫 skill 名稱 |

需求符合 `SKILL.md` 的描述時，agent 也會自己載入這個 skill。各家的資料夾規則會隨版本調整，裝了卻沒出現的話，請對照表格裡連結的官方文件。

#### Google Antigravity CLI（`agy`）

請在專案根目錄執行下面的指令。

```sh
git clone https://github.com/KageRyo/academic-figures.skill.git .agents/skills/academic-figures
```

如果每個專案都要用，改 clone 到 `~/.gemini/config/skills/academic-figures`。已經開著 `agy` 的話，先執行 `/skills reload`，再用 `/academic-figures` 叫用。

### Claude.ai

到[最新版本](https://github.com/KageRyo/academic-figures.skill/releases/latest)下載 `academic-figures.zip`，在 **Customize > Skills** 上傳。需要先開啟程式碼執行功能。ZIP 裡只有一個 `academic-figures/` 資料夾，符合 Claude.ai 要求的結構。

### 其他 agent

如果 agent 只支援專案規則或系統提示，把 `SKILL.md` 的內容放進去，任務需要參考文件時再提供給 agent。

## 怎麼用

給 agent 三樣東西：這張圖要說明的內容、它可以核對的來源（論文草稿、程式、結果檔），以及圖會放在哪裡。提示用中文寫也可以。

規劃一組圖：

```text
用 $academic-figures 幫我規劃資料處理流程的一張總架構圖，以及需要的細部圖。
根據 docs/method.md 和 src/，寫出每張圖要回答的問題、圖上要放什麼，以及每個元素的來源。
這些圖會放進碩士論文和口試簡報。
```

檢查做好的圖：

```text
/academic-figures 把 figures/fig3.pdf 當成 88 mm 單欄圖檢查，看標籤、箭頭和單位，
並把每個數字跟 results/metrics.csv 對一次。
```

Codex 用 `$academic-figures`，Claude Code、Antigravity CLI、Cursor 和 Copilot 用 `/academic-figures`。找來源、檢查簡報、拆開太擠的圖等其他情境，請看[範例 prompt](examples/prompts.zh-TW.md)。

## 可以搭配的工具

這個 skill 管規劃和驗收，畫圖可以交給下面這些獨立專案。裝不裝都可以，授權和安裝方式請看各專案的說明。

- [drawio-research-skill](https://github.com/HaoyangPing0324/drawio-research-skill)：畫可編輯的 Draw.io 研究圖，匯出後會自己檢查。
- [academic-diagram-skill](https://github.com/plbbl/academic-diagram-skill)：參考已發表論文的風格，畫架構圖和方法圖。
- [scientific-visualization](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/scientific-visualization)：用 Matplotlib、Seaborn、Plotly 做投稿用的數據圖。
- [paper-plot-skills](https://github.com/Trae1ounG/paper-plot-skills)：用預設的論文風格畫 Matplotlib 圖表。

不裝 skill 也行，Draw.io、PowerPoint、TikZ、Matplotlib、ggplot2 都能直接用。

## 檔案

| 路徑 | 內容 |
| --- | --- |
| [SKILL.md](SKILL.md) | agent 最先讀的指示。 |
| [references/figure-style.md](references/figure-style.md) | 配色、分組、三線表，以及論文、簡報、會議版本的差別。 |
| [references/flowchart-conventions.md](references/flowchart-conventions.md) | 流程圖的圖形、判斷分支和連接線。 |
| [references/overview-and-detail.md](references/overview-and-detail.md) | 從總架構圖拆出細部圖，以及怎麼記來源。 |
| [references/review-checklist.md](references/review-checklist.md) | 交付前逐張檢查的清單。 |
| [references/powerpoint-native-flowchart.md](references/powerpoint-native-flowchart.md) | 用 `python-pptx` 建立可編輯圖形和黏住端點的箭頭。 |
| [agents/openai.yaml](agents/openai.yaml) | Codex 顯示的名稱和預設提示，其他 agent 會略過。 |
| [examples/](examples/) | 範例 prompt 和完整範例，agent 用不到這些檔案。 |

## 從 academic-figures-tw 換過來

v0.1.0 之前，這個 skill 叫 `academic-figures-tw`。它的內容跟中文無關，所以名稱拿掉了 `-tw`，指示也改成英文；圖上的文字跟著論文、簡報等成品的語言走。GitHub 會把舊的 repo 網址自動轉到新網址。請刪掉舊的 `academic-figures-tw` 資料夾或連結，改裝成 `academic-figures`，之後用 `/academic-figures` 或 `$academic-figures` 叫用。

## 授權

採 [MIT 授權](LICENSE)。Copyright © 2026 Chien-Hsun Chang。
