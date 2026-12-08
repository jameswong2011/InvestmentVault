---
date: 2026-12-04
tags: [research, video-transcript, Semiconductor Capital Equipment, DRAM & HBM Memory, LRCX, AMAT, KLAC, '000660', DRAM, ASML, CXMT, SMIC, SMEE, lithography, export-controls, MATCH-Act, immersion-DUV, multi-patterning, overlay, sponsored]
sector: Semiconductor Capital Equipment
ticker: LRCX
source: 'https://daily.semidoped.com/p/new-episode-why-the-match-act-could'
source_type: video-transcript
publication: 'Semi Doped (Vik) — NEW EPISODE podcast transcript'
title: 'NEW EPISODE: Why The MATCH Act Could Help Build China''s ASML'
published: '2026-12-04 (US); emailed 2026-12-04T15:01:53Z = 2026-12-05 02:01 AEDT (Gmail message 1a24193e46a96bd3)'
email_date_utc: '2026-12-04T15:01:53Z'
speakers: 'Vik (Semi Doped host); Lithos Graphein (anonymous lithography expert, known on X; author of lithowar.com "Lithography War" series); Austin (host, sponsor reads only)'
source_words_basis: '9,272 words: full post body from the subscriber email (episode blurb, Crusoe and Meter sponsor copy, topic list, link to the Lithos article, and the lightly edited transcript including in-episode sponsor reads); header lines, View-on-web line and Unsubscribe footer excluded'
sponsorship: 'Episode presented by Crusoe and supported by Meter; both sponsor reads are unrelated to the lithography content'
---

# NEW EPISODE: Why the MATCH Act Could Help China

## Thesis Delta

Consensus reads the MATCH Act as a straightforward tightening: ban immersion DUV sales to China, pull ASML servicing on the installed fleet, and the Chinese advanced-node build-out stalls. For the book's US semicap names that reads as one more China-revenue headwind on top of the already-falling China share ([[Research/2026-11-09 - LRCX KLAC AMAT - China Revenue Share Plunges at Top 4 Chip Equipment Makers - news]], [[Research/2026-11-29 - LRCX AMAT KLAC - Senate MATCH Act Would Coordinate Tool Curbs With Allies Morgan Stanley NDAA Path - news]]). In this episode Lithos Graphein, an anonymous lithography practitioner, argues almost the opposite on two counts. First, the sales ban is close to redundant: three of the five named targets (Huawei, SMIC, YMTC) are already on the Entity List, and adding CXMT and Hua Hong would achieve the bill's goal "today" without an act of Congress. Second, the servicing ban (which he says is in the Senate version, not the House version) is the dangerous part. It would not stop production, because the big Chinese fabs already run their own preventive maintenance and have stockpiled spares since April, but it would push ASML off roughly 350 installed immersion scanners and hand the service contract, the installed base, ASML-trained local staff and, above all, the machine data stream to SMEE, the domestic scanner maker. His conclusion is that the servicing provision is the step that could "fast track" a Chinese ASML and make export controls "irrelevant" over time.

The non-consensus read for the book has three parts. (a) For [[Theses/LRCX - Lam Research]], [[Theses/AMAT - Applied Materials]] and [[Theses/KLA - KLA Corporation]], the episode says the binding constraint on China is lithography overlay and cost, not etch/dep tool access. Multi-patterning at 7nm and 5nm is a cost tax that needs more litho passes, more ALD hard-mask steps, more etch and more metrology. That makes Chinese advanced-node capacity tool-intensive per wafer, but capped in scale, rather than either "stopped" or "unbounded". (b) For [[Theses/000660 - SK Hynix]] and the DRAM ETF, Lithos says CXMT is capped around 18nm with its legal 1980i scanners and that its six NXT:2100i tools are too few to compete at scale on the next node; he also argues the current controls are already working and that this is being "masked" by the memory boom, and will show up as a cost disadvantage in the next downturn. That is a contrarian, supportive read against the "CXMT 600k wpm by 2028" bear case ([[Research/2026-10-19 - 000660 DRAM LRCX AMAT KLAC - CXMT 320k to 600k wpm Capacity Path Apple Pricing Beijing Fab - news]]), though it concerns cost per bit and leading-node reach, not total wafer capacity. (c) The real long-term risk the episode identifies is not a revenue line item for the US tool makers this year; it is the creation of a domestic Chinese litho vendor with an installed base and production data, which would eventually de-risk China's whole tool stack and reduce the import dependence that keeps China a large customer for everyone.

