---
publish: true
date: 2026-04-21
tags: [thesis, semiconductors, AMD]
status: active
conviction: medium
sector: Compute & AI Compute Accelerators
ticker: AMD
source: AMD Q4 2025 earnings (Feb 2026), MLPerf Inference v6.0 (Apr 1 2026), OpenAI 6GW deal (Oct 2025), Meta 6GW deal (Feb/Mar 2026)
key_metrics_last_refreshed: 2026-12-31
quartr_id: 4705
---

# AMD - Advanced Micro Devices

## Summary

AMD reported record Q3 results and guided to roughly $17bn of Q4 revenue, with the first HPE Helios systems announced for Vultr. That establishes a commercial distribution route outside the anchor deals; it does not establish workload parity with Rubin, contracted utilisation or the margin retained after customer warrants. At $418.96, a 35× earnings case requires about $11.97 per diluted share, so the economics of share won matter as much as its extent. [Primary disclosure](https://ir.amd.com/news-events/press-releases/detail/1303/amd-reports-third-quarter-2026-financial-results)

### Earlier underwriting and dated assumptions


AMD is the sole merchant full-stack alternative to Nvidia at a moment when every hyperscaler has concluded it cannot afford single-source GPU dependence. The OpenAI 6GW deal and Meta 6GW deal signed inside 5 months were engineered by customers who needed a duopoly to restore pricing leverage against Nvidia, not won on hardware merit. AMD traded 10% of its equity (OpenAI warrant at $0.01 over 160M shares) to lock itself in as the structural second source, converting a GPU supply contract into a decade-long capital alignment. At ~$761B market cap and ~57x forward P/E the stock has pulled back from the July ~$910B / 75x print that sat in its own 2028 bull-case zone two years early, but 57x is still flawless-execution pricing: continued EPYC share capture (41% Q2 2025 tracking toward parity with Intel), and ROCm reaching effective CUDA parity by H2 2026, each individually plausible, the combination tight. The non-consensus case is that the hyperscaler-initiated diversification mandate is structurally mispriced as a cyclical market-share trade when it is actually a durable rewiring of AI infrastructure procurement. The bear case is that the OpenAI warrant is dilution, the MI400 is one generation behind Rubin, the ROCm asymptote is farther than disclosed, and the valuation embeds a second-source premium that vanishes the moment Nvidia cuts prices.

## Key Non-consensus Insights

**1. The OpenAI/Meta deals reflect hyperscaler-imposed diversification, not GPU merit, and the market prices them as cyclical wins instead of a structural rewiring.** OpenAI and Meta each signed 6GW multi-year commitments inside 5 months despite the MI355X being within single-digit percent of Nvidia B200 on benchmarks and the MI450 being ~1 generation behind Rubin/GB300. The operative variable is the hyperscalers' refusal to accept a 70%+ gross-margin supplier as a single source after Nvidia's H200/B200 allocation became the gating constraint on their 2025–2026 capex, not AMD's hardware. The OpenAI warrant structure (160M shares at $0.01, vesting across deployment milestones) is financial engineering that converts procurement into equity alignment, a structure Nvidia cannot replicate because it has no need to. Consensus still models AMD's AI revenue as "share gain vs. total AI TAM" when the correct model is "share gain vs. what hyperscalers are willing to single-source from Nvidia," which is a smaller and more durable denominator. The 10% dilution from OpenAI is the price of a decade of guaranteed demand that prevents AMD from needing to compete on price against Nvidia's 75%-share volume, not a cost.

**2. AMD is the only company with the complete Nvidia rack-level stack outside Nvidia itself, and the market still prices it as a GPU-only story.** The Helios rack (Q3 2026, 72 MI455X, 31TB HBM4, 3 AI exaflops) combines EPYC Venice 2nm host CPU, Instinct MI450 accelerator, Pensando Pollara 400 DPU (first UEC-ready AI NIC, already deployed at Azure/Oracle/IBM), and Infinity Fabric scale-up, mirroring Nvidia's Grace + Blackwell + ConnectX + NVLink rack architecture one-for-one. Broadcom has switching silicon but no GPU. Marvell has custom ASIC design services but no merchant accelerator. Intel has no credible AI accelerator and exited merchant switching. ARM CPUs (Ampere, Graviton) lack merchant-market GPUs. AMD is the only company with merchant CPU + merchant GPU + merchant DPU + advanced packaging access + Xilinx FPGA for pre/post-processing. This configuration matters because hyperscalers increasingly buy rack-level not chip-level. Consensus benchmarks AMD vs. Nvidia on chip specs; the competitive surface is actually rack-to-rack integration where AMD is the sole credible merchant alternative to Nvidia's MGX.

**3. The ROCm catch-up is asymmetric and step-function, not asymptotic: the ecosystem gap narrows in framework-release cycles, not compute-parity curves.** Consensus treats ROCm as forever 12–24 months behind CUDA. Empirically, MLPerf Inference 6.0 (April 1, 2026) showed the MI355X hitting 97% of B200 on Llama 2 70B Server, 111% on GPT-OSS-120B Offline, and multi-node 1M+ tokens/sec with 93–98% scale-out efficiency. PyTorch now natively supports ROCm; vLLM, SGLang, Triton inference stacks target ROCm as a first-class backend. Framework-level parity means the marginal workload port from CUDA → ROCm approaches zero friction once the top-5 inference stacks adopt ROCm, which Meta's 6GW production deployment forces to happen by late 2026. Market continues to treat ROCm improvements as asymptotic linear gains when they are actually step-functions tied to each major framework release. The step into "70% of net-new inference workloads are framework-native and GPU-agnostic" has already happened; the market has not repriced it. **AgentX (24 Aug) supports the velocity half and challenges treating ATOM headline wins as customer-equivalent.** MI355X/ATOM and ROCm nightlies still deliver multi-fold gains inside weeks (GLM 5 ~4.8×; MiniMax M3 8.1× in three weeks) [1×: SemiAnalysis] — Insight #3's direction. The customer-relevant comparison is upstream vLLM/SGLang, where NVIDIA flipped B200 ahead of MI355X on DeepSeek V4 perf/$ after 21 Aug Inferact/NVIDIA commits, owns Qwen3.5 SGLang by **>20×** at 90 tok/s/user, and owns GLM 5.3 SGLang by up to **5×** at 150 tok/s/user — "even if the competitor chip hardware was sold for free" still loses on $/token after opex [1×: SemiAnalysis]. ATOM production adoption is ~1 small Alibaba advertising BU; main Qwen org does not use it. Missing `hipMemcpyBatchAsync` until ROCm 7.14 serializes GPU↔CPU memcpy, so none of AMD's MiniMax Pareto-optimal AgentX points use DRAM KV offload while every NVIDIA optimal point above concurrency 20 does. **Hardware (~1.5× HBM vs B200) is not the binding constraint; upstream feature parity and lab willingness to run non-ATOM engines are.** Touches → CLOSE if "ROCm is publicly de-prioritized… in favor of CUDA-only" as evidence-touched (labs privilege CUDA-centered stacks; AMD's best points sit on ATOM) — **does not fire** (no public de-prioritization by a top-3 hyperscaler). Does not fire → LOW Helios/MLPerf (different bench family; Rubin not in matrix). Per [[Research/2026-08-24 - NVDA AMD - SemiAnalysis AgentX InferenceXv3 CUDA Moat - deep-dive]].

**4. Xilinx is free optionality that the market writes down to zero, but sovereign AI and defense buildouts are creating a structural FPGA tailwind the integrated AMD entity can monetize and Xilinx-standalone could not.** Embedded revenue was $823M in Q1 2025, down 2.7% YoY; consensus sees the $49B Xilinx acquisition as destroyed capital. The non-consensus view: sovereign AI programs (EU, UAE, Saudi Humain, India) require US-domiciled reprogrammable silicon for pre/post-processing, signal conditioning, and certification-constrained workloads where ASICs cannot be used. Defense spending on programmable silicon is entering a supercycle (hypersonics, autonomous systems, EW) and the US government will not buy Chinese FPGAs. AMD's integrated GPU+FPGA+CPU offer sells into these workloads as a bundle that Xilinx-standalone could never close. Embedded recovery to +10% growth gets to ~$4B revenue at mid-50% gross margin, a line item the current multiple attributes no value to.

**5. Inference margin economics favor AMD, not Nvidia, once HBM is the scarce input, and the market still prices HBM-per-dollar as a cost disadvantage instead of a strategic allocation advantage.** MI350 ships 288GB HBM3E at 8 TB/s, materially more HBM per package than NVDA H200/B200. For inference workloads, which will be 60–80% of AI compute by 2028, memory capacity, not FLOPS, determines throughput. HBM supply is structurally tight: SK Hynix and Samsung are diverting 40% of advanced wafer capacity from NAND, HBM4 capex in 2026 is $61.3B vs. NAND $22.2B, and NAND fab shortage forces HBM to accept wafer-share tradeoffs. AMD's 11% CoWoS allocation appears small vs. Nvidia's 60–65%, but the effective HBM-per-rack allocation at Helios spec (31TB/rack) is disproportionately large because AMD loaded more HBM per GPU. Consensus sees this as commoditization of inference (bad for Nvidia margins); the same HBM mix is actually a structural reallocation of inference-market spend toward the vendor with more HBM packaged per GPU, which is AMD. **2026-11-14 challenge:** AMD's new MI450X SKU keeps MI455X compute, bandwidth and scale-up/scale-out but cuts HBM4 to 288GB from 432GB (−33%) and is sold on opex [web: AMD newsroom]. AMD itself is now offering *less* HBM per GPU, which suggests customers, HBM4 pricing or supply are pushing back on 432GB; alongside the Rubin Ultra 8-Hi rethink, it is a second sign that buyers trim capacity when HBM is the expensive input. The 'more HBM per GPU is an allocation advantage' framing now holds only for workloads that need more than 288GB ([[Research/2026-11-12 - AMD NVDA 000660 - AMD Advances the Instinct MI400 Series for AI and Scientific Computing - news]]).

## Outstanding Questions

**1. What is the realized cost of the OpenAI warrant dilution at various share-price realizations, and does management have clawback or milestone-recalibration protection?** 160M shares at $0.01 fully diluted at the implied ~$467 is ~$75B of value transfer. Warrant vests across deployment milestones through October 2030. If AMD's AI revenue hits the $100B cumulative "related hyperscale" framing OpenAI referenced, the effective cost-of-capital is still positive but tighter than at the $278 / $44.5B mark ($100B is ~1.2x the warrant vs ~2.2x then); if AI revenue disappoints, dilution compounds into a falling share price. The 10-K should disclose milestone structure: what cumulative GW deployment triggers which tranche? What is management's cumulative EPS dilution forecast 2026–2030? A "pro forma AI revenue per fully-diluted share" disclosure in the next quarterly filing would resolve most of this.

**2. Is the MI450/Helios actually rack-for-rack competitive with Rubin/GR200, or one generation behind at H2 2026 launch?** Helios specs (3 AI exaflops/rack, 72 MI455X, 31TB HBM4) compare favorably to NVL72 Blackwell Ultra on paper but Nvidia will be shipping Rubin GR200 racks in H2 2026 with substantially higher performance per rack and 10x lower inference cost per token. If Helios ships against Rubin (not against Blackwell), AMD's 5–8% AI share target for 2026 is at risk even with OpenAI/Meta commitments. A direct MLPerf Training v5.0 result from both platforms at launch would resolve, but AMD has historically under-submitted to Training benchmarks, suggesting the gap is real. *Update 2026-11-14:* AMD claims MI455X/Helios at 21,333 tok/s/GPU on DeepSeek-R1, 'up to 30%' above Rubin NVL72's published MLPerf v6.1 Offline entry, plus ~20% higher HBM bandwidth than Rubin's current spec [1×: AMD Performance Labs, Oct 2026]. That moves the answer toward 'competitive' on throughput-heavy inference, but the run is AMD-tested, Offline-only and set against a preview-round Rubin entry, with no Server/Interactive or Training numbers, so the question stays open ([[Research/2026-11-12 - AMD NVDA 000660 - AMD Advances the Instinct MI400 Series for AI and Scientific Computing - news]]).

