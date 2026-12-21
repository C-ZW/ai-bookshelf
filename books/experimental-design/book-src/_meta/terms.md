# 全書術語定義索引（Internal Defined-Term Index）

> 本檔案為內部索引，依章節（ch01–ch16）彙整各章首次定義或主責之核心術語、英文對應與數學符號。每個核心概念僅歸屬於一個主責章節；其餘章節提及時以跨章參照回指。

---

## ch01：平行宇宙的缺頁（`ch01-the-missing-page.md`）

| 中文術語 | 英文／縮寫 | 符號 | 一句話定義 |
|---|---|---|---|
| 潛在結果框架 | Potential Outcomes Framework | \(Y_i(1), Y_i(0)\) | 把每個個體想像成同時擁有「接受處置」與「未接受處置」兩種平行宇宙結果的因果語言。 |
| 處置 | Treatment | \(D_i \in \{0, 1\}\) | 實驗者施加或未施加於個體 \(i\) 的干預動作。 |
| 因果推論的基本難題 | Fundamental Problem of Causal Inference | — | 同一個體在同一時間只能觀測到 \(Y_i(1)\) 或 \(Y_i(0)\) 其中之一，另一半永遠缺頁。 |
| 反事實 | Counterfactual | — | 個體在現實中未發生的那個平行宇宙狀態。 |
| 個別處置效應 | Individual Treatment Effect, ITE | \(\tau_i = Y_i(1) - Y_i(0)\) | 同一個體在接受與未接受處置下的潛在結果之差。 |
| 平均處置效應 | Average Treatment Effect, ATE | \(\text{ATE} = \mathbb{E}[Y(1) - Y(0)]\) | 全體母體個別處置效應的期望值。 |
| 受處置者平均處置效應 | Average Treatment Effect on the Treated, ATT | \(\text{ATT} = \mathbb{E}[Y(1) - Y(0) \mid D = 1]\) | 僅針對實際接受處置那群人的平均因果效應。 |
| 選擇偏誤 | Selection Bias | \(\mathbb{E}[Y(0) \mid D=1] - \mathbb{E}[Y(0) \mid D=0]\) | 處置組與對照組在未接受處置前原本就存在的基線差異。 |
| 切換式 | Switching Equation | \(Y_i = D_i Y_i(1) + (1 - D_i) Y_i(0)\) | 把觀測到的單一結果與兩種潛在結果連結起來的代數關係。 |
| 資料生成機制 | Data-Generating Process, DGP | — | 背後決定變數如何產生與彼此因果作用的真實世界規則。 |
| 主動干預 | Intervention | — | 人為改寫原本的資料生成機制，把處置開關交由外部規則控制。 |
| 五道牆 | Five Walls | — | 阻擋因果估計的五類結構性障礙：雜訊牆、混淆牆、維度與成本牆、干擾與時間牆、倫理與不可干預牆。 |

---

## ch02：訊號、雜訊與資訊的代價（`ch02-signal-noise-and-cost.md`）

| 中文術語 | 英文／縮寫 | 符號 | 一句話定義 |
|---|---|---|---|
| 變異數／標準差 | Variance / Standard Deviation | \(\sigma^2, \sigma\) | 衡量個體結果離散程度與背景雜訊大小的指標。 |
| 標準誤 | Standard Error, SE | \(\text{SE} = \sigma / \sqrt{n}\) | 樣本平均數隨抽樣波動的不確定幅度，隨樣本數平方根遞減。 |
| 最小可偵測效應 | Minimum Detectable Effect, MDE | \(\delta\) | 在既定顯著水準與檢定力下，實驗設計承諾能穩定抓出的最小真實效應。 |
| 樣本數平方反比律 | Inverse-Square Law of Sample Size | \(n \approx 16\sigma^2 / \delta^2\) | 欲將 MDE 縮小一半，所需單組樣本數必須乘以 \(4\) 倍的成本定律。 |
| 第一型錯誤率 | Type I Error Rate | \(\alpha\) | 真實效應為零時誤判為有效的偽陽性率（誤報）。 |
| 第二型錯誤率 | Type II Error Rate | \(\beta\) | 真實效應存在時未能檢出的偽陰性率（漏報）。 |
| 統計檢定力 | Statistical Power | \(1 - \beta\) | 當真實效應達到 MDE 時，實驗成功拒絕虛無假設的機率。 |
| Type M 錯誤 | Magnitude Error | — | 低檢定力下，倖存跨過顯著門檻的估計值系統性高估真實效應幅度的錯誤（誇大倍率，Exaggeration Ratio）。 |
| Type S 錯誤 | Sign Error | — | 低檢定力下，顯著結果的估計方向與真實效應正負相反的錯誤。 |