Evidence weight is moderate on mechanism and low on numbers. The guest is anonymous and openly advocating a policy position, the episode is a single source, and the few figures (about 350 tools in China, six 2100i tools at CXMT, about 1nm overlay on the 2100i, EUV prices) are his estimates or recollections. No conviction or status change is implied.

Conviction-trigger touches (flag only, for `/sync` to assess): (1) LRCX / AMAT / KLAC: any trigger tied to China revenue share or export-control escalation. The episode argues MATCH's sales ban mainly re-routes ASML immersion tools to non-China buyers and that the rest of the DUV fleet can still be sold to China, so it is not evidence of a further step-down in WFE China demand by itself. (2) 000660 / DRAM: any trigger tied to CXMT leading-node progress or share gain. Lithos's "capped at about 18nm, six 2100i tools only" view is qualitative support for the incumbents' cost lead. (3) No trigger on [[Theses/6857 - Advantest]] or [[Theses/TSM - Taiwan Semiconductor]] is directly touched.

## Summary

Vik hosts Lithos Graphein, introduced as the show's "first completely anonymous guest", known on X, whose long article on the MATCH Act and lithography is linked in the show notes (lithowar.com). The post is a lightly edited transcript of about 9,000 words, wrapped in a Crusoe presenting-sponsor read and a Meter sponsor read. The structure follows Lithos's article: what lithography is and why overlay matters as much as resolution; the 2019 blocked EUV shipment to SMIC; how immersion DUV plus multi-patterning let Chinese fabs reach 7nm and 5nm without EUV; what the MATCH Act does (sales ban plus servicing ban); why the servicing ban backfires; why production machine data is "the holy grail of lithography"; and what a better export-control approach would look like.

The opening sets up the economics. Lithos describes the modern chip process as "itself a printing process": a design is converted into photomasks (over 100 layers in a modern GPU or CPU), the scanner projects the mask through a lens onto photoresist, and a linked wafer track coats and develops the resist. He says lithography is "about 10% of the process steps" but "consumes about a third of the cost". His key framing is that shrinking geometry depends on two things, not one: "printing something smaller" and "placing the pattern" accurately on top of the previous layer (overlay). "If you print something small, but you can't place it well, it's essentially useless." Everything in the policy argument hangs on that second axis.

The technical middle explains why China has kept scaling without EUV. EUV was "4 decades in the making"; SMIC had a tool on order for 7nm development around 2018, and in 2019 "the US government pressured the Dutch government to let that export license expire", so no EUV tool has ever shipped to China. Lithos stresses how large the entry cost would have been: EUV needs a purpose-built, taller fab with its own ceiling-mounted cleanroom crane, a new mask infrastructure and a whole vendor ecosystem. Without EUV, the industry (not only China) spent about a decade extending 193nm immersion lithography, which suspends a layer of water under the lens to create a "virtually bigger lens". ALD then made multi-patterning practical, both litho-etch-litho-etch and pitch splitting, so downstream process steps could subdivide one litho image. At that point "the scanner companies didn't need to improve resolution, but they needed to improve this pattern placement": ASML and Nikon released new immersion scanners every few years whose main improvement was overlay. Lithos says US Commerce "thought they had stopped them at the 14nm node" and "thought this EUV technology was needed for 7nm", but a four-pass immersion flow can match an EUV final geometry. SMIC went from 14nm to 10nm, 7nm and then a 5nm chip with immersion tools. He does not think it can go further: beyond about five passes, multi-patterning becomes "really unmanageable" on cost and yield, and he calls 5nm "the practical limit", with capacity "capped at seven and five" and loaded with extra cost from "overlay tricks".