**3. How contractually firm are the OpenAI and Meta 6GW commitments: take-or-pay, best-efforts, or cancellable on hardware underperformance?** A 6GW nominal commitment that converts to 2GW actual deployment if MI450 underdelivers is worth one-third of the headline. Hyperscaler GPU orders historically contain performance-adjustment clauses tied to MLPerf or internal benchmarks. Meta specifically has a track record of canceling supplier commitments (see Broadcom's 25.6 Tbps switch cancellation, MTIA delays). If 6GW is <50% take-or-pay, the OpenAI warrant is structurally mispriced. Management has not disclosed the firmness breakdown.

**4. Can AMD capture >15% CoWoS allocation *and* enough 12-Hi HBM4 for 2027, or is Nvidia's 60–65% share structurally defended via TSMC and HBM prepayments?** Nvidia has $45B+ in HBM prepayments with SK Hynix/Samsung plus multi-year CoWoS capacity reservations with TSMC. AMD's 11% 2026 allocation suggests continued subordinate positioning even with OpenAI/Meta demand. If AMD cannot grow CoWoS share to 20%+ by 2027, the $100B AI revenue framing is arithmetically impossible: at current wafer economics, AMD's AI TAM capture is capped by packaging capacity, not demand. Quarterly TSMC capacity disclosures (via earnings call color commentary) are one leading indicator; HBM4 supplier commentary is now the other. Nvidia's Rubin pin-speed cut to ~9.4 Gbps lets it absorb the in-between ~9.4–10.7 Gbps HBM4 bins that previously defaulted to AMD's 7.6 Gbps spec, all three vendors' 2027 DRAM/HBM was reported sold out in August, and AMD may mix 8-Hi and 12-Hi stacks after asking Samsung for more 8-Hi samples [1×: Damnang industry colour] ([[Research/2026-10-27 - AMD NVDA 000660 MU META - Damnang Can AMD Beat NVIDIA Part 2 Rubin HBM4 Downgrade - deep-dive]]). So HBM allocation, not ROCm, is the first brake on the ~4% → ~8% GPU revenue-share path [est.: Damnang], and an up-to-20% CoWoS price rise [1×: TrendForce] makes the packaging allocation costlier to defend. 8-Hi MI455X SKUs (12 × 24 GB = 288 GB) would match Rubin's capacity and remove the agent-capacity edge behind Insight #5 for those parts.

**5. Will ROCm reach training parity (not just inference) by end-2026, or does training remain a CUDA-locked workload through 2027?** MLPerf Inference 6.0 showed 93–111% of B200 performance on specific workloads, but AMD notably did not submit MLPerf Training v4.0 results in 2025. Training workloads require substantially more framework integration, distributed scaling, and mixed-precision optimization than inference. If training remains CUDA-locked through 2027, AMD's share gain caps at the inference segment, large but not transformational at AMD's current market cap embedding. Meta's ROCm-based production training of Llama 5 would be the proof point; absent that, training-parity claims should be discounted. The Meta–AMD "Architecting for Hardware Diversity" paper (Oct 2026) is the strongest partial evidence so far: production recommendation (DLRM) models trained on tens of thousands of MI350X at 82–130% of B200 (mean 101.2%), with >60% of Meta's production model types AMD-compatible and AI kernel agents porting at ~1/10 the development time [1×: Meta–AMD arXiv via Damnang]. It does not answer the question: the B200 was power-capped at 750W, jobs ran at 8–128 GPUs, and the workloads are rec models, not a frontier LLM.

**6. What is the steady-state gross margin impact of the OpenAI/Meta deals: cost-plus pricing, volume discount, or full margin?** Hyperscalers historically extract 10–20% gross-margin concessions on multi-year volume commitments. If AMD's 55% non-GAAP gross margin contracts to 45% on hyperscaler-weighted mix, EPS growth decelerates even with revenue scaling. Consensus models 57% gross margin expansion through 2027; the 6GW deal structure may preclude this.

**7. Is EPYC share gain durable against Intel 18A Clearwater Forest, or does Intel's process lead reclaim share in 2027?** Intel 18A (scheduled 2026 production) and Clearwater Forest E-core server (2027) represent the first credible Intel counterpunch since Zen 3. If Intel 18A delivers on performance/watt claims, AMD's 41% → 50% server share trajectory stalls or reverses. Venice (2nm TSMC) vs. Clearwater Forest (18A) is the next-18-month battle that determines whether EPYC is a structural share gainer or a cyclical one. **Partial update (2026-04-24)**: the agentic-AI workload shift reframes the question. Intel Diamond Rapids removed SMT (192c = 192t), collapsing thread density 2.7x vs AMD Venice Dense (256c = 512t) on exactly the workload that's inflecting (sub-agent orchestration + tool-call parallelism). Intel stranded on Granite Rapids until Coral Rapids (no disclosed date; 2027+ at earliest) per Vik Sekar April 2026 scoring. Intel management was "caught off guard" on CPU demand in Q4 2025 earnings, suggesting Clearwater Forest was not architected for agentic workloads either. The "2027 share trajectory stalls" scenario now requires Intel to restore SMT AND redesign for agentic memory hierarchy, pushing the credible competitive response from 2027 to 2028+. Does not fully resolve the question but shifts the clock in AMD's favor.

**8. What happens to AMD's client/gaming segment if Nvidia enters PC gaming CPUs via the Arm+MediaTek stack in 2026–2027?** Nvidia + MediaTek announced a consumer PC CPU+GPU+NPU chip (Project Digits derivatives). If this ships in 2027 and captures 10% of premium gaming PCs, AMD's Ryzen monopoly on enthusiast PC gaming erodes. Client segment is ~25% of revenue and ~50% of stock beta; share loss here offsets data-center gains.
**9. Did AMD acquire Taalas (HC1, hardwired-model inference silicon)?** Raised 2026-11-11. Only source is Vik's Newsletter describing HC1 as "bought by AMD" [1×: Vik's Newsletter — unverified]; no AMD filing, press release or second source in the vault. Verify via AMD 8-K / IR before any thesis section treats it as fact. If confirmed, it bears on Insight #2 (full-stack vs GPU-only), though [[Research/2026-08-09 - CBRS WOLF HBF AAOI TSEM IA Weekly Mashup - deep-dive]] read Taalas as FPGA/niche embedded rather than data-centre inference ([[Research/2026-11-11 - NVDA AMD VRT VICR HPS.A - Viks AI Data Center Constraints Make Efficiency More Valuable 800VDC - deep-dive]]).

## Business Model & Product Description

AMD designs and licenses x86 CPUs, discrete GPUs, AI accelerators, DPUs, and FPGAs, with fabrication outsourced entirely to TSMC (leading-edge) and Samsung (legacy). The closest analogy is Nvidia's fabless model: AMD is more vertically integrated into CPU and FPGA than Nvidia but less integrated on software/platforms. Compared to Intel, AMD is more capital-light and more process-agile (TSMC N2 in 2026 vs. Intel 18A) but dependent on foundry allocation.

**Four reported segments (Q4 2025 mix):**

| Segment | Share of revenue | Primary products | Economics |
|---|---|---|---|
| **Data Center** | ~52% | EPYC server CPUs (Milan/Genoa/Turin/Venice), Instinct AI accelerators (MI300/MI350/MI355/MI400 series), Pensando DPUs | Gross margin 55–60%, growing 40%+ YoY, primary AI/hyperscaler exposure |
| **Client** | ~25% | Ryzen desktop CPUs (Zen 4/5/6), Ryzen mobile APUs, Ryzen AI NPU | Gross margin 45–50%, cyclical, premium consumer/enthusiast PC exposure |
| **Gaming** | ~12% | Radeon RX discrete GPUs, semi-custom SoCs (PlayStation 5/6, Xbox Series X/S), Navi architecture | Gross margin 15–25%, low-margin volume console royalties + merchant discrete GPU |
| **Embedded** | ~11% | Xilinx FPGAs (Versal, UltraScale+), adaptive SoCs (VP1902), aerospace/defense/industrial | Gross margin 60%+, cyclical recovery from 2024 trough |

**Revenue-generating product tiers within Data Center:**

- **EPYC server CPUs**: Top-of-stack Genoa/Turin/Venice target hyperscaler and enterprise compute; competes directly with Intel Xeon, capturing share on core count (128+ cores), memory channels (12), and energy efficiency. 41% server CPU market share Q2 2025, tracking toward parity with Intel by 2026. EPYC Venice on TSMC N2 (2026) is the next architectural leap.
- **Instinct MI series**: MI300X/MI325X shipping at scale with 2–3 hyperscalers (Azure, Oracle, Saudi Humain) contributing 5–8% of AI GPU share. MI350/MI355X (CDNA4, 288GB HBM3E, 8 TB/s, 2026) is the current flagship, MLPerf-validated within single-digit % of B200. MI400/MI450/MI455X (2026 launch, H2) target rack-scale deployment with Helios. MI500 promised for 2027 with "1000x AI performance" marketing claim.
- **Pensando DPU**: 400G networking silicon (Pollara 400) deployed at Microsoft Azure, Oracle Cloud, IBM Cloud. First Ultra Ethernet Consortium-ready AI NIC. Competes in the DPU category with Nvidia BlueField, AWS Nitro (captive), and Broadcom Jericho3/Tomahawk5 (switching-adjacent).

**Helios rack-scale product (Q3 2026 launch)**: Double-wide rack with 72 MI455X accelerators, 31TB HBM4, 3 AI exaflops per rack. Direct competitor to Nvidia GB200 NVL72 / GB300 / Rubin GR200 racks. Combines EPYC Venice host + MI455X + Pensando + Infinity Fabric scale-up. This is the first rack-scale product where AMD owns the full stack top-to-bottom and the market for competitive comparison is rack-to-rack, not chip-to-chip.

**Commercial model**: Direct to hyperscaler (ODM-integrated), OEM channel (Dell/HPE/Lenovo/Supermicro), and increasingly direct SKU sales at megadeal scale (OpenAI, Meta 6GW). Warrant-linked megadeals (OpenAI 160M shares at $0.01) are a novel commercial innovation converting volume commitments into equity alignment.

## Industry Context

**Competitive structure**: AI accelerator market is a consolidating duopoly (Nvidia ~75% share, AMD 5–8%, ASICs 15–20%) with hyperscalers actively working to prevent further Nvidia consolidation. Server CPU is a duopoly tracking to 50/50 by 2026 (AMD/Intel). Discrete GPU consumer is Nvidia-dominant (~85%); discrete GPU enterprise is the AI accelerator market. DPU is a fragmented oligopoly. FPGA is a duopoly (AMD/Xilinx + Altera standalone after Intel spin).

**Value-chain leverage**:

| Layer | Who has leverage | AMD position |
|---|---|---|
| Fab capacity (TSMC N3/N2) | TSMC: allocates to NVDA 60–65% of 2026 CoWoS, AMD 11% | Subordinate |
| Advanced packaging (CoWoS) | TSMC (monopoly), BESI (42% die attach) | Subordinate to NVDA allocation |
| HBM supply | SK Hynix 57%, Samsung, Micron | AMD preferred on MI350 for Micron: structural advantage |
| Network fabric | Nvidia (NVLink/NVSwitch captive), Broadcom, AMD Pensando | Merchant alternative to Nvidia |
| Software stack | Nvidia CUDA (5.9M dev) vs. AMD ROCm (improving) vs. open-source/vendor-specific | Closing gap via framework-native adoption |
| Physics/simulation | Nvidia PhysX/Warp/Omniverse: no merchant equivalent | No product, no roadmap |
| Sovereign AI | US-domiciled suppliers only | Strong (US-HQ, no China exposure) |

**Structural forces reshaping the industry**:

1. **Hyperscaler-enforced diversification**: OpenAI, Meta, Oracle, and Azure have publicly committed to dual-sourcing AI compute. This is a mandate-driven revenue stream for AMD that would not exist on hardware merit alone.
2. **ASIC threat to merchant GPU**: Google TPU v7 (~70% cost reduction), Trainium 30–40% better price-performance, Meta MTIA (delayed but coming), Groq LPU. ASICs chip away at inference-optimized merchant GPU share. AMD is structurally exposed to this: ROCm being open-source means any ASIC vendor can use AMD's ecosystem work without compensating AMD.
3. **CoWoS-centric supply curve**: Packaging capacity, not wafer fabrication, is the binding constraint. Whoever has CoWoS allocation ships; whoever doesn't defers. NVDA locked in 60–65%; AMD has 11%. Share expansion at AMD requires TSMC to build more CoWoS capacity than NVDA reserves.
4. **ROCm step-function adoption**: Framework-native support (PyTorch, vLLM, SGLang, Triton) converts ecosystem parity from multi-year to multi-quarter timelines. Counter-read from SemiAnalysis Advancing AI 2026 ([[Research/2026-07-25 - AMD Advancing AI CUDA Moat Helios - deep-dive]]): the planned ETA for ConnectX-7 / llm-d Kubernetes inference nightly parity was missed (0% Pollara NIC testing cited); CI under-investment and Helios/MI455X "ramp hell" sit in front of any framework-native win. BEP's +15% Helios spec lead ([[Research/2026-07-27 - AMD NVDA BEP Helios 15pct Spec Lead Decay - deep-dive]]) is not the LOW trigger (>25% MLPerf gap) and is not 2-of-3 HIGH. Financing rebates (~105% equity structures) are demand catalysts, not CUDA-break proof. **AgentX addendum:** DCP/PCP unsupported on every AMD vLLM backend; ATOM ≠ the stack labs will ship — velocity without customer-stack parity is the live software risk.
5. **Taiwan geopolitical tail**: MI400 series manufactured at TSMC N3/N2. Any Taiwan disruption hits AMD's AI revenue as severely as it hits NVDA's, and AMD has less Arizona/Japan optionality.

## Key Metrics