---

## ch03：內部效度與外部效度（`ch03-validity-two-axes.md`）

| 中文術語 | 英文／縮寫 | 符號 | 一句話定義 |
|---|---|---|---|
| 內部效度 | Internal Validity | — | 實驗內部是否真正無偏地識別出處置對結果的因果效應。 |
| 外部效度 | External Validity | — | 實驗內得到的因果結論能否推廣到其他人群、環境、時間或實務情境。 |
| 混淆變因 | Confounder | — | 同時影響處置分派與最終結果、使兩組基線不平的第三變數。 |
| 中途流失／差異性流失 | Attrition / Differential Attrition | — | 受試者退出實驗導致樣本殘缺；當兩組流失比例或特徵不同時會重建混淆牆。 |
| 測量偏誤 | Measurement Bias | — | 量測工具或紀錄方式對兩組產生系統性不對等誤差。 |
| 歷史效應／成熟效應 | History / Maturation Effect | — | 實驗期間的外部事件或受試者自然成長變化混入處置效應。 |
| 可遷移性 | Transportability | — | 將來源族群的因果估計依結構條件轉換至目標族群的理論與方法。 |
| 療效 vs 實效 | Efficacy vs Effectiveness | — | 嚴格理想控管條件下的效果（療效）與日常真實現場下的效果（實效）。 |
| 異質性處置效應 | Heterogeneous Treatment Effects, HTE | — | 同一處置在不同子群體身上產生大小甚至正負不同的因果效應。 |
| 條件平均處置效應 | Conditional Average Treatment Effect, CATE | \(\text{CATE}(x) = \mathbb{E}[Y(1) - Y(0) \mid X = x]\) | 在特定特徵子群 \(X = x\) 內的平均因果效應。 |
| 霍桑效應 | Hawthorne Effect | — | 受試者因意識到自己正被觀察而暫時改變行為的反應性現象。 |
| 需求特徵 | Demand Characteristics | — | 受試者揣測實驗者意圖並配合表現，造成結果失真。 |
| 執行保真度落差 | Implementation Fidelity Gap | — | 實驗室頂配執行與真實世界大規模推行之間的品質落差。 |

---

## ch04：對照、盲法與隨機化（`ch04-control-blinding-randomization.md`）

| 中文術語 | 英文／縮寫 | 符號 | 一句話定義 |
|---|---|---|---|
| 對照組 | Control Group | \(D = 0\) | 與處置組平行推進、用來充當反事實替身的基準組別。 |
| 安慰劑效應 | Placebo Effect | — | 受試者因相信自己正在接受治療而產生的主觀或生理改善。 |
| 觀察者偏誤 | Observer Bias | — | 評估者因知曉受試者分組而在量測或判讀時不自覺偏頗。 |
| 盲法（單盲／雙盲／評估者盲法） | Blinding / Masking (Single / Double / Outcome-Assessor) | — | 隱藏分組資訊，切斷受試者、執行者或評估者心理預期對結果的干擾。 |
| 分派隱藏 | Allocation Concealment | — | 在受試者正式入組前隱藏下一位將被分到哪一組，防止招募者挑選病人。 |
| 隨機化 | Randomization | \((Y(1), Y(0)) \perp D\) | 以純粹隨機機制決定分組，在期望上同時平衡已知與未知的混淆變因。 |
| 隨機對照試驗 | Randomized Controlled Trial, RCT | — | 結合隨機分派與對照組的因果驗證黃金架構。 |
| 隨機化檢定 | Randomization Test | — | 不依賴母體常態假設，直接以隨機分派本身構造虛無分布的精確檢定（如 Fisher 女士品茶）。 |
| 重複 | Replication | \(n\) | 對同一處置施加於多個獨立單位，用來估計並壓低隨機雜訊。 |

---

## ch05：區集化、拉丁方陣與交叉設計（`ch05-blocking-latin-crossover.md`）

