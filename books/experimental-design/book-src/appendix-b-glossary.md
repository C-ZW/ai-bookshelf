# 附錄 B：中英對照術語與公式白話索引

本附錄整理全書的統一數學符號、核心公式速查表，以及按主題分部編排的中英對照術語索引。若你在閱讀後續章節時忘記某個符號代表什麼、某條公式背後的代價是什麼，或想回頭確認某個概念的完整推導，可直接依主責章節索引翻查。

---

## 一、全書統一符號表

全書數學符號皆採單一定義，避免不同產業文獻的習慣寫法互相打架。

| 符號 | 白話意義 | 首次定義章節 | 禁用別名／使用提醒 |
|---|---|---|---|
| \(Y_i(1), Y_i(0)\) | 個體 \(i\) 在接受處置（\(1\)）與未接受處置（\(0\)）下的潛在結果 | ch01 | 不用 \(Y_1^i, Y_0^i\) |
| \(D_i \in \{0, 1\}\) | 個體 \(i\) 實際是否接受處置的二元開關 | ch01 | 與隨機分派工具 \(Z\) 區分 |
| \(\tau_i = Y_i(1) - Y_i(0)\) | 個體 \(i\) 的個別處置效應（ITE） | ch01 | 不用 \(\Delta_i\) |
| \(\text{ATE} = \mathbb{E}[Y(1) - Y(0)]\) | 全體母體的平均處置效應 | ch01 | 不可與觀測平均差混稱 |
| \(\text{ATT}\) | 實際接受處置者的平均處置效應 \(\mathbb{E}[Y(1) - Y(0) \mid D = 1]\) | ch01 | 與全體 \(\text{ATE}\) 區分 |
| \(\alpha, \beta\) | 第一型錯誤率（誤報率）與第二型錯誤率（漏報率）；檢定力為 \(1 - \beta\) | ch02 | 不混寫 Type I / II 符號 |
| \(\delta\) | 最小可偵測效應（MDE），實驗承諾能穩定抓出的最小真實效應 | ch02 | 不用 \(\Delta\)，避免與差分算子混淆 |
| \(\sigma^2, \sigma\) | 結果變數的變異數與標準差 | ch02 | 不用 \(V\)，避免與變異數算子 \(\text{Var}\) 混淆 |
| \(n, N\) | \(n\) 為單組樣本數；總樣本數明確寫 \(N\) 或 \(2n\) | ch02 | \(n\) 不可混指單組與總樣本 |
| \(\text{CATE}(x)\) | 特徵為 \(X = x\) 之子群體的條件平均處置效應 | ch03 | 描述異質性處置效應（HTE） |
| \(2^k, 2^{k-p}\) | \(k\) 個二水準因子的全因子設計與 \(1/2^p\) 部分因子設計 | ch06 | 解析度以羅馬數字 III / IV / V 標示 |
| \(\rho\) | 實驗前共變數 \(X\) 與結果 \(Y\) 的母體皮爾森相關係數 | ch08 | 理論公式一律用 \(\rho\)，不與樣本 \(r\) 混用 |
| \(R_T\) | 多臂老虎機跑滿 \(T\) 步後的累積後悔值 | ch09 | 衡量收益損失而非因果估計誤差 |
| \(\text{GTE}\) | 全局處置效應 \(\mathbb{E}[Y_i(\mathbf{1}) - Y_i(\mathbf{0})]\) | ch10 | SUTVA 失效時用以取代個體 \(\text{ATE}\) |
| \(\rho_{\text{ICC}}, \text{DEFF}\) | 組內相關係數與叢集設計效應 | ch10 | \(\text{DEFF} = 1 + (m - 1)\rho_{\text{ICC}}\) |
| \(Z\) | 工具變數（Instrumental Variable） | ch12 | 不用 \(I\)，避免與指示函數混淆 |

---

## 二、全書核心公式白話速查表

下表依章節列出全書載重公式、一句話白話意義與成立前提，方便快速對照各道牆背後的數學代價。