**9 December review.** [AMD price history](https://finance.yahoo.com/quote/AMD/history/): USD 418.96 at the 2026-12-08 local close. [Standardised accounts](https://finance.yahoo.com/quote/AMD/financials/), twelve months to 2026-09-30: operating revenue USD 45.4bn, operating income USD 8.05bn (17.7% margin). [Operating cash flow less cash capex](https://finance.yahoo.com/quote/AMD/cash-flow/) was USD 7.06bn on the same trailing basis, before acquisitions and financing.

Earlier estimates and scenario inputs below retain their stated periods; they were not all rebased to this quote.


| Metric | Value | Notes |
|--------|-------|-------|
| Market Cap | ~$796B | Implied ~$467/share ($761B ÷ ~1.63B diluted shares), below the July $560 print and well above the Apr $278 mark |
| EV/Revenue | ~17.5x | TTM revenue ~$41B; FY2026 consensus ~$51B implies forward EV/Rev ~13.5x |
| Revenue Growth | +34.3% YoY | Data Center +40%+ YoY; guided >60% CAGR 3–5 years |
| Gross Margin | ~53.7% | 45–55% client/embedded, 55–60% data center, 15–25% gaming drag |
| FCF Yield | ~0.9% | Elevated capex for TSMC/HBM prepayments; OpenAI warrant dilution adds shadow cost |
| Forward P/E | 27.5x | Sector median ~31x; 57.4x is ~1.9× median; still embeds execution |
| AI Revenue Guidance | "Tens of billions" FY2027; $100B cumulative with hyperscaler bucket | OpenAI management framing, not formal guidance |
| Data Center share of revenue | >50% | First quarter in AMD history |
| Server CPU market share | 41% Q2 2025 | Tracking to parity with Intel by 2026 (Mercury Research) |
| AI GPU market share | 5–8% | Target 15–20% by end-2026 (Lisa Su public framing) |
| CoWoS allocation (2026) | ~11% | Nvidia 60–65%; structural bottleneck on AI revenue ceiling |

## Management and culture

Hypothesis: Inert on [[Lens - Management and Culture]] as a conviction modifier: Gate 1 passes (GPU/custom/AI/ROCm/rack feed), Gate 2 fails because Helios/MI400 and the OpenAI/Meta second-source story already sit in the ~68x. [MC-2] Professional-manager, not founder: Su CEO Oct 2014 / Chair Feb 2022; 4.31M shares (0.26%) as of the 19 Mar 2026 DEF 14A; single class, no FY2025 related-party. CEO mix 96% at-risk / 67% PRSUs on relative TSR vs S&P 500 plus EPS-growth modifier; no ROIC or product-volume metric; 2022 PRSUs paid 96.84% of target. 10b5-1 plan adopted 9 Sep 2025; Su sold 125k-share lots through 2026 (10 Jun 2026, $57.6M) with no open-market buys. Guido CCO buys Feb/May 2025 (~$1.5M) are not a clustered-CEO catalyst. [MC-7] Product/functional P&L (Norrod Data Center; Huynh Computing & Graphics; Client+Gaming combined Q1 2025); ~31k employees YE2025 vs ~26k YE2023 after a Nov 2024 4% cut. [MC-5] Talent gravity vs NVDA is the test: Levels.fyi US SWE median ~$215k AMD vs ~$340k NVDA (Aug 2026); Glassdoor CEO approval 95% (97% Mar 2024) vs Jensen 99%. SemiAnalysis Jul 2026: Su answers email and replaced software-committee leadership; CI clusters still yanked from vLLM, gating ETAs missed. [MC-6]/[G-10] No founder-control entropy fighter at 31k after Xilinx/ZT/Silo; ROCm/Helios software is the new-venture the 68x already prices. Swing: software-org conversion of the AI feed, not another Su-halo re-rating.

## Bull Case

Benchmark the total cost to complete the same production task on an accepted cluster, including porting, networking and customer support. A second independent customer expanding an existing installation at less onerous warrant terms would demonstrate leverage from the initial subsidy. Reuters reported growing buyer attention to AMD as AWS prepared to raise reserved Nvidia B200 rates by about 10% to $15.63 an hour from 7 January 2027 [web: newsable.asianetnews.com]; neither observation establishes that customers have accepted AMD clusters on the total-cost test above ([[Research/2026-12-31 - NBIS - AWS Raises Nvidia B200 Rental Rates by 10 Percent - news]]).

**Price target framework**: If AMD captures 15% AI GPU share by end-2027 on a $400B AI accelerator TAM, AI revenue alone is $60B. At 55% gross margin and 35% operating margin, AI operating income is ~$21B. Combined with $30B of CPU/client/embedded operating income at mid-cycle, total operating income is $50B+. At a 30x multiple (derate from current on scale normalization), market cap is $1.5T, up >3x from $453B over 2–3 years.

**Drivers that have to go right**:

1. **OpenAI 6GW deploys on schedule H2 2026 → full ramp 2028**: MI450 and Helios hit deployment milestones; OpenAI warrant vests; other hyperscalers (Google, AWS, Microsoft expanded) follow the OpenAI precedent and sign similar megadeals. Each major hyperscaler commitment is worth $20–30B over 3–5 years.
2. **ROCm reaches de facto CUDA parity for training by end 2027**: Meta deploys Llama 5 on ROCm at scale; AWS adds ROCm support in Bedrock; enterprise adoption follows. Inference-first adoption compounds into training adoption once framework-native parity becomes production-proven.
3. **EPYC passes 50% server CPU share by end 2026, with Venice Dense specifically taking the agentic-AI action-workload category.** Venice 2nm launch outperforms Intel Clearwater Forest / 18A; AMD becomes the incumbent rather than the challenger. The agentic-AI wave expands the server CPU TAM orthogonally: Vik Sekar's 9-metric reasoning/action scoring framework (April 2026) scored Venice Dense 5/5 on action workloads (256 Zen6c cores, 512 SMT threads, 1GB L3, x86 breadth for tool-call compatibility) vs Intel Diamond Rapids 3/3 (192 cores, 192 threads after Intel's unprecedented SMT removal, a 2.7x thread-density disadvantage vs Venice Dense and a regression from Granite Rapids' 128c/256t). Intel's Diamond Rapids-SP cancellation strands Intel on Granite Rapids through 2028 until Coral Rapids restores SMT. Server CPU revenue doubles by 2028 at mid-cycle; the agentic-AI-driven CPU demand inflection (Dylan Patel's April 2026 observation that CPUs are "completely sold out" driven by RL environments + AI-generated code deployment) provides an additional volume tailwind not in prior thesis models.
4. **Pensando DPU scales to a $2–3B business by 2027**: UEC standardization drives hyperscaler adoption beyond Azure/Oracle/IBM to Google and AWS (displacing Nitro captives at the margins). Ultra Ethernet becomes the dominant AI rack fabric.
5. **Xilinx embedded returns to 10%+ growth via sovereign AI and defense**: Current $3.2B annualized run-rate grows to $5B+ by 2028 at 60%+ gross margin as EU, UAE, Saudi, Indian sovereign programs order US-domiciled FPGAs.
6. **Inference becomes the dominant workload (60–80% of AI compute by 2028) and AMD's memory-per-dollar advantage wins**: MI350/MI400 HBM capacity advantage positions AMD as the inference-optimized merchant choice. ROCm is sufficient for inference even if training stays CUDA-dominant.

**Valuation anchor**: 25x 2028E EPS of $22–25 implies $550–625 share price, approximately 2x upside on a 2-year horizon. Plus-case of ROCm full parity + ASIC containment + EPYC 60% share implies $700+.
- **Samsung HBM4 path for MI400**: industry sources say Instinct MI400 already leveraging Samsung HBM4 at ~80% yield ([[Research/2026-08-12 - 000660 NVDA AMD - Samsung HBM4 Golden Yield 80pct - news]]): diversifies memory supply vs SKH-centric NVDA Rubin books.
- **Three ASIC-era legs, not one (added 2026-11-17).** Damnang adds AECG (the ex-Xilinx group) broadening into external custom-ASIC design, with discussions on Google and Microsoft chips, and EPYC as host CPU inside customer ASIC systems (Google TPU 8tx) beside Instinct substitution; he ranks AMD third on secured 2028 supply and hears Google plans to use AMD beyond TPU 10 (~2030) [1×: Damnang industry accounts]. Nearer-term upside is Instinct and EPYC repeat orders; AECG is further out. The AECG leg has no matching Conviction Trigger ([[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]]).
- **Buyer-side proof that the porting tax is collapsing (added 2026-11-17):** Anthropic (a chip buyer, on its IPO roadshow) says Claude Mythos brought up prefill for one model on MI355X in about three days with almost 100% of kernels AI-written [1×: Tom's Hardware]. This moves 'ROCm is no longer broken' from vendor-stage claims to a customer number. Offsets: prefill only (no decode or performance comparison), and AI-written kernels shift AMD's constraint from engineers to test-hardware time; MI400/MI450 in 1H 2027 is the repeatability test ([[Research/2026-11-16 - NVDA MRVL NBIS AMD - Claude Mythos Onboards AMD MI355X in Three Days Almost 100pct Kernels Autonomous - news]]).
- **OpenAI is choosing AMD, not just diversifying to it (added 2026-11-18):** TensorWave signed a six-year deal to supply OpenAI 457 MW of dedicated IT capacity on MI455X/Helios across several US sites, online from 1H27 and fully deployed by early 2028 [3 sources: Business Wire, DCD, TNW]; it is the first neocloud publicly named under the OpenAI–AMD partnership, in the same week Altman said OpenAI will not buy from every supplier. Evidence against the LOW trigger (OpenAI/Meta renegotiating down >30%), not a fire. Caveats: AMD Ventures is a TensorWave investor (circular-financing flavour), value and sites undisclosed. Core Scientific's 285 MW Texas build on a campus where AMD leases 110 MW and the closed ~$8.2B World Labs deal add scale. See [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]].
- **EPYC wins the confidential-compute host socket inside Google's TPU 8TX (added 2026-11-18):** Google swapped its own Axion head node for 5th-gen EPYC so AMD SEV can extend VM isolation to the attached 8T accelerator for confidential inference and private fine-tuning by outside tenants [1×: Semi Doped hosts reading Google/AMD material]. Confirms the 2026-11-17 EPYC-in-ASIC leg with a mechanism (SEV 'flight history'). Durability caveat: Arm CCA and Intel TDX exist, Vik says it 'locks nobody out forever', and a secure Axion variant is plausible; model as a per-SKU win, not a sticky multi-generation socket. HIGH leg (≥2GW third hyperscaler) not fired; the CLOSE leg (EPYC share <35%) moves marginally further away. See [[Research/2026-11-17 - AMD ARM 2454 NVDA INTC - Semi Doped Google Built Two New TPUs 8i Max 8TX - video-transcript]].

## Bear Case

A hyperscaler can use AMD as a credible alternative to negotiate with Nvidia without moving the workloads that generate the best margins. Rack deliveries and the equity issued to win them can grow together while earnings per original share lag.

**Downside scenario**: AMD ships MI450 into a Rubin/GR200 market, OpenAI warrant overhang compounds dilution, ROCm plateaus at 85% CUDA parity without crossing the training threshold, ASIC inference share (Google TPU, Trainium, Groq) scales faster than AMD's merchant GPU share, EPYC share gains slow as Intel 18A ships, and the 38x forward P/E derates to sector median 25x as growth rate decelerates.

**Drivers that cause this**:

1. **MI450 Helios launches against Rubin, not Blackwell**: Nvidia's Rubin GR200 ships H2 2026 with materially better performance per rack than Helios. Hyperscalers that made commitments on "second source" strategy discover the second source is 30% slower at similar cost, and take-or-pay clauses are renegotiated. Apparent 6GW deals convert to 2–3GW realized.
2. **ROCm hits the training wall**: Inference parity is achievable; training parity is a different problem involving distributed scaling, mixed-precision communication, and 100k+ GPU cluster stability. If ROCm plateaus at 70% of CUDA training performance by end 2027, AMD caps at inference-only share (maybe 10–12% of a smaller denominator).
3. **OpenAI warrant becomes a dilution death spiral**: Each tranche vests regardless of AMD share price; if AI revenue misses and AMD falls to $150, dilution is less nominal but more real as book value compresses and the company trades closer to a cyclical semi (15x P/E) than a growth semi (35x+). Fully diluted share count could be ~10% higher by 2030.
4. **ASICs eat inference faster than consensus**: Google TPU v7 + v8, Trainium 3 + 4, Meta MTIA (if it ever ships), Apple AXP, and Groq all target inference. If 40% of 2028 inference is ASIC-served, merchant GPU TAM compresses and AMD's 15% share becomes 15% of a smaller pie.
5. **Intel 18A Clearwater Forest is legitimate**: If Intel delivers on 18A performance/watt, AMD's 41% server share peaks and drifts to 35% by 2028. Given CPU is 25%+ of revenue, this flattens the integrated story.
6. **Taiwan tail**: Any blockade or disruption at TSMC N3/N2 fabs directly hits MI450/MI500 supply. AMD has less Arizona optionality than Nvidia (which has Arizona + Japan capacity reservations).
7. **Valuation compression**: At 38x forward P/E and sector median 31x, AMD is pricing in 25%+ structural growth persistence. If AI revenue flattens in 2028 at $40B (not $80B), the multiple compresses to 22x on $15 EPS = $330 share price, ~18% downside from current.

**Bear-case price target**: $180–220 on 2-year horizon if 2–3 of the above materialize.
- **Software composability still gates Helios displacement**: SemiAnalysis Advancing AI + BEP reads: ConnectX-7/llm-d parity missed, Helios MI455X ramp "hellish," +15% spec lead vs Vera Rubin decays under NVIDIA's adaptive-compression marketing and unverified software drop ([[Research/2026-07-25 - AMD Advancing AI CUDA Moat Helios - deep-dive]], [[Research/2026-07-27 - AMD NVDA BEP Helios 15pct Spec Lead Decay - deep-dive]]). Financing warrants (OpenAI/Meta) validate second-source demand; they do not close the CUDA production-cost gap.

## Catalysts

Reconcile MI-series revenue, EPYC contribution and customer incentives with Q4 guidance; system sales through an OEM cannot stand in for a three-way MLPerf, ROCm deployment and customer capacity test.

### Earlier catalyst calendar (past dates retained as forecast history)

| Date | Catalyst | Direction |
|---|---|---|
| Early May 2026 | Q1 2026 earnings (~$9.8B guide) | ±5% on DC beat/miss |
| Q2 2026 | MI355X volume ramp progress at Meta/OpenAI | + on hyperscaler-confirmed deployment |
| July–Aug 2026 | Q2 2026 earnings + updated AI revenue forecast | Magnitude of AI revenue scaling |
| Q3 2026 | Helios/MI455X launch + OpenAI 1GW deployment start | + on execution; - on hardware delay |
| Q3 2026 | Zen 6 Venice EPYC launch on TSMC N2 | + on performance leadership vs. Intel Clearwater Forest |
| Fall 2026 | MLPerf Training v5.0 results | Proof point for ROCm training parity (positive catalyst if competitive, negative if absent/weak) |
| Next MLPerf Inference round | AMD-submitted MI455X Server/Interactive DeepSeek-R1 entry vs Rubin | Resolves the 12 Nov AMD-run Offline +30% claim; LOW leg 1 is written on *published* MLPerf ([[Research/2026-11-12 - AMD NVDA 000660 - AMD Advances the Instinct MI400 Series for AI and Scientific Computing - news]]) |
| Q4 2026 | Potential 3rd hyperscaler megadeal (Google, AWS, Azure) | + on market validation of second-source thesis |
| Early 2027 | Intel 18A Clearwater Forest server launch | - risk to EPYC share gain trajectory |
| 2027 | MI500 architectural disclosure | Critical: determines competitive position vs. Nvidia Feynman |
| Ongoing | TSMC CoWoS capacity allocation commentary (earnings calls) | Leading indicator for AI revenue ceiling |
| Tail | Taiwan disruption (any form) | -30–50% to AI revenue trajectory |

## Risks

**Thesis risks (investment case is wrong)**:

1. **Nvidia cuts AI GPU pricing and erases the second-source premium**. Nvidia's gross margin has room from 75% to 60% before compression hurts; cutting prices 20–30% closes the price gap that justifies AMD's second-source premium. Consensus assumes Nvidia defends margin; contrarian case is Nvidia defends share.
2. **ROCm never crosses training parity**. Inference parity is achievable at framework-level integration; training parity requires distributed systems work where CUDA has decade-plus lead. If training stays CUDA-locked, AMD's share caps at inference only.
3. **ASIC substitution for inference outpaces merchant GPU**. 60–80% of 2028 AI compute is inference; if 40% of inference is ASIC-served, merchant GPU TAM compresses faster than AMD gains share.
4. **OpenAI/Meta commitments convert to lower realized take**. 6GW nominal → 2–3GW actual if performance or cost terms renegotiate. Warrant dilution does not adjust.
5. **CoWoS allocation ceiling**. AMD's 11% 2026 allocation caps AI revenue regardless of demand. If TSMC doesn't add capacity faster than Nvidia reserves it, AMD's share is bounded.

5a. **Nvidia Vera as a merchant agentic CPU (new 2026-10-19).** Nvidia's Vera team now sells Vera as standalone "pure racks of just CPUs" for agent tool calls and RL sandboxes, arguing agentic loops are latency-bound sequential work where dense chiplet core counts are the wrong optimisation (claims 1.6x geomean / up to 2x vs the leading x86 part, Nvidia benchmarks) [1×: Nvidia via Wccftech]. This contests Bull Case #3's assignment of the agentic action-workload category to Venice Dense. Counterweights: vendor benchmark vs an unnamed part; x86 sandbox compatibility and installed base; sandbox hosting is cost-per-sandbox scale-out where thread density can still win. CLOSE leg (EPYC <35%) untouched ([[Research/2026-10-18 - NVDA 000660 AMD INTC ARM - Nvidia Vera Team Monolithic CPU Agentic Reversal - news]]).

**Position risks (thesis is right but stock goes down anyway)**:

6. **Semi-cycle macro downturn**. All semiconductor stocks derate in recession; AMD's ~57x P/E and beta to AI narrative amplify drawdowns: 75x→57x is a partial de-rating, not a cushion; the multiple still sits near double the ~31x sector median, leaving little room for an MI450-vs-Rubin miss.
7. **Hyperscaler capex reset**. If one or more hyperscalers publicly cut AI capex (2022 Meta precedent), all AI-exposed stocks sell off; AMD would trade down even if its share gain story is intact.
8. **Taiwan geopolitical shock**. MI400 series is 100% TSMC Taiwan. Any blockade/invasion signal hits AMD as hard as NVDA.
9. **Warrant vesting mechanics create volatility at each tranche**. Share count increments + announcement dilution cause headline overhangs at each milestone.
10. **Intel turnaround narrative disrupts AMD-share-gain story**. If Intel 18A delivers and US policy favors Intel foundry (CHIPS Act 2.0), AMD's relative-momentum trade unwinds.
- **China compliance reaches AMD (added 2026-11-21):** short seller Hunterbrook alleges that IEIT Systems, blacklisted in March 2025, kept loading newer AMD firmware (at least six versions) and that three IEIT-linked vendors, including Instinct partner Aivres, posted near-identical firmware [1×: Hunterbrook via Semi Doped] ([[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]]). The report does not show who supplied the code or whether a licence covered it; AMD says the claims 'misrepresent AMD's business practices and relationships'; the stock closed −7.7% [1×: Semi Doped]. Mast's licence data (Nvidia + AMD sought ~3.4M China AI chips Dec–May, >879,000 approved) adds licence-level exposure. This sits against the Industry Context 'Sovereign AI … no China exposure' row (surfaced, not merged). No existing trigger covers China-compliance risk.
- **Venice server-CPU volume capped by 2.5D packaging, not demand (added 2026-11-25, unconfirmed chatter):** industry whispers say AMD's rumoured 6M-unit 2027 Venice target is too high because 2.5D packaging is the bottleneck, with SPIL building a dedicated EFB line under a capacity reservation [1×: Semi Doped 'unconfirmed industry whispers']. Adjacent to but not the CoWoS-allocation LOW leg ([[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]]).

## Conviction Triggers

The dated third-hyperscaler ≥2GW leg by Q3 is not proved by the Vultr announcement; benchmark parity and Meta production training on ROCm are independent requirements. A miss on HIGH does not demonstrate the contractual cuts, allocation loss or benchmark shortfall required for LOW.

→ **HIGH if**: MLPerf Training v5.0 shows MI455X within 10% of Rubin GR200 on Llama 5-class training workloads, **AND** Meta publicly confirms Llama 5 production-trained on ROCm, **AND** a 3rd hyperscaler (Google, AWS) signs a commitment ≥2GW by end Q3 2026. (Any 2 of 3 qualifies as conviction strengthened; all 3 triggers HIGH.)

→ **LOW if**: MI450/Helios ships with a benchmark gap >25% to Rubin GR200 on published MLPerf results, **OR** OpenAI/Meta renegotiate commitments downward by >30% on realized take-or-pay, **OR** CoWoS 2027 allocation disclosed at <12% (no structural improvement from 2026 bottleneck).

→ **CLOSE if**: AI revenue in FY2027 prints below $20B (vs. "tens of billions" guidance implying $25–40B+), **OR** ROCm is publicly de-prioritized by any top-3 hyperscaler in favor of CUDA-only or ASIC-only workloads, **OR** Intel 18A Clearwater Forest reclaims server CPU share trajectory (AMD EPYC share falls below 35% in any quarter through 2027).

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this opportunity. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the evidence in this thesis, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied** (2026-07-09 batch-3 pass, evidence-tested against July-2026 web research; 2026-08-20 Management & Culture backfill): [[Generalist - Overview]] (expectations, base rates) · [[Industry - Semiconductors]] (#13, #14) · [[Lens - Value Layer Monopoly]] (§4) · [[Lens - Management and Culture]]
- **Triggers + evidence status**: hypotheses tested, not verdicts:
	- *#14 second-source reclassification*: CONFIRMED running ahead of thesis: Q1 $10.3B (+38%, beat), DC $5.8B (+57%), record **46.2% server-revenue share** (Mercury Q1), AMD passed Intel in total DC revenue for the first time; Meta added 6GW custom-MI450 (Feb 24) days after expanding its Nvidia commitment, the dual-track procurement mechanic of Insight #1, live. No renegotiation, no ROCm defection, EPYC-share LOW trigger strongly refuted.
	- *Expectations inversion: the multiple consumed the bull case*: re-rated 38–41x → ~59–80x fwd; the stock ($584 peak) entered the thesis's own 2028 bull target zone two years early, and the re-rate was disproportionately the CPU/agentic story (Su's ">$120B server-CPU TAM by 2030"; Wells Fargo/Cantor/UBS all citing CPU, not GPU). The unproven leg, MI450 vs Rubin, is therefore the marginal variable at maximum embedded expectations. HIGH trigger: **0 of 3 met**, all resolve H2 2026 (MLPerf Training vs Rubin; Llama-on-ROCm confirmation; 3rd hyperscaler ≥2GW by end-Q3: Oracle's 50K-MI450 deal is ~10x too small). Proxy evidence mildly positive: MLPerf v6.0 MI355X within 5–6% of B200 single-node, but B300 21–26% faster and AMD skipped the MoE benchmarks.
	- *Dilution correction*: combined OpenAI+Meta warrants = up to **320M shares / ~16.7% max dilution**, 2x the thesis's single-warrant model; first price-milestone tranches near-money at the $584 touch. Rebuild the per-share math before acting on any trigger.
	- *Memoryflation crossover*: upgraded from "modest cost headwind" to guided P&L hit: ~20% H2 gaming revenue decline + Q2 consumer decline on memory costs. Cuts against Insight #5's clean "HBM scarcity favors AMD": DRAM inflation taxes the ~35% client/gaming book while helping DC.
	- *ASIC denominator compression*: pressure rising on the merchant-GPU TAM: custom ASIC +45% 2026, Google 4-partner inference chain, DeepSeek in-house chip (Jul 8); the thesis's "ROCm work is free to ASIC vendors" asymmetry remains unhedged. Arm crossed ~50% of hyperscaler CPU share, an erosion asterisk under the $120B x86 TAM narrative consensus is ignoring.
	- Management & Culture [MC-1] · optionality gates: Gate 1 passes (GPU/custom/AI/ROCm/rack feed); Gate 2 fails: Helios/MI400 and OpenAI/Meta second-source already in the ~68x, so the lens is inert as a conviction modifier.
	- Management & Culture [MC-2] · incentive duration: professional-manager (not founder): 0.26% Su stake, TSR/EPS PRSUs with no ROIC or product-volume metric, 10b5-1 selling not open-market buys; isolated Guido 2025 buys are not a clustered-CEO catalyst.
	- Management & Culture [MC-5] · talent gravity vs NVDA: US SWE median TC ~$215k AMD vs ~$340k NVDA (Levels.fyi Aug 2026); AMD cannot recruit on below-market learning while NVDA is the destination; software CI under-capacity is the conversion test.
	- Management & Culture [MC-7] · product vs matrix: product/functional P&L (Norrod Data Center, Huynh Client/Graphics; Client+Gaming combined Q1 2025) at ~31k headcount, 6× the ~5k matrix heuristic; correct pole for scale, not start-up energy.
	- Management & Culture [MC-6] · bureaucratic entropy: 12-year professional-manager tenure plus Xilinx/ZT/Silo integrations has no founder-control fighting mechanism; Nov 2024 4% cut then net-hire to 31k is not a §4 recalibration.
- **Disconfirming check** (evidence-updated): fundamentals ran ahead of thesis while price ran ahead of fundamentals: at ~59–80x with 0/3 HIGH legs confirmed, the position is pre-paying for benchmark results that don't exist yet. Base rate: challengers reaching training parity with the incumbent's next generation on the first "no asterisk" attempt are rare; Forrest Norrod's claim is a claim. Single falsifiers, dated: **Advancing AI keynote Jul 22–23** (Helios positioning, possible 3rd-customer news), Q2 print Aug 4, fall MLPerf. -12% in the July rout (macro, not AMD-specific). Batch flag: NVDA and AMD are now opposite expectation trades on the same H2-2026 benchmark event: NVDA at ~21x priced for share loss, AMD at ~70x priced for share gain; the MLPerf print arbitrates both. Management & Culture [MC-6]/[G-10]: a 31k-headcount professional-manager org with no founder-control entropy fighter must still beat the new-venture destruction base rate on ROCm/Helios software; the 68x already prices conversion that Gate 2 treats as consensus.
- Generalist [G-13] · vendor benchmark ≠ audited benchmark; Industry Semiconductors #1 · SKU down-binning under input scarcity [added 2026-11-14]: hypothesis: the MI455X +30% claim sits at the Offline end of the BEP curve where AMD's lead is widest, and the 288GB MI450X is AMD pricing off opex because HBM4 is the binding cost. Test: an AMD-submitted Server/Interactive MLPerf entry; the MI450X vs MI455X mix at Helios customers. Disconfirm: audited Server results within ~10% of the Offline claim ([[Research/2026-11-12 - AMD NVDA 000660 - AMD Advances the Instinct MI400 Series for AI and Scientific Computing - news]]).

## Related Research

- [[Compute & AI Compute Accelerators]]: sector MOC; AI accelerator competitive dynamics
- [[Theses/NVDA - Nvidia]]: primary GPU competitor; AMD 5–8% vs. NVDA 75% share; vertical software stack comparison
- [[Theses/AVGO - Broadcom]]: custom ASIC competitor; Pensando vs. Broadcom networking/switching competitive context
- [[Theses/TSM - Taiwan Semiconductor]]: fab dependency; CoWoS allocation + Taiwan geopolitical tail
- [[Theses/SNDK - SanDisk]]: HBF memory tier; AMD is preferred GB200/MI350 memory-density customer
- [[Theses/285A - Kioxia]]: NAND/memory supply chain
- [[Theses/IQE - IQE]]: III-V epitaxy for photonics; relevant to CPO transition where TSMC COUPE entered risk production with AMD Feb 2026
- [[Theses/LITE - Lumentum]]: photonics/CPO supply; AMD CPO adoption via TSMC COUPE
- [[AI Bubble Risk and Semiconductor Valuations]]: AI capex cycle framework; AMD valuation in bubble scenarios
- [[Research/2026-01-15 - AI Compute and Memory Demands - HBM Shortage]]: HBM supply context, MI350 288GB positioning
- [[Research/2026-04-19 - TSM - Stress Test]]: Taiwan geopolitical tail exposure for MI400 series
- [[Research/2026-03-18 - CPO Market Entry for Pluggable Optics]]: TSMC COUPE AMD risk production Feb 2026
- [[Research/2025-11-27 - Broadcom Data Center Opportunity]]: DPU competitive context (Pensando vs. Nvidia BlueField vs. AWS Nitro)
- [[Research/2026-03-14 - CXL Technology Adoption]]: CXL relevance to EPYC server memory architecture
- [[Research/2026-04-24 - Agentic AI CPU Bottleneck and Server CPU Framework - deep-dive]]: Venice Dense 5/5 action score, 2.7x thread-density advantage over Intel Diamond Rapids post-SMT-removal; reframes Outstanding Question #7
- [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]]: CPUs "completely sold out" via RL environments + AI-generated code deployment; volume tailwind beyond thesis model
- [[Research/2026-04-24 - Iran War Japan Semiconductor Photo Materials Shortage - news]]: indirect HBM4 supply chain exposure for MI450 via Japanese PR/BARC disruption
- [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]: Vera Rubin HBM4 ~70/30/0 SK Hynix/Samsung/Micron initial split implies MI400/MI450 HBM4 sourcing competes for the SK Hynix-dominated supply pool; supplier diversification path forces AMD toward Samsung (less qualified) or wait for Micron HBM4 12-Hi redesign (late entrant); HBM supply risk for MI450 ramp materially compounded by SK Hynix's primary allocation to Rubin
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Tier 4 cyclical challenger; TRIM Medium→3-4% (sole merchant full-stack alt + aligned-up retro signal, but ROIC 8% on 62x P/E; OpenAI/Meta anchor-binary)
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: SemiAnalysis CPO deep-dive: NVLink SerDes plateau opens a scale-up-fabric opportunity for AMD; TSMC COUPE hybrid bonding "proven on AMD parts"; scale-up-fabric optionality vs Nvidia
- [[Research/2026-05-31 - DRAM HBM Memory Supercycle - deep-dive]]: memory supercycle: MI350 288GB→MI400 432GB HBM content step-up supports accelerator demand; memoryflation a modest cost headwind
- [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]]: Venice 256c N2 (1.7x perf/watt vs Turin) widens per-core lead; new SP8 8-channel platform attacks Intel enterprise base as Intel cancels its own 8-channel SKU; EPYC share-gain catalyst into a "strong double digit" CPU-TAM-growth year
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: SemiAnalysis silicon shortage: MI350X (N3) + MI400 AID/MID tiles (N3) compete inside the binding N3 pool and the SK-Hynix→Nvidia-priority HBM allocation; MI350→MI400 +50% HBM into 3x→4x wafer/bit crowd-out; sharpens the MI450 HBM/N3 supply-gating risk
- [[Research/2026-07-25 - AMD Advancing AI CUDA Moat Helios - deep-dive]]: Advancing AI: ROCm progress vs CUDA; Helios software/parity gaps
- [[Research/2026-07-27 - AMD NVDA BEP Helios 15pct Spec Lead Decay - deep-dive]]: Helios +15% spec lead decay math; volume 2H'27 base case
- [[Research/2026-07-28 - NVDA AMD PhotonCap Rack Split Optics Paypoints - deep-dive]]: Rack split optics paypoints; copper scale-up vs optical scale-out
- [[Research/2026-08-12 - 000660 NVDA AMD - Samsung HBM4 Golden Yield 80pct - news]]: Samsung HBM4 yield; MI400 attach
- [[Research/2026-08-05 - NVDA BEP Inference Specialists vs System Moat - deep-dive]]
- [[Research/2026-08-13 - AMD TSM AVGO - Instinct MI455X CDNA5 TSMC N2 - news]]
- [[Research/2026-07-22 - META Infrastructure Culture Reset - deep-dive]]
- [[Research/2026-07-23 - Vera Rubin NVL72 vs GB200 Inference TCO - deep-dive]]
- [[Research/2026-08-03 - Kimi K3 Architecture Inference Performance - deep-dive]]
- [[Research/2026-08-06 - AIP Arteris Chiplet NoC Interconnect Thesis - deep-dive]]
- [[Research/2026-08-10 - NVDA TileRT Ultra-High Interactivity InferenceX - deep-dive]]
- [[Research/2026-08-11 - NVDA Superposition Open Weights Execution Share - deep-dive]]
- [[Research/2026-08-09 - CBRS WOLF HBF AAOI TSEM IA Weekly Mashup - deep-dive]]
- [[Research/2026-08-13 - NVDA TSM AVGO MRVL - Amazon 2026 Capex 220B - news]]

- [[Research/2026-08-24 - NVDA AMD - SemiAnalysis AgentX InferenceXv3 CUDA Moat - deep-dive]]: ATOM can win AgentX bands; labs refuse ATOM; DCP/PCP + hipMemcpyBatchAsync gap — CLOSE CUDA-only de-prioritization evidence-touched, not fired
- [[Research/2026-09-28 - META NVDA MU AMD - TrendForce Weekly Radar 003 Server CPU Muse - news]]: TrendForce Radar 003 — Muse CPU wave / $1T colour

- [[Research/2026-09-29 - NVDA AMD CBRS - Semi Doped Daily Update September 29 - news]]: Semi Doped 29 Sep — World Labs $8.2B + Schneider Helios adjacency
- [[Research/2026-10-08 - 000660 NVDA DRAM 2383 3110 - Foxconn NT1tn Month Nanya 612pct CCL Price Hikes - news]] — Lisa Su Taiwan trip: MI455 1H27 capacity; OpenAI 6GW from 2H26 (colour)

- [[Research/2026-10-12 - NVDA - BEP Vera CPU Agentic Execution Economics - deep-dive]] — BEP Vera series: AMD Venice/Helios as Mar 31 2027 independent agentic throughput/MW falsifier vs Vera Rubin
- [[Research/2026-10-12 - 000660 DRAM NVDA SPCX - TrendForce Weekly Radar 005 - news]] — Lisa Su: HBM4 shipments for MI455 underway; 3–5y HBM+packaging partnerships
- [[Research/2026-10-13 - NVDA - Vera Rubin OCP MGX 1.2 and Vera CPU Racks Shipping - news]] — peer NVDA Vera Rubin OCP MGX 1.2 + Vera CPU racks shipping
- [[Research/2026-10-18 - NVDA 000660 AMD INTC ARM - Nvidia Vera Team Monolithic CPU Agentic Reversal - news]] — Nvidia Vera team: standalone agentic CPU racks; monolithic single-thread-first vs chiplet density; 1.6x geomean vs x86 (vendor benchmark)
- [[Research/2026-10-19 - 000660 NVDA DRAM - UBS Google TPU HBM Up 229pct in 2027 as Nvidia Share Falls to 41pct - news]] — UBS (Aug model): AMD 7%→12% of 2027 accelerator HBM bits (~3.3× bits [est.])
- [[Research/2026-10-19 - NVDA NBIS MRVL - AWS TorchNeuron Native PyTorch Backend Takes Aim at CUDA Default - news]] — AWS TorchNeuron; upstream de-CUDA PyTorch patches would help ROCm too (weak match)
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]] — TrendForce Weekly Radar 006: HDD 50W vs 16W, 2028 HDD shortage expected after 2028 LTAs; first 4Q26 eSSD round capped ~30% QoQ; DRAM module silicon (PMIC/RCD/CKD/EPD) caps RDIMM; ASML +30% 2027/28 not enough; Lam 'sold out' [1×: TrendForce]
- [[Research/2026-10-25 - NVDA 000660 MU ISRG DE - Damnang Physical AI Explained Eight Layers - deep-dive]] — Damnang names AMD in L1 training GPUs and L3 device compute; no share or design-win data
- [[Research/2026-10-27 - NVDA 000660 NBIS META AMD - Meta 35B Equity Raise Up to 95B Nvidia 3B AMD 1B Cornerstone Checks - news]] — Meta up to ~$97.5B equity raise (incl. unagreed $60B ATM) with Nvidia $3B / AMD $1B cornerstone checks; Helios racks in test, custom Instinct planned; Vera Rubin / Spectrum-X / BlueField-4 deployment
- [[Research/2026-10-27 - AVGO SPCX TSM AMAT BESI - Semi Doped Daily Update October 27 - news]] — Semi Doped 27 Oct: Broadcom residual value support on the $63B Anthropic facility, CoWoS up to +20% capped only by EMIB-T yield, AMAT lifts Besi stake to ~20%
- [[Research/2026-10-27 - AMD NVDA 000660 MU META - Damnang Can AMD Beat NVIDIA Part 2 Rubin HBM4 Downgrade - deep-dive]] — Damnang part 2: Rubin HBM4 cut (~9.4 Gbps, 19.2 TB/s) flips bandwidth lead to MI455X (+21%); Meta–AMD production training paper; HBM4 allocation becomes AMD's binding constraint
- [[Research/2026-10-28 - NVDA ORCL INTC - Nvidia and Oracle Bring Vera CPU Instances Online Multi-Gigawatt OCI Superclusters Rubin HGX NVL8 Dual Xeon 6 Hosts Acceleron - news]] — Oracle AI World: multi-gigawatt OCI Vera Rubin superclusters plus GA of standalone Vera CPU instances (first hyperscaler standalone Vera); HGX NVL8 Rubin clusters on dual Xeon 6 hosts; in-house Acceleron networking replaces 'some' Nvidia networking chips; no units [Tom's Hardware]
- [[Research/2026-10-28 - AVGO 000660 ORCL CBRS ASMI - Semi Doped Daily Update October 28 - news]] — Semi Doped 28 Oct roundup: Broadcom $63B Anthropic XPU RVS reframed as collateral quality (custom-XPU resale market is a handful of buyers vs merchant GPU); CXMT HBM3E at 20–30% yield, China-only, 4F² vs SK hynix EUV 6F²; SK hynix $75B return programme (Bloomberg $45B, unreconciled); Oracle adds TPU/Cerebras/SambaNova for 2027 plus expanded Vera Rubin; SEMCO 8x AI MLCC demand and ABF pricing lever; ASMI 2027 target +~24% [1×: Semi Doped]
- [[Research/2026-10-28 - CBRS NVDA AMD MRVL - Irrational Culper Research vs Cerebras Neutral Engineering View - news]] — Irrational Analysis on Culper's Cerebras short: reliability physics wrong (power draw cannot yield an electromigration lifetime, so the 1.5–2.5yr figure is unsupported), economics largely right (fixed-price OpenAI contract, dummy load destroys inference COGS, 1.5–3→3–5yr useful-life change pre-IPO, manufacturability unproven); CS-4 hardware GM in ~6 months is the test [1×: Culper via IA]
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]] — Semi Doped 30 Oct daily: Nvidia credit support on Nscale's $45B Anthropic contract tied to a ~$35B Nscale IPO (FT); Samsung Q3 ₩107.4T OP with device loss; Intel −23% on guide; TSMC buying 2 AUO fabs for CoWoS; SEMCO 8 MLCC LTAs >₩5T, Murata ¥1T; Hanmi ₩90.8B OP at ~50% margin on TC bonders + SK Hynix decade-alliance plaque
- [[Research/2026-11-01 - NBIS SPCX NVDA META - How Big Tech Finances AI Data Centres Off Balance Sheet Alphabet 91.9B Backstops Meta 41.5B RVGs - news]] — FourWeekMBA from 10-Qs: Alphabet $91.9B backstops, Meta $41.5B RVGs (max exposure $68.4B), tenant-credit ~6% vs ~9%; SpaceX $40B Apollo lease on balance sheet; Nvidia $105B SB Energy cap; CoreWeave ~1,000bp CDS
- [[Research/2026-11-02 - 000660 DRAM NVDA SNDK 285A - TrendForce Weekly Radar 008 DRAM Tightness Splits by Capacity - news]] — TrendForce Radar 008: GPU Balanced→Tightening (Rubin); DRAM 19 wks but Very Tight in 32/64GB RDIMM; MLCC 38 wks; Samsung 70–80% / SK hynix 50% under LTA, shortage into 2028–30; Alphabet FCF −$9.1B, Meta first burn, MSFT FCF $18.6B
- [[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]] — IA: Marvell as possible second-source optical engine behind Ayar Labs (inference)
- [[Research/2026-11-08 - 000660 NVDA MRVL TSM AVGO - HBM Fight Moved to a 2.7pct Part TSMC Base Die Samsung Google Decision - deep-dive]] — Korea Invest Insights: AMD behind on all three base-die paths; NVHBM bandwidth/power/cost gains widen Nvidia's lead [1×: KII]
- [[Research/2026-11-10 - NVDA AMD TSM ONTO AVGO - Semi Doped Daily Update November 10 - news]] — Semi Doped 10 Nov: Google TPU 8tx on 5th Gen EPYC host; EPYC host at >10 hyperscalers/labs across GPU and ASIC systems [1×: AMD]; AMD +13%
- [[Research/2026-11-11 - NVDA AMD VRT VICR HPS.A - Viks AI Data Center Constraints Make Efficiency More Valuable 800VDC - deep-dive]] — Vik's: MI500 optical scale-up; Taalas HC1 described as acquired by AMD [1×: Vik's Newsletter — unverified]
- [[Research/2026-11-11 - NBIS SPCX NVDA 000660 - Anthropic Sets IPO Price Range 70 to 78 Implied Valuation 1p404 Trillion - news]] — TechCrunch: Anthropic IPO $70–78 ($1.404trn FD at top); $26bn non-voting Class N to seven suppliers (Google, Nvidia $10bn each); $81bn end-Oct run-rate; ~$132bn cash
- [[Research/2026-11-11 - 000660 SNDK 285A AMD DRAM - AMD MEXT Memory Solution Flash Replaces DRAM Same Performance - news]] — Wccftech/AMD slide: MEXT AI page-tiering to NVMe cuts DRAM per server 20–75% at ~80–99% of all-DRAM perf (vendor, illustrative); Phase 1 EPYC + NVMe only, AMD IT 145→2,000 servers
- [[Research/2026-11-11 - NVDA CRWV TSM AMD NBIS - Semi Doped Daily Update November 11 - news]] — Semi Doped 11 Nov: 6th Gen EPYC (Zen 6, TSMC N2) shipping with Meta as lead customer; 256-core part at $14,904; AMD claims 2.2× Xeon 6980P and 3.7× Vera (AMD estimates)
- [[Research/2026-11-12 - NVDA 000660 AMD AVGO NBIS CRWV - SemiAnalysis Nvidia and the World Without Jensen - deep-dive]] — SemiAnalysis: Huang exit; founder-mediated Nvidia supply/credit/allocation; SK Hynix 2027 HBM4 ~$3.0–3.3/Gb Nvidia vs ~$3.7–4.1/Gb other Tier 1 [est.]; 'Jensen put' neocloud backstops; RASA House 369–22
- [[Research/2026-11-12 - NVDA AMD ARM INTC - Semi Doped Jensen Huang Resigns - video-transcript]] — Semi Doped podcast: Huang resigns, Kress interim; near-term demand intact, medium-term entropy risk; succession list (Buck, Haas; Su/Tan/Cook ruled out) [opinion]
- [[Research/2026-11-12 - NVDA AMD TSM AVGO CRWV 2454 - SEMIVISION After Jensen Huang NVIDIA Leadership Crisis Supply Chain - deep-dive]] — SEMIVISION: three-channel frame (procurement diversification, Nvidia financing withdrawal, cadence slip); TSMC insulated; design wins ≠ shipments
- [[Research/2026-11-13 - NVDA 000660 AVGO AMD CRWV - P Equity Nvidias Future My Question Marks - deep-dive]] — P Equity (opinion, free post): three-channel key-person read of the Huang exit — regulatory (Megaspeed → tighter export/remote-access controls → guidance risk even on a small DOJ fine), supply-chain relationship discount (restates SemiAnalysis 2027 HBM4 ~$3.0–3.3 vs ~$3.7–4.1/Gb [est.]), vendor financing (Kress questioned backstop deal selection/ROI per WSJ → less neocloud financing → ASIC opening); doubts Culper's >20% grey-channel China share; competitor growth figures [1×: P Equity]
- [[Research/2026-11-12 - AMD NVDA 000660 - AMD Advances the Instinct MI400 Series for AI and Scientific Computing - news]] — AMD newsroom: MI455X 21,333 tok/s/GPU (AMD-run Offline, +30% vs Rubin v6.1); MI450X 288GB HBM4 SKU; MI430X FP64
- [[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]] — Damnang: AECG custom-ASIC design (Google, Microsoft talks), EPYC in TPU 8tx, #3 on secured 2028 supply
- [[Research/2026-11-16 - NVDA MRVL NBIS AMD - Claude Mythos Onboards AMD MI355X in Three Days Almost 100pct Kernels Autonomous - news]] — Tom's Hardware on Anthropic roadshow: Claude Mythos onboards MI355X prefill in ~3 days, ~100% kernels AI-written
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]] — Semi Doped 17 Nov: TensorWave–OpenAI 457 MW MI455X deal (first named neocloud under the OpenAI–AMD partnership), World Labs close, Core Scientific 110 MW AMD lease.
- [[Research/2026-11-17 - AMD ARM 2454 NVDA INTC - Semi Doped Google Built Two New TPUs 8i Max 8TX - video-transcript]] — Semi Doped episode: AMD EPYC + SEV is the host CPU in Google TPU 8TX for confidential multi-tenant TPU compute.
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]] — Semi Doped 18 Nov: Nvidia FQ3 FY27 $115.8B (vs ~$109B), Q4 guide $130B ±3% ex-China DC, FY28 growth ~75%, GM 74.8% → 71–72% 'bottom'; supply commitments $390B (mainly multiyear memory), inventory $39.7B; licensed Hopper China shipments stopped; TrendForce HBM avg price +122% 2027, no DRAM decline in 2027, NAND contract down from Q2 2027; Credo–Marvell AEC settlement; Lam Taiwan centre.
- [[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]] — SemiAnalysis: AMD cut less than Nvidia (2028–30 spend −29/35/32%); some MI400/MI450 volume pulled into Q4 2026; Anthropic said to prefer TPU/Trainium/AMD
- [[Research/2026-11-19 - NVDA AVGO AMD MU TSM - Anthropic Sets 70-78 IPO Range Targets 1.02T Valuation - news]] — Anthropic IPO: AMD $2.5B in the $26B private placement
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]] — Semi Doped 19 Nov: Micron 75% of 2027 production sold, customers negotiating 2028, 26 supply/collaboration agreements backed by $32B of upfront cash and commitments with take-or-pay terms and pricing bands, 2027–28 'even tighter' than 2026; Intel's first (unnamed) 18A-P customer and Microsoft's EMIB/Xeon deal; remote-access rule hitting Alibaba, Tencent and Datasection (forecast −89%); Anthropic's $107.3B raise and its risk factor on providers' third-party chip financing; unconfirmed chatter: Heidrick & Struggles approached Arm's Rene Haas, Anthropic renting another 10 GW from SpaceX.
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]] — Semi Doped 20 Nov: remote-access rule reaches foundries (TSMC halts affected Chinese designs at 16nm and below without licences, 28/40nm without HBM or advanced packaging; TSMC and Samsung delay some China shipments); SK hynix converts ¥129B Kioxia CBs for a votable ~14.1% stake (close 4 Dec, 15% voting cap to 2028); SpaceX $32B bonds in a $40B+ Apollo-trust lease package for ~$47.3B of Vera Rubin NVL72 at 8.26%; Hunterbrook alleges IEIT kept loading AMD firmware (AMD −7.7%); Mast licence data and California AG subpoena of Nvidia; Samsung puts HBM developer Hwang Sang-joon in charge of memory; unconfirmed chatter on Google EMIB-T yields, SK hynix Besi bonders, Zen 6 on N2X.
- [[Research/2026-11-20 - MRVL NVDA LITE COHR AVGO - PhotonCap Wiring of the Inference War 72 on Copper 1000 on Light - deep-dive]] — PhotonCap: inference competition is moving to domain size (NVL72 72 GPUs on copper vs TPU 8i up to 1,152 chips via OCS, not a like-for-like 10x); Marvell–Lumentum read as a light-source/InP grab (AXT 6-yr reservation) as much as OCS; author puts ~60% (qualitative) on NVL576 not in meaningful customer volume by end-2027; NVL576 absent from 17 Nov call; Coherent InP capacity doubling again by end-2027, Guangzhi ≥$600M InP LOI cancellable on China licence.
- [[Research/2026-11-22 - NVDA AMD - The US Approved 879000 Nvidia and AMD Chips for China in 6 Months - news]] — Mast-released BIS records: MI-series in the China applications with the same 'low' diversion ratings; China revenue immaterial
- [[Research/2026-11-23 - TSM AMAT LRCX KLAC MU NVDA - Viks Where Are We in AI Now Tasks Not Tokens - deep-dive]] — Vik's Newsletter (22 Nov, post-TomorrowX): Druckenmiller 'least 12-month clarity in ~50 years', infrastructure a tactical trade on washed-out positioning but no longer the engine, 'tasks, not tokens'; Vik calls bottleneck hunting over and favours TSMC (capex conservatism), WFE and perf-per-watt; cites SemiAnalysis 2030 capex ~$1.5T → ~$900B [1×]; Hunterbrook AMD short named as a drawdown cause (no new facts).
- [[Research/2026-11-23 - AVGO NVDA LITE COHR MRVL - Damnang CPO Update Company-by-Company Map to 2030 - deep-dive]] — Damnang CPO map: AMD building in-house optics from MI500 scale-out links (2027); possible optics acquisition [1×: single contact]
- [[Research/2026-11-25 - ALAB NVDA AMD AVGO - Semi Doped Cornelis Active Compute Fabric KV Cache MoE - video-transcript]] — Cornelis CEO: OEM-validated AMD CPU + AMD GPU + Cornelis fabric reference design; 'strengthening partnership'; customer base is solution builders, AMD's natural buyer set
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]] — Semi Doped 24 Nov chatter: Venice 6M 2027 target too high on 2.5D/EFB packaging at SPIL (unconfirmed)
- [[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]] — Semi Doped 26 Nov: Trainium3 beat MI355X, B300 and GB300 on AgentX perf/$ (preview); Vik: next comparison MI455 vs Rubin vs Trn4
- [[Research/2026-11-29 - NVDA TSM MRVL AVGO - DIGITIMES 2027 CoWoS Demand 2p165M Wafers TSMC 85p8pct of AI Accelerator Packaging Broadcom MediaTek 393k - news]] — DIGITIMES via Taiwan press: 2027 TSMC CoWoS customer demand ~2.165M wafers (~180k/month), TSMC 85.8% of AI-accelerator packaging; Broadcom + MediaTek ~393k ≈ Nvidia's ~400k increment; vs Nomura ~1.81M capacity → ~355k gap [est.]; Marvell not named [1× origin]
- [[Research/2026-11-29 - NVDA - Vera Rubin Sweeps MLPerf Training v6.1 Up to 2x GB300 per GPU 97pct Scaling - news]] — MLPerf Training v6.1 (16 Nov US): Vera Rubin first round, sole full-suite submitter; up to 2x GB300 per GPU only on DeepSeek-V3 671B, median ~1.5x; 97% scaling; Nvidia reruns cut GB300 time-to-train ~20–28% on software alone [est., unverified]
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]] — Irrational Analysis 30 Nov: DRAM ~1x fwd P/B prices a full -20% GM bust, partial LTA survival enough for upside; discloses longs AEHR/AAOI, shorts MRVL and SNDK (long MU/short SNDK pair); unsourced Hynix N12 base-die failure claim; training-oversupply bear case
- [[Research/2026-12-01 - GFS MRVL TSM TSEM SOI AMD - Damnang GlobalFoundries Pay Attention Again - deep-dive]] — Damnang 1 Dec: GlobalFoundries SiGe/SiPh booked through 2027 with ~10% 2027 price rise; TSMC interposer outsourcing to GF from 1H28; Soitec ~71% of GF SOI purchases; field claims of photonics designs moving TSMC→GF `[1×: field]`
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]] — Semi Doped 2 Dec: Tencent/Alibaba/ByteDance shift 2027 compute budgets home; Huang sworn diversion concession; MRVL beat (DC +75%, FY28 >$22B) then −6% AH; Micron low-20% supply growth to 2028; Kioxia price-floor LTAs >50% of 2028 `[chatter]`; 512Gb TLC spot −8.18% w/w
- [[Research/2026-12-03 - MRVL NET NVDA LSCC LAES - Damnang How Post-Quantum Cryptography Changes Semiconductors - deep-dive]] — Damnang 3 Dec: PQC money sits in silicon (secure elements, TPM, RoT, HSM) not already-hybrid software; Cloudflare >65% hybrid ML-KEM already shipped; Marvell in OCP server-HSM working group; NSA AI-cryptanalysis premise undisclosed
- [[Research/2026-12-03 - NVDA 000660 ALAB CBRS AMD - SemiAnalysis The Everything Store Now Sells Annapurna Silicon - deep-dive]] — SemiAnalysis 3 Dec: Amazon to sell Annapurna silicon — Trn3SR SRAM decode 'no longer needs Cerebras', Graviton vs Vera/x86 cost-per-core, Trainium4 8x HBM4 12-Hi, Astera Scorpio/Leo/Aries content; NVLink Fusion option on Trainium4
- [[Research/2026-12-08 - NBIS 000660 MRVL - TrendForce Cuts 2027 AI Server Growth Forecast to 30pct on Export Controls - news]] — TrendForce 8 Dec: 2027 GPU accelerator growth ~30% vs NA CSP ASIC +85%; possible next-gen ramp delays and SEA shipment limits
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]] — Semi Doped 8 Dec: AMD acquires Robotec.ai (Warsaw robot simulation on AMD hardware) [2 sources: AMD, SiliconANGLE]
- [[Research/2026-12-08 - NVDA AMD VRT 000660 NBIS SPCX - Semi Doped Why Akash Systems Uses Diamonds to Cool GPUs - video-transcript]] — Akash Systems names AMD GPUs among those it retrofits with diamond thermal interfaces; vendor-reported
- [[Research/2026-12-31 - NBIS - AWS Raises Nvidia B200 Rental Rates by 10 Percent - news]] — AWS raises reserved B200 rates while spot and other rental categories diverge.

