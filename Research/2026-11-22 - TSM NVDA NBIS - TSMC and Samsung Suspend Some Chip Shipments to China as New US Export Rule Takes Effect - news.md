---
date: 2026-11-22
tags: [research, foundry, export-controls, china, remote-access, bis, TSM, NVDA, NBIS]
sector: Semiconductor Foundries
ticker: TSM
source: 'https://casrai.org/news/tsmc-samsung-suspend-china-chip-shipments-bis-rule-2026'
source_type: news
propagated_to: [TSM, NVDA, NBIS]
---

<!-- vault_filename: 2026-11-22 - TSM NVDA NBIS - TSMC and Samsung Suspend Some Chip Shipments to China as New US Export Rule Takes Effect - news.md -->

# TSMC and Samsung Suspend Some Chip Shipments to China as New US Export Rule Takes Effect

## Thesis Delta

Consensus reads the 19 November BIS rule as a China-AI story, so the debate is about Chinese accelerator designers losing TSMC's 7nm and below. The source implies something broader. That part is already in the vault (2026-11-20 notes). What the rule text adds is that the control has moved from the chip to the *customer relationship*. Three changes do this. (1) Any data centre, anywhere, needs a licence if it gives more than 12,000,000 aggregate TPP of compute to firms headquartered in China (Country Group D:5) or Macau. (2) Indonesia, Malaysia, Singapore, Thailand and Brazil now need licences for advanced semiconductors, unless the buyer is US-headquartered and the exporter files monthly reports. (3) Designers based in or owned from D:1/D:4/D:5 can no longer clear the foundry presumption through the fabricator's own attestation or an OSAT's attestation. For [[Theses/TSM - Taiwan Semiconductor]], the direct revenue hit is small, but compliance now carries a cost the market has not priced: KYC on parents, shareholders, packagers and shipping routes, plus licence delays even for consumer phone chips. For [[Theses/NVDA - Nvidia]], the five-country licence requirement lands exactly on the Singapore/Malaysia billing geography that the SEC-probe question already flags. The US-HQ carve-out pushes Southeast Asian GPU demand toward American hyperscalers and neoclouds, and away from local and Chinese-linked operators. For [[Theses/NBIS - Nebius Group]] this is mildly helpful: a non-Chinese, KYC-capable neocloud gains share when eligibility becomes the binding constraint. Conviction-trigger touch (flag only): none fired. The TSM LOW legs (HPC growth <10%, GM <63%, CoWoS-alternative win, Arizona/Intel) and the NBIS legs are not addressed. No conviction or status change is implied.

## Summary

CASRAI, a research-administration outlet, reports (20 Nov 2026, editorial board, edited by Gabriel Nieves Castro) that TSMC and Samsung Electronics have suspended some chip shipments to Chinese customers while they apply for US export licences. It relays a Financial Times report of 19 November, through Seoul Economic Daily, National Technology and MLQ.ai. According to the FT, both foundries told Chinese clients "in recent days" that they would halt sales of certain processors pending licences from the Commerce Department. Seoul Economic Daily names Baidu's Kunlun AI unit and ByteDance as Samsung customers, and Xiaomi, Oppo and Vivo as TSMC smartphone-chip customers.

The trigger is the BIS interim final rule *Addressing Remote Access to Advanced Semiconductors*. BIS released it on 16 November. It was published in the Federal Register on 19 November 2026 (91 FR 74970, document 2026-23529, Docket No. 261116-0005) and took effect on publication. I checked the rule metadata and text directly against the Federal Register. The rule does four things:

1. **Data-centre end-use control.** A licence is required where there is "knowledge" that a data centre, or a set of "linked data centers", including digitally linked ones, provides more than 12,000,000 aggregate TPP to companies headquartered, or with an ultimate parent headquartered, in Macau or D:5. Data centres already serving such firms must get a licence within 90 days or face future restrictions. Compute used only for a "commercial recommender system" is excluded if the operator files the customer name, the aggregate TPP and its due diligence with BIS. Generative systems are explicitly outside that exclusion.
2. **Five new licence destinations.** Indonesia, Malaysia, Singapore, Thailand and Brazil, plus any country the Secretary later designates. US-headquartered end users are exempt if the exporter files monthly §743.10 reports, due by the first business day of the following month, for exports on or after 19 November.
3. **Foundry/OSAT presumption.** Under the existing control, a logic chip at 16/14nm or below is presumed to be a controlled data-centre AI chip unless the presumption is overcome. The rule removes two of the three routes (the fabricator's own transistor-count attestation and an approved OSAT's attestation) for designers located in, or with an ultimate parent in, D:1, D:4 or D:5 or the newly licensed destinations. It also adds a licence requirement for front-end fabricators and OSATs making applicable advanced-node ICs for non-approved, non-authorized designers anywhere.
4. **AI Diffusion Rule rescinded,** including the ECCN 4E091 model-weights control, the Data Center Validated End User framework, and License Exceptions AIA (§740.27) and LPP (§740.29).