| 章節 | 公式名稱 | 數學式 | 白話意義與成立前提 |
|---|---|---|---|
| ch01 | 切換式 | \(Y_i = D_i Y_i(1) + (1 - D_i) Y_i(0)\) | 現實只交出對應開關 \(D_i\) 的那一頁結果，另一頁永遠無法直接觀測。 |
| ch01 | 觀測差拆解 | \(\mathbb{E}[Y \mid D = 1] - \mathbb{E}[Y \mid D = 0] = \text{ATT} + \big(\mathbb{E}[Y(0) \mid D = 1] - \mathbb{E}[Y(0) \mid D = 0]\big)\) | 直接拿兩組平均相減，算出來的是「真實效應＋選擇偏誤」；樣本再大都消不掉後者。 |
| ch02 | 標準誤與兩組差標準誤 | \(\text{SE} = \sigma / \sqrt{n},\quad \text{SE}_{\text{diff}} = \sigma\sqrt{2/n}\) | 雜訊壓縮只隨樣本數平方根改善，精準度愈高邊際成本愈陡。 |
| ch02 | 雙樣本樣本數近似式 | \(n \approx 16\sigma^2 / \delta^2\) | 雙尾 \(\alpha = 0.05\)、檢定力 \(80\%\)、等變異常態近似下的每組樣本數；\(\delta\) 砍半，樣本數變 \(4\) 倍。 |
| ch03 | 目標族群遷移式 | \(\text{ATE}_{\text{target}} = \sum_x \text{CATE}(x)\,P_{\text{target}}(X = x)\) | 就算各子群體因果機制不變，只要目標市場人群組成改變，整體平均效應也可能縮水甚至翻號。 |
| ch04 | 女士品茶精確機率 | \(p = 1 / \binom{8}{4} = 1/70 \approx 1.43\%\) | 隨機化本身就能造出可精確計算的虛無分布，無須依賴常態假設。 |
| ch04 | 隨機化無偏識別 | \(\mathbb{E}[Y \mid D = 1] - \mathbb{E}[Y \mid D = 0] = \text{ATE}\) | 隨機分派讓處置獨立於潛在結果，把選擇偏誤在期望上歸零。 |
| ch05 | RCBD 與拉丁方陣變異分解 | \(SS_{\text{Total}} = SS_{\text{Treatment}} + SS_{\text{Block}} + SS_{\text{Error}}\) | 把已知的區集（或列、行）變異從誤差項抽出來，不必加樣本就能縮小 \(\sigma^2\)；須滿足可加性假設。 |
| ch05 | 交叉設計樣本節省比 | \(N_{\text{cross}} / N_{\text{parallel}} = \frac{1}{2} \cdot \frac{\sigma_e^2}{\sigma_b^2 + \sigma_e^2}\) | 讓受試者自己當對照組可徹底消除個體間變異 \(\sigma_b^2\)，前提是無殘留效應。 |
| ch06 | 全因子 vs OFAT 估計變異數 | \(\text{Var}(\hat{E}_A^{\text{factorial}}) = 4\sigma^2 / N\) 對比 \(\text{Var}(\hat{E}_A^{\text{OFAT}}) = 2(k+1)\sigma^2 / N\) | 相同總試驗數 \(N\) 下，全因子靠隱藏重複把變異數壓成 OFAT 的 \(2/(k+1)\) 倍，且能抓出交互作用。 |
| ch06 | 田口二次品質損失期望值 | \(\mathbb{E}[L(y)] = k\big[\sigma^2 + (\mu - T)^2\big]\) | 品質成本同時來自「打歪目標 \((\mu - T)^2\)」與「波動太大 \(\sigma^2\)」，兩者都要壓低。 |
| ch07 | 最陡上升步長比例 | \(\Delta x_j / \Delta x_i = b_j / b_i\) | 在編碼空間裡，哪個方向坡度愈陡就往哪個方向跨更大步，最快逼近山頂。 |
| ch07 | 二階反應曲面駐點 | \(\mathbf{x}_s = -\frac{1}{2}\mathbf{B}^{-1}\mathbf{b}\) | 令所有方向一階導數同時為零的極值點；由矩陣 \(\mathbf{B}\) 的特徵值判定山頂、山谷或馬鞍點。 |
| ch07 | 混料約束與 D-optimal 準則 | \(\sum_{i=1}^q x_i = 1,\; x_i \ge 0\)；\(\max_{\mathbf{X}} \det(\mathbf{X}^\top \mathbf{X})\) | 配方比例受限於單純形空間；若可行域不規則，改由演算法挑出參數誤差體積最小的點集。 |
| ch08 | SRM 卡方檢定 | \(\chi^2 = (N_A - E_A)^2 / E_A + (N_B - E_B)^2 / E_B\) | 檢驗實測分流人數是否偏離預期比例；一旦顯著失衡即暫停判讀、排查分流根因，待釐清前不可採信結果。 |
| ch08 | CUPED 調整與變異數縮減 | \(Y_{\text{cv}} = Y - \theta(X - \mathbb{E}[X])\)；\(\text{Var}(Y_{\text{cv}}) = \text{Var}(Y)(1 - \rho^2)\) | 取最佳係數 \(\theta^* = \text{Cov}(Y, X)/\text{Var}(X)\) 扣除實驗前基線差異；\(\rho = 0.7\) 時變異數剩 \(51\%\)，近似樣本翻倍。 |
| ch09 | 隨時有效 \(p\) 值保證 | \(\mathbb{P}_{H_0}(p_T^{\text{av}} \le \alpha) \le \alpha\) | 不論於哪個隨機停止時間 \(T\) 收手，第一型錯誤率皆守住 \(\alpha\)，代價是門檻較寬。 |
| ch09 | 累積後悔值與 UCB1 分數 | \(R_T = T\mu^* - \sum_{t=1}^T \mu_{A_t}\)；\(\text{UCB}_k(t) = \hat{\mu}_k(t) + c\sqrt{\ln t / N_k(t)}\) | 老虎機以最小化次優選擇損失為目標；UCB1 把不確定性折算成樂觀加分，自動平衡探索與利用。 |
| ch10 | 叢集設計效應與有效樣本數 | \(\text{DEFF} = 1 + (m - 1)\rho_{\text{ICC}}\)；\(n_{\text{eff}} = N / \text{DEFF}\) | 組內個體愈相像、單一叢集人數 \(m\) 愈大，有效樣本縮水愈慘，精準度上限由叢集個數 \(M\) 決定。 |
| ch11 | 零事件三倍法則 | \(p_{\max} \approx 3 / n\) | 追蹤 \(n\) 名受試者未見任何嚴重不良反應，僅能以 \(95\%\) 信心排除發生率高於 \(3/n\) 的風險。 |
| ch11 | 不完全順從之 ITT 稀釋 | \(\text{ITT} = c \cdot \tau_{\text{C}}\) | 若僅有比例 \(c\) 的人實際服藥，ITT 估計值會按比例稀釋，但仍保有無偏性與隨機化防線。 |
| ch11 | 平台試驗共享對照組總樣本 | \(N_{\text{shared}} = \frac{n}{2}(\sqrt{k} + 1)^2\)（對比獨立試驗 \(N_{\text{ind}} = 2kn\)） | 同時驗證 \(k\) 款新藥並共用同一對照組時，按 \(\sqrt{k}:1\) 比例配置可大幅減少總受試者與對照組人數。 |
| ch12 | 雙重差分估計量 | \(\hat{\tau}_{\text{DiD}} = (\bar{Y}_{T,\text{after}} - \bar{Y}_{T,\text{before}}) - (\bar{Y}_{C,\text{after}} - \bar{Y}_{C,\text{before}})\) | 用對照組的前後變化扣掉共同時間趨勢，在平行趨勢假設下識別處置組的 \(\text{ATT}\)。 |
| ch12 | 精確斷點迴歸估計量 | \(\tau_{\text{RDD}} = \lim_{x \to c^+} \mathbb{E}[Y_i \mid X_i = x] - \lim_{x \to c^-} \mathbb{E}[Y_i \mid X_i = x]\) | 比較緊貼門檻 \(c\) 兩側的極限落差，在無精準操弄假設下抓出門檻處的局部因果效應。 |
| ch12 | 華德工具變數估計量 | \(\tau_{\text{IV}} = \frac{\mathbb{E}[Y \mid Z = 1] - \mathbb{E}[Y \mid Z = 0]}{\mathbb{E}[D \mid Z = 1] - \mathbb{E}[D \mid Z = 0]} = \text{LATE}\) | 把工具變數對結果的總影響除以它撬動處置的順從率，在排除限制與單調性下還原順從者的因果效應。 |
| ch12 | 合成控制反事實 | \(\hat{Y}_{1t}(0) = \sum_{j=2}^{J+1} w_j Y_{jt}\)（\(w_j \ge 0,\; \sum w_j = 1\)） | 用事前資料替未受干預地區算出非負權重，凍結權重後向事後投影拼出虛擬對照組。 |
| ch13 | 代理指標因果拆解 | \(\tau_Y = \gamma\tau_S + \tau_{\text{direct}}\) | 處置對終極目標 \(Y\) 的影響除了經由代理指標 \(S\) 傳導，還可能走繞道項 \(\tau_{\text{direct}}\) 造成反效果。 |
| ch13 | 家族錯誤率與經驗貝氏收縮 | \(\text{FWER} = 1 - (1 - \alpha)^m\)；\(\hat{\tau}_{\text{shrunk}} = \frac{\sigma_\tau^2}{\sigma_\tau^2 + \text{SE}^2}\hat{\tau}_{\text{obs}}\) | 同時看 \(m\) 個獨立檢定會讓誤報率暴衝；對選出的贏家須依訊噪變異比例收縮，才不會中贏家詛咒。 |
| ch14 | 基準汙染觀測分數 | \(S_{\text{obs}} = (1 - c)\,s_{\text{gen}} + c\,s_{\text{mem}}\) | 排行榜分數是「真實泛化能力」與「題目外洩記憶分數」按汙染比例 \(c\) 加權後的混血兒。 |
| ch14 | 非確定評測預算與配對降變異 | \(\text{Var}(\bar{Y}) = \sigma_u^2 / m + \sigma_\varepsilon^2 / B\)；\(\text{Var}_{\text{paired}}(\bar{D}) = (\sigma_A^2 + \sigma_B^2 - 2\rho\sigma_A\sigma_B)/m\) | 固定呼叫預算 \(B = mk\) 時，拉高題目數 \(m\) 比重複抽同題划算；讓兩模型答同題可扣掉 \(2\rho\sigma_A\sigma_B\)。 |
| ch14 | 位置對調去偏 | \(\hat{\Delta} = (S_{(A,B)} + S_{(B,A)}) / 2\) | 交換兩模型呈現順序再評一次取平均，讓裁判的固定位置偏誤 \(b\) 正負相消。 |
| ch15 | 跨產業實驗資源總成本近似式 | \(C_{\text{pair}} \approx c \cdot \frac{32\sigma^2(1 - \rho^2)[1 + (m - 1)\text{ICC}]}{\delta^2}\) | 將單人成本、MDE、降變異與干擾代價寫進同一張帳本，直觀對照六大產業的約束差異。 |