## Log
### 2026-12-24
- Numbers refresh: 3 metrics updated (FMP), 0 material. Market Cap ~$682B→~$780B (+14.4%); FCF Yield ~1.0%→~0.9% (-0.10pp); Forward P/E 51.4x→59.0x (+14.8%). Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 2 metrics updated (FMP), 0 material. Forward P/E 52.1x→51.4x (-1.3%); Market Cap ~$690B→~$682B (-1.2%). Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 3 metrics updated (FMP), 0 material. Market Cap ~$761B→~$690B (-9.3%); Forward P/E 57.4x→52.1x (-9.3%). Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-numbers 20261210-013809).md]]

### 2026-11-26
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Forward P/E 62.4x→51.1x (Δ-18.0). Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Forward P/E 64.1x→62.4x (Δ-2.7). Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$790B→~$845B (Δ7.0). Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Forward P/E 73.7x→63.0x (Δ-14.5). Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-numbers 20261105-012801)]]

### 2026-10-29
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ~$888B→~$921B (Δ3.7). Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Forward P/E 76.5x→71.2x (Δ-6.9). Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$1043B→~$952B (Δ-8.7). Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ~$982B→~$1043B (Δ6.2). Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-numbers 20261008-014025)]]


### 2026-09-30
- Numbers refresh: 6 metrics updated, 2 material. Largest Δ: Forward P/E 60x→79.0x (Δ31.6). Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-numbers 20260930-003638)]]

