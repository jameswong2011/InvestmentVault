---
date: 2026-12-08
tags: [research, video-transcript, Data Center Power & Cooling, Compute & AI Compute Accelerators, Neoclouds & GPU-as-a-Service, DRAM & HBM Memory, NVDA, AMD, VRT, '000660', NBIS, SPCX, thermal-management, diamond, chip-level-cooling, token-throughput, orbital-compute, sponsored]
sector: Data Center Power & Cooling
ticker: NVDA
source: 'https://daily.semidoped.com/p/new-episode-why-akash-systems-uses'
source_type: video-transcript
publication: 'Semi Doped (Vik Sekar & Austin) — NEW EPISODE podcast transcript'
title: 'NEW EPISODE: Why Akash Systems Uses Diamonds to Cool GPUs'
published: '2026-12-08 (Gmail message 1a256d3f656a3d46)'
speakers: 'Vik Sekar (Semi Doped / Vik''s Newsletter / SemiExponent); Austin (Semi Doped co-host, intro only); Felix Ejeckam (founder, Akash Systems)'
source_words_basis: '7,156 words: full post body from the subscriber email (episode blurb, sponsor reads for Crusoe and Meter, topic list and the lightly edited transcript); staged-file frontmatter excluded'
sponsorship: 'Crusoe is the presenting sponsor and Meter a supporting sponsor; neither is the guest. Akash Systems is private and the guest closes with a sales pitch (rentals, lease-to-own, free diamond sample)'
propagated_to: [NVDA, AMD, VRT, NVT, MOD, '000660', NBIS, SPCX]
---

# NEW EPISODE: Why Akash Systems Uses Diamonds to Cool GPUs

## Thesis Delta

Consensus prices AI thermal management as a facility-and-rack problem, in which value accrues to whoever moves heat away from the cold plate (the CDU, chiller and liquid-loop vendors behind [[Theses/VRT - Vertiv Holdings]], [[Theses/NVT - nVent Electric]] and [[Theses/MOD - Modine]]), while the junction-to-cold-plate path inside the server is treated as a fixed, Nvidia- and TSMC-owned envelope that sets a hard TDP; Akash Systems' founder argues instead that the thinnest layer in the stack, the interface between the GPU package and its heat sink or cold plate, is where a 10°C junction-temperature reduction is won, and that this headroom converts into tokens per second (he claims 2–4x on some open models once software pushes GPU–HBM transfers harder), into longer chip life (Arrhenius doubling per 10°C), and into the option to run servers at 120°F ambient with capped fans and no 'fancy liquid plumbing'. If even a fraction of that holds under independent benchmarking, the thermal bottleneck is partly an interface-materials problem rather than a pure facility-capex problem, which is a quiet substitute pressure on the air-and-chiller end of facility cooling for small inference deployments and a performance-per-GPU lever for every neocloud, but the evidence is entirely self-reported by a private vendor on a podcast, so we hold it as a hypothesis to test, not a datapoint.