---

## 三、中英對照術語白話索引（按部別與主題編排）

### Part I：實驗的本質、因果推論與效度（ch01–ch03）

| 中文術語 | 英文全名與縮寫 | 一句話白話意義 | 主責章節 |
|---|---|---|---|
| 潛在結果框架 | Potential Outcomes Framework | 把每個個體想像成同時存在「做了」與「沒做」兩個平行宇宙的因果記帳語言。 | ch01 |
| 因果推論的基本難題 | Fundamental Problem of Causal Inference | 同一個體在同一時刻只能活在一個平行宇宙，永遠缺了另一半反事實頁面。 | ch01 |
| 反事實 | Counterfactual | 現實中沒發生的那個平行宇宙結果，是所有對照組試圖替補的對象。 | ch01 |
| 個別處置效應 | Individual Treatment Effect, ITE | 同一個體接受處置與未接受處置的結果差值 \(\tau_i = Y_i(1) - Y_i(0)\)。 | ch01 |
| 平均處置效應 | Average Treatment Effect, ATE | 全體母體個別處置效應的平均值，是隨機實驗最常鎖定的目標。 | ch01 |
| 受處置者平均處置效應 | Average Treatment Effect on the Treated, ATT | 只算在實際接受處置那群人身上的平均因果效應。 | ch01 |
| 選擇偏誤 | Selection Bias | 兩組人在實驗還沒開始前就原本不一樣，導致觀測差歪掉的系統性誤差。 | ch01 |
| 資料生成機制 | Data-Generating Process, DGP | 真實世界裡決定變數如何產生與互相牽動的底層規則。 | ch01 |
| 主動干預 | Intervention | 實驗者親手撥動處置開關、改寫既有資料生成機制的動作。 | ch01 |
| 五道牆 | Five Walls | 橫在答案面前的五類結構障礙：雜訊、混淆、維度與成本、干擾與時間、倫理與不可干預。 | ch01 |
| 標準誤 | Standard Error, SE | 樣本平均數隨隨機抽樣晃動的典型幅度，等於 \(\sigma / \sqrt{n}\)。 | ch02 |
| 最小可偵測效應 | Minimum Detectable Effect, MDE | 實驗設計承諾在既定檢定力下能穩定抓出來的最小真實效應 \(\delta\)。 | ch02 |
| 樣本數平方反比律 | Inverse-Square Law of Sample Size | 想把偵測門檻 MDE 砍半，所需樣本數不是翻倍而是直接乘以 \(4\) 倍。 | ch02 |
| 第一型錯誤率 | Type I Error Rate (\(\alpha\)) | 明明沒效卻誤判有效的偽陽性率，代表放行壞改動的風險。 | ch02 |
| 第二型錯誤率 | Type II Error Rate (\(\beta\)) | 明明有效卻沒測出來的偽陰性率，代表錯殺好點子的風險。 | ch02 |
| 統計檢定力 | Statistical Power (\(1 - \beta\)) | 當真實效應達到 MDE 時，實驗成功抓出顯著訊號的機率。 | ch02 |
| Type M 錯誤 | Magnitude Error | 低檢定力實驗裡，好不容易跨過顯著門檻的估計值往往大幅誇大真實效應。 | ch02 |
| Type S 錯誤 | Sign Error | 低檢定力實驗裡，顯著結果的正負方向反而與真實效應完全相反。 | ch02 |
| 內部效度 | Internal Validity | 在這場實驗的圍牆裡面，你是否真的無偏抓到了因果關係。 | ch03 |
| 外部效度 | External Validity | 實驗裡抓對的結論，走出實驗室大門換了人群或現場之後還算不算數。 | ch03 |
| 混淆變因 | Confounder | 同時牽動處置分派與最終結果的第三變數，讓相關性偽裝成因果。 | ch03 |
| 中途流失／差異性流失 | Attrition / Differential Attrition | 受試者半途退出導致資料缺損；若兩組流失原因或比例不同，會重新砌起混淆牆。 | ch03 |
| 測量偏誤 | Measurement Bias | 量測方法或記錄品質對處置組與對照組大小眼，造出虛假差距。 | ch03 |
| 可遷移性 | Transportability | 判斷並換算「來源實驗結論能否、以及如何搬移到目標環境」的系統方法。 | ch03 |
| 療效 vs 實效 | Efficacy vs Effectiveness | 理想控管環境下能做到的效果（療效）對比日常真實現場落地的效果（實效）。 | ch03 |
| 異質性處置效應 | Heterogeneous Treatment Effects, HTE | 同一個改動對不同子群體效果不同，甚至對甲有效、對乙有害。 | ch03 |
| 條件平均處置效應 | Conditional Average Treatment Effect, CATE | 鎖定特定特徵子群體 \(X = x\) 算出的平均因果效應。 | ch03 |
| 霍桑效應 | Hawthorne Effect | 受試者因為知道自己正被實驗觀察，而暫時改變原有行為的現象。 | ch03 |
| 需求特徵 | Demand Characteristics | 受試者猜測實驗者想看到什麼結果，進而無意間配合演出。 | ch03 |
| 執行保真度落差 | Implementation Fidelity Gap | 實驗期間投入頂配資源執行，全面推行後卻因資源稀釋而讓處置變質的落差。 | ch03 |