### 2026-09-02
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: EV/Revenue ~20x→~22x. Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-numbers 20260902-215602)]]
- Numbers refresh: 0 metrics updated, 0 material. No mapped cell changes (custom/gap/complex cells left). Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-numbers 20260902-214001)]]
- Numbers refresh: 4 metrics updated, 0 material. Largest Δ: Forward P/E 68x→60x. Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-numbers 20260902-213324)]]
### 2026-04-21
- Initial thesis created. Conviction: medium — AMD is the sole merchant full-stack Nvidia alternative (CPU+GPU+DPU+FPGA) benefiting from hyperscaler-imposed diversification (OpenAI 6GW + Meta 6GW = 12GW signed in 5 months), but valuation at 38–41x forward P/E embeds flawless execution across MI400/MI450 hardware parity, ROCm training-parity, EPYC 50% share capture, and CoWoS allocation expansion — each plausible, the combination demanding.
- Status change: draft → active — promoted to active portfolio consideration after initial thesis review. Thesis snapshot skipped (no analytical content change); sector snapshot: [[_Archive/Snapshots/Semiconductors (pre-status 2026-04-21-112827)]]

### 2026-04-22
- Sector re-scoped: Semiconductors → GPU & AI Compute Accelerators (vault-wide subsector taxonomy reorganization).
- Wikilink cleanup: replaced stale [[Sectors/Semiconductors]] with [[Compute & AI Compute Accelerators]] in Related Research (aligned with frontmatter sector field and new sector-note sector fill). Conviction unchanged; pure wikilink hygiene.