| 中文術語 | 英文／縮寫 | 符號 | 一句話定義 |
|---|---|---|---|
| 區集化／區集 | Blocking / Block | — | 事前將已知異質性相近的單位編成同組，只在區集內隨機分派以剝離已知雜訊。 |
| 完全隨機設計 | Completely Randomized Design, CRD | — | 不分區集、將所有試驗單位直接隨機分派至各處置的基礎設計。 |
| 隨機完全區集設計 | Randomized Complete Block Design, RCBD | \(SS_{\text{Block}}\) | 每個區集都完整包含所有處置、並在區集內部隨機排序的單方向降雜訊設計。 |
| 可加性假設 | Additivity Assumption | — | 假設區集效應與處置效應各自相加、彼此不存在交互作用。 |
| 拉丁方陣 | Latin Square | \(k \times k\) | 讓每種處置在每一列與每一行各出現一次，同時控制兩個正交干擾方向的設計。 |
| 希臘拉丁方陣 | Graeco-Latin Square | — | 疊加兩張正交拉丁方陣，同時控制三個干擾方向的設計（\(k=2, 6\) 不存在）。 |
| 裂區設計 | Split-Plot Design | — | 因應難變因子（主區，Whole Plot）與易變因子（副區，Subplot）切換成本懸殊的雙層誤差設計。 |
| 交叉設計 | Crossover Design (AB / BA) | — | 讓同一受試者依序接受不同處置、自己當自己的對照組以消除個體間變異 \(\sigma_b^2\)。 |
| 時期效應 | Period Effect | — | 實驗前後兩段時間因季節、學習或病程自然變化造成的系統性偏移。 |
| 殘留效應 | Carryover Effect | — | 前一時期處置留下的餘波滲入下一時期，破壞交叉設計的估計。 |
| 洗脫期 | Washout Period | — | 交叉設計兩時期之間不給藥的空白緩衝期，用於清除殘留效應。 |
| N-of-1 隨機對照試驗 | N-of-1 Trial | — | 針對單一個體反覆隨機交替處置的多週期交叉試驗，用於個人化療效驗證。 |

---

## ch06：因子設計與部分因子（`ch06-factorial-and-taguchi.md`）

| 中文術語 | 英文／縮寫 | 符號 | 一句話定義 |
|---|---|---|---|
| 一次單因子法 | One Factor at a Time, OFAT | — | 固定其他變數、每次只調一個因子的直覺做法，既浪費樣本又看不見交互作用。 |
| 全因子設計 | Full Factorial Design | \(2^k\) | 涵蓋 \(k\) 個二水準因子所有組合頂點的設計，兼具隱藏重複與正交性。 |
| 隱藏重複 | Hidden Replication | — | 全因子設計中每個主效應都動用全部試驗資料估計，大幅壓低變異數的幾何優勢。 |
| 主效應 | Main Effect | \(E_A\) | 單一因子從低水準切到高水準時，對結果的平均淨影響。 |
| 交互作用 | Interaction | \(E_{AB}\) | 一個因子的效應隨另一個因子水準不同而改變的非可加現象。 |
| 正交性 | Orthogonality | — | 設計矩陣各欄位內積為零，使不同效應的估計互不牽連。 |
| 部分因子設計 | Fractional Factorial Design | \(2^{k-p}\) | 只執行全因子組合的 \(1/2^p\) 子集，以可控的混疊代價換取試驗次數驟降。 |
| 生成元 | Generator | \(D = AB\) | 將新增因子指派給基礎全因子交互作用欄位的代數規則。 |
| 混疊 | Aliasing / Confounding | \(A = BD\) | 部分因子設計中兩個以上效應綁在同一欄位、無法從該批資料拆開的現象。 |
| 解析度 | Resolution (III / IV / V) | — | 衡量部分因子混疊嚴重程度的等級：III 主效應與二階混疊、IV 主效應乾淨、V 主效應與二階皆乾淨。 |
| 效應稀疏原則 | Effect Sparsity | — | 實務系統通常僅由少數關鍵因子主導，多數因子效應微弱的經驗法則。 |
| 效應階層原則 | Effect Hierarchy | — | 主效應通常大於二階交互作用、二階又大於高階交互作用的經驗順序。 |
| 折疊設計 | Fold-over Design | — | 反轉部分因子設計符號再補跑一批，用以解開特定混疊鏈的策略。 |
| 田口穩健設計 | Taguchi Robust Design | — | 區分控制因子（Control Factors）與雜訊因子（Noise Factors），調校參數使產品對不可控雜訊遲鈍。 |
| 正交表／內外直積表 | Orthogonal Arrays / Crossed Array | — | 田口方法將控制因子內表與雜訊因子外表直積組合的實驗配置。 |
| 二次品質損失函數 | Quadratic Loss Function | \(L(y) = k(y - T)^2\) | 只要輸出偏離目標值 \(T\) 即產生平方級損失，同時納入變異數 \(\sigma^2\) 與偏誤 \((\mu - T)^2\)。 |

