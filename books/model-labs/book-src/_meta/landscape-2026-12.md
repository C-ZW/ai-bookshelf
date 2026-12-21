---
last_verified: 2026-12-17
review_after_days: 90
status: verified-baseline
source: web research 2026-12-17 (3 Hydrogen research subagents, synthesized by Neon; superseding landscape-2026-06.md)
topic: "Why eight AI labs' LLMs have different strengths — fact baseline (2026-12)"
---

# AI-Lab Landscape Fact Baseline (landscape-2026-12)

This file is the single source of truth for the book *《藍圖之外：同一套 Transformer，八家大模型為何各擅勝場》* as of **2026-12-17** (superseding `landscape-2026-06.md`).
Chapter authors: do NOT pull versions, prices, GPU counts, or rankings from memory. Pull them from here, and copy the date stamp (`截至 2026-12`) with them.

## How to read the confidence markers

| Marker | Meaning | How to write it |
|---|---|---|
| ✅ | **Confirmed** — primary source (lab blog, arXiv paper, court filing, Wikipedia with citation) or ≥2 independent reputable sources agree. | State as fact, keep the date stamp. |
| 🟡 | **Reputation / directional** — widely believed consensus or reputable secondary reporting; exact boundaries or rankings shift over time. | Write as "is known for / associated with / reported around", never "is the best at". |
| ⚠️ | **Unconfirmed / contested / self-reported / fast-moving** — disputed numbers, Musk/press projections, or unshipped announcements. | Hedge explicitly. Name the dispute. Do not assert as timeless fact. |

**Golden rule for the whole book:** there is NO single uniform winner, rankings change monthly, and benchmarks saturate or leak. Every "X is strongest at Y" must be framed as "截至 2026-12，X 以 Y 著稱."

---

# PART 1 — THE EIGHT LABS (as of 2026-12)

---

## 1. OpenAI

### Models (as of 2026-12)
- ✅ **GPT-5 → GPT-6 generational shift**: After consolidating into GPT-5 in Feb 2026 (retiring GPT-4 and standalone o-series) and shipping **GPT-5.6** (2026-07-09), OpenAI transitioned in Sep–Dec 2026 to the **GPT-6** family organized in celestial capability/cost tiers (**Astra** = flagship, **Sol** = balanced workhorse, **Terra** = visual/computer-use, **Luna** = economy):
  - **GPT-6 Astra** (2026-09-03), **GPT-6 Sol & Luna** (2026-09-22), **GPT-6.1 Sol** (2026-09-29), **GPT-6 Instant** (Oct 2026), **GPT-6.1 Terra** (2026-10-26), **GPT-6 Cyber** (Nov 2026), **GPT-6.2 Astra/Sol** (2026-11-17), and current flagship **GPT-6.3 Astra** (**2026-12-11**).
- ✅ **Durable product architecture preserved**: OpenAI's **unified router** (auto-routing across tiers/thinking depth) plus explicit `reasoning_effort` dial (`low` / `medium` / `high` / `xhigh` / `max`) remains the structural constant even as point-versions churn rapidly.

### Known strengths (🟡 reputation)
- Broadest general capability, agentic coding/computer-use, knowledge work, and unmatched consumer mindshare.

### Product / strategy
- ✅ **ChatGPT scale**: Reached **1.2 billion weekly active users (WAU)** (first disclosed at DevDay 2026-09-29, reaffirmed Nov–Dec 2026; up from ~900M in Feb 2026). 🟡 Standalone MAU tracked ~1.38B; **>100M total paid subscribers** (individual + business combined) reported Dec 2026.

### Compute / infra
- ✅ **Microsoft Azure relationship amended (Apr 2026)**: Removed cloud exclusivity (allowing multi-cloud scaling) and capped OpenAI's revenue-share payments to Microsoft at **$38B through 2030**. Azure remains a foundational host for first-party products and stateless APIs; Amazon and Nvidia also joined as strategic investors in early 2026.
- ✅ **Stargate mixed reality**: On **2026-12-14/15**, Oracle announced completion of the initial **Stargate Abilene, TX** campus ahead of schedule (**832 MW** IT capacity, **455,000 Nvidia GB200** GPUs running OpenAI workloads under the $300B Oracle–OpenAI deal). However, Stargate remains friction-filled: tentative Abilene expansion was scrapped earlier in 2026, New Mexico and Wisconsin sites faced permitting/construction delays, and OpenAI pulled back from UK and Narvik (Norway, taken over by Microsoft).