### 2026-05-11 (/sync)
- [[Research/2026-05-11 - HBM Packaging Equipment Stack - MR-MUF to Hybrid Bonding Transition - deep-dive]]: Vera Rubin HBM4 ~70% SK Hynix / ~30% Samsung / 0% Micron initial split is adverse for MI400/MI450 — SK Hynix HBM4 supply primarily allocated to Nvidia Rubin in first-shipment quarters, forcing AMD toward Samsung (less qualified at 1c yield ~50%) or wait-and-watch on Micron HBM4 12-Hi redesign (late entrant). HBM4 supplier diversification path is structurally harder than thesis modeled. Conviction directionally weakened on MI450 ramp velocity (HBM supply gating); unchanged on full-stack hyperscaler-diversification thesis.

### 2026-04-24 (/sync)
- [[Research/2026-04-24 - Agentic AI CPU Bottleneck and Server CPU Framework - deep-dive]]: Rewrote Bull Case #3 to integrate Venice Dense 2.7x thread-density vs Intel Diamond Rapids (SMT removed); updated Outstanding Question #7 with partial-resolution framing (Intel's credible agentic-AI response pushed to 2028+ on SMT+Coral Rapids). Conviction strengthened — Bull #3 durability improved on structural, not cyclical, CPU positioning. Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-sync 2026-04-24-101646)]]
- [[Research/2026-04-24 - Dylan Patel on AI Token Supply and Demand - video-transcript]]: "CPUs completely sold out" via RL environments + AI-generated code deployment — direct validation of Venice Dense demand trajectory and EPYC capture rate. Conviction unchanged (already captured in Bull #3 rewrite).
- [[Research/2026-04-24 - Iran War Japan Semiconductor Photo Materials Shortage - news]]: Indirect MI450 HBM4 supply-chain exposure via Japanese PR/BARC; adds to Risks #8 Taiwan tail as a non-kinetic material-input tail. Conviction unchanged.

### 2026-05-01 (/sync)
- [[Research/2026-04-24 - Luo Fuli on OpenClaw and Agent-Era Compute Reallocation - video-transcript]]: 3:1:1 research:pre-train:post-train framework + 1T-model entry ticket structurally expand the total compute fleet — second-source AMD addressable share grows even at constant share-of-fleet. Conviction unchanged — strengthens demand-floor pillar.
- [[Research/2026-04-24 - Thomas Kurian on TPU Capacity Anthropic Hosting and Agentic Chip Design - video-transcript]]: Cross-hyperscaler capacity tightness (Google Cloud "more demand than we can possibly meet" from frontier AI labs) signals industry-wide GPU under-supply spilling beyond NVDA — second-source MI400/MI500 ramp benefits. Conviction unchanged.

### 2026-05-12 (/sync)
- [[Research/2026-05-11 - INTC - Institutional Equity Research - deep-dive]]: Intel **Diamond Rapids slipped 2026 → mid-2027** (Jaykihn Apr 2026) + Coral Rapids SMT restoration mid-2028 = no competitive Intel P-core response for ~20 quarters; AMD already at **41.3% Q4 2025 server revenue / 28.8% units (Mercury — first quarter ever >40%)** with 12.5-pt quality-of-share gap pointing to ASP-richer enterprise/sovereign deals. 50% server share by mid-2026 now Intel's own Bear Case baseline. Conviction strengthened on Venice/Zen 6 share-capture window — Intel's structural absence at the P-core agentic-AI inflection now spans 2026–mid-2028.
- [[Research/2026-05-11 - INTC - Institutional Equity Research - deep-dive]]: Intel EMIB cost-arb ($900–1,000 CoWoS Rubin-class vs "low hundreds" EMIB) is the first quantified external-packaging cost-pressure datapoint on AMD's MI400/MI450 CoWoS dependency; combined with TSMC CoWoS 35K→130K WPM at +20% pricing and NVDA pre-booking 60–65%, AMD risks marginal-AI-customer packaging-cost squeeze even before any EMIB customer migration. Watch for AMD packaging diversification commentary in next 2 quarters. Conviction unchanged on Bull Case core; weakens MI400/MI450 unit-economics tail.

### 2026-05-19 (/sync)
- Cross-thesis propagation from [[Macro & Technology/800VDC Adoption]]: Macro note covers 800VDC rack-architecture transition (NVIDIA Kyber row-rectified ±400V/800V March 2026 + OCP Mt. Diablo sidecar Meta/Google co-authored) with new quant-screening framework (AI-DC Rev/OP %, ROIC/EV-EBIT) across ~50 value-chain beneficiaries. AMD listed under §Adjacent exposure in the macro: Helios MI455X H2 2026 *explicitly sidesteps* 800VDC by going double-wide OCP form factor (a hyperscaler-imposed Mt. Diablo accommodation, not Kyber-style integration); MI500 (2027) must compete at Kyber-equivalent density per processor if NVIDIA Rubin Ultra (600 kW/rack) sets the standard. The architectural-density question rises in importance through 2027-2028 — if AMD cannot match Rubin Ultra power-delivery scale, Helios stays sub-Kyber and the rack-level integration gap widens at hyperscalers running both architectures in parallel. Conviction unchanged at medium — adds a 2027-2028 power-density execution risk that consensus underweights vs the chip-level MI455X/MI500 benchmark narrative.

### 2026-05-22 (manual)
- Status change: portfolio-wide alignment — confirmed as current Live Portfolio holding; conviction medium→high.

### 2026-05-24
- Retro insight: 1w retrospective — AMD is the cleanest aligned-up confirmation of the 5-22 medium→high realignment ($417→$462, +10% week) driven by Meta $60B AI infra deal + OpenAI 6GW commitment + MI400/Helios merchant-GPU validation; gap magnitude rated **high** with vault and price both pointing same direction. Next tests: AVGO Jun 3 (custom-silicon TAM commentary as read-across), Computex 2026 (early-June Vera competitive framing), AMD Aug 4 Q-print (MI400 binary). [[Research/2026-05-24 - Retrospective 1w - Synthesis]]

### 2026-05-26
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Rebalancing flags TRIM to 3-4% (structural second-source thesis real + aligned-up signal, but ROIC 8% on 62x P/E uncomfortable) — sizing call; conviction unchanged (high).

### 2026-05-31 (/sync)
- [[Research/2026-05-31 - CPO Scale-Up Inflection and Supply Chain - deep-dive]]: NVLink SerDes plateau (copper 2m reach wall) opens a scale-up-fabric opening for AMD; COUPE hybrid bonding "proven on AMD parts". Early optionality, not yet a thesis driver — no body edit. Conviction unchanged (high).

### 2026-06-01 (/sync)
- [[Research/2026-05-31 - DRAM HBM Memory Supercycle - deep-dive]]: MI350 288GB→MI400 432GB HBM content step-up supports accelerator demand; memoryflation a modest cost headwind (passed through) — conviction unchanged (high).

### 2026-06-02 (/sync)
- [[Research/2026-06-02 - Datacenter CPU Landscape 2026 - deep-dive]]: Venice (256c N2, 1.7x perf/watt vs Turin) widens the per-core lead while Intel cancels its 8-channel Diamond Rapids-SP — AMD's new 8-channel Venice SP8 attacks Intel's enterprise stronghold exactly as Intel exits it; "strong double digit" 2026 server-CPU TAM growth. Reinforces existing Bull #3 (Venice Dense agentic-action lead); conviction unchanged (high).

### 2026-06-06 (/sync)
- [[Research/2026-06-05 - AI Silicon Shortage - N3 and Memory Constraint - deep-dive]]: MI350X (N3) + MI400 AID/MID tiles (N3, XCD on N2) compete inside the binding N3 pool (AI 60%→86% of N3 output 2026→2027) and the SK-Hynix→Nvidia-priority HBM allocation; +50% HBM MI350→MI400 lands into the 3x→4x wafer/bit crowd-out. Reinforces the existing MI450 HBM/N3 supply-gating risk (06-01 log) — second-source-via-Samsung path stays structurally harder. Conviction unchanged (high).

### 2026-07-09
- Sector re-scoped: frontmatter `sector:` aligned to [[Sectors/Compute & AI Compute Accelerators]] (prior value resolved to no sector note, so sector propagation was silently skipped) — conviction unchanged; metadata hygiene per [[_Archive/Docs/2026-07-09 - Skills Audit Report]].
- Mental models pass: batch-3 evidence sweep populated ## Mental Models — fundamentals ran ahead (46.2% server share, DC crossover vs Intel, Meta 6GW) but multiple consumed the 2028 bull target 2yrs early (38-41x → 59-80x) on the CPU story while the GPU proof (MI450 vs Rubin) stays unproven; HIGH 0/3, all resolve H2-26; warrants = 16.7% max dilution (2x thesis model) — conviction unchanged; Advancing AI Jul 22-23, Q2 Aug 4.

### 2026-07-11
- Status change: conviction high → medium — vault-wide multi-agent valuation scoreboard: stock sits inside the thesis's own 2028 bull target two years early at 59-80x fwd with 0/3 HIGH triggers met; the unproven MI450-vs-Rubin leg is the marginal variable at maximum embedded expectations. Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-status 2026-07-11-063211)]]

### 2026-07-12
- Numbers refresh: 4 metrics updated, 3 material. Forward P/E 38-41x→75x (multiple nearly doubled — confirms Mental Models' "multiple consumed the bull case" read). Revenue Growth left unedited (unchanged after rounding). Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-numbers 20260712-174116)]]

### 2026-07-12 (/numbers)
- Numbers refresh (2nd same-day pass): 0 metrics changed — all 5 mapped rows (Market Cap, Revenue Growth, Gross Margin, FCF Yield, Forward P/E) render identical to prior refresh after rounding; data confirmed stable intraday. Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-numbers 20260712-184120)]]