---

## ch07：反應曲面與序貫探索（`ch07-rsm-and-sequential-design.md`）

| 中文術語 | 英文／縮寫 | 符號 | 一句話定義 |
|---|---|---|---|
| 反應曲面法 | Response Surface Methodology, RSM | — | 由 Box 與 Wilson（1951）提出，透過篩選、爬坡、局部二次擬合逐步尋找連續參數最佳解的序貫策略。 |
| 序貫探索 | Sequential Experimentation | — | 將試驗預算切分為多階段，依前一批結果動態決定下一批落點的迭代實驗節奏。 |
| 篩選設計 | Screening Design | — | 序貫流程第一階段，用部分因子快速淘汰無關變數並檢驗曲率。 |
| 中心點 | Center Points | — | 所有因子設於區間正中央的重複試驗點，用來估計純誤差與偵測曲面彎曲。 |
| 編碼變數 | Coded Variables | \(x_i \in [-1, +1]\) | 將不同物理單位的連續因子標準化為無量綱區間，以便幾何對稱與梯度計算。 |
| 最陡上升路徑 | Path of Steepest Ascent | \(\Delta x_j / \Delta x_i = b_j / b_i\) | 沿一階平面梯度方向跨步，最快逼近最佳值區域的爬坡路線。 |
| 二階反應曲面模型 | Second-Order Model | — | 加入平方項與交互項以描繪山頂、山谷、馬鞍點（Saddle Point）或山脊（Ridge System）的局部模型。 |
| 駐點 | Stationary Point | \(\mathbf{x}_s = -\frac{1}{2}\mathbf{B}^{-1}\mathbf{b}\) | 二階曲面各方向一階導數同時為零的極值候選點。 |
| 中心複合設計 | Central Composite Design, CCD | — | 在原有二水準因子點上直接加鋪中心點與軸向星點，無縫升級為二階曲面並具旋轉性（Rotatability）。 |
| Box-Behnken 設計 | Box-Behnken Design, BBD | — | 將試驗點置於稜邊中點與中心點、刻意避開極端角落的三水準二階設計。 |
| 混料設計／單純形格子點 | Mixture Design / Simplex-Lattice Design | \(\sum_{i=1}^q x_i = 1\) | 針對各成分比例總和恆為 \(100\%\) 的配方問題，在單純形幾何空間布點的設計（配合 Scheffé 正規多項式）。 |
| D-optimal 最佳設計 | D-Optimal Design | \(\max \det(\mathbf{X}^\top \mathbf{X})\) | 在不規則可行域或受限預算下，由演算法挑選資訊矩陣行列式最大之試驗點組合。 |
| 模型失擬 | Lack of Fit | — | 擬合模型本身無法捕捉真實曲面形狀所殘留的系統性誤差。 |

---

## ch08：線上 A/B 測試與降變異（`ch08-ab-testing-and-cuped.md`）

