---
date: 2026-11-29
tags: [research, memory, hbm, ai-compute, custom-asic, '000660', MRVL]
sector: DRAM & HBM Memory
ticker: '000660'
source: 'https://pbxscience.com/google-reportedly-pursuing-custom-hbm5-for-its-10th-generation-tpu-with-up-to-512gb-per-chip'
source_type: news
propagated_to: ['000660', 'MRVL', 'MU', '2454', 'TSM', 'INTC']
---

<!-- vault_filename: 2026-11-29 - 000660 MRVL - Google TPU v10t Custom HBM5 512GB MediaTek Base Die TSMC A14 Intel EMIB-T 2028 - news.md -->

# Google Reportedly Pursuing Custom HBM5 for Its 10th-Generation TPU, With Up to 512GB Per Chip

## Thesis Delta

The Korean press frames this as bad news for memory makers: consensus there assumes that once hyperscalers design their own HBM base die, SK Hynix loses design control and with it pricing power. The sources point somewhere else. SK Hynix already outsourced its base-die logic to TSMC starting with HBM4, so a MediaTek-designed base die changes who draws the logic layer, not who makes the stacked DRAM. The reports name no stacked-DRAM supplier, and the number that matters most for [[Theses/000660 - SK Hynix]] is content: KGI expects 512GB of HBM5 on the training TPU v10t, about 2.7× the 192GB on Ironwood. On this reading, custom base dies make memory makers more interchangeable at the DRAM layer, which is the real risk. That is a supplier-qualification question for 2028, not a design-power loss. For [[Theses/MRVL - Marvell Technology]] the read is more negative: MediaTek, not Marvell, is named as the candidate for both the SerDes and the base die on Google's two next training generations, alongside EMIB-T packaging experience.

## Summary

The primary source is a PBX Science English write-up (27 Nov 2026) of a Friday Economy Tribune (이코노미트리뷴) exclusive by 김용현, which cites unnamed industry sources. It reports that Google is developing a custom version of HBM5 for its 10th-generation TPU. MediaTek is described as the leading candidate to design two parts: the HBM5 base die (the logic chip at the bottom of the stack that moves data between the stacked DRAM and the accelerator) and the SerDes (high-speed serial interface). The reason given is that MediaTek reportedly has hands-on experience with both HBM5 base dies and Intel's EMIB-T advanced packaging, the two capabilities central to the project. On packaging, the article notes that TSMC CoWoS dominates AI accelerators today. Google reportedly plans to adopt Intel EMIB-T starting with its 9th-generation TPU, also co-developed with MediaTek, to secure packaging capacity and allow larger packages. Roadmap reports have the 10th-generation chip on EMIB-T and TSMC A14. Timing is inconsistent: one report says a Q4 2028 launch, another says mass production in 2029. Securities analysts expect up to 512GB of HBM5 per chip, roughly 2.7× Ironwood's 192GB, which would support larger models and longer context on a single accelerator. The article frames this as part of a broader shift in HBM design control from Samsung and SK Hynix toward large technology companies. It notes that Nvidia's NVHBM, unveiled in August 2026, reportedly uses a fully in-house base die, while Google is weighing an external design partner. It ends with a caveat: Google, MediaTek, Intel and the memory makers have not confirmed any specification, partner or schedule.

The second source, TokenPost Korea (김하린, 27 Nov 2026), traces the numbers to their origin. The 512GB figure comes from a KGI Securities semiconductor report dated 10 November. That report lists Google and MediaTek as design partners for the *training* TPU v10t, puts it on TSMC A14 with Intel EMIB-T, and gives a Q4 2028 launch. The same KGI roadmap shows TPU v9t on TSMC N2 with HBM4E and EMIB-T. TokenPost adds three points of context that the English relay leaves out. (1) MediaTek being a base-die candidate "does not mean it will also supply the stacked DRAM," and no stacked-DRAM supplier is named. (2) The incumbents already take different base-die routes: Samsung uses its own 4nm foundry logic for HBM4, while SK Hynix uses TSMC's advanced logic process from HBM4 onward. (3) For the current TPU 8t, KGI says Google designs the compute die itself *and buys HBM directly*, while MediaTek handles the I/O die and packaging integration. TokenPost notes this describes the 8th generation and does not settle MediaTek's v10t role.

