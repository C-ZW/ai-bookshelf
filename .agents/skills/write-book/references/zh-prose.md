# zh-TW 措辭契約（prose contract for Traditional-Chinese books）

Applies to every zh-TW book, all forms. The chapter-writer template makes
writers read this file; P1 merges `forms/zh-prose.lint.json` into the book's
lint config so the worst patterns surface as WARN. These are style rules —
the linter warns, a human (or reviewer agent) decides; never mass-replace on
a hit (pitfalls rule 4).

## 原則：白話直述，動詞優先

寫給人讀的中文，不是譯稿。判斷標準：一句話唸出聲，像不像一個懂行的人
在對同行說話。像論文摘要或翻譯腔，就重寫。

## 禁止的翻譯腔模式（lint 以 WARN 偵測）

| 模式 | 改法 | 例 |
|---|---|---|
| 「進行／加以」＋動作名詞 | 直接用動詞 | 進行分析 → 分析 |
| 「透過…的方式」 | 用／靠／以 | 透過快取的方式加速 → 用快取加速 |
| 「在…的情況下」 | 當／若／…時 | 在高負載的情況下 → 高負載時 |
| 「對於…而言」 | 對… | 對於讀者而言 → 對讀者 |
| 「存在著」 | 有 | 存在著三種寫法 → 有三種寫法 |
| 「是…的」空殼斷言連用 | 拆掉空殼 | 這是很重要的 → 這很重要 |
| 「作為（一個）…」開頭 | 換主語直述 | 作為一個佇列，它… → 這個佇列… |

## 節奏與句構

- 一段一個論點；說理長句之後接一個短句落點。
- 名詞化堆疊（「…的…的…的」三連以上）拆句。
- 被動「被」只在受事者是焦點時用；平常用主動。
- 每個代名詞（它／這／其）要能立刻指認對象，指認不了就寫出名詞。

## 個人材料規則（不入 meta、不入內文）

除非使用者在當次對話明確要求，否則**不要主動提及、推測、或刻意橋接讀者的
個人學經歷、任職公司、過往專案、招牌指標或履歷**，也不要把這些個人資料寫
進 `_meta/style-guide.md`。新書只以一般化的目標讀者程度來校準；需要具體
場景時，一律使用一般化場景（「一個推播管線」「一家中型電商的結帳服務」）
或公開案例。（既有教訓：概念書要向外不向內。）