### 2026-07-12 (/deepen --sync-metrics)
- Metrics synced: market cap / fwd P/E $453B/38-41x → $910B/75x across Summary, Risks #6, Key Metrics Notes — stock has re-rated into its own 2028 bull-case zone two years early. Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-deepen-metrics-sync 2026-07-12-203456)]]

### 2026-07-24 (/sync)
- [[Research/2026-07-24 - TSM Q2 2026 Results - earnings]]: AI demand "multi-year" (2029-30), N2 sold out (Venice is N2), CoWoS/SoIC still allocation-constrained; A14 pre-prod 2027/HVM 2028 keeps the MI400/COUPE runway intact (A16 unmentioned on the call) — conviction unchanged (medium); MI400 volume hinges on packaging allocation as much as demand.

### 2026-08-12
- [[Research/2026-07-25 - AMD Advancing AI CUDA Moat Helios - deep-dive]] / BEP Helios lead-decay: software/composability still the displacement gate; warrants ≠ CUDA parity — conviction unchanged (medium), GPU-share upside **weakened** until Helios volume+ROCm evidence.
- [[Research/2026-07-27 - AMD NVDA BEP Helios 15pct Spec Lead Decay - deep-dive]]: Helios lead-decay clock sharpens the window for MI software catch-up — still gated; conviction unchanged.
- [[Research/2026-08-05 - NVDA BEP Inference Specialists vs System Moat - deep-dive]]: Inference-specialist vs system-moat panel — AMD still needs software to convert silicon parity; conviction unchanged.

### 2026-08-13
- [[Research/2026-08-13 - AMD TSM AVGO - Instinct MI455X CDNA5 TSMC N2 - news]]: MI455X CDNA 5 on TSMC N2, 12×HBM4, 23.3 TB/s, Helios rack — hardware parity-attempt vs Rubin; CUDA gap unchanged — conviction unchanged (medium).
### 2026-08-14
- [[Research/2026-07-22 - META Infrastructure Culture Reset - deep-dive]]: Meta tribal SKUs + custom MI450X can nuke AMD volume — anchor-binary sharper — conviction unchanged (medium).
- [[Research/2026-07-23 - Vera Rubin NVL72 vs GB200 Inference TCO - deep-dive]]: Rubin TCO still CUDA-gated; Helios not in the operator-ownership math — conviction unchanged (medium).
- [[Research/2026-08-03 - Kimi K3 Architecture Inference Performance - deep-dive]]: Day-0 vLLM recipes are adjacency, not ROCm training parity — conviction unchanged (medium).
- [[Research/2026-08-06 - AIP Arteris Chiplet NoC Interconnect Thesis - deep-dive]]: chiplet NoC ≠ Helios composability — conviction unchanged (medium).
- [[Research/2026-08-10 - NVDA TileRT Ultra-High Interactivity InferenceX - deep-dive]]: interactivity software raises the CUDA bar Helios must clear — conviction unchanged (medium).
- [[Research/2026-08-11 - NVDA Superposition Open Weights Execution Share - deep-dive]]: HIP/ROCm economic substitutability is the kill test, not model-count — conviction unchanged (medium).
- [[Research/2026-08-09 - CBRS WOLF HBF AAOI TSEM IA Weekly Mashup - deep-dive]]: HBF/CPO blotter — no MI455X training print — conviction unchanged (medium).
- [[Research/2026-08-13 - NVDA TSM AVGO MRVL - Amazon 2026 Capex 220B - news]]: Amazon $220B capex + Trainium lock — second-source TAM, not a 3rd ≥2GW AMD commit — conviction unchanged (medium).

### 2026-08-16
- Metrics synced: 16 figures across 4 sections. $910B/75x/~13x EV/S → $839B/68x/~20x. Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-metrics-pass 2026-08-16-000858)]]
- EV/S fill: FMP ratios-ttm evToSales null; used FMP key-metrics-ttm 20.3x (Yahoo 18.88 / stockanalysis 20.12). quote.name Advanced Micro Devices, Inc.

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis inert (Gate 2 fail: Helios/MI400 already in the 68x); org conversion Weak if scored. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-08-27
- [[Research/2026-08-24 - NVDA AMD - SemiAnalysis AgentX InferenceXv3 CUDA Moat - deep-dive]]: ROCm/ATOM velocity is real (4.8× / 8.1× in weeks) but customer-relevant AgentX ranking uses vLLM/SGLang where NVIDIA leads (Qwen3.5 >20×; GLM 5.3 5×; DCP/PCP unsupported) — ⚡ Trigger touch: → CLOSE if "ROCm is publicly de-prioritized… in favor of CUDA-only" — evidence-touched, not fired (no top-3 hyperscaler public de-prioritization) — conviction unchanged (medium).

### 2026-09-30
- [[Research/2026-09-28 - META NVDA MU AMD - TrendForce Weekly Radar 003 Server CPU Muse - news]]: TrendForce 003 — Server CPU lead times 25–30W + Muse persistent-VM CPU bet; AMD crossed $1T amid CPU rally colour — not MLPerf/Meta Llama 5/ROCm/3rd-hyperscaler ≥2GW HIGH trigger — conviction unchanged (medium).

### 2026-10-02
- [[Research/2026-09-29 - NVDA AMD CBRS - Semi Doped Daily Update September 29 - news]]: Semi Doped 29 Sep — $8.2B all-stock World Labs (Li Fei-Fei → chief scientist) + Schneider Helios power/cooling — stack/talent option, not near-term GPU-share print — conviction unchanged.

### 2026-10-08
- [[Research/2026-10-08 - 000660 NVDA DRAM 2383 3110 - Foxconn NT1tn Month Nanya 612pct CCL Price Hikes - news]]: colour, not an MLPerf or allocation print — HIGH/LOW/CLOSE untouched; the TSMC 15 Oct call is the first read on MI450/MI455 capacity and input-price pass-through — conviction unchanged (medium).

### 2026-10-13
- [[Research/2026-10-12 - NVDA - BEP Vera CPU Agentic Execution Economics - deep-dive]]: BEP Part 1 names AMD Venice/Helios ≥ Vera Rubin agentic throughput/MW by Mar 31 2027 as Vera falsifier — peer competitive watch, not ship print — conviction unchanged (medium).
- [[Research/2026-10-12 - 000660 DRAM NVDA SPCX - TrendForce Weekly Radar 005 - news]]: TrendForce — Lisa Su confirms MI455 HBM4 shipments underway + 3–5y supply-chain partnerships — attach colour — conviction unchanged (medium).
- [[Research/2026-10-13 - NVDA - Vera Rubin OCP MGX 1.2 and Vera CPU Racks Shipping - news]]: NVDA opens Vera Rubin MGX 1.2 to OCP + Vera CPU racks shipping — competitive standard-setting pressure vs Helios/Venice rack narrative; no AMD product delta — conviction unchanged (medium).

### 2026-10-15
- Cross-thesis signal via [[Research/2026-10-13 - 000660 NVDA DRAM - Damnang What Is Happening in HBM4 - deep-dive]]: Insight #5 (HBM capacity-per-package advantage; MI400/MI450 432GB) contradicted at the margin by 000660/HBM4 evidence: AMD reportedly dropped SK 12-Hi HBM4 for 8-Hi only and requested Samsung 8-Hi (Damnang est. AMD split Samsung 55% / SK 40%, SK = 8-Hi) [1×: Damnang field]; 8-Hi caps per-stack capacity (~⅔ of 12-Hi) unless Samsung 12-Hi fills the SKU. Review §Risks/§Bear Case.

### 2026-10-19
- [[Research/2026-10-18 - NVDA 000660 AMD INTC ARM - Nvidia Vera Team Monolithic CPU Agentic Reversal - news]]: Nvidia's standalone Vera "agentic CPU" racks contradict Bull Case #3 (Venice Dense takes the agentic action-workload category) on a single-thread / fabric-latency argument against chiplet density → Risk 5a added; vendor benchmarks only; HIGH/LOW/CLOSE untouched — conviction unchanged (medium).

### 2026-10-20
- [[Research/2026-10-19 - 000660 NVDA DRAM - UBS Google TPU HBM Up 229pct in 2027 as Nvidia Share Falls to 41pct - news]]: UBS puts AMD at 12% of 2027 accelerator HBM bits from 7% (model unchanged since Aug) — volume support, no revenue-share figure — conviction unchanged (medium).
- [[Research/2026-10-19 - NVDA NBIS MRVL - AWS TorchNeuron Native PyTorch Backend Takes Aim at CUDA Default - news]]: weak match — PyTorch already targets AMD GPUs by configuration; AWS's upstream de-CUDA patches help ROCm if merged — conviction unchanged (medium).

### 2026-10-21
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]]: weak match — GPU Balanced with MI450/Helios ramping gradually from 4Q26; CPU Tight (25–30W), vendors cannot fully meet orders — conviction unchanged (medium).

### 2026-10-25 (/sync)
- [[Research/2026-10-25 - NVDA 000660 MU ISRG DE - Damnang Physical AI Explained Eight Layers - deep-dive]]: neutral, named-only — MLPerf/GW/CoWoS triggers untouched — conviction unchanged.

### 2026-10-28
- [[Research/2026-10-27 - NVDA 000660 NBIS META AMD - Meta 35B Equity Raise Up to 95B Nvidia 3B AMD 1B Cornerstone Checks - news]]: 'Initial Helios racks installed and being tested' at Meta + custom Instinct planned + $1B equity check → first public operating milestone on the 6 GW deal (OQ #3); HIGH leg (production on ROCm) not met — flag only, conviction unchanged (medium).

### 2026-10-29
- [[Research/2026-10-27 - AVGO SPCX TSM AMAT BESI - Semi Doped Daily Update October 27 - news]]: CoWoS up to +20% makes the LOW leg (2027 CoWoS allocation <12%) costlier to defend — context-touched, not fired — conviction unchanged (medium).
- [[Research/2026-10-27 - AMD NVDA 000660 MU META - Damnang Can AMD Beat NVIDIA Part 2 Rubin HBM4 Downgrade - deep-dive]]: Rubin pin cut flips bandwidth lead to MI455X (+21%); Meta production DLRM training on MI350X at 101.2% of a 750W-capped B200 → HIGH leg 2 adjacent not met (not Llama 5), HIGH leg 1 not met (23% is a model), HIGH leg 3 lapsed, LOW gap leg defused directionally; HBM4 allocation now binding → OQ #4/#5 updated; 3 Nov GM vs 56% guide is the falsifier — conviction unchanged (medium).
- [[Research/2026-10-28 - NVDA ORCL INTC - Nvidia and Oracle Bring Vera CPU Instances Online Multi-Gigawatt OCI Superclusters Rubin HGX NVL8 Dual Xeon 6 Hosts Acceleron - news]]: weak match — Venice density lead restated, not challenged; Vera enters a hyperscaler CPU menu; no server-share trigger touch — conviction unchanged.

### 2026-10-31
- [[Research/2026-10-28 - AVGO 000660 ORCL CBRS ASMI - Semi Doped Daily Update October 28 - news]]: $1B Meta commitment + 160M warrants restates the 27 Oct raise note; HIGH leg (Llama 5 production-trained on ROCm) not touched — conviction unchanged (medium).
- [[Research/2026-10-28 - CBRS NVDA AMD MRVL - Irrational Culper Research vs Cerebras Neutral Engineering View - news]]: cited as a high-SRAM CPU threat to Cerebras and for SeaMicro history — low-signal — conviction unchanged (medium).

### 2026-11-02
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]]: Intel's persistent server CPU supply shortfall is an EPYC share opening; CLOSE leg (EPYC <35%) moves further away; no MI-series trigger tested — conviction unchanged (medium).
- [[Research/2026-11-01 - NBIS SPCX NVDA META - How Big Tech Finances AI Data Centres Off Balance Sheet Alphabet 91.9B Backstops Meta 41.5B RVGs - news]]: AMD gives credit support behind Fermi America's 222 MW Project Matador lease, amount undisclosed — a contingent-liability question, not a datapoint; no trigger — conviction unchanged (medium).

### 2026-11-04
- [[Research/2026-11-02 - 000660 DRAM NVDA SNDK 285A - TrendForce Weekly Radar 008 DRAM Tightness Splits by Capacity - news]]: preview only — 3Q26 guide ~$13B (+41% YoY) with flat GM guide flagged as Instinct mix pressure; Su's server-CPU TAM ~50% CAGR to >$200B by 2030; results (3 Nov) not in this source — conviction unchanged (medium).

### 2026-11-05
- [[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]]: weak match — IA's motive list includes Marvell lasers second-sourcing AMD's optical engine behind Ayar Labs; inference, not disclosure — conviction unchanged (medium).