The more durable read for the book is narrower. The episode confirms, from a materials specialist, that memory-to-GPU data movement is thermally gated in shipping code ("they have to respect a certain thermal limit of the chip"), which bears on the thermal-envelope framing already embedded in [[Theses/000660 - SK Hynix]] (Key Non-consensus Insight #2, MR-MUF as a thermal advantage) and on the HBM5 integrated-cooling roadmap Vik raises; and a founder with flight-qualified hardware in orbit says data centres in space need 'trillionaire level' capital and that Akash has no active effort there, which sides with the [[Theses/SPCX - SpaceX]] framing of orbital compute as option value rather than near-term pipeline.

Conviction-trigger touches (flag only, for `/sync` to assess): none fire. Nearest misses: (1) VRT → CLOSE if NVIDIA announces DGX-integrated thermal management; Akash is a third-party retrofit through OEMs (MiTAC, Supermicro, one unnamed OEM via UBB boards), not Nvidia internalising thermal, so the trigger is untouched. (2) 000660 → HIGH clause on a qualified EMC source 'at production thermal envelope'; the source says nothing about HBM materials, so no touch. (3) [[Theses/NBIS - Nebius Group]] → LOW if AI-cloud adj. EBITDA margin compresses below 35%; a cheaper-per-token interface retrofit would help neocloud unit economics, but nothing here is NBIS-specific. (4) [[Theses/NVDA - Nvidia]] carries no `## Conviction Triggers` section (no triggers to test); [[Theses/AMD - Advanced Micro Devices]] triggers are benchmark/allocation-based and untouched. No conviction or status change is implied.

## Summary

Vik Sekar hosts Felix Ejeckam, founder of Akash Systems, for roughly 6,500 words of lightly edited transcript, preceded by a short intro from co-host Austin; the post blurb promises an 'Austin and Vik debrief' that does not appear in the emailed transcript, so the only analysis in the text is Vik's questioning. Felix explains that Akash (Sanskrit for 'sky') started in space, where a near-perfect vacuum of 'something like 10^-13 Torr' removes convection entirely, so heat has to leave the transistor by solid-state conduction; the company's answer was synthetic diamond, which Felix puts at about 2,000 W/mK, 'about five times' copper, grown directly on gallium nitride to build power-amplifier MMICs for satellite radios. He says Akash has 'half a dozen' satellite radios in orbit and that the radios are the fastest ever made in that form factor, work he says was done with DARPA, the Navy and NASA contracts and is covered by 'dozens of patents' on growing diamond on GaN without damaging the GaN.

The middle of the episode is the manufacturing and integration mechanism. Diamond is grown by chemical vapour deposition: methane is cracked in a microwave-plasma chamber, hydrogen is pumped away, and carbon deposits on a silicon substrate, with substrate temperature setting where the film lands between single-crystal diamond and graphite; Akash deliberately targets the defect-rich polycrystalline regime that still conducts 1,900–2,000 W/mK, because, as Felix puts it, gemstone clarity is what makes diamond expensive and electronics 'don't care about the defects'. The silicon is then removed, leaving a free-standing, unpolished wafer of diamond. For GPUs there is no growth step: Akash bonds free-standing diamond into the existing stack using proprietary materials 'above and below' that solve diamond's chemical inertness ('if you were to put a piece of glue on this, it wouldn't stick') without adding thermal resistance, without changing stack height, and without using cost-prohibitive 'unobtainium'. Operationally, Akash receives fully assembled servers from OEMs (MiTAC Computing and Supermicro, with more to be added), opens them, removes the heat sink or cold plate, inserts the diamond, refits the original cooler and reassembles; a further OEM ships UBB boards for Akash to modify. Felix says every server ships with a three-year warranty and that the diamond never needs replacing, unlike gaming-PC thermal paste.

The performance claims are where the investment content sits, and where the evidence is thinnest. Felix says Akash has shown a 10°C reduction in chip temperature, which by the Arrhenius relationship doubles chip lifetime, and that the larger prize is in software: because shipping code throttles GPU–HBM data movement to respect a thermal limit, a 10°C wider envelope lets developers move data more aggressively, which he says has produced 'anywhere from 2 to 4x increase in the tokens per second' depending on model, along with longer context lengths, on open models 'whether it's Kimi K3, or some of the other larger models'. He adds that some models run on diamond-equipped GPUs but not on non-diamond ones, that servers have kept producing tokens at 120°F ambient where a stock server throttles, and that capping fan speeds trades the headroom for lower noise, which he says draws inquiries from metropolitan sites constrained on noise. Akash uses that headroom commercially by hosting customers' GPUs in its own rooms without liquid plumbing or expensive air conditioning, and says it therefore charges a better $/GPU-hour; it also works alongside liquid-cooled systems, where it says chip temperature still falls.

The closing segments widen the frame. Vik and Felix agree diamond is not a substitute for air or liquid cooling, because the heat still has to be ejected from the system; it moves heat out of the junction faster into whichever loop is downstream. On data centres in space, Vik cites US mid-term-election opposition to terrestrial builds and says Google has put 'one or four' Hopper GPUs in orbit, but Felix says Akash is 'trying to keep up with demand on Earth', has no active space-compute effort, and that the field needs near-'trillionaire level' capital. Vik raises integrated cooling blocks in HBM5 roadmaps ('heat path block', 'ICE'), and Felix answers in general terms that diamond has a role wherever semiconductors are pushed to their thermal limit, adding that customers will immediately consume any headroom Akash creates, which is 'good for business'. The episode ends with the commercial menu: two-to-three-year rentals, lease-to-own, outright purchase with white-glove installation (servers hand-delivered in the Bay Area days earlier), and on-premise sovereign deployments for law and accounting firms.

## Framework / Mental Model

**Felix's heat-path framing: where thermal value is captured in a GPU server.** The episode does not name a framework, but it applies a consistent three-layer model of heat removal that can be re-applied to any thermal vendor:

| Layer | Definition (per the episode) | Physics | Who owns it today | Akash's claim |
|---|---|---|---|---|
| 1. Junction / die | Heat generated in the transistor; 'phonons' interfering with electrons | Conduction inside silicon | Chip designer and foundry (Nvidia, AMD, TSMC packaging) | Untouched: 'We're not affecting the very complex circuitry' |
| 2. Interface / spreader | The material between the package and the heat sink or cold plate | Solid-state conduction; limited by the worst material in the stack | OEM-chosen thermal interface materials and lids | Replace with free-standing diamond (~2,000 W/mK) bonded with proprietary adhesion layers |
| 3. Rejection | Heat sink, cold plate, CDU, fans, chillers that eject heat from the system | Convection (air or liquid) | Facility and rack vendors (Vertiv, nVent, Modine, Schneider) | Complementary: 'That part never goes away' |

Methodology as applied in the episode: (a) find the layer with the lowest thermal conductivity on the path from junction to coolant; (b) insert the highest-conductivity material that can be bonded there without changing stack height, safety, cost structure or warranty; (c) convert the resulting junction-temperature drop into whichever output the customer values most, choosing between throughput (aggressive software scheduling of GPU–HBM transfers), lifetime (Arrhenius), ambient tolerance (hotter rooms, no air conditioning), or acoustics (capped fans). The same junction-temperature delta can only be spent once, which is the point Felix concedes when he says customers will 'take the performance right to the limit again'.

## Evidence

All figures are single-source claims by Akash's founder on a sponsor-supported podcast; no independent benchmark, baseline configuration, customer name or revenue figure is given.

| Claim | Value | Tag |
|---|---|---|
| Synthetic diamond thermal conductivity | ~2,000 W/mK (1,900–2,000 in production regime) | [1×: Felix Ejeckam, Semi Doped] |
| Multiple vs copper | 'about five times' / 'four, five times' | [1×: Felix Ejeckam, Semi Doped] |
| Vacuum in orbit | ~10^-13 Torr | [1×: Felix Ejeckam, Semi Doped] |
| Akash satellite radios in orbit | ~6 ('half a dozen') | [1×: Felix Ejeckam, Semi Doped] |
| Satellite radio power range | few watts to kilowatts | [1×: Felix Ejeckam, Semi Doped] |
| Satellite radio architecture | 3 boards (diamond PA board, CPU, DAC); iPhone-sized box | [1×: Felix Ejeckam, Semi Doped] |
| GaN-on-diamond IP | 'dozens of patents'; DARPA, Navy, NASA contracts | [1×: Felix Ejeckam, Semi Doped] |
| GPU junction temperature reduction | ~10°C ('in other cases, it's a little bit less') | [1×: Felix Ejeckam, Semi Doped] |
| Chip lifetime effect | 2x per 10°C reduction (Arrhenius) | [1×: Felix Ejeckam, Semi Doped] |
| Token throughput uplift | 2–4x tokens/s, model-dependent (open models incl. Kimi K3) | [1×: Felix Ejeckam, Semi Doped] |
| Ambient temperature tolerance | up to 120°F (~49°C) without throttling | [1×: Felix Ejeckam, Semi Doped] |
| Warranty | 3 years on all servers | [1×: Felix Ejeckam, Semi Doped] |
| Rental term offered | 2–3 years; also lease-to-own and outright sale | [1×: Felix Ejeckam, Semi Doped] |
| Named OEM partners | MiTAC Computing, Supermicro; one unnamed OEM ships UBBs | [1×: Felix Ejeckam, Semi Doped] |
| Named GPU vendors integrated | Nvidia and AMD GPUs; AMD referred to as a partner | [1×: Felix Ejeckam, Semi Doped] |
| Google GPUs in orbit (host aside) | 'one or four' Hopper GPUs | [1×: Vik Sekar, Semi Doped] |
| Space-compute capital requirement | near-'trillionaire level' | [1×: Felix Ejeckam, Semi Doped] |
| Thermal-limit horizon | heat problem persists ~50 years | [1×: Felix Ejeckam, Semi Doped] |

| Not disclosed | Why it matters |
|---|---|
| Baseline for the 2–4x token claim (air- or liquid-cooled; throttled or not; same software stack or not) | Determines whether the uplift is from diamond or from re-tuned software on a previously throttled box |
| Whether diamond sits on bare die or above a lid/IHS | Vik asked directly; Felix answered with the OEM teardown process instead, so the interface position is unconfirmed |
| Cost per GPU or per server for the diamond retrofit | The cost-structure claim ('in line with industry cost structures') cannot be checked |
| Volumes, customers, revenue, wafer capacity | No sizing possible |
| Whether Nvidia qualifies or endorses the retrofit | Warranty is the OEM's three-year term, not an Nvidia qualification |

## Contradiction Check

**[[Theses/VRT - Vertiv Holdings]] (tracked, not held) and the facility-cooling cohort ([[Theses/NVT - nVent Electric]], [[Theses/MOD - Modine]], [[Sectors/Data Center Power & Cooling]]).** The headline claim, 120°F rooms with capped fans and no liquid plumbing or expensive air conditioning, reads as a substitute for facility thermal capex, which would cut against the VRT §Key Non-consensus Insights premise that power-plus-cooling integration is the binding margin driver; but Felix concedes the heat still has to be rejected and that Akash also sells into liquid-cooled stacks, so at hyperscale the honest read is complementary, with substitution pressure confined to small inference rooms and enterprise on-premise deployments where Vertiv-class liquid loops were never the sale. The VRT Outstanding Question on NVIDIA vertical integration of thermal management is not advanced: Akash is a third-party retrofit through OEMs, and the more probable path, if the interface layer proves valuable, is that Nvidia, TSMC packaging or the OEMs absorb the material spec themselves, which is the VRT CLOSE-trigger logic applied one layer closer to the die. No VRT trigger is touched.

**[[Theses/NVDA - Nvidia]].** Mostly orthogonal to the moat case and low signal. The one useful datapoint is the claim that shipping inference code throttles GPU–HBM transfers to respect a thermal limit, which, if true, makes the junction-temperature envelope a binding constraint on realised tokens per GPU and therefore a lever on the §Key Metrics tokens-per-watt framing; the counterweight is the base rate, since a 10°C junction delta on a modern GPU usually buys single-digit percentage clock or boost headroom, and a 2–4x throughput claim is far outside that reference class unless the baseline was heavily throttled or the software was re-tuned at the same time. NVDA has no `## Conviction Triggers` section to test.

**[[Theses/000660 - SK Hynix]] (held, Full).** Directional support for the thesis assumption that thermal envelope, not just bandwidth spec, gates realised HBM utilisation, which is the substrate of Key Non-consensus Insight #2 (MR-MUF's thermal and warpage advantage) and Outstanding Question Q2 on MR-MUF at 20-Hi thermals. Vik's aside that HBM5 roadmaps carry integrated cooling blocks ('heat path block', 'ICE') matches [[Research/2026-10-03 - 000660 - Samsung HBM4E Interposer Heat Cooling - news]] and [[Research/2026-09-03 - 000660 - Samsung HBM5 CUBE vs HBM4E Roadmap - news]], but nobody names which vendor uses which design, and Felix does not claim diamond is in any HBM roadmap. No falsifier is touched; this is a confirm-priors datapoint of low weight.

**[[Theses/NBIS - Nebius Group]] (held, Full) and [[Sectors/Neoclouds & GPU-as-a-Service]].** Akash is quietly a micro-neocloud, renting diamond-cooled GPUs on two-to-three-year terms from rooms without liquid plumbing or expensive air conditioning, and claiming a better $/GPU-hour on the avoided cooling cost. That challenges, at the margin, the neocloud bull narrative that scale in power and facility build is the cost moat (the same argument Crusoe made in [[Research/2026-12-02 - NBIS CRWV NVDA 000660 SNDK - Semi Doped Beyond GPU Rental Crusoe Managed Inference MemoryAlloy - video-transcript]]), but only for small-batch enterprise and sovereign on-premise demand that NBIS is not chasing. If the throughput claim survives benchmarking, the more relevant implication is that NBIS's own server design (custom racks, own DCs) could adopt an interface-material upgrade to lift tokens per GPU, which would support rather than threaten the AI-cloud adj. EBITDA margin LOW trigger threshold. No trigger is touched.

**[[Theses/SPCX - SpaceX]] (tracked).** Supports the thesis framing that orbital datacentres (Starmind AI1) are option value, not 2027 pipeline. A founder whose company has flight-qualified thermal hardware in orbit, and who would be a natural supplier, says Akash has no active space-compute programme and that it 'requires a tremendous amount of capital', at near-'trillionaire level'; the vacuum-conduction physics he describes is also why orbital compute is radiator- and mass-gated. This is consistent with the thesis, not a challenge; no SPCX trigger is touched.

**[[Theses/AMD - Advanced Micro Devices]].** AMD is cited as an integration partner whose GPUs Akash retrofits; nothing bears on the MLPerf, take-or-pay or CoWoS allocation triggers.

**Low-signal caveat.** Every quantitative claim comes from the founder of a private company selling the product, on a sponsor-supported show, with no baseline, no named customers and no third-party benchmark; the most important technical question (bare die or above the lid) was asked and not answered. The honest read is that this source mostly confirms priors (thermal remains a binding constraint and heat rejection never goes away) and challenges only the implicit assumption that the junction-to-cold-plate interface is a solved, commoditised layer.

Mental-model triggers (for `/sync` to assess; hypotheses, not verdicts):
- [[Mental Models/Industry - Semiconductors]] #8 · architecture transitions remap the bottleneck location — Akash argues the binding thermal constraint is migrating from heat rejection (facility) to the junction-to-cooler interface as power density rises; test against whether Nvidia or TSMC respecify the interface material in Rubin-class packaging.
- [[Mental Models/Industry - Semiconductors]] #2 · qualification-gate monopolies — a three-year OEM warranty and OEM teardown partnerships are a qualification proxy, but Nvidia qualification is absent; the gate is not yet passed at the layer that matters.
- [[Mental Models/Lens - Value Layer Monopoly]] §2 · layer-renter masquerading as layer-owner — Akash's GPU business depends on opening other OEMs' servers; if the interface layer has value, the die owner or OEM can internalise it, so any future public comp in chip-level thermal materials should be screened on this disqualifier.
- [[Mental Models/Generalist - Overview]] [G-10] · base rates and the outside view — a 2–4x tokens/s uplift from a ~10°C junction delta sits far outside the reference class for thermal-headroom gains; treat as inside-view until independently benchmarked.
- [[Mental Models/Generalist - Overview]] [G-14] · Jevons paradox — Felix's own claim that customers immediately spend the headroom ('take the performance right to the limit again') is the Jevons mechanism applied to thermal budget, supporting the sector-level view that cooling demand scales with, not against, efficiency gains.
- [[Mental Models/Industry - Semiconductors]] · S-curve location — diamond thermal interfaces for GPUs are pre-chasm (two named OEMs, no disclosed volumes), a binary outcome distribution where the investable read-through is on incumbents, not the entrant.

Weak-match and macro context for `/sync` review: [[Sectors/Compute & AI Compute Accelerators]], [[Sectors/DRAM & HBM Memory]], [[Macro & Technology/Datacenter Power Supply Chain - Bottlenecks to 2030]], [[Macro & Technology/AI Supply-Demand Considerations to 2030]].

## Source Excerpts

> Felix: "This is a lab-grown diamond that we grow in the lab. This is all carbon, and the thermal conductivity is about five times faster than the next best material, that being copper ... This is about 2,000 W/mK."

> Felix: "Today we have half a dozen satellite radiocoms orbiting the Earth today and all of that has this very, very unique piece of material, synthetic diamond."

> Felix: "We're quite happy if it is full of defects. All we want is for the thermal conductivity, the packing of these carbon atoms into diamond to be as high as possible. So, that's a very important distinction, because that enables us to keep the cost low."

> Felix: "What is challenging with diamond is how to integrate it with electronics. This material is very inert. It doesn't like to react to anything. It doesn't like to stick to anything."

> Felix: "We receive these servers from them, fully assembled. Then we open the server. Then we remove the cooling stack above the GPU. In some cases that's a heat sink. In other cases it's a cold plate. And then we insert our technology."

> Felix: "So all of our servers ship with 3 years warranty without fail."

> Felix: "Because these chips run cooler, the Arrhenius equation tells us that we're doubling the lifetime of these chips every time we reduce it by 10°."

> Felix: "The way the code is written today, they're respecting, they have to respect a certain thermal limit of the chip. But because we now have a new envelope of temperature, you know, roughly 10° in most cases, in other cases, it's a little bit less, it means that if I'm writing code to move data back and forth, I can be super aggressive."

> Felix: "Depending on the model, we've seen anywhere from 2 to 4x increase in the tokens per second because of the diamond."

> Felix: "We've gone up to 120°F, and these GPUs will continue to put out tokens, whereas a non-diamond will throttle."

> Felix: "We'll put it in a room, in our data center room, where there's no fancy liquid plumbing, there's no expensive air conditioning to cool it down ... we can charge a lot better dollars per GPU hour to the customer."

> Vik: "So your diamond cooling is not a substitute for air or liquid cooling ... The heat has to be ejected out eventually." Felix: "That is correct."

> Felix: "We don't have an active effort in trying to facilitate, quite frankly we're trying to keep up with demand on Earth ... I think you really have to be close to, you know, trillionaire level status to be able to play well there."

> Felix: "What everyone's going to very quickly rush to do is to take the performance right to the limit again ... So it's good for business, I will candidly say that."