### Part II：古典實驗設計——對照、區集、因子與曲面（ch04–ch07）

| 中文術語 | 英文全名與縮寫 | 一句話白話意義 | 主責章節 |
|---|---|---|---|
| 對照組 | Control Group | 與處置組並排推進、用來當作反事實替身的基準組別。 | ch04 |
| 安慰劑效應 | Placebo Effect | 受試者單純因相信自己正在接受治療而產生的主觀或生理好轉。 | ch04 |
| 觀察者偏誤 | Observer Bias | 評估者因為知道受試者分在那一組，量測與打分時不自覺往預期方向傾斜。 | ch04 |
| 盲法（單盲／雙盲／評估者盲法） | Blinding / Masking | 刻意對受試者、執行者或評估者隱藏分組，切斷心理預期造成的測量偏誤。 | ch04 |
| 分派隱藏 | Allocation Concealment | 在受試者正式入組前封鎖下一位分派結果，防止招募者暗中挑人進組。 | ch04 |
| 隨機化 | Randomization | 把分組權交給純粹機率，在期望上一次切斷所有已知與未知混淆變因。 | ch04 |
| 隨機對照試驗 | Randomized Controlled Trial, RCT | 結合隨機分組與平行對照組，用來正面拆解混淆牆的標準設計。 | ch04 |
| 隨機化檢定 | Randomization Test | 直接利用隨機分派的組合數建構精確虛無分布，無須假設資料服從常態。 | ch04 |
| 重複 | Replication | 把同一處置施於多個獨立單位，用來壓低隨機波動並估計誤差大小。 | ch04 |
| 區集化 | Blocking | 事前把已知特徵相近的單位綁成一組，只在組內隨機分派以鎖住已知雜訊。 | ch05 |
| 完全隨機設計 | Completely Randomized Design, CRD | 不先劃分區集、將全部單位直接隨機分派至各處置的基礎設計。 | ch05 |
| 隨機完全區集設計 | Randomized Complete Block Design, RCBD | 每個區集都完整放入所有處置並隨機排列，從誤差項中剝離單一方向雜訊。 | ch05 |
| 拉丁方陣 | Latin Square | 讓每種處置在每列每行各出現一次，同時封鎖兩個正交方向已知雜訊的設計。 | ch05 |
| 希臘拉丁方陣 | Graeco-Latin Square | 疊合兩張正交拉丁方陣，一次控制三個干擾方向的結構設計。 | ch05 |
| 裂區設計 | Split-Plot Design | 當部分因子難以頻繁切換（主區）而另一些容易切換（副區）時，分層配置並具兩套誤差的設計。 | ch05 |
| 交叉設計 | Crossover Design | 讓同一受試者先後接受兩種處置、自己當自己對照組，徹底消去個體間差異。 | ch05 |
| 殘留效應／洗脫期 | Carryover Effect / Washout Period | 前期處置的餘波拖到後期造成汙染，須靠不給藥的空白洗脫期清除。 | ch05 |
| N-of-1 隨機對照試驗 | N-of-1 Trial | 只針對單一慢性病患反覆隨機交替處置的個人化交叉試驗。 | ch05 |
| 一次單因子法 | One Factor at a Time, OFAT | 每次只改一個變數的直覺測法，既浪費樣本又完全看不見交互作用。 | ch06 |
| 全因子設計 | Full Factorial Design (\(2^k\)) | 跑遍所有因子高低水準組合的設計，同時兼顧高樣本效率與完整交互作用估計。 | ch06 |
| 隱藏重複 | Hidden Replication | 全因子設計裡每個主效應都能動用全場資料計算，不必額外加跑重複試驗。 | ch06 |
| 主效應／交互作用 | Main Effect / Interaction | 單一因子的平均影響（主效應），以及兩因子合在一起產生額外增減的效果（交互作用）。 | ch06 |
| 部分因子設計 | Fractional Factorial Design (\(2^{k-p}\)) | 只跑全因子的一小部分組合，用可控混疊換取指數級的試驗次數縮減。 | ch06 |
| 混疊與解析度 | Aliasing / Resolution (III, IV, V) | 部分因子中不同效應綁在同一欄位無法拆開的現象；解析度標示混疊發生的層級。 | ch06 |
| 效應稀疏／效應階層原則 | Effect Sparsity / Effect Hierarchy | 多數系統由少數關鍵因子主導，且主效應與低階交互作用通常遠大於高階項。 | ch06 |
| 田口穩健設計 | Taguchi Robust Design | 調校可控因子使產品對不可控雜訊因子遲鈍，從追高均值轉向壓低品質波動。 | ch06 |
| 正交表／二次品質損失函數 | Orthogonal Arrays / Quadratic Loss Function | 田口用來排列控制與雜訊因子的標準表，以及把偏離目標值一律計為平方損失的成本觀。 | ch06 |
| 反應曲面法 | Response Surface Methodology, RSM | 透過「篩選 → 最陡上升爬坡 → 二階曲面擬合」分階段尋找連續變數最佳點的序貫方法。 | ch07 |
| 最陡上升路徑 | Path of Steepest Ascent | 順著一階近似平面的最大坡度方向跨步，最快離開平坦山腳逼近高點區域。 | ch07 |
| 中心複合設計 | Central Composite Design, CCD | 在二水準因子點上加鋪中心點與星點，直接沿用舊資料升級出二階曲面的設計。 | ch07 |
| Box-Behnken 設計 | Box-Behnken Design, BBD | 刻意避開所有極端角落、把試驗點放在稜邊中點與中心的安全三水準曲面設計。 | ch07 |
| 混料設計／單純形 | Mixture Design / Simplex | 針對成分比例總和必為 \(100\%\) 的配方問題，在單純形幾何內配置試驗點的設計。 | ch07 |
| D-optimal 最佳設計 | D-Optimal Design | 當可行域不規則或預算非標準時，靠演算法挑出參數估計體積最小的試驗點組合。 | ch07 |

