# CLAUDE.md

共用 `write-book` skill 主檔位於 [`.agents/skills/write-book/SKILL.md`](.agents/skills/write-book/SKILL.md)；`.claude/skills/write-book` 是指向該目錄的相對 symbolic link。Codex、Gemini CLI、Antigravity、Cursor 使用共用路徑，Claude Code 保留 `/write-book` 入口。只維護主檔，不另複製版本。

專案性質：跨領域技術與知識書庫（繁體中文）＋單檔離線閱讀器。主要產出是 `books/<slug>/book-src/`（以及因歷史因素留在專案根 `book/` 的《從後端到 AI Infra》）下的 Markdown 與離線 HTML 書架。

## 硬規則：不提及個人履歷與經歷

- 本專案**不存放個人履歷或個人背景檔案**，`write-book.config.json` 的 `profile_path` 維持 `null`。
- 除非使用者在當次對話明確提供並要求，否則所有 agent 在對話、撰寫 `_meta/style-guide.md`、設計案例或撰寫章節時，**禁止主動提及、推測、或刻意橋接使用者的個人學經歷、任職公司、過往專案或職涯背景**。
- 新書一律只依使用者當下口頭設定的「一般目標讀者輪廓」與語氣來校準，所有範例採用一般化情境或公開案例。

## 修改 book/ 內容前，必讀（依序）

1. `book/_meta/maintenance.md` — **跨章一致性基準表**（改任何基準數字必須照表全書同步，如 Llama-3.3-70B 320 KiB/token）、已知脆弱事實清單、掃描協定與掃描日誌。
2. `book/_meta/style-guide.md` — 寫作契約：繁體中文台灣用語（禁簡體詞）、章節骨架（從你已知的出發／故障模式與防禦／動手做／自我檢核／延伸閱讀）、深度標準。
3. `book/_meta/outline.md` — 各章範圍邊界，跨章主題用「（見 chNN）」帶過、不展開。

時效性事實（版本、價格、硬體狀態）以 `book/_meta/landscape-2026.md` 為基準；查證後有修正時：更新 landscape、依一致性基準表同步所有引用章節、在 maintenance.md 掃描日誌記一行。重大修正（推翻既有基準）需兩個獨立來源。

## 修改後，必跑

- 動到任何章節文字：`python3 tools/md-reader/gate_book.py book`（Tier-1 lint，exit 0 才算過；發佈前加 `--verify --writer-family anthropic` 查核本書的 Claude 原稿；其他書須填實際寫作者家族，三家模型獨立重算載重數字）。經 write-book skill 產的書，P3/P4 兩階段閘門為**硬性要求**。
- 動到 ASCII 圖：`python3 tools/md-reader/check_diagrams.py book`（CJK=2 欄對齊規則，exit 0 才算過）
- 動到任何 book/ 內容：`python3 tools/md-reader/build_reader.py web/book.config.json` 重新打包；書架有變動先跑 `python3 tools/md-reader/build_shelf.py`（閱讀器的「⌂ 書架」按鈕會自動連到最近的上層 bookshelf.html，所以書架要先存在）
- `web/index.html`、`bookshelf.html`（專案根）是產生物，**不要手改**；書架位置由 `books.json` 的 `shelf_output` 欄位決定

工具放在專案內 `tools/md-reader/`（說明見該處 README；程式一律英文），不依賴相鄰目錄。**每本書設定檔的 `id` 必須全域唯一**（localStorage 命名空間，重複會讓閱讀進度互相覆蓋）。

書籍登記簿使用專案內的 `books.json`；寫新書用 `write-book` skill（v3，引擎設定在 repo 根 `write-book.config.json`；phase 規格／書型 pack／prompt 模板／陷阱庫在 skill 的 `references/`、P2/P4 workflow scripts 在 `scripts/`）。**所有新書集中放在本專案 `books/<slug>/` 下**（如 `books/tlaplus/`，各有自己的 CLAUDE.md），只有《從後端到 AI Infra》因歷史因素留在 repo 根的 `book/`。

## 慣例

- 使用者閱讀偏好：light mode（閱讀器預設紙感米白）。
- 閱讀器字型對齊假設 Apple 平台（Menlo＋PingFang）：CJK=2 欄由 build_reader 的 **wrapCJK** 在渲染時把 `pre` 內中文包進 `.cjkw` span（PingFang、120.41%）達成。**不要改回 @font-face size-adjust**——WebKit/Safari 對 `local()` 字型忽略 size-adjust，會讓中文行右邊框塌掉（2026-06-12 教訓）。細節與限制見 maintenance.md。
- 「掃描書的時效性」＝執行 maintenance.md 的掃描協定。
