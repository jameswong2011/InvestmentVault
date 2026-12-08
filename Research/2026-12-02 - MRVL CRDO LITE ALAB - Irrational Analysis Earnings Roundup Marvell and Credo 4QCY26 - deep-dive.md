---
date: 2026-12-02
tags: [research, networking, optical, MRVL, CRDO, LITE, ALAB, AVGO, COHR]
sector: 'Custom Silicon & Networking Semiconductors'
ticker: MRVL
source: 'https://irrationalanalysis.substack.com/p/earnings-roundup-marvell-and-credo'
source_type: deep-dive
publication: 'Irrational Analysis (Substack)'
published: 2026-12-02
---

# Earnings Roundup Marvell and Credo 4QCY26 (Irrational Analysis)

*Irrational Analysis long-form post, published 2026-12-02 (email 12:56 UTC, about 23:56 Sydney), subtitled "Matt Murphy guiding for 2038 while everyone else is arguing over 2028". The post reacts to Marvell's and Credo's same-night prints and to slides and call excerpts that are embedded as images. Those images did not come through in the email or the web text, so this note keeps the author's reactions and only the management statements he paraphrases. No reported revenue, margin or guidance figures appear in the text. The author says he is heavily invested in semiconductors and that he re-shorted Marvell after hours. In this note, **IA** marks the author's claims and **[VB read]** marks this vault's own inference. Related theses: [[Theses/MRVL - Marvell Technology]], [[Theses/CRDO - Credo Technology]], [[Theses/LITE - Lumentum]], [[Theses/ALAB - Astera Labs]], [[Theses/AVGO - Broadcom]], [[Theses/COHR - Coherent]], [[Theses/AAOI - Applied Optoelectronics]], [[Theses/CBRS - Cerebras Systems]], [[Theses/NVDA - Nvidia]]. Sectors: [[Sectors/Custom Silicon & Networking Semiconductors]], [[Sectors/Optical Networking & Photonics]].*

## Thesis Delta

**Consensus (as the after-hours tape priced it on 2 Dec):** the market sold Marvell on a print it read as a weak near-term setup topped off with very long-dated merger guidance. It also sold Credo and, as collateral, Astera Labs, without separating margin noise from thesis damage. The Lumentum deal is still marketed as a broad electrical-plus-optical synergy story. **This source implies** the merger's value sits almost entirely in two narrow co-design efforts: micro-VCSEL scale-up NPO/CPO, and DSP-firmware/OCS link-retraining reduction. Most of the other synergy claims are "peanut synergies", per IA. The real risk is customer conflict from keeping Lumentum's Cloudlight transceiver business, which IA says will push share to Broadcom, Credo and Coherent unless it is spun out. On Credo, IA is engineering-bullish on the DSP product but flags open questions on xAI customer exposure, 1.6T AEC reach and multi-mode fiber cost in the ALC line.

