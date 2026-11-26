# academic-figures-tw

給碩士論文、學術簡報和個人會議用的 Agent Skill。從每張圖要回答的問題出發，決定該畫什麼、細節留多少，以及交付前怎麼驗收。

## 安裝

把這個 repo clone 到工具會讀取 Skill 的資料夾，例如：

```bash
git clone https://github.com/KageRyo/academic-figures-tw.git ~/.claude/skills/academic-figures-tw   # Claude Code
git clone https://github.com/KageRyo/academic-figures-tw.git ~/.agents/skills/academic-figures-tw   # Codex
```

## 怎麼用

讓支援 Agent Skills 的工具讀取 [SKILL.md](SKILL.md)，或在已能載入本 Skill 的工具中指定 `$academic-figures-tw`。提供要說明的內容、能核對的來源，以及圖會放在哪裡。規劃一組圖時，先提出一張總架構圖，再把需要單獨解釋的部分拆成細部圖。

畫圖時依用途搭配已安裝的 Skill 或工具。架構圖和流程圖用 `drawio-research-skill`、`academic-diagram` 或 PowerPoint 原生圖形。數據圖用 `scientific-visualization` 或 `plot-from-data`。

**示意用法**

> 用 `$academic-figures-tw` 幫我規劃一張資料處理總圖和需要的細部圖。根據這份方法說明與程式，寫出每張圖要回答的問題、圖上要放的內容和來源。圖會放進論文與簡報。

## 參考文件

- [論文圖風格](references/figure-style.md)
- [流程圖慣例](references/flowchart-conventions.md)
- [總圖與細部圖](references/overview-and-detail.md)
- [逐張驗收清單](references/review-checklist.md)
- [PowerPoint 原生流程圖範例](references/powerpoint-native-flowchart.md)

## English

An Agent Skill for planning and reviewing figures for master's theses, research presentations, and personal meetings. It helps you give each figure one question, trace its content to sources, link detail figures to an overview, and inspect exports at their final size. Use the drawing or plotting tool that fits your deliverable and keep the editable source.

## 授權

採 [MIT 授權](LICENSE)。