The policy section is the core. The MATCH Act would (1) ban sales of immersion scanners to China outright, which Lithos notes hits 28nm mature-node fabs that make "run-of-the-mill consumer electronics", not just advanced fabs; and (2) block ASML from servicing the installed fleet, selling spare parts or pushing software updates. He agrees with public estimates of "about 350 of these tools currently in China". His fighter-jet analogy (leaving aircraft in enemy territory) is about what happens next: ASML would have to break its service contracts; ASML itself has said it expects "a different badge" to take over (blue badge is ASML, "red badge" the Chinese replacement); Lithos expects SMEE to take the contract, start with spare parts and move on to reverse-engineering critical modules such as the Zeiss lens manipulator inside the NXT:2100i, then hire ASML's China-based staff, "Chinese citizens" whom ASML has trained "sometimes a decade". He says production would not stop: of the three parts of a service contract (planned preventive maintenance, applications work, unplanned downtime), preventive maintenance has always been an optional ASML service on TWINSCAN tools, most big fabs do it themselves, Chinese fabs will have stockpiled spares "since April, when this MATCH Act was introduced", and good preventive maintenance makes hard-down events rare. The real loss would be the data. Scanner improvement depends on millions of production wafers across DRAM and logic layers; ASML holds the internal data from "hundreds, if not thousands of sensors" in each tool, while the fab only keeps wafer metrology. A new owner of the service contract "then take[s] over that data stream", which is exactly what SMEE lacks without an installed base.

The close is Lithos's alternative. Put CXMT and Hua Hong on the Entity List now (the other three named companies already are), keep ASML servicing in place to keep "eyes on this fleet", and rely on the fact that tools cannot be moved without ASML because the lens needs special packaging and the export license names the fab. He argues ASML's own business is not much hurt: it has said MATCH will not affect it, it has "over a two-year backlog" on immersion scanners, the tool it can sell into China is its oldest (the 1980i), and a 2027 slot that would have gone to China as a 1980i could go to Korea as a more expensive 2150i, so "near-term revenue probably goes up". The rest of ASML's DUV fleet can still be sold to China. He also argues the controls already work, but the memory "boom market, where chip prices were very high" is masking the cost penalty, and that a downturn will change perceptions. His final point is that fixed node thresholds are "way too static" when 14nm, 7nm and even EUV are maturing (he cites UMC moving to install EUV), and that export controls need a moving roadmap like the industry's own DRAM and logic roadmaps. Vik's suggested answer to "why now" is AGI urgency, citing the Situational Awareness letter; Lithos says he has "never seen a good argument" for it.

## Framework / Mental Model

**Lithos's two-axis model of lithography capability plus a three-part service-contract model.** The episode gives two reusable structures. The first explains how a country without EUV can keep shrinking geometry, and where that stops. The second explains why pulling a service contract does not stop production but does transfer knowledge.

**1. Two axes of litho capability**

| Axis | Definition (per Lithos) | How it is improved | What it buys |
|---|---|---|---|
| Resolution | The smallest feature a single exposure can print | Shorter wavelength (i-line 365nm → 248nm → 193nm → EUV) or a bigger effective lens (immersion, High NA, Hyper NA) | Smaller features per exposure |
| Overlay / pattern placement | "The error in pattern placing one pattern on top of another"; alignment is the scanner measuring the underlying pattern sites, overlay is the resulting error | Scanner metrology, lens manipulators (e.g. Zeiss manipulator in the 2100i), new scanner releases per node | Lets multi-patterning combine several exposures into one smaller final geometry |

**Methodology:** final geometry ≈ single-exposure resolution ÷ number of patterning passes, *provided* overlay is tight enough to stack the passes. With immersion stuck near 193nm resolution (Lithos: "roughly 4x worse resolution than what EUV eventually would do"), each extra pass needs better overlay. A four-pass immersion flow can reach an EUV-equivalent final geometry. Beyond about five passes, cost and yield become unmanageable, so the practical limit for an immersion-only player is about 5nm. Between the overlay a scanner natively delivers and the geometry the fab wants, the fab pays an "overlay tax": duplicated litho steps or extra alignment and overlay measurements.

