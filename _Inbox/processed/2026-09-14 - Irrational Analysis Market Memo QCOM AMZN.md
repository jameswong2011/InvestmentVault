# [Market Memo] Qualcomm/Amazon, Apple C2 Modem, Credo uLED 30M Claim, Cerebras I/O Conspiracy Theory

Irrational Analysis

Sep 14, 2026

- Irrational Analysis is heavily invested in the semiconductor industry.
  - Positions will change over time and are regularly updated.
- **Opinions are authors own and do not represent past, present, and/or future employers.**
- All content published on this newsletter is based on **public information and independent research** conducted since 2011.
- This newsletter is not financial advice and readers should **always do their own research before investing in any security.**
- Feel free to contact me via email at: *irrational_analysis@proton.me*

---

How was everyone’s weekend?

This is a rhetorical question. I don’t actually care about your weekend. More of an excuse for me to share about mine.

Twitter had a mini-meltdown while I was busy catching up on work. My thoughts on the “slow down AI” conversation are as follows:

And David Sachs wrote an absolute gem that I 100% agree with.

Let’s just say I have rather extremist political views and opinions on human nature.

Also enjoy history a lot. Don’t really talk about that much because the historical events that interest me are rather dark and off-putting.

For other/normal people.

Do not fear AI. Fear your fellow human and the horrors we will inflict upon each other and ourselves.

It’s ironic how much time and effort these cultists spend trying to understand AI when they clearly don’t understand themselves or the people around them.

---

Anyway, let’s talk about some interesting side-topics. The “market memo” format is low-effort filler garbage in-between real projects. It only takes me an hour or two to write these shitposts comprised of minor topics that are too large for a Tweet but too small for real effort.

# Contents

1. Qualcomm/Amazon Deal
2. Apple C2 Modem
3. Credo uLED 30-meter Claim
4. Cerebras I/O Conspiracy Theory

---

# [1] Qualcomm/Amazon Deal

Many people have pinged me on this so let me just publicly repeat teh same answer.

This deal is likely for backend physical design services with some SerDes IP (Alphawave) bundeld.

Additionally I assumed an 800G DSP built on SF4X because TSMC-based optical DSP is in critical shortage. Heard that the project is actually for coherent lite DSP and was underway before Qualcomm bought Alphawave.

Alphawave/Qualcomm is the only entity with good 112G SerDes on SF4X which is an asset given the critical shortages. Their 224G has never shown evidence of functioning but surely they will get it together soon.

Funny story, a long time ago AWS blacklisted Alphawave after Tony did something to them on N7. Alphawave has a long history of scummy behavior. If you know you know.

Anyway this deal is fine. Margins likely to be low. Much lower than the Apple modem margins this revenue is attempting to replace and the QTL revenues that are definitely going to be in jeopardy early next year.

Apparently this deal was already in Qualcomm’s financial guidance. This makes me think they timed the press release to try and drown out Apple modem news.

# [2] Apple C2 Modem

Frankly I am very surprised they got mmWave support in time for the QTL licensing cliff. **This has massive implications and is very under-covered.**

My original theory was Apple would get a temporary waiver from Verizon to launch one year worth of iPhones without mmWave support in the USA.

Verizon by now should have fully-deployed the C-band they bought back in 2021. As long as only one year worth of iPhones without mmWave hit the networks, it would be fine. My expectation was a compromise solution enabling mmWave Apple modem to launch next year.

The fact that Apple is ahead of schedule is quite surprising. They are fully-self sufficient now and can attack Qualcomm with little to no repercussion.

It seems that Apple kept this under wraps and surprised Qualcomm management last month or so.

Original plan was for 20% share to Qualcomm this year. At the last-minute that got slashed to low single-digit, likely only because of contractual obligations. Minimum order volume and such.

Things are gona get spicy in April 2027.

# [3] Credo uLED 30-Meter Claim

Credo was at the recent Goldman Sachs TMT conference in SF. Sadly I was unable to attend given busy with dayjob and trying to keep enough goodwill with my manager to take 4-days PTO for OCP.

