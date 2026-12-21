# 維護手冊（Maintenance）

- **書名**：《干預的藝術：實驗的本質、設計譜系與跨產業地圖》
- **Slug / Reader ID**：`experimental-design` / `expdes`
- **書型**：`narrative`（`zh-TW`，KaTeX `"math": true`）
- **單一基準來源**：`_meta/outline.md` 內的「跨章基準表」（`_meta/running-examples.md` 為逐字複本，不可手改）。

## 修改後必跑命令

```bash
python3 books/experimental-design/build_figures.py
python3 tools/md-reader/gate_book.py books/experimental-design/book-src --lang zh-TW --config books/experimental-design/book-src/_meta/lint.config.json --strict-math
python3 tools/md-reader/check_diagrams.py books/experimental-design/book-src
python3 tools/md-reader/build_shelf.py
python3 tools/md-reader/build_reader.py books/experimental-design/web/book.config.json
```

## 數學排版注意事項

- 本書啟用離線 KaTeX（`book.config.json` 設 `"math": true`），資產位於 `tools/md-reader/vendor/katex/`。
- 行內公式一律使用 `\(...\)`，區塊公式一律使用 `$$...$$`，**禁止單個 `$`**。
- 結構性 ASCII 圖表仍保留於 ` ```text ` 區塊，並由 `check_diagrams.py` 驗證 CJK=2 欄寬。

## 脆弱事實與未來掃描重點

- **ch14 AI 評測案例**：GSM1k（Zhang et al. 2024）、MT-Bench / Chatbot Arena LLM-as-a-Judge 偏誤（Zheng et al. 2023）為較新研究，未來重掃時可補充後續新基準與評測協議演進。
- **ch11 RECOVERY 平台試驗**：dexamethasone（2021 *NEJM*）為已定案歷史數據；若補充新型平台試驗案例須查核原始期刊數字。

## 掃描與修訂日誌

- **2026-12-17**：初版完稿（16 章 ＋ 2 附錄）；完成 P3 Tier-1 全數通過與 P4 跨模型查證修訂；完成 `tools/md-reader/` 離線 KaTeX 整合與閱讀器打包。