| 中文術語 | 英文／縮寫 | 符號 | 一句話定義 |
|---|---|---|---|
| 線上受控實驗／A/B 測試 | Online Controlled Experiments / A/B Testing | — | 在大流量數位產品中將用戶隨機分流至不同版本以評估極微小改動效應的實驗。 |
| A/A 測試 | A/A Testing | — | 兩組施以完全相同版本，用來驗證分流機制與統計檢定校準是否正常的健康檢查。 |
| 樣本比例失衡 | Sample Ratio Mismatch, SRM | \(\chi^2\) | 實測兩組樣本比例顯著偏離預期分流比，代表分流或紀錄受損、整場結果作廢的紅燈訊號。 |
| 分層抽樣／事後分層 | Stratification / Post-stratification | — | 依已知特徵先將母體切層再各自隨機分流（或事後依層加權），等效於線上版區集化。 |
| 離群值截尾 | Winsorization | \(Y_{\text{win}} = \min(Y, C)\) | 以同一門檻將長尾極端數值壓回上限 \(C\)，在偏誤與變異數權衡下馴服重尾雜訊。 |
| CUPED | Controlled-Experiment Using Pre-Experiment Data | \(Y_{\text{cv}} = Y - \theta(X - \mathbb{E}[X])\) | 利用實驗前共變數 \(X\) 扣除個體既有基線差異，將變異數壓縮至 \((1 - \rho^2)\) 倍的無偏降變異法。 |
| 控制變量法 | Control Variates | \(\theta^* = \text{Cov}(Y, X) / \text{Var}(X)\) | CUPED 背後的蒙地卡羅統計原理，透過與目標相關的零均值調整項縮小估計變異數。 |
| 處置後偏誤 | Post-Treatment Bias | — | 誤將受處置影響的實驗後變數當成共變數調整，導致因果估計失真。 |

---

## ch09：偷看的代價、序貫檢定與多臂老虎機（`ch09-peeking-sequential-bandits.md`）

| 中文術語 | 英文／縮寫 | 符號 | 一句話定義 |
|---|---|---|---|
| 偷看問題／選擇性停止 | Peeking Problem / Optional Stopping | — | 在固定樣本檢定中途反覆查看 \(p\) 值並於顯著時提早停機，使真實偽陽性率遠超名目 \(\alpha\)。 |
| 重對數律 | Law of the Iterated Logarithm | — | 隨機漫步在無限時間軸上必然以機率 \(1\) 跨越固定顯著邊界的數學定理。 |
| 序貫機率比檢定 | Sequential Probability Ratio Test, SPRT | — | Wald 提出的逐筆資料累積檢定法，在滿足上下邊界時立即決策停止。 |
| 群組序貫設計 | Group Sequential Design, GSD | — | 事先規劃少數期中檢查點並收緊早期門檻（如 Pocock 與 O'Brien–Fleming 邊界），合法分期使用 \(\alpha\)。 |
| \(\alpha\) 消耗函數 | Alpha Spending Function | \(\alpha(t)\) | 依累積資訊比例 \(t\) 彈性分配第一型錯誤預算，不必事先鎖死固定檢查次數。 |
| 隨時有效 \(p\) 值／信賴序列 | Always-Valid \(p\)-values / Confidence Sequence | \(p_T^{\text{av}}\) | 透過混合序貫機率比檢定（mSPRT）與非負鞅、維爾不等式（Ville's Inequality）保證在任意停止時間皆守住 \(\alpha\)。 |
| 多臂老虎機 | Multi-Armed Bandit, MAB | — | 以動態調配流量最大化累積收益而非均等求因果的決策框架。 |
| 累積後悔值 | Cumulative Regret | \(R_T\) | 演算法總收益與事後諸葛全程押注最佳臂之間的累計落差。 |
| 探索與利用權衡 | Exploration–Exploitation Trade-off | — | 在「試探未知方案以收集資訊」與「把流量集中給目前贏家」之間的資源拉鋸。 |
| \(\epsilon\)-貪婪／UCB1／湯普森抽樣 | \(\epsilon\)-greedy / Upper Confidence Bound / Thompson Sampling | \(\text{UCB}_k(t)\) | 三大經典老虎機策略，分別以固定比例隨機探索、樂觀信賴上界或後驗機率匹配調度流量。 |
| 自適應抽樣偏誤 | Adaptive Sampling Bias | — | 因表現差的方案被提前縮減流量，導致直接取樣本平均時產生系統性低估偏誤。 |

---

## ch10：當實驗組會傳染對照組（`ch10-interference-and-networks.md`）