**What this changes:** for [[Theses/MRVL - Marvell Technology]] (a live holding, Low weight), this is the third Irrational Analysis read that the Lumentum deal destroys value, after [[Research/2026-11-03 - MRVL LITE AVGO CRDO - Irrational Analysis Marvellous Value Destruction - news]]. It adds a concrete, falsifiable ask: does Marvell spin out or shrink Cloudlight? Flag only. It bears on the thesis's Lumentum-integration / Bear Case leg for `/sync` to place, and no conviction trigger fires from this source. For [[Theses/CRDO - Credo Technology]] (not held) it is supportive on product and cautionary on customer concentration. For [[Theses/ALAB - Astera Labs]] it repeats IA's view that UALink has been dead since ESUN was announced at OCP 2025. Mental-model triggers (hypotheses for `/sync`): Lens Management and Culture (IA reads the long-dated guide and the synergy claims as a credibility hit to management), and Industry Semiconductors customer-conflict / channel-neutrality (a component supplier that moves into its customers' end product puts its shared design wins at risk).

## Summary

IA opens by blaming Marvell for "single-handedly breaking" the short semis rally of the prior week. He re-shorted about $800K of names he dislikes, Marvell included, to get back to market-neutral after he saw weakness after hours and what he calls "hilarious" guidance. His framing: semis are cyclical, the buyside is debating CY2028, and Marvell answered with numbers out to CY2037 (the body says CY2037, the subtitle 2038). He suggests shareholders "did not ask for this" and might soon be asking for the heads of Matt Murphy and Michael Hurlston. He reads the guide as part of the merger sales pitch, not as an operating outlook.

He then goes through the merger slides and call claims one by one. He **agrees** with one category: the scale-up NPO/CPO synergy built on micro-VCSEL, which he "strongly support[s] on engineering merits" and has covered in a dedicated post. He finds a second idea new and interesting: co-optimising OCS (optical circuit switch) and DSP firmware to cut link retraining, which he calls "the real opportunity". He **dismisses** the rest. Transceiver PCB design is "not terribly difficult". CW-laser beam shaping with micro-lenses is standard. Marvell has no manufacturing capability. And the claimed electrical-optical co-design synergy is "mostly false", because electrical parts are modelled as small-signal devices and impedance-matched with PCB tricks and SerDes/analog control knobs. The synergy exists but is "tiny". In his words, a "murder-suicide merger did not need to happen over these peanut synergies".

His central warning is about **Cloudlight**, Lumentum's internal transceiver business. He says it is small, with most volume going to Google as he recalls. Lumentum sells most of its components to outside customers, including transceiver makers such as Innolight, Eopto, AAOI and Accelink, and these are customers Marvell and Lumentum share. Growing or keeping Cloudlight would anger them, and he says China and many joint customers will not tolerate the merger as it stands. His conclusion is that Marvell must spin out Cloudlight or "hemorrhage share to Broadcom, Credo, and Coherent". He agrees with one management claim: Amazon and Google lack the capabilities Marvell is building through the merger, and Nvidia has them only "sort of". He also says a management remark (in an image) confirmed his year-old view that UALink was dead once ESUN was announced at OCP 2025, and he thinks that remark, or Credo's print, is why ALAB fell after hours without reporting.

On **Credo**, which "imploded" without a merger, IA makes four points. (1) A product image shown was a mechanical mock-up, and Credo is still pivoting from micro-LED to micro-VCSEL. Its micro-VCSEL NPO has to use a proprietary form factor because Open CPX is locked to 212G, and micro-VCSEL channels need about 32G NRZ. He adds that the pivot also happened because Credo's micro-LED solution "is not good". (2) From OCP and engineering talks, he says nobody yet has 1.6T AEC working at 5 meters. Marvell, Credo and Broadcom are all still working on it, and Broadcom's strong data turned out to be simulations. He guesses skew is the problem. (3) Credo "is at risk with xAI", and management named xAI in an answer because it knew where the question came from. (4) He doubts the 50-meter ALC (active LED/optical cable) claim. Dispersion probably limits reach to 20–30 meters, multi-mode fiber is "revolting" in cost compared with single-mode fiber and copper, and ALC margins will depend almost entirely on that fiber cost. Still, he is "very bullish" on Credo's DSP compared with Marvell's Ara, and he thinks keeping Cloudlight would let Credo "vaporize" Marvell's transceiver position. He closes with a jab at Cerebras, saying its new Nvidia partnership ended its criticism of cabling in Nvidia systems, and teases a weekend special report on a CPU startup.

## Framework / Mental Model

**OCS link-retraining reduction by owning the DSP on both ends (IA's engineering frame).**
- **Problem:** in OCS networks the transceiver has to retrain the link after every switch event. That adds a large switching delay on top of the MEMS mirror switching time, and IA names it as a big blocker for wider OCS adoption.
- **What link training is:** a set of parameters is tuned while a PRBS test pattern runs, and then control passes to firmware for LMS-based adaptation. On the receive side everything is proprietary. On the transmit side the FIR coefficients are standardised, but swing, driver resistance and common-mode tuning are not.
- **Parameters involved (not exhaustive):** Tx FIR; CTLE (up to 6–8 tunable parameters); VGA settings; CDR PID settings; Rx FFE; DFE tap weights; MLSD/Viterbi thresholds. Tx FIR and CTLE take the most time, and they depend mostly on where the major reflections sit in the link.
- **Method:** if one vendor controls the DSP at both ends plus a sideband signal to the OCS, it can characterise (channel-sound) every possible connection pair in advance and store a table of settings. A switch event then loads known settings instead of retraining from scratch. Wireless MIMO phased arrays already do this.
- **Effort/ROI per IA:** a few weeks with internal Marvell DSP firmware (the external version locks many registers) plus an OCS test setup would show how much re-lock time can be cut. He sizes the full effort at about a 3–6 month project with "very clear ROI (massive TAM expansion of OCS)". **[VB read]** This is the one merger synergy that needs both sides of the deal: Marvell DSP firmware plus Lumentum OCS.

## Evidence

| Item | Value / claim | Tag |
|---|---|---|
| IA re-short size after MRVL print | ~$800K, back to market-neutral (MRVL included) | [1×: IA] |
| Horizon of Marvell guidance | CY2037 in body / "2038" in subtitle vs buyside debating CY2028 | [1×: IA] |
| Merger synergy IA accepts | micro-VCSEL scale-up NPO/CPO; OCS + DSP firmware link-retraining co-design | [1×: IA] |
| Synergies IA rejects | transceiver PCB design, CW laser micro-lens beam shaping, electrical-optical co-design ("tiny") | [1×: IA] |
| Cloudlight | small internal transceiver unit, most volume to Google ("IIRC") | [1×: IA] |
| Shared customers at risk | Innolight, Eopto, AAOI, Accelink | [1×: IA] |
| Share-loss beneficiaries if Cloudlight kept | Broadcom, Credo, Coherent | [1×: IA] |
| UALink status | "dead" since ESUN announcement at OCP 2025 | [1×: IA] |
| CTLE tunable parameters | up to 6–8 | [1×: IA] |
| OCS retraining project scope | ~3–6 months engineering | [1×: IA est.] |
| Open CPX lane rate | locked to 212G (incompatible with micro-VCSEL) | [1×: IA] |
| Micro-VCSEL channel rate | ~32G NRZ | [1×: IA] |
| 1.6T AEC at 5 m | nobody working yet (Marvell, Credo, Broadcom); Broadcom data was simulation | [1×: IA, OCP talks] |
| Credo ALC reach claim vs IA estimate | 50 m claimed by management; IA: dispersion limits to ~20–30 m | [1×: IA est.] |
| Credo customer risk | xAI named by management in response | [1×: IA] |
| Reported MRVL / CRDO financials | not in text (slides and transcript excerpts are images) | — |

## Contradiction Check

**[[Theses/MRVL - Marvell Technology]]:** this challenges the thesis wherever it counts the Lumentum combination as accretive vertical integration, which was the framing in [[Research/2026-10-30 - MRVL LITE COHR NVDA AVGO CRDO - Semi Doped Cignal AI Why Marvell Wants Lumentum Vertical Integration - video-transcript]] and [[Research/2026-11-05 - MRVL LITE - Marvell to Acquire Lumentum NAND Research Economics Integration - deep-dive]]. IA narrows the accretive case to micro-VCSEL and OCS co-design and turns Cloudlight into a named, checkable risk for the Bear Case: do the shared transceiver customers (Innolight, Eopto, AAOI, Accelink) shift optical DSP sockets to Broadcom or Credo? `/sync` should attach this to the thesis's merger / Lumentum integration assumption and its Bear Case, not to the custom-silicon (XPU) leg. The source says nothing about that leg. It does not justify a status change. It is opinion from an openly short author with no figures. **[VB read]** The most useful follow-ups are any management comment on Cloudlight's future and any regulatory (China) conditions on the deal, which tie back to [[Research/2026-11-02 - MRVL LITE NVDA COHR - Marvell Buys Lumentum for 115B Definitive All-Stock Deal - news]] and [[Research/2026-11-21 - MRVL LITE - Lumentum CEO on 115 Billion Marvell Deal - news]].

**[[Theses/CRDO - Credo Technology]]:** mixed. It supports the DSP-competitiveness argument (Credo DSP over Marvell Ara) and the share-gain-from-Marvell-missteps argument. It challenges the AEC roadmap (1.6T at 5 m not yet working anywhere), the economics of the ALC optical line (multi-mode fiber cost, reach), and customer concentration (xAI). It also confirms IA's earlier micro-LED skepticism in [[Research/2026-09-16 - CRDO MRVL 000660 - PhotonCap microLED Dispersion Problem - deep-dive]] and [[Research/2026-10-20 - CRDO ALAB LITE COHR IQE - Semi Doped MicroVCSELs vs MicroLEDs MicroExplainer - video-transcript]].

**[[Theses/ALAB - Astera Labs]]:** challenges any UALink-dependent scale-up leg and is consistent with the switch pivot framed in [[Research/2026-08-06 - ALAB Astera Labs Switch Company Scorpio X - deep-dive]]. This is a restatement of IA's OCP view in [[Research/2026-10-19 - MRVL CRDO LITE - Irrational Analysis OCP Global Summit 2026 Recap - deep-dive]], not new evidence.

**[[Theses/AVGO - Broadcom]] / [[Theses/COHR - Coherent]]:** mildly supportive, as possible share gainers if Marvell keeps Cloudlight. For Broadcom it is a slight caution: its 1.6T AEC data was simulation. **[[Theses/CBRS - Cerebras Systems]]:** colour only, on the Nvidia partnership.

**Low-signal caveats.** (a) The text carries none of the slide or transcript content IA is reacting to, so every management claim is second-hand through IA's paraphrase. (b) IA is short Marvell and says so, so treat the merger critique as an advocacy view. (c) The engineering claims (AEC at 5 m, dispersion reach, fiber cost) are his estimates and talks he heard at OCP, without data.

## Source Excerpts

> "Semis are cyclical, buyside is debating CY2028 and Marvell is like yes we hear your concerns and raise you with CY2037 numbers."

> "Lumentum sells most of their components externally. Cloudlight internal transceiver business is small (most volume to google IIRC) and expanding that will piss off MANY transceiver companies such as Innolight, Eopto, AAOI, Accelink. These are key shared customers."

> "If you control the DSP on both sides and the OCS in-between, you can pre-emptivly characterize (channel sound) ever pair of connections and get a table of most of these settings, dramatically reducing link re-training time."

> "You are going to hemorrhage share to Broadcom, Credo, and Coherent if you do not eject the transceiver business."

> "Open CPX is locked to 212G and thus incompatible with micro-VCSEL. The micro-VCSEL NPO they are working on is proprietary form-factor because it has to be. Need to drive the channels at ~32G NRZ."

> "My understanding from OCP and various engineering discussions is nobody has 1.6T AEC working at 5 meters. Marvell, Credo, Broadcom all are still working on it."

> "The margins of the ALC business are going to be almost entirely dependent on multi-mode fiber cost."

> "Very bullish Credo DSP product as is compared to Marvell Ara garbage. Strategic self-immolation from Marvell would only help Credo."