CASRAI quotes Reuters (via MLQ.ai) as saying that TSMC halted orders at 16nm and below from affected Chinese designers unless they hold licences, and that no mainland Chinese company is on the US approved-designer list. TSMC's guidance reportedly calls for checks on customers' operating locations, parent companies, major shareholders, packaging providers and shipping routes, including orders placed through intermediaries in Taiwan, the US, Europe, Japan and Southeast Asia. The curbs reach beyond AI. A lawyer quoted by the FT says both companies must now seek licences even for consumer chips made on advanced processes. Industry sources expect Commerce to grant smartphone-chip licences, but say approval delays could disrupt production. China's Commerce Ministry has vowed countermeasures. Next dates: a savings clause covers in-transit shipments completed by **21 December 2026**, the 90-day licence window for existing data centres ends around **17 February 2027**, and comments close **19 January 2027**.

The ICO Optics write-up (20 Nov) independently restates the five countries, the 12M-TPP trigger, the 90-day window, the KYC duty and the 19 January comment close. It adds that enforcement will lean on technical logs, IP addresses and utilisation records.

## Evidence

| Item | Value | Tag |
|---|---|---|
| Rule citation | 91 FR 74970; FR doc 2026-23529; Docket 261116-0005; 30 pages | [filing: federalregister.gov] |
| Published / effective | 19 Nov 2026 / 19 Nov 2026 (released by BIS 16 Nov) | [filing: federalregister.gov]; release date [1×: CASRAI] |
| Comment deadline | 19 Jan 2027 | [filing: federalregister.gov] |
| Data-centre access threshold | >12,000,000 aggregate TPP to D:5/Macau-HQ companies (single or linked DCs) | [filing: federalregister.gov] |
| Scale of threshold | ~750 H100-class GPUs at ~16,000 TPP each | [est.: my arithmetic, per-chip TPP assumed, not in source] |
| Existing DC licence window | 90 days from 19 Nov (~17 Feb 2027) | [filing: federalregister.gov]; date [est.] |
| New licence destinations | 5: Indonesia, Malaysia, Singapore, Thailand, Brazil | [filing: federalregister.gov] |
| US-HQ exclusion | Monthly §743.10 reports, due first business day of following month | [filing: federalregister.gov] |
| Savings clause | In-transit shipments must complete by 21 Dec 2026 | [filing: federalregister.gov] |
| BIS licence-volume estimate | ~100 additional licences/yr; ~970 additional exclusion submissions/yr | [filing: federalregister.gov, PRA section] |
| Foundry presumption node | Logic at 16/14nm or below presumed 3A090 unless overcome | [filing: federalregister.gov] |
| Routes removed for D:1/D:4/D:5 designers | 2 of 3 (fab self-attestation; OSAT attestation) | [filing: federalregister.gov] |
| TSMC/Samsung shipment pause | Certain processors to Chinese clients, pending licences | [1×: FT via CASRAI/Seoul Economic Daily] |
| Named affected customers | Samsung: Baidu Kunlun, ByteDance; TSMC: Xiaomi, Oppo, Vivo (phone chips) | [1×: Seoul Economic Daily via CASRAI] |
| Approved Chinese designers | None on the US approved-designer list | [1×: Reuters via MLQ.ai/CASRAI] |
| Smartphone licences | Likely granted; delay risk to production | [1×: FT industry sources via CASRAI] |
| China response | MOFCOM vows countermeasures (unspecified) | [1×: MLQ.ai via CASRAI] |
| Enforcement tools | Technical logs, IP addresses, utilisation records | [1×: ico-optics.org] |

Vault cross-reference (context only, not from this source): H1 2026 China-HQ customers were 6.76% of TSMC consolidated revenue (TSPA/SemiVision, per the TSM thesis, 2026-08-18). Nvidia stopped licensed Hopper shipments to China in the week of 19 Nov and left China data-centre revenue out of its outlook (2026-11-19 note).

## Contradiction Check