| 中文術語 | 英文／縮寫 | 符號 | 一句話定義 |
|---|---|---|---|
| 穩定單位處置值假設 | Stable Unit Treatment Value Assumption, SUTVA | — | 要求「無干擾」且「無隱藏處置版本」，讓個體潛在結果僅取決於自身處置。 |
| 全局處置效應 | Global Treatment Effect, GTE | \(\text{GTE} = \mathbb{E}[Y_i(\mathbf{1}) - Y_i(\mathbf{0})]\) | 全系統所有單位皆接受處置對比全系統皆未接受處置的真實總效應。 |
| 直接效應／溢出效應 | Direct Effect / Spillover Effect | \(\tau_{\text{direct}}, \gamma\) | 個體自身受處置帶來的影響（直接）與鄰居或市場受處置外溢帶來的影響（溢出）。 |
| 社群網路溢出／市場競食 | Network Spillover / Marketplace Interference (Cannibalization) | — | 干擾的兩種主因：資訊行為沿社交圖傳染，或兩組爭搶同一池有限資源。 |
| 叢集隨機化／圖叢集隨機化 | Cluster / Graph Cluster Randomization | — | 將互動密集的群體（城市、學校、社群團塊）整包作為隨機化單位以封鎖內部溢出。 |
| 組內相關係數 | Intraclass Correlation Coefficient, ICC | \(\rho_{\text{ICC}}\) | 同一叢集內個體結果的相關程度，等於組間變異占總變異之比例。 |
| 設計效應／有效樣本數 | Design Effect, DEFF / Effective Sample Size | \(\text{DEFF} = 1 + (m-1)\rho_{\text{ICC}}\) | 叢集化導致變異數放大的倍率，使實際精準度上限受制於獨立叢集數 \(M\)。 |
| 時間切換實驗 | Switchback Experiment | — | 當空間難以切割時，讓全市場依時間區段在處置與對照間交替切換的設計（需防範時間殘留效應）。 |
| 雙邊隨機化／多飽和度設計 | Two-Sided / Multiple-Saturation Randomization | — | 同時切分買賣雙方或對不同叢集施以不同處置滲透率，拆解直接效應與市場干擾。 |
| 自我中心叢集隨機化 | Ego-Cluster Randomization | — | 以核心節點（Ego）與其鄰居（Alters）組成星狀局部群體分派，精準估計一階網路溢出。 |
| 地理實驗／配對市場設計 | Geo-Experiments / Matched-Market Design | — | 以行政區或指定市場區域（DMA）為單位投放，對應跨通路或線下廣告干擾。 |

---

## ch11：臨床試驗的紅線（`ch11-clinical-trials-and-ethics.md`）

| 中文術語 | 英文／縮寫 | 符號 | 一句話定義 |
|---|---|---|---|
| 知情同意 | Informed Consent | — | 受試者在充分理解風險、利益與替代方案後自願參與試驗的倫理前提（源自紐倫堡法典、赫爾辛基宣言、貝爾蒙特報告）。 |
| 臨床均勢 | Clinical Equipoise | — | 醫學專家社群對新舊療法何者較優存在真實不確定性，方允許啟動隨機分組的倫理門檻。 |
| 臨床四期架構 | Phase I–IV Clinical Trials | — | 依序把關安全性與最大耐受劑量（MTD，Phase I）、初步療效訊號（Phase II）、大規模確證性 RCT（Phase III）與上市後監測（Phase IV）。 |
| 三倍法則 | Rule of Three | \(p_{\max} \approx 3/n\) | 當 \(n\) 名受試者中出現零例不良事件時，真實發生率的 \(95\%\) 信賴上限約為 \(3/n\)。 |
| 意向治療分析 | Intention-to-Treat, ITT | — | 無論受試者後續是否按時服藥或退組，一律留在原隨機分派組別計算，以守住隨機化平衡。 |
| 符合計畫書分析 | Per-Protocol, PP | — | 僅分析完全遵從計畫書服藥者的做法，易因健康順從者效應（Healthy Adherer Effect）引入嚴重選擇偏誤。 |
| 獨立資料監測委員會 | Data and Safety Monitoring Board, DSMB | — | 獨立於試驗團隊、唯一有權定期檢視解盲期中數據並決定安全、壓倒性療效或無效中止的機構。 |
| 適應性設計 | Adaptive Trials | — | 依事前寫死並模擬驗證的規則，在試驗中途動態調整樣本數、劑量或反應適應性隨機化比例。 |
| 主計畫書試驗（籃式／傘式／平台試驗） | Master Protocols (Basket / Umbrella / Platform Trials) | — | 在單一總體架構下跨癌別測單藥（籃式）、同癌別分型測多藥（傘式）或共享對照組長期迭代多藥（平台，須控管時間漂移）。 |

