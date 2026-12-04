---
title: 'Marvellous Value Destruction'
subtitle: 'Worst merger ever?'
publication: Irrational Analysis (irrationalanalysis.substack.com)
author: Irrational Analysis
post_date: '2026-11-03T07:48:52Z (2026-11-03 18:48 AEDT)'
audience: everyone (free full text; Substack API audience=everyone, no paywall marker)
canonical: 'https://irrationalanalysis.substack.com/p/marvellous-value-destruction'
fetched: '2026-11-05 ~13:34 AEDT via Substack public API body_html (tokened open.substack.com page also fetched, 286 KB)'
source_words: 1054 (prose body only; excludes the 82-word standard disclaimer, image markdown, and the image-text appendix below)
---

## Standard disclaimer (boilerplate, not counted)

* Irrational Analysis is heavily invested in the semiconductor industry.

    * Positions will change over time and are regularly updated.

  * **Opinions are authors own and do not represent past, present, and/or future employers.**

  * All content published on this newsletter is based on **public information and independent research** conducted since 2011.

  * This newsletter is not financial advice and readers should **always do their own research before investing in any security.**

  * Feel free to contact me via email at: _irrational_analysis@proton.me_

## Post body (full prose)

It is said a picture is worth a thousand words. 

# Contents:

  1. Deal overview slides. (steelmanning)

  2. Conspiracy Corner

     1. Why would Matt Murphy want this?

     2. Why would Michale Hurlston want this?

  3. Good engineers do not tolerate incompetent management.

  4. I have no idea what I’m doing.




* * *

# [1] Deal overview slides.(steelmanning)

There is ZERO integration in ELSFP case.

For uVCSEL NPO/CPO, yes I will admit there is quite a bit of integration and co-design opportunity. 

This is generic BS slide. What could be interesting is a co-designed Marvell DSP firmware that works in tandem with OCS control-plane software. One of the big problems with OCS is that switching requires full link retraining/bringup. Thus, the switching speed of the OCS itself is irrelevant. 

There exist clever ways to reduce link retraining time or maybe even avoid it altogether. Doubt they will figure this out but lets see.

On the transceiver side, there is a small amount of co-design that can be achieved between EML, DSP, Driver, and TIA. Emphasis on small. Impedance matching and careful package design are always needed. In theory this should be simpler in the combined company but Marvell management is so inept that Innolight will almost certainly out execute them anyway.

* * *

Which brings to the obvious question I feel is not highlighted well enough. There is no mention of Lumentum’s transceiver business (Cloudlight) getting spun out. What the fuck are Innolight, Eopto, Accelink, AAOI, and friends thinking about this deal. Anyone here think they are happy seeing Marvell compete with their own customers? All of them are going to move business to Broadcom/Credo/Semtech/Macom. Coherent was always in an interesting position of fragile neutrality but this is probably a bridge too far. 

# [2] Conspiracy Corner

I don’t know why this is happening. Writing every theory I can think of. 

## [2.a] Why would Matt Murphy want this?

  * He want’s Marvell to become like Broadcom.

    * Broadcom has internal InP (EML + CW) and GaAs (VCSEL).

  * Nvidia and/or Google want a stronger Marvell to weaken Broadcom.

  * He realized he has no lasers to be the second source optical engine provider for AMD (Ayar Labs primary source) and YOLO into this deal.

  * Celestial has failed so might as well collect the last few optical components he did not have in the portfolio before all the talent leaves.

  * He sees traditional optical DSP at the peak (due to NPO/CPO) and wants to M&A his way out of this problem.

  * He wants to convince Nvidia or AMD to buy the combined Marvell+Lumentum in 2028? 




## [2.b] Why would Michale Hurlston want this?

  * He thinks this is the top for optics and wants out.

  * He is a dealmaker and already made so much money he does not care and wants out.

  * He does not know how to build a moat for Lumentum going forward.

    * Public talk about Lumentum wanting to buy a silicon company a month or two ago.

    * Public comments to investors where he seemed unsure how to differntiate OCS with software.

  * He thinks the Chinese are going to figure out 300+ mW laser (-150 dBc/Hz RIN, < 1 MHz linewidth) within the next 12-18 months.

    * YJ semi figured it out but they are small and Nvidia bought all thier supply immidatly anyway.

    * If one of the big players figure it out, Lumentum’s highest margin (80-90%) products get crushed.

    * Clearly Hurlston knows something I don’t. 




# [3] Good engineers do not tolerate incompetent management.

What makes me very angry about this situation is I know what the end state is.

Remember when Marvell bought Innovium?

Switch startup. Pissed away all the potential. I have heard legendary horror stories from ex-Innovium refugees on how incompetent Marvell management is. They all left, went to Upscale AI, Astera Labs, MatX, and Broadcom mostly.

That is why Matt Murphy had to buy Xconn. All of his switching talent fled.

I know several very senior engineers at Celestial who DESPISE Marvell management and describe these fools as clueless and utterly incompetent. They were counting down the days to last RSU grant but given the stock implosion maybe they just leave early lol.

**Highly motivated, skilled engineers do not tolerate incompetent management. They leave.**

Marvell is widely ridiculed in engineering circles. There is a diaspora of engineers who have left to Credo, Astera Labs, Nvidia, Broadcom, and a long list of startups. These people all talk shit about their former employer. Matt Murphy, Chris Koopmans, and Sandeep Bharathi are regularly called out by name as idiots.