### 2026-11-09
- [[Research/2026-11-08 - 000660 NVDA MRVL TSM AVGO - HBM Fight Moved to a 2.7pct Part TSMC Base Die Samsung Google Decision - deep-dive]]: Cross-thesis signal: NVHBM's claimed +30% bandwidth / −15% power plus cost widens Nvidia's lead and AMD remains a weak HBM buyer against strong supplier power — challenges AMD's memory-bandwidth parity path; review §Risks/§Bear Case — conviction unchanged (medium).

### 2026-11-11
- [[Research/2026-11-10 - NVDA AMD TSM ONTO AVGO - Semi Doped Daily Update November 10 - news]]: EPYC as host CPU in Google TPU 8tx and at >10 hyperscalers/labs across GPU + custom-ASIC systems [1×: AMD] supports Insight #1 dual-track procurement; CLOSE leg (EPYC <35%) moves further away; HIGH leg (3rd hyperscaler ≥2GW) not fired (host socket ≠ GW accelerator commitment); +13% day sharpens the expectations-inversion warning — conviction unchanged (medium).
- [[Research/2026-11-11 - NVDA AMD VRT VICR HPS.A - Viks AI Data Center Constraints Make Efficiency More Valuable 800VDC - deep-dive]]: MI500 optical scale-up matches 2027 roadmap row; Taalas HC1 "bought by AMD" claim is [1×: Vik's Newsletter — unverified], logged as Outstanding Question #9 only, not stated as fact — conviction unchanged (medium).
- [[Research/2026-11-11 - NBIS SPCX NVDA 000660 - Anthropic Sets IPO Price Range 70 to 78 Implied Valuation 1p404 Trillion - news]]: AMD is one of seven Class N suppliers buying Anthropic equity at the IPO price — vendor-financing colour, amount undisclosed — conviction unchanged (medium).
- [[Research/2026-11-11 - 000660 SNDK 285A AMD DRAM - AMD MEXT Memory Solution Flash Replaces DRAM Same Performance - news]]: MEXT is an EPYC-locked TCO lever (Phase 1 EPYC + NVMe only) — mild support to Insight #2 platform-stack framing; CLOSE leg (EPYC share) touched only indirectly — conviction unchanged (medium).

### 2026-11-12
- [[Research/2026-11-11 - NVDA CRWV TSM AMD NBIS - Semi Doped Daily Update November 11 - news]]: Supports Insight #2 and the CPU-as-AI-product re-rate; CLOSE leg (EPYC share <35%) pushed further away; 3.7× Vera is an AMD estimate, not evidence vs NVDA; MI450-vs-Rubin GPU leg still unaddressed — conviction unchanged (medium).

### 2026-11-13
- [[Research/2026-11-12 - NVDA 000660 AMD AVGO NBIS CRWV - SemiAnalysis Nvidia and the World Without Jensen - deep-dive]]: 'Capacity easier for others to acquire' without Huang: LOW leg 'CoWoS 2027 allocation <12%' touched in the opposite direction, no figure, so not tested; AMD China-based software engineers are exposed if RASA-type rules tighten — supportive, conviction unchanged (medium).
- [[Research/2026-11-12 - NVDA AMD ARM INTC - Semi Doped Jensen Huang Resigns - video-transcript]]: Hosts read Huang's exit as AMD's moment to accelerate ('foot on the gas'); no MLPerf, ≥2 GW or EPYC-share datapoint, so no trigger leg moves — colour only, conviction unchanged (medium).
- [[Research/2026-11-12 - NVDA AMD TSM AVGO CRWV 2454 - SEMIVISION After Jensen Huang NVIDIA Leadership Crisis Supply Chain - deep-dive]]: AMD named 'most direct alternative' (Instinct, Helios, ROCm); 'platform stability' added as a hyperscaler diversification reason supports Insights #1/#2 in direction; no HIGH/LOW/CLOSE leg touched — supportive, conviction unchanged (medium).

### 2026-11-14
- [[Research/2026-11-13 - NVDA 000660 AVGO AMD CRWV - P Equity Nvidias Future My Question Marks - deep-dive]]: Opinion support for the share path if Nvidia backstops shrink (capital-constrained buyers choose cheaper silicon); AMD DC +97% YoY Q3'26 is [1×: P Equity], not propagated as verified; no MLPerf / ≥2GW / EPYC-share datapoint, so no HIGH/LOW/CLOSE leg moves — supportive, conviction unchanged (medium).
- [[Research/2026-11-12 - AMD NVDA 000660 - AMD Advances the Instinct MI400 Series for AI and Scientific Computing - news]]: AMD-run Offline MI455X +30% vs Rubin v6.1 moves OQ#2 toward 'competitive' but is unaudited; LOW leg 1 (gap >25% on *published* MLPerf) directionally defused, not resolved; HIGH leg 1 (Training) untouched; MI450X 288GB SKU challenges Insight #5's HBM-per-GPU framing — mixed, conviction unchanged (medium), flag only.

### 2026-11-17
- [[Research/2026-11-16 - NVDA AVGO MRVL AMD 2454 000660 - Damnang The ASIC Era Is Coming NVIDIA and Its Rivals After Jensen - deep-dive]]: Adds AECG custom-ASIC and EPYC-in-ASIC legs beside Instinct; AMD ranked third on secured supply — strengthened (optionality; channel colour, no trigger moves).
- [[Research/2026-11-16 - NVDA MRVL NBIS AMD - Claude Mythos Onboards AMD MI355X in Three Days Almost 100pct Kernels Autonomous - news]]: Customer-side evidence that the CUDA rewrite-cost barrier is collapsing; Bull Case bullet — strengthened, conviction unchanged (medium).

### 2026-11-18
- [[Research/2026-11-17 - NVDA AMD 000660 TSM CRWV MRVL - Semi Doped Daily Update November 17 - news]]: TensorWave 457 MW OpenAI capacity on MI455X is evidence against the LOW leg (commitment cut >30%); AMD Ventures circularity noted; Bull Case bullet — strengthened, conviction unchanged.
- [[Research/2026-11-17 - AMD ARM 2454 NVDA INTC - Semi Doped Google Built Two New TPUs 8i Max 8TX - video-transcript]]: EPYC/SEV host socket in TPU 8TX confirms the EPYC-in-ASIC leg with mechanism but not durability; Bull Case bullet — strengthened (optional leg), conviction unchanged.

### 2026-11-19
- [[Research/2026-11-18 - NVDA 000660 DRAM SNDK 285A LRCX MRVL - Semi Doped Daily Update November 18 - news]]: Taalas deal closed; Cerebras uses AMD for prefill in disaggregated inference — low signal, conviction unchanged (medium).
- [[Research/2026-11-19 - NVDA 000660 NBIS LRCX AMAT KLAC 6857 - SemiAnalysis Slashes AI Compute Capex Forecast 2030 Down to 923B - news]]: AMD cut less than Nvidia in the SemiAnalysis revision; Q4 2026 MI400/MI450 pull-in — Related Research — strengthened (relative), conviction unchanged (medium).
- [[Research/2026-11-19 - NVDA AVGO AMD MU TSM - Anthropic Sets 70-78 IPO Range Targets 1.02T Valuation - news]]: AMD $2.5B into Anthropic's IPO placement; vendor equity in a multi-vendor customer — Related Research only — unchanged.

### 2026-11-20
- [[Research/2026-11-19 - MU 000660 DRAM NVDA INTC SPCX AMAT - Semi Doped Daily Update November 19 - news]]: OpenAI's models rewrote SystemVerilog for AMD's flagship GPU IP for up to 14% PPA (no block breakdown), some changes already in a design sent to manufacturing, single-digit gains verified on next flagship CPU blocks — design-velocity support; no trigger leg (MLPerf, ≥2 GW, EPYC share) touched — strengthened (mild), conviction unchanged (medium).

### 2026-11-21
- [[Research/2026-11-20 - 285A 000660 SPCX NVDA AMD TSM - Semi Doped Daily Update November 20 - news]]: Hunterbrook IEIT firmware allegation (unproven, denied; −7.7%) and Mast licence data make China compliance an AMD risk — Risks bullet; contradicts 'no China exposure' Sovereign AI row (surfaced); unconfirmed Zen 6 desktop slip to N2X is client-only — weakened (mild); conviction unchanged (medium).
- [[Research/2026-11-20 - MRVL NVDA LITE COHR AVGO - PhotonCap Wiring of the Inference War 72 on Copper 1000 on Light - deep-dive]]: AMD EPYC Gen 5 is the TPU 8tx host while AMD competes with its own racks; already logged 18 Nov — Related Research only — unchanged.

### 2026-11-22
- [[Research/2026-11-22 - NVDA AMD - The US Approved 879000 Nvidia and AMD Chips for China in 6 Months - news]]: AMD shares the licence-record exposure (MI-series, 'low' diversion ratings) but China revenue is small — Related Research only — unchanged (medium).

### 2026-11-23
- [[Research/2026-11-23 - TSM AMAT LRCX KLAC MU NVDA - Viks Where Are We in AI Now Tasks Not Tokens - deep-dive]]: Hunterbrook short named as a cause of the drawdown; no new facts beyond the 20 Nov Semi Doped note; China-compliance Risk unchanged — Related Research only — unchanged; conviction unchanged (medium).

### 2026-11-24
- [[Research/2026-11-23 - AVGO NVDA LITE COHR MRVL - Damnang CPO Update Company-by-Company Map to 2030 - deep-dive]]: single-contact report of in-house optics from MI500 (2027); no trigger bears on optics — Related Research only — unchanged (medium).

### 2026-11-25
- [[Research/2026-11-24 - NVDA TSM 000660 AVGO 2454 AMD - Semi Doped Daily Update November 24 - news]]: Venice volume capped by 2.5D/EFB packaging (unconfirmed); CoWoS LOW leg not touched — Risks — weakened (mild, unconfirmed); conviction unchanged (medium).
- [[Research/2026-11-25 - ALAB NVDA AMD AVGO - Semi Doped Cornelis Active Compute Fabric KV Cache MoE - video-transcript]]: third-party fabric option for the open AMD rack (Insight #2), mildly cuts Pensando NIC attach — Related Research only — strengthened (mild); conviction unchanged (medium).

### 2026-11-27
- [[Research/2026-11-26 - NVDA 285A 000660 MU AVGO CRWV - Semi Doped Daily Update November 26 - news]]: MI355X trailed Trainium3 on SemiAnalysis AgentX perf/$ (preview, modeled costs); Nvidia CoWoS-share chatter gives no AMD allocation figure — Related Research only — weakened (mild, compute-per-dollar surface); MLPerf-based HIGH/LOW legs and CoWoS <12% leg not touched; conviction unchanged (medium).

### 2026-11-29
- [[Research/2026-11-29 - NVDA TSM MRVL AVGO - DIGITIMES 2027 CoWoS Demand 2p165M Wafers TSMC 85p8pct of AI Accelerator Packaging Broadcom MediaTek 393k - news]]: Venice spans four package types (deliberate multi-sourcing); server CPUs pushed to ASE/Amkor as CoWoS demand exceeds capacity — neutral; conviction unchanged (medium).
- [[Research/2026-11-29 - NVDA - Vera Rubin Sweeps MLPerf Training v6.1 Up to 2x GB300 per GPU 97pct Scaling - news]]: Nvidia sole full-suite MLPerf Training v6.1 submitter (80% of closed entries); no AMD times published — absence from a benchmark is not evidence of inferiority — no change; conviction unchanged (medium).

### 2026-12-02
- Numbers refresh: 5 metrics updated (5 FMP), 1 material. EV/Revenue ~23.8x→~16.8x (-29.5%); Market Cap ~$678B→~$761B (+12.2%), Fwd P/E 51.1x→57.4x. Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-numbers 20261202-214057)]]

### 2026-12-03
- Metrics synced: 3 clusters updated across 6 locations in 4 sections (all via refreshed Key Metrics table). Largest: Forward P/E reconciled across 3 locations. Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-deepen-metrics-sync 2026-12-02-215119)]]

### 2026-12-08
- [[Research/2026-11-30 - AEHR MRVL 000660 SNDK DRAM MU AAOI - Irrational Analysis TomorrowX Irrational Recap SMTC Earnings Updated Market Thoughts - deep-dive]]: Author short AMD as a funding short on OpenAI exposure and ASIC proliferation — opinion — conviction unchanged (medium).
- [[Research/2026-12-01 - GFS MRVL TSM TSEM SOI AMD - Damnang GlobalFoundries Pay Attention Again - deep-dive]]: Enosemi, Ayar Labs stake and MI500 optics point to GF as likeliest CPO foundry — 'not officially confirmed', field stories; unverified optionality — conviction unchanged (medium).
- [[Research/2026-12-02 - NVDA MRVL MU 000660 AMD 285A - Semi Doped Daily Update December 2 - news]]: Supply-limited into 2027 with memory named as the binding constraint — supports server-CPU shortage read — conviction unchanged (medium).
- [[Research/2026-12-03 - MRVL NET NVDA LSCC LAES - Damnang How Post-Quantum Cryptography Changes Semiconductors - deep-dive]]: Caliptra co-designer; PQC is a spec item for 2027+ server platforms — neutral to mildly positive — conviction unchanged (medium).
- [[Research/2026-12-03 - NVDA 000660 ALAB CBRS AMD - SemiAnalysis The Everything Store Now Sells Annapurna Silicon - deep-dive]]: Lowest BOM per core does not protect against a hyperscaler selling at ~30% vs ~65% margin (Meta Graviton deal); Zen 6 Venice expected to retake EDA lead — challenge confined to cloud-native cost-per-core — conviction unchanged (medium).
- [[Research/2026-12-08 - NBIS 000660 MRVL - TrendForce Cuts 2027 AI Server Growth Forecast to 30pct on Export Controls - news]]: GPU growth ~30% vs ASIC +85% in 2027 and possible next-gen ramp delays — mild headwind to merchant GPU share — conviction unchanged (medium).

### 2026-12-09
- Underwriting review: commercial Helios route established, not the named scale or performance evidence required by HIGH — conviction unchanged.
- [[Research/2026-12-08 - 000660 NVDA CRWV MU TSM LRCX - Semi Doped Daily Update December 8 - news]]: Robotec.ai is a small robotics-software tuck-in — low signal, no trigger touched — conviction unchanged.
- [[Research/2026-12-08 - NVDA AMD VRT 000660 NBIS SPCX - Semi Doped Why Akash Systems Uses Diamonds to Cool GPUs - video-transcript]]: AMD cited only as a retrofit platform; MLPerf, take-or-pay and CoWoS allocation triggers untouched — conviction unchanged.

### 2026-12-31
- Numbers refresh: 3 metrics updated (3 FMP), 1 material. Forward P/E 59.0x→27.5x (-53.5%). Snapshot: [[_Archive/Snapshots/AMD - Advanced Micro Devices (pre-numbers 20261231-013433)]]
- [[Research/2026-12-31 - NBIS - AWS Raises Nvidia B200 Rental Rates by 10 Percent - news]]: §Bull Case: dearer Nvidia reservations coincide with greater buyer attention to AMD. — conviction unchanged: no evidence of customer deployments (medium).