---

## ch12：準實驗與自然實驗（`ch12-quasi-and-natural-experiments.md`）

| 中文術語 | 英文／縮寫 | 符號 | 一句話定義 |
|---|---|---|---|
| 自然實驗／準實驗 | Natural Experiment / Quasi-Experiment | — | 當無法主動隨機化時，借用自然、制度或歷史裂縫與識別假設從觀測資料估計因果。 |
| 雙重差分法 | Difference-in-Differences, DiD | \(\hat{\tau}_{\text{DiD}}\) | 先算處置組前後差，再減去對照組前後差以消去固定差異與共同時間趨勢。 |
| 平行趨勢假設 | Parallel Trends Assumption | — | DiD 的核心假設：若無政策干預，處置組與對照組的平均結果會沿平行軌跡演進。 |
| 斷點迴歸設計（精確／模糊） | Regression Discontinuity Design, RDD (Sharp / Fuzzy) | \(\tau_{\text{RDD}}\) | 利用資格門檻 \(c\)，比較驅動變數（Running Variable）緊鄰門檻兩側個體的局部因果跳躍。 |
| 無精準操弄假設 | No Manipulation | — | RDD 核心假設：個體無法精準控制自己剛好跨過門檻（可用 McCrary 密度檢驗輔助診斷）。 |
| 工具變數 | Instrumental Variable, IV | \(Z\) | 只透過推動處置 \(D\) 來影響結果 \(Y\) 的外生推力，用於撬開內生性黑箱（如隨機鼓勵設計）。 |
| 華德估計量 | Wald Estimator | \(\tau_{\text{IV}}\) | 二元工具變數下的 IV 估計式，等於結果的 ITT 差值除以處置順從率差值。 |
| 局部平均處置效應 | Local Average Treatment Effect, LATE | \(\text{LATE}\) | 工具變數在單調性假設下僅針對順從者（Compliers）識別出的因果效應（相對永遠接受者、永不接受者、逆反者）。 |
| 排除限制 | Exclusion Restriction | — | IV 最關鍵且不可直接檢驗的假設：工具變數 \(Z\) 只能透過處置 \(D\) 影響結果 \(Y\)，無任何其他路徑。 |
| 弱工具變數 | Weak Instrument | — | 工具變數對處置的推動力過小，導致分母趨近零、估計量偏誤與變異數劇烈放大。 |
| 合成控制法 | Synthetic Control Method | \(\hat{Y}_{1t}(0)\) | 以候選池（Donor Pool）中多個未受干預單位的非負凸組合拼出虛擬對照組，並以空間安慰劑檢驗評估顯著性。 |

---

## ch13：實驗的暗面（`ch13-dark-side-of-measurement.md`）

| 中文術語 | 英文／縮寫 | 符號 | 一句話定義 |
|---|---|---|---|
| 代理指標陷阱／代理悖論 | Surrogate Metrics Trap / Surrogate Paradox | \(\tau_Y = \gamma\tau_S + \tau_{\text{direct}}\) | 短期代理指標 \(S\) 雖與終極目標 \(Y\) 相關，但處置推高 \(S\) 時卻因繞道負效應或非因果關聯反而傷害 \(Y\)（見 Prentice Criteria）。 |
| 暫態效應（新奇效應／習慣阻力） | Transient Effects (Novelty Effect / Primacy Effect) | \(\eta(t)\) | 老用戶剛接觸改版時因新鮮感高估（新奇）或因習慣改變低估（阻力）的短期失真，可對照曝光天數與長期保留組診斷。 |
| 古德哈特定律 | Goodhart's Law | \(M = V + G\) | 當衡量指標變成優化目標，系統會轉而鑽營博弈空間 \(G\) 而非提升實質價值 \(V\)，使指標失效。 |
| 綜合評估準則 | Overall Evaluation Criterion, OEC | — | 實驗中用來拍板優效性決策的單一或加權核心北極星指標。 |
| 護欄指標 | Guardrail Metrics | — | 用於防止核心體驗、效能或安全退化的紅線指標，採非劣性檢定且特別嚴控第二型錯誤率 \(\beta\)。 |
| 多重比較／家族錯誤率 | Multiple Comparisons / Family-Wise Error Rate, FWER | \(\text{FWER} = 1 - (1-\alpha)^m\) | 同時檢定 \(m\) 個假說使至少出現一次誤報的機率暴增，常以 Bonferroni 校正控管。 |
| 錯誤發現率 | False Discovery Rate, FDR | — | 在所有被宣告顯著的結果中，偽陽性所占的預期比例（如 Benjamini–Hochberg 程序）。 |
| 贏家詛咒 | Winner's Curse | — | 從眾多候選中挑選最亮眼贏家上線時，因選擇偏誤疊加迴歸均值（Regression to the Mean）導致實際效果大幅縮水。 |
| 經驗貝氏收縮估計 | Empirical Bayes Shrinkage | \(\hat{\tau}_{\text{shrunk}}\) | 依真實訊號與抽樣誤差的變異數比例，把極端觀測值向群體均值拉回以修正贏家詛咒。 |