### Signature techniques
- RLHF at scale (InstructGPT, Mar 2022) → kicked off the reasoning-model era (o1, Sep 2024) → unified router + tunable reasoning effort across GPT-5/GPT-6.

### ✏️ Signature strength & the WHY
**OpenAI: broadest general capability + consumer dominance + pioneered reasoning. WHY = first-mover on RLHF-chat (ChatGPT) and RL-reasoning (o1), massive consumer scale (1.2B WAU) feeding product iteration, and multi-cloud + Stargate compute expansion.**

---

## 2. Google DeepMind

### Models (as of 2026-12)
- ✅ **Gemini 3.5 Pro skipped wide GA**: Unveiled at Google I/O (2026-05-19) with a 2M-token context target, Gemini 3.5 Pro missed June and July 2026 targets due to coding and token-efficiency shortfalls (reported by Bloomberg Jul 2026) and was effectively bypassed as DeepMind pivoted directly to **Gemini 4**.
- ✅ **Gemini 4 family (Oct–Nov 2026)** — chemical-element naming:
  - **Gemini 4 Argon** (preview 2026-09-30, GA 2026-10-13)
  - **Gemini 4 Carbon** (flagship: deepest reasoning, long-horizon coding, cybersecurity; preview 2026-10-28, GA **2026-11-10**)
  - **Gemini 4 Hydrogen** (fast, cost-effective daily/agentic workhorse; **2026-11-12**)
  - **Gemini 4 Neon** (balanced depth/efficiency; **2026-11-18**)