The Economy Tribune original (Korean, read as a cross-check and not counted in source_words) adds one detail. MediaTek management is reportedly working with the customer's in-house development team on the 10th-generation TPU and is confident of winning the project. It also says Samsung applied the same 4nm base-die process to its HBM4E samples. Kuai Keji's (快科技) Chinese relay on 28 Nov repeats the same facts with nothing new.

## Evidence

| Item | Value | Tag |
|---|---|---|
| Google 10th-gen TPU (v10t, training) HBM | Up to 512GB HBM5 per chip | [1×: KGI Securities 10 Nov report, via TokenPost; relayed by PBX Science] |
| Ironwood (current) HBM | 192GB | [web: pbxscience.com] |
| HBM capacity step v10t vs Ironwood | ~2.7× | [web: pbxscience.com] |
| v10t process / packaging | TSMC A14 + Intel EMIB-T | [1×: KGI via TokenPost] |
| v10t timing | Q4 2028 launch (KGI); another report says 2029 mass production | [2 sources, conflicting] |
| v9t configuration | TSMC N2 + HBM4E + EMIB-T | [1×: KGI via TokenPost] |
| EMIB-T adoption start | 9th-gen TPU (with MediaTek) | [2 sources, one origin: Economy Tribune] |
| MediaTek v10t role | Candidate for SerDes + HBM5 base die | [2 sources, one origin: Economy Tribune industry sources] |
| TPU 8t division of labour | Google: compute die + direct HBM purchase; MediaTek: I/O die + packaging integration | [1×: KGI via TokenPost] |
| Stacked-DRAM supplier for v10t | Not named | [web: tokenpost.kr] |
| Samsung HBM4 base die | In-house 4nm foundry logic (also HBM4E samples) | [web: tokenpost.kr; economytribune.co.kr] |
| SK Hynix HBM4 base die | TSMC advanced logic process from HBM4 | [web: tokenpost.kr] |
| Nvidia NVHBM | Unveiled August 2026; in-house custom base die | [2 sources, one origin: Economy Tribune] |
| Official confirmation | None (Google, MediaTek, Intel, memory makers) | [web: pbxscience.com] |
| Stack count at 512GB | ~8 stacks if HBM5 reaches 64GB per stack | [est.] |

## Contradiction Check