---

## ch14：科學、工程與 AI 評估（`ch14-engineering-and-ai-eval.md`）

| 中文術語 | 英文／縮寫 | 符號 | 一句話定義 |
|---|---|---|---|
| 消融實驗 | Ablation Study (Leave-One-Out) | \(\Delta_{-A}\) | 每次移除單一元件測試系統效能落差的做法；本質屬 OFAT，易產生協同放大幻覺與冗餘掩護幻覺。 |
| 基準測試／資料汙染 | Benchmark / Data Contamination | \(S_{\text{obs}} = (1-c)s_{\text{gen}} + c s_{\text{mem}}\) | 固定公開評測集流入模型訓練資料，使排行榜分數混入記憶紅利而導致外部效度崩塌（對策為動態基準）。 |
| 配對比較 | Paired Comparison | \(\text{Var}_{\text{paired}}(\bar{D})\) | 讓兩個模型回答完全相同的 \(m\) 道題目再算逐題勝負差，借區集化消除題目難度變異。 |
| 以模型當裁判 | LLM-as-a-Judge | — | 用大型語言模型替代人類為系統輸出評分，常伴隨位置偏誤、冗長偏誤與自我偏好偏誤。 |
| 位置對調 | Position Swapping | \(\hat{\Delta} = (S_{(A,B)} + S_{(B,A)})/2\) | 盲評中交換兩模型呈現順序再評一次取平均，對稱消去裁判的位置偏誤。 |
| 混沌工程 | Chaos Engineering | — | 在生產系統中定義穩態假說、控制爆炸半徑並主動注入故障，以驗證系統韌性的現場受控干預。 |
| 金絲雀發布 | Canary Release | — | 將小比例線上流量導入新版本並與同條件基準實例（Baseline）比對的微縮受控發布（常搭配自動化金絲雀分析 ACA）。 |

---

## ch15：六大產業實驗設計比較圖譜（`ch15-six-industries-atlas.md`）

| 中文術語 | 英文／縮寫 | 符號 | 一句話定義 |
|---|---|---|---|
| 五維產業約束 | Five Industry Constraints | — | 塑造各產業實驗設計譜系的五個參數：單一樣本成本、同時變動因子數、回饋週期長短、個體干擾強度、倫理與法規紅線。 |
| 單次二元對照實驗資源總成本近似式 | Total Resource Cost Approximation | \(C_{\text{pair}}\) | 整合單一樣本成本 \(c\)、MDE \(\delta\)、CUPED 降變異 \((1-\rho^2)\) 與叢集設計效應的跨產業統一成本帳。 |
| 跨產業技術遷徙 | Cross-Industry Method Migration | — | 實驗技法隨底層約束共振在不同產業間轉移演化的脈絡（如群組序貫自臨床遷徙至線上 A/B）。 |

---

## ch16：回到第一頁：實驗設計者的決策地圖（`ch16-designers-decision-map.md`）

> 本章依寫作大綱不引入任何新統計技法或新公式，僅將 ch01–ch15 收束為一套選型心智框架。

| 中文術語 | 英文／縮寫 | 符號 | 一句話定義 |
|---|---|---|---|
| 五步提問清單 | Five-Question Decision Checklist | — | 依「能否干預 → 是否干擾 → 雜訊與成本瓶頸 → 單一確證或多維搜尋 → 量尺是否變形」順序排查的實驗設計決策流程。 |