### Part III：線上與動態實驗——A/B 測試、序貫檢定與干擾（ch08–ch10）

| 中文術語 | 英文全名與縮寫 | 一句話白話意義 | 主責章節 |
|---|---|---|---|
| 線上受控實驗／A/B 測試 | Online Controlled Experiments / A/B Testing | 在大流量數位產品裡隨機分流用戶，用來驗證極微小改動效應的常態化實驗。 | ch08 |
| A/A 測試 | A/A Testing | 給兩組完全相同版本跑實驗，用來檢查分流系統與統計工具本身有沒有生病。 | ch08 |
| 樣本比例失衡 | Sample Ratio Mismatch, SRM | 兩組實際人數比例顯著偏離設定值，代表分流或埋點可能損毀，須暫停判讀、排查分流根因，待釐清前不可採信結果。 | ch08 |
| 分層抽樣／事後分層 | Stratification / Post-stratification | 先按已知特徵把用戶切層再分流（或事後加權），把已知群體差異從雜訊中扣掉。 | ch08 |
| 離群值截尾 | Winsorization | 用同一上限把極端大戶的數值壓平，避免少數離群值綁架整場實驗的平均數。 | ch08 |
| CUPED | Controlled-Experiment Using Pre-Experiment Data | 用實驗前歷史資料扣除每個人原本的高低差，不花流量就把變異數縮成 \((1 - \rho^2)\) 倍。 | ch08 |
| 處置後偏誤 | Post-Treatment Bias | 誤拿實驗開始後受處置影響的指標當共變數調整，親手扭曲原本無偏的因果估計。 | ch08 |
| 偷看問題／選擇性停止 | Peeking Problem / Optional Stopping | 實驗中途反覆偷看 \(p\) 值並一看到顯著就停機，會把真實誤報率遠遠拉破 \(5\%\)。 | ch09 |
| 群組序貫設計 | Group Sequential Design, GSD | 預先安排幾次期中檢查並設下更嚴格的早期門檻，合法把錯誤預算分期花掉。 | ch09 |
| \(\alpha\) 消耗函數 | Alpha Spending Function | 依實際累積的資訊比例彈性核銷第一型錯誤預算，容許不固定次數的期中檢查。 | ch09 |
| 隨時有效 \(p\) 值／mSPRT | Always-Valid \(p\)-values / Mixture SPRT | 以稍寬的顯著門檻換取「隨時查看、隨時停機都守住 \(\alpha\)」的線上序貫檢定框架。 | ch09 |
| 多臂老虎機 | Multi-Armed Bandit, MAB | 動態把流量往表現好的方案集中，追求總收益最大化而非均等估計每個方案的因果效應。 | ch09 |
| 累積後悔值 | Cumulative Regret | 整個過程的實際總收益，與事後諸葛全程押注最佳方案之間少賺的累積差額。 | ch09 |
| 探索與利用權衡 | Exploration–Exploitation Trade-off | 該花流量試探還沒摸清的選項（探索），還是集中押注目前贏家賺錢（利用）的兩難。 | ch09 |
| UCB1／湯普森抽樣 | Upper Confidence Bound / Thompson Sampling | 兩大主流老虎機演算法，分別以樂觀信賴上界與後驗機率抽樣自動平衡探索與利用。 | ch09 |
| 自適應抽樣偏誤 | Adaptive Sampling Bias | 表現暫時落後的方案提早被砍流量，導致直接取樣本平均時系統性低估其真實水準。 | ch09 |
| 穩定單位處置值假設 | Stable Unit Treatment Value Assumption, SUTVA | 假設個體之間互不傳染干擾且處置版本一致，是古典與基礎 A/B 測試的隱形地基。 | ch10 |
| 全局處置效應 | Global Treatment Effect, GTE | 全市場全數上線新版本對比全市場維持舊版本的真實總體效應。 | ch10 |
| 社群網路溢出／市場競食 | Network Spillover / Marketplace Interference | 處置組透過人際互動外溢影響對照組，或在雙邊市場裡搶走對照組有限資源的干擾。 | ch10 |
| 叢集隨機化／圖叢集隨機化 | Cluster / Graph Cluster Randomization | 把互動密集的單位整包成團塊再隨機分派，把干擾關在同一個房間裡。 | ch10 |
| 組內相關係數／設計效應 | Intraclass Correlation Coefficient (ICC) / Design Effect (DEFF) | 衡量同一叢集內個體有多像（ICC），以及叢集化讓變異數放大多少倍（DEFF）。 | ch10 |
| 時間切換實驗 | Switchback Experiment | 空間切不開時改切時間，讓全市場按時段輪流切換處置與對照組。 | ch10 |
| 雙邊隨機化／多飽和度設計 | Two-Sided / Multiple-Saturation Randomization | 同時切分買賣雙方或施以不同滲透率，直接拆出直接效應與市場干擾偏誤。 | ch10 |
| 自我中心叢集隨機化 | Ego-Cluster Randomization | 把核心用戶與其直接鄰居打包成局部星狀小網，專門用來量測一階社群溢出。 | ch10 |
| 地理實驗／配對市場設計 | Geo-Experiments / Matched-Market Design | 以城市或指定市場區域為單位做投放對照，解決線下與跨裝置廣告的干擾難題。 | ch10 |