- **[[Theses/TSM - Taiwan Semiconductor]], Risk #8 "Export control expansion: small direct impact but signals political risk".** **Supports** the risk as written and sharpens it. The direct exposure is bounded (China HQ ~6.8% of H1 revenue, and Chinese AI designs were already blocked), so the "small direct impact" framing survives. The new element is that the burden of proof now sits with TSMC. Every 16nm-and-below order from a D-group-linked designer needs a licence, and the KYC sweep covers intermediaries in Japan, Europe and Southeast Asia. That is an ongoing compliance cost and a **licence-timing risk on smartphone volume** (Xiaomi/Oppo/Vivo), not a one-off. BIS's own estimate of ~100 additional licences a year looks low against the number of Chinese consumer-chip SKUs this now covers. Either BIS expects broad approvals or the PRA estimate understates the queue. That is a question to watch, not a fact. **Does not touch** any LOW leg: HPC growth, GM <63%, CoWoS-alternative, Arizona and Intel are all unaddressed. Insight #5 (pricing power) gets a mild **supporting** read through the SEMIVISION eligibility-allocation frame already logged on 2026-11-21. Capacity freed at ≥16nm goes to compliance-ready buyers. This source gives no data on that reallocation.
- **TSM Outstanding Question #6 (Huawei/SMIC shrinking TSMC's China TAM).** **Supports acceleration.** With no Chinese firm on the approved-designer list and the OSAT route closed, Chinese designers are pushed onto SMIC for any node near the line. That accelerates the parallel-ecosystem path, but the TAM was already mostly excluded.
- **[[Theses/NVDA - Nvidia]], Outstanding Question "SEC probe and China halt" (Singapore/Malaysia geography split).** **Challenges** the durability of Southeast Asian billings as reported. Singapore and Malaysia now need licences, and the US-HQ exception depends on monthly reporting. A non-US-HQ buyer in those countries (local neoclouds, Chinese-linked operators) now faces case-by-case review. Some revenue booked through those geographies may slow or move to US-HQ intermediaries. The data-centre end-use control also gives Commerce a direct tool against the remote-access route behind the Megaspeed affair. The source gives no Nvidia revenue figures, so this is directional only.
- **[[Theses/NBIS - Nebius Group]] (Insight #5 customer quality; neocloud eligibility).** **Mildly supportive.** Nebius is not D:5-headquartered and does not depend on Chinese tenants as far as the vault records. Rules that tie GPU allocation to KYC-clean, US-aligned operators favour it over SEA and Chinese-linked rivals. The cost is the new KYC and recordkeeping burden on any customer with D:5/Macau parentage. No HIGH/LOW/CLOSE leg (active power, ARR, funding mix) is touched.
- **Honest read:** most of the market impact (TSMC ≤16nm China halt, phone chips caught) was in the 2026-11-20 notes. The genuinely new items are the rule mechanics checked against the Federal Register (12M TPP, linked DCs, recommender carve-out, five countries with a US-HQ exception, 21 Dec savings clause, 90-day window, BIS's ~100-licence estimate), Samsung's named Chinese customers (Baidu Kunlun, ByteDance) and MOFCOM's countermeasure threat.

## Portfolio Impact

- **TSM:** mild negative on China/phone licence timing and compliance cost. Direct revenue exposure is bounded (China HQ ~6.8% of H1). Watch the Q4 print (mid-Jan 2027) for any China/licence commentary and for whether smartphone licences arrive before the 21 Dec savings-clause cut-off.
- **NVDA:** mild negative on Southeast Asian distribution and revenue quality; the five-country licence requirement adds to the SEC/Commerce scrutiny already in the thesis. Next checkpoints: the Bessent compliance response (~25–26 Nov [est.]), the House letter deadline on 1 Dec and Lutnick at Senate Banking on 10 Dec.
- **NBIS:** small relative positive (eligibility favours KYC-clean, non-Chinese neoclouds). No numbers.
- **Memory (000660, DRAM), semicap (AMAT, LRCX, KLAC):** Samsung's foundry pause is a Samsung foundry matter. Fewer Chinese advanced-node designs could slow SMIC-adjacent tool demand at the margin, but the source has no data. No supported transmission.
- **PLTR, NET, SPCX, SNDK, 285A:** none.

## Mental Models

- [[Industry - Semiconductors]] #16 · parallel market / bifurcation: the foundry-presumption change makes eligibility, not chip specs, the gate, which pushes Chinese designers onto SMIC and speeds up the split. Treat this as a hypothesis. Test it against SMIC advanced-node utilisation and Chinese designer tape-out disclosures.
- [[Generalist - Overview]] [G-13] · expectations: the direct numbers are small and the rule text was available from 16–19 Nov. Any further TSM/NVDA price reaction will come from licence-queue evidence (phone-chip delays, SEA billings), not from the rule itself.

## Source Excerpts

> "TSMC and Samsung told Chinese clients in recent days that they would halt sales of certain processors while they seek licences from the US Commerce Department." (CASRAI, relaying FT)

> "One lawyer quoted by the FT said both companies must now apply for licences even for consumer chips made on advanced processes. Industry sources told the FT that Commerce is likely to grant licences for smartphone chips, but that approval delays could disrupt production." (CASRAI)

> "You may not knowingly export, reexport, or transfer (in-county) items ... for use in a data center to or within any destination worldwide that will provide access to more than 12,000,000 'aggregate TPP' ... to companies headquartered in, or whose ultimate parent company is headquartered in, Macau or a destination specified in Country Group D:5." (Federal Register, 91 FR 74970)

> "A foreign data center declining or being unable to provide information sufficient to verify compliance with this end use control shall be considered a red flag that presumptively provides you with 'knowledge'." (Federal Register, 91 FR 74970)

> "Enforcement agencies intend to rely heavily on technical audits, including the evaluation of technical logs and IP addresses." (ICO Optics)

Primary: CASRAI (third-hand relay of the FT via Seoul Economic Daily, National Technology and MLQ.ai; these are echoes, so one source). Second source: ICO Optics (https://ico-optics.org/new-us-export-controls-restrict-remote-access-to-advanced-semiconductors). Rule mechanics were verified against the Federal Register text (https://www.federalregister.gov/documents/2026/11/19/2026-23529/addressing-remote-access-to-advanced-semiconductors). The FT original was not read (behind a login).