**Applying it to scanners and nodes (Lithos's mapping):**

| Scanner / rule | Overlay spec cited | Practical node at competitive cost (per Lithos) |
|---|---|---|
| US Commerce threshold | Overlay of 2.5nm (Vik's framing; Lithos confirms as the US rule) | Corresponds to an obsolete tool, available only refurbished |
| Dutch rule | SMO below 1.5 (set at the oldest scanner ASML still sells new) | — |
| 1980i (oldest new immersion scanner China can buy) | Better than the US threshold | About 10nm logic at scale; about 18nm DRAM at CXMT; 7nm/5nm only with added cost |
| NXT:2100i | About 1nm overlay, with a Zeiss manipulator tuned on a DRAM layer | Next DRAM node, but CXMT has only six units |
| 2150i | Not given | More expensive tool that would go to non-China buyers instead |

**2. Three parts of an ASML service contract**

| Component | What it is | Who does it in big fabs | Effect of a service ban |
|---|---|---|---|
| Planned downtime (preventive maintenance) | Regular maintenance per ASML procedures | Optional in TWINSCAN contracts; most major fabs, and "every fab in China" per Lithos, use own staff | None near term; fabs also manage their own spares inventory |
| Applications work | Optimising how tools run in the fab | ASML applications teams | Lost to ASML; can be taken over by a replacement vendor |
| Unplanned downtime | Repair of major tool events | ASML | The real long-run risk to the fleet, but rare because PM works |
| (Implicit fourth) Machine data | Internal sensor and component data from the tool | ASML holds it; fabs keep wafer metrology only | Transfers to whoever takes over the contract (SMEE per Lithos) |

**3. Policy test Lithos applies:** for any control, ask (i) does existing law already reach the named targets (the Entity List)? (ii) does it remove Western "eyes on the fleet"? (iii) does it transfer an installed base or data stream to a domestic competitor? (iv) is the threshold static, or tied to a moving node roadmap?

## Evidence

| Item | Value / claim | Tag |
|---|---|---|
| Guest | Lithos Graphein, anonymous lithography expert; first anonymous Semi Doped guest | [1×: Semi Doped] |
| Sponsors | Crusoe (presenting), Meter (supporting); sponsor copy unrelated to topic | [1×: Semi Doped] |
| Litho share of steps vs cost | ~10% of process steps, ~one third of cost | [1×: Lithos via Semi Doped] |
| Mask layers in modern GPU/CPU | Over 100 | [1×: Lithos via Semi Doped] |
| EUV development time | ~4 decades | [1×: Lithos via Semi Doped] |
| EUV production shipments began | ~2018 to TSMC, Intel, Samsung | [1×: Lithos via Semi Doped] |
| SMIC EUV order | On order for 7nm development; license allowed to expire 2019 after US pressure on the Dutch government | [1×: Lithos via Semi Doped] |
| EUV tools ever shipped to China | Zero | [1×: Semi Doped] |
| EUV price, initial (2016) | ~$160M | [1×: Lithos via Semi Doped] |
| High NA EUV price | ~$400M | [1×: Lithos via Semi Doped] |
| Hyper NA EUV price | "Approaching the billion-dollar mark" (speculative) | [1×: Lithos via Semi Doped; est.] |
| Immersion scanners online | ~2006 | [1×: Lithos via Semi Doped] |
| Immersion vendors | Only Nikon and ASML | [1×: Lithos via Semi Doped] |
| Immersion vs EUV resolution | Immersion roughly 4x worse | [1×: Lithos via Semi Doped] |
| Multi-patterning gain | Pitch splitting can cut final geometry by 2x; four passes ≈ EUV geometry | [1×: Lithos via Semi Doped] |
| Practical multi-patterning limit | About five passes; ~5nm practical limit for immersion-only | [1×: Lithos via Semi Doped] |
| SMIC immersion-only nodes | 14nm, 10nm, 7nm, then a 5nm chip | [1×: Lithos via Semi Doped] |
| US Commerce overlay threshold | 2.5nm | [1×: Semi Doped] |
| Dutch threshold | SMO below 1.5 | [1×: Lithos via Semi Doped] |
| 1980i practical node | ~10nm logic at scale; ~18nm DRAM at CXMT | [1×: Lithos via Semi Doped] |
| NXT:2100i overlay | ~1nm | [1×: Lithos via Semi Doped] |
| CXMT NXT:2100i count | 6 (estimated, ordered before rules) | [1×: Lithos via Semi Doped; est.] |
| Immersion tools installed in China | ~350 (public estimates; Lithos agrees) | [1×: Lithos via Semi Doped; est.] |
| MATCH Act introduced | "April" (year implied 2026; Vik says "last six months") | [1×: Lithos via Semi Doped] |
| Servicing ban scope | Senate version includes it; House version blocks sales only (Lithos "believe[s]") | [1×: Lithos via Semi Doped] |
| Named target companies | 5: Huawei, SMIC, YMTC, CXMT, Hua Hong | [1×: Lithos via Semi Doped] |
| Already on Entity List | 3 (Huawei, SMIC, YMTC); not listed: CXMT, Hua Hong | [1×: Lithos via Semi Doped] |
| Expected replacement servicer | SMEE ("red badge") | [1×: Lithos via Semi Doped; opinion] |
| ASML immersion backlog | "Over a two-year backlog" | [1×: Lithos via Semi Doped] |
| ASML stance | Has said MATCH will not affect its business; expects "a different badge" to take over servicing | [1×: Lithos via Semi Doped] |
| Revenue mix effect | China gets 1980i; displaced 2027–28 slots could ship to Korea as 2150i at higher price | [1×: Lithos via Semi Doped; opinion] |
| ASML US assets cited | Lasers in San Diego; reticle stage in Wilton, Connecticut | [1×: Lithos via Semi Doped] |
| Zeiss age | ~140 years | [1×: Lithos via Semi Doped; approx.] |
| Stockpiling reference | Center for Technology and Statecraft report on stockpiling | [1×: Lithos via Semi Doped] |
| CXMT stock | "Blockbuster IPO", "since actually the stock's dropped quite a bit" | [1×: Lithos via Semi Doped] |
| EUV at mature foundries | UMC moving to install EUV "in the near future" | [1×: Lithos via Semi Doped] |
| Figures NOT disclosed | No China revenue figures, tool prices for 1980i/2100i/2150i, cost-per-wafer penalty, or yield numbers | [source gap] |

## Contradiction Check

**[[Theses/LRCX - Lam Research]], [[Theses/AMAT - Applied Materials]], [[Theses/KLA - KLA Corporation]] (all Low weight in the live book).** The episode challenges the simple reading that MATCH is a further China-revenue step-down for US WFE. As described, the bill targets ASML immersion scanners and ASML servicing, and Lithos says the rest of the DUV fleet can still go to China. Read with the two-axis model, an immersion-only China is a process-intensity story for the non-litho tool makers: every extra multi-patterning pass adds deposition (ALD hard masks), etch and overlay metrology steps, which is the tool mix LRCX, AMAT and KLAC sell. That fits the AMAT Q4 FY26 print showing China still at about a quarter of revenue ([[Research/2026-11-12 - AMAT LRCX KLAC 000660 285A - Applied Materials Q4 FY26 Record 10p41B DRAM 33pct China 25pct Q1 Guide 11p1B - earnings]]). It also challenges the bull reading in one way: if the servicing ban passes and SMEE gets the installed base and data stream, the long-run threat is a self-sufficient Chinese tool stack, which is the same direction as China's tester and etch localisation ([[Research/2026-10-06 - 6857 AEHR 000660 - China Memory Tester Localisation 80pct Import Market - news]], [[Research/2026-10-07 - 000660 AMAT LRCX KLAC 6857 - CXMT CNY35B Capex 93pct Tools In-House Test - news]]). The episode does not discuss US tool makers directly, so the process-intensity point is an inference from the mechanism, not a claim made by the speakers. It bears on the China-exposure risk sections of each thesis, and on the stockpiling question in [[Research/2026-10-05 - AMAT LRCX KLAC - China 343 DUV Stockpile Export Ban Push - news]] (Lithos agrees China has been stockpiling, citing CTS).

**[[Theses/000660 - SK Hynix]] and the DRAM ETF (High and Low weight).** Supports the incumbent cost-lead assumption against the CXMT bear case. Lithos's claim is specific: CXMT is limited to about the 18nm node with the 1980i, smaller nodes add "a lot of cost", and six 2100i tools cannot compete "with a Micron or a Hynix or a Samsung at scale at the next node". That sits against the capacity-growth notes ([[Research/2026-10-19 - 000660 DRAM LRCX AMAT KLAC - CXMT 320k to 600k wpm Capacity Path Apple Pricing Beijing Fab - news]]) and the 4F2 notes ([[Research/2026-11-01 - 000660 DRAM LRCX AMAT KLAC - CXMT Completes Validation of 4F2 DRAM Prototype Ahead of Samsung and SK Hynix - news]]). The reconciliation is that wafer capacity can grow on older nodes while cost per bit stays worse. Lithos's point that the boom is masking the cost penalty is the one to watch: it is a supportive argument for 000660 in a downturn, but it also concedes that in today's high-price market CXMT can grow profitably. It does not address 4F2 or vertical DRAM architectures, which could reduce litho intensity per bit, so treat it as partial. Compare [[Research/2026-08-13 - CXMT 000660 MU - China DRAM Challenge to Incumbents - deep-dive]] and [[Research/2026-11-12 - MU 000660 DRAM LRCX AMAT KLAC ASML - Damnang When Will Next Generation DRAM Make Economic Sense - deep-dive]].

**[[Theses/TSM - Taiwan Semiconductor]] (tracked).** Mostly confirms priors. The claim that SMIC is capped at about 5nm and pays a cost penalty at 7nm and 5nm matches the SMIC metal-pitch work in [[Research/2026-08-13 - INTC SMIC TSM - SMIC N+3 vs Intel 18A Metal Pitch Teardown - deep-dive]]. Low signal for TSM.

**Policy path.** The prior note framed the Senate bill as coordinating tool curbs with allies via an NDAA path ([[Research/2026-11-29 - LRCX AMAT KLAC - Senate MATCH Act Would Coordinate Tool Curbs With Allies Morgan Stanley NDAA Path - news]]). This episode adds that the servicing provision may be Senate-only and that the Dutch government is "actively fighting" the bill (Vik's claim, which Lithos does not confirm). It also lines up with the "static thresholds" critique in [[Research/2026-11-20 - TSM NVDA 000660 6857 AMAT LRCX KLAC - SEMIVISION The New 16nm Divide US Export Controls Redrawing the Manufacturing Map - deep-dive]].

**Low-signal caveat.** The guest is anonymous, argues a policy position, and supplies almost all the figures himself. The mechanism (overlay, multi-patterning, service-contract structure, data flywheel) is well explained and internally consistent; the numbers should be treated as one practitioner's estimates.

Mental-model triggers (for `/sync` to assess against `[[Mental Models/Industry - Semiconductors]]` and `[[Mental Models/Lens - Value Layer Monopoly]]`): a data-flywheel moat, where the scanner monopoly is protected less by the hardware than by the production data from the installed base, and losing the installed base is how a monopoly gets replicated. Also the "controls look ineffective in a boom, effective in a bust" cycle point, which bears on the DRAM cycle duration framing in the macro note on the DRAM memory cycle.

## Source Excerpts

> Lithos: "If about 10% of the process steps are lithography, it consumes about a third of the cost. It is the core of the chipmaking process."

> Lithos: "If you print something small, but you can't place it well, it's essentially useless."

> Lithos: "In 2019, the US government pressured the Dutch government to let that export license expire. And so they never shipped the tool, and since then, that machine in particular has been banned from export to China."

> Lithos: "The nature of lithography really shifted from, 'I'm printing something smaller,' to, 'I need to release tools every few years for each technology node that place the pattern better.'"

> Lithos: "If you can do a four-pass or split the image four times, an immersion image, that's equivalent to EUV lithography."

> Lithos: "The complexity of multi-patterning going beyond five becomes really unmanageable, both from a cost standpoint and a yield standpoint ... I do believe 5nm is the practical limit."

> Lithos: "There's about 350 of these tools currently in China by reports and estimates out there. And I actually agree that that's probably the right number."

> Lithos: "Even ASML has said recently they expect a different badge to take over that service contract ... A red badge is going to take over that. And that is the company in China who I believe will take over the contract is called SMEE."

> Lithos: "This is basically getting in on the ground floor of what will become China's ASML ... By forcing them to walk away, we really fast track their development of a comparable scanner."

> Lithos: "So, nothing will stop once you pull the service contract, just because the preventive maintenance piece is already handled by the local fab staff."

> Lithos: "There's hundreds, if not thousands of sensors inside this machine and electronic components that generate this huge data set that tells you how this machine is operating, and that's really what ASML uses."

> Lithos: "And once a domestic vendor can make a tool like ASML, then basically export controls are irrelevant."

> Lithos: "So although CXMT has six of them, they're not going to be able to compete with a Micron or a Hynix or a Samsung at scale at the next node with only six. They're really capped."

> Lithos: "Commerce can just put CXMT and Hua Hong on the Entity List and achieve that goal. We don't need an act of Congress for that."

> Lithos: "They have over a two-year backlog on these scanners ... if what would have been sold in 2027 ends up going to Korea, it's a 2150i. That tool's much more expensive. So their near-term revenue probably goes up."

> Lithos: "I think these export control laws actually were effective, and what was masking it was the boom market, where chip prices were very high."

> Lithos: "I actually think these hard node rules that Commerce has are way too static and that we actually need a roadmap for our export controls."