### Part IV：倫理、準實驗與量測陷阱（ch11–ch13）

| 中文術語 | 英文全名與縮寫 | 一句話白話意義 | 主責章節 |
|---|---|---|---|
| 知情同意 | Informed Consent | 受試者在充分知曉風險與權益後自願參與，是人體試驗不可妥協的倫理底線。 | ch11 |
| 臨床均勢 | Clinical Equipoise | 醫學界真心不知道哪種療法較好時，才具備把病人隨機分組的倫理正當性。 | ch11 |
| 臨床四期架構 | Phase I–IV Clinical Trials | 依序把關安全劑量（I）、初步療效（II）、確證性 RCT（III）與上市後監測（IV）的閘門。 | ch11 |
| 意向治療分析 | Intention-to-Treat, ITT | 不管病人後來有沒有按時吃藥，一律留在原隨機分派組別計算，守住因果無偏。 | ch11 |
| 符合計畫書分析 | Per-Protocol, PP | 只挑乖乖吃藥的人分析，極易因健康順從者效應破壞隨機化平衡。 | ch11 |
| 獨立資料監測委員會 | Data and Safety Monitoring Board, DSMB | 獨立檢視期中解盲數據、有權因安全危害或壓倒性療效提前喊停的第三方裁判。 | ch11 |
| 適應性設計 | Adaptive Trials | 依事前寫死並驗證的規則，在試驗中途動態調整樣本數、劑量或分組比例的設計。 | ch11 |
| 主計畫書試驗（籃式／傘式／平台） | Master Protocols (Basket / Umbrella / Platform Trials) | 共享研究基礎設施與對照組，同步評估多種療法或多種分子亞型的現代臨床架構。 | ch11 |
| 自然實驗／準實驗 | Natural Experiment / Quasi-Experiment | 無法主動隨機分派時，向自然、法規或歷史裂縫借對照組，以識別假設換取因果估計。 | ch12 |
| 雙重差分法 | Difference-in-Differences, DiD | 比較處置組與對照組在政策前後的變化差值，依賴平行趨勢假設消除固定差異與共同趨勢。 | ch12 |
| 平行趨勢假設 | Parallel Trends Assumption | 假設若沒發生政策干預，處置組與對照組原本會沿著平行軌跡往前走。 | ch12 |
| 斷點迴歸設計 | Regression Discontinuity Design, RDD | 比較資格門檻緊鄰兩側個體的局部落差，要求門檻附近無法被個體精準操弄。 | ch12 |
| 工具變數 | Instrumental Variable, IV | 靠只推動處置但不直接碰結果的外生推力 \(Z\)，撬開內生混淆估計因果。 | ch12 |
| 排除限制 | Exclusion Restriction | 工具變數最關鍵也最難驗證的假設：外生推力只能透過處置這條路影響結果。 | ch12 |
| 局部平均處置效應 | Local Average Treatment Effect, LATE | 工具變數真正估出的不是全體平均，而是只針對受推力改變選擇之順從者的因果效應。 | ch12 |
| 合成控制法 | Synthetic Control Method | 當只有單一地區接受政策時，用多個未受影響地區的加權組合拼出一個虛擬對照組。 | ch12 |
| 代理指標陷阱／代理悖論 | Surrogate Metrics Trap / Surrogate Paradox | 拿短期指標代替長期終極目標時，推高代理分數卻可能因繞道副作用反而傷害終極結果。 | ch13 |
| 新奇效應／習慣阻力 | Novelty Effect / Primacy Effect | 老用戶剛遇改版時因新鮮感暫時變好，或因操作習慣被打亂而暫時掉分的短期幻覺。 | ch13 |
| 古德哈特定律 | Goodhart's Law | 當一個衡量指標變成優化目標，大家會學會刷分數而非創造真實價值，指標隨即失靈。 | ch13 |
| 綜合評估準則／護欄指標 | Overall Evaluation Criterion (OEC) / Guardrail Metrics | 用單一北極星指標拍板好壞（OEC），並以嚴控漏報的紅線指標守住底線安全（護欄）。 | ch13 |
| 多重比較／家族錯誤率／錯誤發現率 | Multiple Comparisons / FWER / FDR | 同時測太多指標或方案會讓假陽性暴衝，須改以控管至少誤報一次（FWER）或誤報比例（FDR）。 | ch13 |
| 贏家詛咒 | Winner's Curse | 從眾多候選裡挑出最亮眼贏家上線後，因選擇偏誤疊加迴歸均值導致真實增幅大幅縮水。 | ch13 |
| 經驗貝氏收縮估計 | Empirical Bayes Shrinkage | 依真實訊號與雜訊的變異數比例，把過度樂觀的極端觀測值往均值拉回的修正法。 | ch13 |