- ✅ **Context window & Deep Think**: Gemini 4 ships with a **unified 1M-token context window** (shared across input, reasoning, and long decode) — the 2M window from 3.5 Pro did not ship on Gemini 4 (Gemini 1.5 Pro's 2024 2M window remains the historical proof point). "Deep Think" evolved into tunable thinking levels (`low` / `medium` / `high` / `xhigh`).

### Known strengths (🟡 reputation)
- Long context + native multimodality (text/image/audio/video) + deep reasoning and scientific research heritage.

### Product / strategy
- ✅ **Gemini app crossed 1 billion MAU on 2026-08-11** (announced by Sundar Pichai; Google's 14th product to 1B, fastest-growing; up from ~750M earlier in 2026). Embedded across Search (AI Overviews / AI Mode), Workspace, and Android.

### Compute / infra — TPU vertical integration goes external
- ✅ **TPU v7 (Ironwood)** deployed in 9,216-chip liquid-cooled pods. **8th-gen TPU** expanded from **TPU 8t** (training) & **TPU 8i** (inference, Apr 2026) to **TPU 8tx** (confidential computing) and **TPU 8i Max** (multi-chip packaged for massive-context agents, **2026-11-09**).
- ✅ **Major strategic shift (H2 2026)**: Google broke its historical "internal-only TPU" posture — beginning to **sell TPU racks externally** (including to rival clouds like OCI) and open-sourcing **TorchTPU** (**2026-10-20**, co-developed with Meta) to run PyTorch natively on TPUs.

### Research depth / heritage
- ✅ AlphaGo (2016), AlphaFold2 (2020; Hassabis & Jumper shared 2024 Nobel Prize in Chemistry).

### ✏️ Signature strength & the WHY
**Google DeepMind: long context + native multimodal + deep research bench. WHY = TPU vertical integration (now expanding externally via rack sales & TorchTPU), AlphaGo/AlphaFold RL-and-science heritage, and Search-scale efficiency pressure.**

---

## 3. Anthropic

### Models (as of 2026-12)
- ✅ **June 2026 Fable 5 / Mythos 5 export-control episode**: After launching Fable 5 & Mythos 5 (2026-06-09), a U.S. government emergency export-control directive (over cyber-safeguard jailbreak concerns) forced Anthropic to globally suspend both on **2026-06-12**; controls lifted for Mythos 5 (vetted U.S. orgs) on **2026-06-26** and globally for Fable 5 on **2026-06-30**, redeploying **2026-07-01**. Permanent subscription rules settled: Pro = usage credits only for Fable; Max/Ultra = up to 50% of weekly limits.
- ✅ **Project Glasswing → Cyber Verification Program (CVP)**: Folded in **Oct 2026** into a 3-tier **Cyber Verification Program** (*Defense / Red Team / Specialized Access*) plus a parallel **Life Sciences Verification Program** for restricted Mythos access.
- ✅ **Claude 5 / 5.5 / 5.2 lineup replaced 4.x across H2 2026**:
  - Claude Sonnet 5 (late Jun 2026), Claude Opus 5 (late Jul 2026), Claude Fable 5.1 (2026-09-01)
  - **Claude Opus 5.5** (2026-09-22), **Claude Sonnet 5.5** (2026-09-28), **Claude Haiku 5.5** (2026-10-07)
  - Current pinnacle: **Claude Fable 5.2 & Mythos 5.2** (**2026-11-09**, 1M context, 128K max output).

### Known strengths (🟡 reputation)
- Coding & long-horizon agentic reliability (Claude Code, computer-use), instruction-following, safety & interpretability depth.

### Alignment / safety & interpretability
- ✅ **Constitutional AI / RLAIF** (Bai et al., Dec 2022, arXiv:2212.08073).
- ✅ **Interpretability leadership**: Open-sourced `circuit-tracer` (cross-layer transcoders & attribution graphs), published **Emotion Concepts** (Apr 2026), **Jacobian Lens / Global Workspace** (Gurnee et al., Jul 2026), and **Natural Language Autoencoders (NLAs)** (late 2026).

### Compute / infra — multi-cloud + rival-cluster lease
- ✅ **AWS Trainium** remains primary (Project Rainier; Trainium3 scaling in 2026; Trainium3SR unveiled at re:Invent 2026).
- ✅ **3.5 GW Google TPU / Broadcom deal (Apr 2026)**: Three-way agreement for ~3.5 GW of next-gen Google TPU capacity (2027–2031).
- ✅ **Colossus 1 lease (mid-2026)**: Signed a multi-year lease (through mid-2029) with rival xAI/SpaceX for **>220,000 Nvidia GPUs (~300 MW)** at Colossus 1 to relieve Claude / Claude Code capacity bottlenecks.

### ✏️ Signature strength & the WHY
**Anthropic: coding/agentic reliability + safety & interpretability depth. WHY = Constitutional AI/RLAIF scaling alignment, the industry's deepest mechanistic interpretability bench, and a pragmatic multi-cloud (Trainium + TPU + leased Nvidia) compute base.**

---

## 4. Meta

### The H2 2026 evolution: Closed frontier + selective open-weight return under "Muse"
- ✅ **Dual-track strategy (not purely closed, not Llama 5)**:
  - **Closed-weight frontier stuck**: Meta Superintelligence Labs (MSL, under Alexandr Wang) followed Muse Spark (2026-04-08) with **Muse Spark 1.1** (Jul), **Muse Spark 1.3** (Sep), and proprietary flagship **Muse Wonder & Muse Wonder Full** (**2026-10-12**, featuring Active Memory/Active Focus) + **Muse Code** CLI agent (beta Aug 2026).
  - **Selective open-weight return (under "Muse", not Llama)**:
    - **Muse Glimmer** (**2026-08-10**): ~30B dense local agentic model, distilled from Spark, 128K context, **Apache 2.0**.
    - **Muse Spark Open** (**2026-10-15**): Frontier sparse MoE (**816B total / ~42B active**, 256 experts, **1M context**, native multimodal) under a custom **Muse Model License** (commercial scale restrictions on large MaaS providers).
  - ✅ **No Llama 4.5, Llama 5, or Llama 4 Behemoth shipped**: Meta's frontier roadmap shifted to the Muse family.

### Compute / infra
- ✅ **FY2026 Capex narrowed upward to $135B–$145B** (Q3 2026 earnings, 2026-10-21; up from ~$72B in 2025).
- ✅ Building multi-GW superclusters: **Prometheus** (1 GW, New Albany, Ohio — initial phases online) and **Hyperion** (Richland Parish, Louisiana — scaling toward 5 GW). Also co-developed open-source **TorchTPU** with Google (Oct 2026).

### ✏️ Signature strength & the WHY
**Meta: built the open-weight ecosystem (Llama), pivoted closed at the frontier (Muse Spark/Wonder), then settled into a dual-track strategy (closed flagship + selective open Muse Glimmer/Spark Open). WHY = massive 3B-user platform monetization pull and $135B–$145B capex forced frontier protection, while ecosystem goodwill and developer adoption pulled Meta back to selective open weights.**

---

## 5. Mistral AI

### Models (as of 2026-12)
- ✅ **Mistral Large 4 ("Le Chonk")**: Preview API **2026-10-06**; open weights on Hugging Face (`mistralai/Mistral-Large-4-1T-A52B`) **2026-10-29**. Sparse MoE: **~1.05T total / ~52B active** (~49B routing), natively multimodal (text+image), **1M context**, 160+ languages. Trained from scratch on ~3,800 Nvidia Grace Blackwell GPUs in European DCs.
- ✅ **MAJOR LICENSE SHIFT (No longer Apache 2.0 on flagship)**: Unlike Mistral Large 3 (Apache 2.0), **Mistral Large 4** uses the **Mistral Ecosystem Open-Weight License** — permits download, modification, fine-tuning, and internal/commercial app use, **but prohibits third-party Model-as-a-Service (MaaS) / API resale without a separate commercial license**.
- 🟡 **Mistral Small 4** (119B total / ~6.5B–8B active MoE, 256K ctx) remains the lightweight workhorse alongside specialized models (Voxtral 3, Timestral). **Mistral Forge** is active with named enterprise adopters (**ASML, Ericsson, ESA, Singapore's HTX**).

### Sovereignty & compute
- ✅/🟡 **Bruyères-le-Châtel (Paris) Sovereign DC**: $830M debt financing, **44 MW**, **13,800 Nvidia GB300 GPUs**, came online around **mid-2026** ("Mistral Compute").
- ✅/🟡 **Les Ulis (Paris region) Inference Cluster**: **10 MW** facility backed by **€229M** debt finalized **Dec 2026** (50% French state guarantee).
- 🟡 **Sweden expansion**: €1.2B EcoDataCenter partnership in Borlänge (23 MW, targeted 2027).

### ✏️ Signature strength & the WHY
**Mistral: efficient MoE engineering + European sovereign AI stack (now protecting flagship API monetization via anti-MaaS-resale open-weight licensing). WHY = small-team efficiency culture, EU sovereign demand (French state guarantees, ASML/Ericsson/ESA), and commercial realism forcing a shift off pure Apache 2.0 on its 1T flagship.**

---

## 6. xAI (acquired by SpaceX → SpaceXSI)

### Corporate & Models (as of 2026-12)
- ✅ **SpaceX acquired xAI (2026-02-02)**: All-stock merger valuing xAI at **$250B** and SpaceX at **$1T** (**$1.25T combined**); AI division operates under **SpaceXSI** (*SpaceX Super Intelligence*). Strategic rationale includes long-term orbital solar-powered data centers.
- ✅ **Grok 5 STILL NOT publicly shipped (as of 2026-12-17)**: Remains "in training" (pushed toward late 2026 / 2027+). ⚠️ The **~6T parameter** MoE claim remains an unverified Musk/press projection.
- ✅ **Current flagship — Grok 4.7** (**2026-09-21**): 500K context window, coding & knowledge-work focus ($2/$6 per 1M input/output tokens).

### Colossus 1 & 2
- ✅/🟡 **Colossus 1 (Memphis)** (~230k GPU range): In a striking industry twist, **rival Anthropic leased >220,000 Nvidia GPUs (~300 MW)** at Colossus 1 through mid-2029.
- 🟡/⚠️ **Colossus 2 (Whitehaven / Southaven, MS)**: Scaling with GB200/GB300 GPUs; self-reported/press figures cite **~555k GPUs scaling toward 1M–1.2M** (⚠️ self-reported/fast-moving); ~1 GW continuous load expanding toward 1.5–2 GW, facing Clean Air Act / NOx lawsuits (SELC/NAACP) over unpermitted natural gas turbines.

### Real-time data from X
- ✅ Native access to real-time X (Twitter) firehose remains Grok's structural differentiator.

### ✏️ Signature strength & the WHY
**xAI / SpaceXSI: speed-to-scale + real-time X data + brute-force compute (now backed by SpaceX capital). WHY = self-built Colossus megaclusters (large enough to even lease surplus capacity to Anthropic) and privileged X firehose access — though Grok 5's repeated slippage shows raw compute alone doesn't guarantee frontier cadence.**

---

## 7. DeepSeek

### Models & Pricing (as of 2026-12)
- ✅ **DeepSeek-V3** (Dec 2024, arXiv:2412.19437, 671B/37B MoE) & **DeepSeek-R1** (2025-01-20, open-weight reasoning shock) remain the historical milestones.
- ✅ **DeepSeek-V4 (Pro & Flash)** (Apr 2026) confirmed **open-weight under permissive MIT License**: `DeepSeek-V4-Pro` (1.6T total / 49B active MoE) and `DeepSeek-V4-Flash` (284B total / 13B active MoE), **1M context** (DeepSeek Sparse Attention).
- ✅ **New release — `DeepSeek-V4.1-Flash-1214`** (**2026-12-14**, **MIT License**): Causal Encoder-Decoder (CED) MoE with native multimodality, compressed KV cache, parallel tool calling, and long-horizon desktop **Computer Use Agent** capabilities.
- ✅ **DeepSeek-R2 has NOT shipped as a standalone model (as of 2026-12-17)**: Reports confirm R2 training hit technical hurdles on Huawei Ascend chips, forcing a pivot back to Nvidia for frontier training; DeepSeek instead folded reasoning ("thinking modes") directly into the V4 / V4.1 line.
- ✅ **Official API pricing**: Shifted from the May 2026 "75% discount" narrative to lower baseline pricing + **Peak / Off-Peak (50% off)** windows (`deepseek-flash`: $0.15/$0.30 cache-miss input, $0.60/$1.20 output per 1M tokens Off-Peak/Peak; `deepseek-v4-pro`: $0.66/$1.32 input, $1.98/$3.96 output).

### Hardware & Cost Narrative (REDLINE INTACT)
- 🟡 **Training vs. Inference split**: Frontier training still relies heavily on available Nvidia clusters, while high-volume **inference** is shifting onto domestic chips (e.g., Huawei Ascend 950DT) and domestic DCs.
- ✅ **Cost narrative redline (MUST KEEP INTACT)**: The famous **~$5.6M** figure is **community-estimated GPU-hours for V3's final pre-training run only** (~2.788M H800 hours × $2), NOT DeepSeek's disclosed total cost. True all-in program cost is disputed and estimated at **~$1.3B–$1.6B** ⚠️. Never write "$5.6M to build a frontier model" bare.

### ✏️ Signature strength & the WHY
**DeepSeek: frontier-class open-weight (MIT) quality at a fraction of Western pricing. WHY = efficiency stack (MLA, GRPO, MoE, MTP, FP8, Sparse Attention) forced by compute scarcity — though the R2 Huawei Ascend hurdle shows hardware constraints still bite at the training frontier.**

---

## 8. Alibaba Qwen

### Models & Licensing (as of 2026-12)
- ✅ **Qwen3 (2025) → Qwen3.7 (May 2026, API-only) → Qwen3.8 (Aug 2026) → Qwen4 (Nov–Dec 2026)**:
  - **`Qwen4-Max`** (GA **2026-11-16**): Sparse MoE, **2.4T total / 71B active**, **1M context**, natively multimodal (text/image/video) — **CLOSED-WEIGHTS / proprietary API-only** via Model Studio / QwenCloud.
  - **`Qwen4-35B-A3B`** (**2026-12-04**): First open-weight Qwen4 model (multimodal MoE, ~35B total / ~3.8B active, hybrid Gated DeltaNet + Qwen Sparse Attention, **1M context**, **Apache 2.0**).
- ✅ **MAJOR LICENSING NUANCE — Tiered strategy**: Mid/small open weights (`Qwen3.8-27B`, `Qwen4-35B-A3B`) stay **Apache 2.0**, while the largest frontier tier diverged (`Qwen3.8-2.4T-A95B` used a custom license; **`Qwen4-Max` went closed API-only**).

### Hugging Face & Ecosystem
- ✅ **Dominant #1 on Hugging Face**: Per Hugging Face's *State of Open Models* (Summer 2026, Jan–Jul 2026), Qwen logged **~2.05B–2.06B downloads** (~5× Google, ~9× Meta Llama in that period) and **151,000+ derivative models**.

### ✏️ Signature strength & the WHY
**Qwen: broadest open-weight size ladder + multilingual depth + #1 Hugging Face ecosystem, now paired with a closed frontier flagship (Qwen4-Max). WHY = Alibaba Cloud's ecosystem-seeding distribution strategy + deep Chinese/Asian data, balanced against frontier monetization pressure.**

---

# PART 2 — CROSS-CUTTING FACT AREAS (2026-12 UPDATES)

## A. Architecture & B. Scaling Laws & C. Reasoning & D. Alignment
- ✅ Core durable facts from `landscape-2026-06.md` remain unchanged:
  - Decoder-only Transformer + self-attention (2017 original paper was encoder-decoder); RoPE + GQA/MLA + MoE + Sparse Attention.
  - Kaplan 2020 → Chinchilla (Hoffmann 2022, ~20 tokens/param) → inference-driven overtraining.
  - Reasoning era: OpenAI o1 (2024-09) → DeepSeek-R1 (2025-01-20) → by 2026-12, standalone reasoning lines (o-series, R-series) have largely **merged into unified flagship models** with tunable thinking effort (GPT-6, Gemini 4, Claude 5.2, DeepSeek V4/V4.1).
  - Alignment lineage: RLHF (InstructGPT, Mar 2022) → Constitutional AI/RLAIF (Anthropic, Dec 2022) → RLVR/GRPO (DeepSeek, 2024–25).

## E. Compute & Infra (2026-12)
- ✅ **Nvidia**: GB300 (Blackwell Ultra) anchors late-2026 enterprise volume; **Vera Rubin NVL72** (3nm, HBM4) production shipments began **Aug–Sep 2026**.
- ✅ **Google TPU**: Ironwood (v7) + TPU 8t/8i/8tx/8i Max; **Google now sells TPU racks externally** and open-sourced **TorchTPU** (Oct 2026, with Meta).
- ✅ **AWS Trainium**: **Trainium3** (GA Dec 2025) scaled through 2026; **Trainium3SR** (SRAM-accelerated fast decoding) unveiled at re:Invent 2026; Trainium4 targeted H2 2027.
- ⚠️ All aggregate GPU/TPU fleet counts remain self-reported / contested.

## F. Benchmarks & Saturation (2026-12)
- ✅ **`arena.ai`** (formerly LMArena / LMSYS Chatbot Arena): >9M votes; frontier models cluster tightly above 1500 Elo, pushing focus to specialized sub-arenas (Coding, WebDev, Hard Prompts, Agentic).
- ✅ **MMLU-Pro & GPQA Diamond (~95–96% closed / 91–93% open)**: Fully saturated; losing frontier discriminative power (Vals AI phasing out MMLU-Pro).
- ✅ **SWE-bench Verified retired**: OpenAI stopped reporting it in **Feb 2026** citing pre-training leakage and defective tests (~60% of audited failures); archived by trackers as top agents hit ~95–97%.
- ✅ **Current frontier suites (2026-12)**:
  - **SWE-bench Pro** (Scale AI, multi-language enterprise/held-out repos — though also audited for noise).
  - **Terminal-Bench v4.1** (hardened verifiers; top agents ~65–71% 🟡).
  - **ARC-AGI-2 & ARC-AGI-3**: On **2026-12-04** (ARC Prize 2026), **4 teams cleared ARC-AGI-2's 85% Grand Prize bar for the first time** (1st: 91.25% vs ~24% in 2025). **ARC-AGI-3** (interactive symbolic environments) stays unsaturated (~72.6%, Grand Prize unclaimed).
  - **Humanity's Last Exam (HLE-Rolling)** (~70–74% for top tool/reasoning models).
  - **FrontierMath v2** (2026-06-12: Epoch AI fixed errors in 42% of original problems, invalidating pre/post-June 2026 direct comparisons).

## G. Data Wall & Copyright Litigation (2026-12)
- ✅ ***NYT v. OpenAI / Microsoft***: **No final merits ruling or settlement as of 2026-12-17.** Jan 5, 2026: 20M de-identified logs order affirmed; Sep 2026: U.S. DOJ filed statement of interest backing OpenAI's fair-use argument; Nov–Dec 2026: cross-motions for summary judgment briefing; **Dec 4, 2026**: Second Circuit revived publishers' DMCA CMI-removal claims; **Dec 15, 2026**: NYT signed a multiyear AI licensing deal with **Google** while continuing to sue OpenAI/Microsoft.
- ✅ ***Bartz v. Anthropic***: Final approval (**2026-07-20**) of **$1.5 billion** class-action settlement (~482,460 works) over pirated shadow-library downloads (LibGen/PiLiMi), while preserving the split distinction that training on *lawfully acquired* books was fair use; pirated copies must be destroyed.
- ✅ ***Kadrey v. Meta***: Fair-use training partial summary judgment (2025) held, but BitTorrent distribution/acquisition claims continue toward 2027 trial.
- ✅ **Music**: Udio (UMG/WMG) and Suno (WMG) settled/licensed; *Concord v. Anthropic* (I & II) ongoing.
- ✅ **Data wall**: Epoch AI still sees public high-quality text exhaustion as a late-2020s/early-2030s constraint; labs shift compute toward RLVR, synthetic data in verifiable domains, and licensed/proprietary feeds.

## H. Interpretability (2026-12)
- ✅ **SAEs vs. linear probes**: 2026 evaluations (DeepMind negative results, *SAEBench*, UAI 2026) showed dense/regularized **linear probes** often match or outperform SAE-based probes on safety/OOD tasks, exposing an **amortization gap** in SAEs.
- ✅ **Anthropic circuit tracing → Global Workspace**: Open-sourced `circuit-tracer`, published **Jacobian Lens / Global Workspace** (Gurnee et al., Jul 2026 — capacity-limited broadcast workspace for silent reasoning / detecting unverbalized misalignment) and **Natural Language Autoencoders (NLAs)** (late 2026).

## I. Open-Weight vs. Closed-Weight Convergence (2026-12)
- ✅ **Industry converged on "tiered / dual-track" openness**: Meta returned selectively to open weights (Muse Glimmer Apache 2.0 + Muse Spark Open custom license) while keeping Muse Wonder closed; Mistral moved its 1T flagship off Apache 2.0 to block third-party MaaS resale; Qwen kept 35B Apache 2.0 while closing Qwen4-Max; DeepSeek remains pure MIT open-weight. Open-weight models trail closed flagships by only ~2–4 months on most coding/science tasks (🟡), driving a two-tier enterprise stack.

---

# PART 3 — FRAGILE FACTS: RECHECK BY ~2027-03

1. ⚠️ **OpenAI GPT-6.x cadence** — GPT-6.3 Astra (2026-12-11) and Astra/Sol/Terra/Luna point-versions churn monthly.
2. ⚠️ **Google Gemini 4.x & 2M context** — Whether Gemini 4.5 or a 2M-context successor ships; TorchTPU & external TPU rack adoption.
3. ⚠️ **Anthropic Claude 5.2 / 5.5 & CVP** — Fable 5.2 / Mythos 5.2 pricing, subscription quotas, and Cyber Verification Program scope.
4. ⚠️ **Meta dual-track stability** — Whether Meta continues both closed Muse Wonder and open Muse Spark Open, or shifts again.
5. ⚠️ **Mistral Large 4 license & European DCs** — Ecosystem License reception; Sweden Borlänge 23 MW (2027) progress.
6. ⚠️ **xAI / SpaceXSI Grok 5** — Still unreleased as of 2026-12-17; 6T parameter claim unverified; Colossus 2 GPU count & Clean Air Act lawsuits.
7. ⚠️ **DeepSeek V4.1 / R2 & IPO** — Whether a standalone R2 ever appears; Ascend vs. Nvidia training/inference split; $5.6M cost-narrative redline must stay intact.
8. ⚠️ **Alibaba Qwen4** — Whether larger Qwen4 open-weight models ship or `Qwen4-Max` stays closed API-only.
9. ⚠️ **All GPU/TPU fleet counts** — Every aggregate count remains self-reported / contested.
10. ⚠️ **Benchmarks** — ARC-AGI-3 saturation, SWE-bench Pro / Terminal-Bench v4.1 leaderboards, `arena.ai` Elo compression.
11. ⚠️ **Copyright rulings** — *NYT v. OpenAI* summary judgment decision (briefing closes Dec 2026); *Kadrey v. Meta* 2027 BitTorrent trial; *Concord v. Anthropic*.
12. ⚠️ **Interpretability** — Whether Jacobian Lens / NLAs yield practical safety monitors beyond linear probes.