Marvell customers routinely trash talk them. I shit you not, I have heard from 4 seperate sources that Marvell botched Ara 1.6T DSP so badly they had to pay fines to Innolight. If there was not such a critical shortage, Marvell DSP revenue would be imploding right now. Once the shortage lets up a little, everyone seems to be planning to dump Marvell DSP.

On the custom ASIC side, both Anthropic and OpenAI silicon teams think Marvell is a joke. Totally unviable.

MatX dumped Marvell in favor of Broadcom even though Marvell was a strategic investor. That is how shit Marvell is. Real custom silicon projects don’t go to Marvell, it’s mostly the stuff Broadcom passed on lol.

Engineers who respect themselves choose to leave Marvell and take their talents elsewhere. If this deal goes through, all the engineering advantages Lumentum has will be pissed away by the incompetent clowns who run Marvell.

# [4] I have no idea what I’m doing.

Should have sold the last of my Lumentum at $1000 right after the deal leaked to the press and stock popped after hours. Idiotically decided to hold on until November 24th long-term capital gains tax and shorted Marvell as a hedge. It softened the blow slightly. Did the math and this tax-driven mistake has cost me $100K so far. 

Presently sitting of $360K in cash in checking account in preparation for this quarters tax prepay.

Not sure what to do about Lumentum to be honest. Maybe I should hold and wait for a bounce. Or maybe hold to run an activist campaign just to torture Matt Murphy.

You may think I am an idiot. Well I am an idiot. But at least I am a transparant idiot.

I hate you Matt Murphy.

Hundreds of former and current Marvell employees think you are a simpleton. They regularly shit on you.

## Appendix: text and figures visible in the post's images (transcribed by ingest agent, not counted in source_words)

1. Opening meme (Murphy holding a gun over a slumped "Lumentum"; caption "Why would investors do this?"). Ticker overlays: LITE NASDAQ 684.40, -156.30 (-18.59%); MRVL NASDAQ 171.41, -24.99 (-12.72%).
2. Deal deck slide 14 "Optical tomorrow – CPO, Scale-in" (Marvell + Lumentum): scale-up XPU and switch packages ringed with PIC/EIC tiles fed by UHP lasers in ELSFP modules; scale-in XPU with an optical I/O engine (VCSEL array, PD array, EIC). Callouts: "Integration is critical to achieve bandwidth density, latency, and power requirements" (circled in red by IA); "Extreme co-design accelerates time-to-market and reduces risk for customers". Banner: "Pre-validated optical engines + highly reliable lasers enable next-gen AI connectivity".
3. Deal deck slide 15 "Covering all networking use-cases": Network Switching (electrical domain: hyperscale scale-out, low-latency scale-up, expanding cloud networking) + Optical Switching (optical domain: lower-power optical spine, more resilient AI fabrics, reconfigurable connectivity). "Additive TAMs, Topology Agnostic, Supports All Customer Architectures": scale-across (distributed DCs), scale-out (data center), scale-up (rack/multi-rack), scale-in (package/tray).
4. Deal deck slide 16 "Complete heterogeneous platform for optical connectivity": SiPho (waveguides, optical transmitters, receivers), SiGe (HBTs, high-frequency RF front-ends), InP (lasers, modulators, detectors), GaAs VCSEL; CMOS at centre; "Co-designed in system and in package"; "Fully integrated, process agnostic, foundry ready and future proof". IA cartoon caption: "I caught all the photonic modulators! Surely now I can get a CPO/NPO customer other than second-sourcing Ayar Labs for AMD?"
5. Deal deck slide 9 "Marvell's strategic M&A supercharging organic execution" (Strategic foresight / World-class integration / Destination for talent / Robust value creation). Undisturbed MRVL share price at each announcement: $10 (11 Jul 2016, Murphy became CEO), Cavium $18, Aquantia + Avera Semi ~$24, Inphi $40, Innovium $61, Celestial AI ~$90, XConn (no price shown), Lumentum ~$252 (undisturbed 28 Oct 2026); "~25x increase in Marvell share price over the last decade". IA circles Innovium, Celestial AI and XConn in red.
6. Reposted image from IA's OCP 2026 coverage: Marvell 400G/lane demo on an oscilloscope with "Waveforms (Average): 8" circled; overlay "Waveform averaging is cheating"; Marvell logo with tagline struck through and replaced by "Incompetent Cheaters". Results panel: RLM ~0.856, TDECQ shown greyed as "?2.10 dB". Bullets: eyes ugly with clear linearity issues, especially the bottom eye; RLM catastrophically fails spec of 0.95; TDECQ so bad the oscilloscope cannot measure it (grey text and question mark).
7. "I Don't Know What I'm Doing" dog meme.
8. IA brokerage screenshot: Net account value $929,960.57; day's P&L +$4,235.13 (+0.46%); open P&L +$211,269.72 (+28.72%); market value $946,856.49; cash balance -$16,895.92.
9. IA positions screenshot "My Positions (4)": LITE last $686.75 / avg $230.25, open P&L +$228.25K (+198.26%); SMTC last $121.75 / avg $127.25, -$13,742.48 (-4.32%); BE last $199.28 / avg $201.44, -$3,244.98 (-1.07%); CBRS last $96.49 / avg $180.01, -$83.52 (-46.40%). No MRVL short visible in this view.
10. IA P&L overview, range 01/01/2026-11/02/2026: P&L +$545,021.10 (+51.61%) vs SMH +41.15%; YTD realized P&L +$886,763.00; YTD dividends -$162.85.