Credo CEO made claims that are nonsense at the conference.

Set aside my virulent hatred of micro-LED.

Even after fixing several un-fixable problems, uLED runs into massive chromatic dispersion and modal dispersion issues that limit reach.

There is no way they have 30-meter working at all, let alone reliable. I call bullshit on this.

Apparently Credo is going to have a demo at OCP. Really want to go and dedicate at least half an hour interrogating them.

No amount of DSP can make uLED work at 30-meter.

MAYBE 10 meter.

30 meter is such bullshit. No fucking way.

# [4] Cerebras I/O Conspiracy Theory

Want to write about this separate from the giant parametric yield deep-dive.

In part because my previous phishing attempts have worked and I wana get even more info lol.

Before Hot Chips 2026, I was 70% confident that Cerebras on/off wafter I/O was a direct extension of the NoC.

After speaking with JP at the conference and seeing him try to bullshit me by pretending to not understand the question, I am now 100% confident.

Kinda kicking myself at not spotting this earlier. It was obvious from my own pictures.

The fact that this I/O is a parallel port and direct extension of the NoC explains a lot.

- Why Cerebras has been so defensive about I/O.
- Why improving the existing I/O has been effectively impossible.

Physically, I have no idea how they add these extra pads on two edges. Probably some post-wafer special process on top of TSMC N5. Custom metal stack maybe?

Regardless, what matters is the schematic-level implementation and that I know exactly what they are doing. NoC hits a buffer chain to drive it to the far-away pads.

With the new better cooling and power delivery, they doubled all the clocks.

The NoC clock and external I/O both doubled because they are one and the same lol.

Broadly speaking, a parallel port is many wires running at “the chips clock speed” while a serial port (SerDes) system uses far fewer wires but running much faster than the rest of the chip.

Let’s use ARM AXI as an example. This is a very popular and high-quality NoC IP.

Most people run their NoCs at say 1-2 GHz inside the chip. Then when interfacing with a SerDes macro, say 224G PAM4 (112 GHz), many AXI lanes connect to the digital interface of the SerDes macro.

Almost nobody trys to use their NoC (ARM AXI or custom) to drive off-chip communications. Paralell ports are very shoreline inefficient and have massive crosstalk issues.

Cerebras is the only modern example of parallel ports in…. any electronics lol.

If you have a really old home computer… you might spot a parallel port or two.

Even the ancient PS/2 port is serial.

So what Cerebras has for on/off wafer I/O is comically primitive. I would not be surprised if each lane runs at like 200 MHz and they DOUBLED it to 400 MHz in the CS-3 system.

Do the math on shoreline efficiency. It’s hilariously bad.

2 edges each at 21.5 cm = 43 cm

WSE-3 turbo (the good overclocked just launched one) total I/O = 2.4 Tbps.

So we are at 2.4/430 = 0.0056 Tbps/mm

Even a dogshit LR/VSR/XR SerDes can hit at least 1 Tbps/mm.

---

So what is Cerebras going to do about this? Well one of my many little birds sent me a tip. There is a concept of a plan.

[https://www.design-reuse.com/news/202530779-skyechip-advances-custom-interface-ip-engagement-with-cerebras-for-wafer-scale-ai-platforms/](https://www.design-reuse.com/news/202530779-skyechip-advances-custom-interface-ip-engagement-with-cerebras-for-wafer-scale-ai-platforms/)

Cerebras has partnered with this company I have never heard of to develop a custom interface IP. Although it’s not clear if they are gona serialize or try to make a much better NoC extension parallel port thing.

The I/O pads on the edges of the existing WSE seem insufficient compared to the NoC I/O between each reticle. They probably are only using a fraction of the existing NoC pins on the edge due to physical limitations on the buffer network.

**If anyone has more info please send me an email.**

- Curious on if they can utilize all four edges going forward or have to stick with two edges.
- Biggest question is if they are going to serialize or stay parallel.
- Existing NoC pin utilization on the edges would be nice to know.
- Existing NoC clock also nice to know.
- With more info, I could try to make a crappy guess as to what next-gen I/O speeds are reasonably possible.