### Part V：軟體工程、AI 評估與跨產業比較（ch14–ch15）

| 中文術語 | 英文全名與縮寫 | 一句話白話意義 | 主責章節 |
|---|---|---|---|
| 消融實驗 | Ablation Study | 每次拔掉一個系統元件觀察效能掉多少，本質是 OFAT，容易錯看元件間的交互作用。 | ch14 |
| 基準汙染／動態基準 | Data Contamination / Dynamic Benchmarks | 公開考題滲入訓練集讓高分變成背題紅利；改以持續更新的動態題庫重建外部效度。 | ch14 |
| 配對比較 | Paired Comparison | 讓兩個模型答完全相同的題目再算逐題勝負差，借區集化把題目難度雜訊消掉。 | ch14 |
| 以模型當裁判 | LLM-as-a-Judge | 讓大型語言模型替系統輸出打分，須防範位置偏誤、冗長偏誤與自我偏好偏誤。 | ch14 |
| 位置對調 | Position Swapping | 盲評時交換兩模型的呈現順序重評一次取平均，對稱抵銷裁判偏愛特定位置的毛病。 | ch14 |
| 混沌工程 | Chaos Engineering | 在生產環境裡控制爆炸半徑、主動注入故障以檢驗穩態假說的系統韌性受控實驗。 | ch14 |
| 金絲雀發布 | Canary Release | 把小股真實流量切向新版本並與同條件基準實例對照，在全量上線前攔截事故的微縮實驗。 | ch14 |
| 五維產業約束 | Five Industry Constraints | 樣本成本、同時因子數、回饋週期、干擾強度與倫理紅線——這五個參數決定各產業用哪把武器。 | ch15 |
| 跨產業技術遷徙 | Cross-Industry Method Migration | 當兩個產業撞上相同約束時，源自甲產業的實驗設計會換上制服遷徙到乙產業。 | ch15 |
