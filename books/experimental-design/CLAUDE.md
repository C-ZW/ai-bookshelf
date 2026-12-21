# CLAUDE.md

專案性質：深度閱讀型專書《干預的藝術：實驗的本質、設計譜系與跨產業地圖》（繁體中文，`narrative` 書型）＋單檔離線 KaTeX 閱讀器。主要產出位於 `book-src/`（16 章正文＋導讀＋2 附錄）與 `build_figures.py` 生成的 6 張出版級統計圖。

全書脊椎：**因果帳本與五道牆**（雜訊牆、混淆牆、維度與成本牆、干擾與時間牆、倫理與不可干預牆），統一回答「如何逼近平行宇宙差值 \(\tau_i = Y_i(1) - Y_i(0)\)」。與姊妹書《如何不騙自己》（`../scientific-method/`）互補：科學哲學議題屬於後者，本書專注於實驗設計本質、技法譜系與跨產業約束。

## 修改 book-src/ 內容前，必讀（依序）

1. `book-src/_meta/maintenance.md` — 維護協定、重建命令、脆弱事實與修訂日誌。
2. `book-src/_meta/style-guide.md` — 寫作契約：繁體中文台灣用語、`narrative` 單一主題無固定骨架、KaTeX 數學語法（行內 `\(...\)`、區塊 `$$...$$`，禁用單個 `$`）、每個核心公式附 3–5 步直覺短推導、統一符號表。
3. `book-src/_meta/outline.md` — 各章範圍邊界與**跨章基準表**（唯一基準來源；`book-src/_meta/running-examples.md` 為其逐字複本，禁止手改複本）。

## 修改後，必跑（從 repo 根目錄執行）

```bash
python3 books/experimental-design/build_figures.py
python3 tools/md-reader/gate_book.py books/experimental-design/book-src --lang zh-TW --strict-math
python3 tools/md-reader/check_diagrams.py books/experimental-design/book-src
python3 tools/md-reader/build_shelf.py
python3 tools/md-reader/build_reader.py books/experimental-design/web/book.config.json
```

- `web/index.html` 與專案根的 `bookshelf.html` 是產生物，**不要手改**。
- 動到實質數字、史實或跨章論證時，發佈前另跑 P4 跨模型查證（`verify_book.py books/experimental-design/book-src --writer-family <實際寫手家族> --timeout 240 --json`）。

## 慣例

- Reader config `id` 為 `expdes`（全域唯一，登記於專案根 `books.json`），設定 `"math": true` 與 `"inline_images": true`。
- 統計與曲線圖統一由 `build_figures.py` 呼叫 `tools/md-reader/plot_style.py` 產生於 `book-src/figures/`，並由 `build_reader.py` 自動內嵌為離線 data URL；閱讀器自動將獨立圖片包成 `<figure>` 圖說並提供點擊放大（Lightbox）。
- 程式碼、設定檔與註解一律英文；書籍內容與圖表標註一律繁體中文。