- **[[Theses/000660 - SK Hynix]], HBM content-per-accelerator leg:** **supports.** A 2.7× capacity step on Google's own training silicon, on top of Nvidia's roadmap, extends the bits-per-accelerator curve into 2028 beyond the merchant-GPU path. It also extends the custom-ASIC demand base that [[Research/2026-10-29 - NVDA NBIS SPCX MRVL AVGO - Alphabet Q3 2026 Earnings Call Profit Miss Cloud 103pct 561B Backlog TPU System Sales 2027 Capex - earnings]] showed growing (TPU system sales from 2027). This is single-origin broker modelling two years out, so treat it as directional, not as a bit forecast.
- **000660, moat / pricing-power assumption (custom HBM as a lock-in):** **challenges, partly.** The common bull framing treats custom HBM (customer-specific base dies) as something that *raises* switching costs for SK Hynix (check against the thesis's moat section at /sync). If a third party (MediaTek) designs the base die to Google's spec and Google buys HBM directly, as KGI says it already does for TPU 8t, then the customer owns the interface IP and can more easily qualify a second DRAM supplier on the same base die. That weakens the "custom equals sticky" argument for hynix and makes Samsung and Micron requalification easier. Partial offset: SK Hynix already relies on TSMC for base-die logic, so the incremental design control it loses is smaller than the Korean framing implies. Watch for which stacked-DRAM vendor(s) qualify for v9t (HBM4E) and v10t (HBM5).
- **000660, iHBM / HBM5 thermal-roadmap leg ([[Research/2026-10-21 - 000660 DRAM - SK Hynix iHBM Mass Production Supply Chain Talks 30pct Thermal Resistance HBM5 - news]]):** neutral. A 512GB part at A14 power densities favours whoever leads on thermal resistance and stack height, which is still a DRAM/bonding advantage that a third-party base die does not neutralise.
- **[[Theses/MRVL - Marvell Technology]], custom-silicon (XPU and XPU-attach) growth leg:** **challenges.** MediaTek is now named for SerDes, the base die and EMIB-T integration across Google's v9t and v10t training parts. Those are the XPU-attach and custom-HBM-interface blocks Marvell markets as differentiators. Combined with [[Research/2026-11-14 - NBIS NVDA AVGO 2454 AMAT 285A SPCX - 456X Morning Brief November 14 MediaTek Custom ASIC 2p5B Nebius Shelved Bond ARR Slip - news]], MediaTek is entrenching at Google across generations. The source says nothing about Marvell, so this is competitive context for any custom-silicon design-win-breadth trigger in the thesis, not a lost socket.
- **[[Theses/2454 - MediaTek]], [[Theses/INTC - Intel]], [[Theses/TSM - Taiwan Semiconductor]]:** MediaTek's role grows from I/O and packaging on 8t to a base-die and SerDes candidate on v10t. Intel EMIB-T gets a second-generation Google commitment (v9t to v10t), a capacity release valve from CoWoS. TSMC keeps the compute die (N2 to A14) but cedes some packaging share.
- **Mental-model triggers:** `BM-1` (two conditions forecast together): HBM capacity at 2.7× and a packaging switch away from CoWoS on the same part, so the constraint moves to EMIB-T yield and HBM5 stack availability at once. `CY-3` caution: a broker roadmap 24+ months out is the kind of extrapolated demand that should not be capitalised into 2028 bit-supply plans.
- **Low-signal honesty:** every hard number traces to one broker report (KGI, 10 Nov) and one Korean exclusive. No company confirmation, and the timing already conflicts between Q4 2028 and 2029.

## Portfolio Impact

- **000660 (held):** mild positive on long-dated HBM content per accelerator. A new watch item is customer-owned base-die IP making DRAM suppliers more interchangeable. No conviction or status change.
- **MRVL:** mild negative competitive datapoint on Google custom-silicon breadth. Watch MRVL's 2 Dec AEDT print for custom-HBM and XPU-attach win commentary.
- **MU (Micron) / Samsung:** potential beneficiaries if a hyperscaler-owned base die lowers qualification barriers.

## Source Excerpts

> "MediaTek is considered a strong candidate to handle both the SerDes (high-speed serial interface) and the HBM base die design." (PBX Science, citing Economy Tribune)

> "If the projection holds, a 512GB HBM5 configuration would be roughly 2.7 times the 192GB of HBM carried by Google's current Ironwood TPU." (PBX Science)

> "미디어텍이 베이스다이 설계 후보로 거론됐다는 사실은 적층 D램 공급까지 맡는다는 뜻은 아니다. 보도에서는 적층 D램 공급 업체를 특정하지 않았다." ("MediaTek being named as a base-die design candidate does not mean it will also supply the stacked DRAM. The report did not name a stacked-DRAM supplier.") (TokenPost)

> "케이기증권은 같은 보고서에서 TPU 8t의 연산 칩은 구글이 직접 설계하고 HBM도 직접 구매하며, 미디어텍은 입출력 칩과 패키징 통합 등을 맡는다고 분석했다." ("In the same report, KGI said Google designs the TPU 8t compute die itself and buys the HBM directly, while MediaTek handles the I/O die and packaging integration.") (TokenPost)

Second source (included in source_words): https://www.tokenpost.kr/news/ai/445418. Original cross-check (Korean, not counted): https://www.economytribune.co.kr/news/articleView.html?idxno=3904543. Also reported by: https://www.163.com/dy/article/LCQGBPCQ0511CPVM.html (Kuai Keji relay). Briefly noted in [[Research/2026-11-27 - 000660 NVDA 2454 TSM MU NBIS - Semi Doped Daily Update November 27 - news]].
