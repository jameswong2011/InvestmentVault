---
title: 'OCP Global Summit 2026: Irrational Recap'
subtitle: 'NPO, Slow-and-Wide, Analog (Semtech Analyst Day), Bubble Vibes'
author: 'Irrational Analysis'
publication: 'Irrational Analysis (irrationalanalysis.substack.com)'
url: 'https://irrationalanalysis.substack.com/p/ocp-global-summit-2026-irrational'
published: 2026-10-19
published_utc: '2026-10-19T01:23:36Z'
audience: everyone (free full text)
source_words: 7257
extraction: 'Substack /api/v1/posts body_html -> markdown; images/slides stripped (text only)'
---

# OCP Global Summit 2026: Irrational Recap

* Irrational Analysis is heavily invested in the semiconductor industry.

  + Positions will change over time and are regularly updated.
* **Opinions are authors own and do not represent past, present, and/or future employers.**
* All content published on this newsletter is based on **public information and independent research** conducted since 2011.
* This newsletter is not financial advice and readers should **always do their own research before investing in any security.**
* Feel free to contact me via email at: *irrational\_analysis@proton.me*

---

Too much to write about. Not even gona bother with an intro.

# Contents:

1. NPO // Open CPX

   1. Overview and Live Demos
   2. INTEGRATED LASER NPO IS A TERRIBLE IDEA
   3. Glorious Investor Presentation by Capital Group
   4. LightCounting Market Forecast
2. CPO + OCI-MSA
3. LPO
4. Slow-and-Wide

   1. Credo Capitulation
   2. LightXcelerate
   3. Avicena Teaser
5. 224G/lane (1.6T) AEC
6. 448G Not Looking Great (OIF Workshop + S-param Tour)
7. Scale-Across (Coherent Optics, Ciena, Linktel)
8. Astera Labs
9. Power (800V DC, voltage regulator tech, reliability, safety)
10. Storage Stuff
11. Expo Showfloor Crawl (stuff not in other sections already)

    1. Marvell Legendary Incompetent Cheating
    2. Macom
    3. Credo
12. Ayar Labs: Schrodinger’s ELSFP
13. Corning Magic Optical Connector
14. Point2 + AttoTude
15. Lumentum OCS Presentation
16. Eliyan
17. MISC Exotic

    1. Wavelength-Granular OCS
    2. QD Comb Laser (Quintessent)
    3. Alibaba Revival of Phase-Change Memory
18. Semtech Analyst Day
19. Bubble Vibes…

---

# [1] NPO // Open CPX

Last OCP (2025) the hottest topic was CPO. This year it was NPO, in the Open CPX format.

<https://www.opencpxmsa.org/wp-content/uploads/OpenCPX-Specification-v1.0.pdf>

Official spec is 78 pages and quite boring. Will cover it here for the section intro. Much more useful info was in OCP talks and expo show floor.

I like to think of this in terms of OSFP (8-lane) transceiver consolidation. So Open CPX is equivalent to 4 or 4.5 legacy transceivers. Not sure why the 4.5 option exists but whatever.

Type 1 is true NPO (connectors on package substrate)

Type 2 is lame NPO (connectors on PCB)

There is an option for integrated and external laser. I have a lot of opinions on this… but must contain myself a little.

For now just note the integrated laser version is at least 9 mm longer and at most 34 mm longer than the external laser version.

These connectors are so fucking expensive. I just know it from experience.

Standard coolant temp worst case is 50 C so makes sense for worst case to be 52 C.

40W worst case is pretty trash. Implies pj/bit of 5.6 to 6.3.

Personally I care about die-die (aka bump-bump) loss but I understand why standards orgs include die to socket spec. Margin of Open CPX is reduced by 4 dB compared to standard C2M style specs for regular/legacy transceivers.

You know how that 4 dB gap is closed? Semtech linear equalizers inside the CPX module. :)

My view is the most common split ration will be 1:8 (3x) for both ILS and ELS based systems.

One fiber/laser split into 8 lanes of 200G on the PIC using a 3-stage athermal MZI splitter with 3.5 dB insertion loss per stage.

These supply noise specs are kinda terrible. Places a large burden on the CPX module internal power tree to clean up the crap it receives from the host. Makes PCB real-estate inside the CPX module precious.

## [1.a] Overview and Live Demos

I went to Ciena’s booth and played with one of the connectors. It is… surprisingly robust.

My math sees 12-16 as the optimal. Will show block diagrams later.

That eye uses waveform averaging, a form of cheating. TDECQ above 2 dB is bad.

Here is their live demo at show floor.

Waveform averaging == cheating

I am going to have to call out several companies for pulling this bullshit.

Extinction ratio of 4.25 dB is decent. TDECQ of 2.41 dB is mediocre **while also being invalid due to waveform averaging**. Ideally this number **without waveform averaging** should be < 1.5 dB. Sub 2 dB is acceptable. Above 2 dB is bad. Above 3 dB is fail.

---

Next is Innolight/Terrahop.

**Just like Ciena, Inno/Terra used scope waveform averaging. This is a form of cheating.** **Any eye diagram that uses this setting is automatically invalid. Any TDECQ measurement with waveform averaging is automatically invalid.**

Extinction ratio of 2.9-3.1 dB is not great. I suspect they sacrificed the length and quality of their MZI modulators in favor of reducing loss induced by said modulators. There is a direct inverse relationship between ER and IL.

TDECQ of 2.8 to 2.9 dB is quite bad. Almost an outright failure according to official standards even after significant help from waveform averaging which invalidates the measurement anyway.

Their setup has optical power and clearly shows all fiber connector points. This allows me to back-calculate the laser power. :)

## [1.b] INTEGRATED LASER NPO IS A TERRIBLE IDEA

It is well established by public data that both CPO (external laser) and traditional transceiver failures (link flap + device dead combined) come from lasers.

In the Meta+Broadcom large scale CPO trial, the most common failure (link flap) mode was in the ELS electrical driver. Lasers are extrodinarily sensitive to current ripple and will easily mode hop if something polutes the driver.

Last year OCP had excellent data on this exact topic for traditional tranceivers.

Got into a debate with Andrew Schmitt of Cignal AI and it was very helpful. Appreciate Andrew taking the time to provide pushback and his own insights from many years of experience.

He is both right and wrong. Let me share our email follow-up discussion.

Let’s look at the OCP 2026 talk that I missed and Andrew Schmitt cited.

Andrew Schmitt’s argument was that this talk showed pulling the DSP out (LPO) made the link much better and this is true. His initial extrapolation that the DSP was the cast of these failures is wrong, but his second conclusion that minimizing the “amount of stuff” is **exactly right.**

InP lasers are stupidly sensitive to electrical noise/crosstalk in the driver and thermal noise from other hot stuff in the module. Especially hot stuff that fluctuates in temperature, placing pressure on the laser TEC PID control loop.

---

Now that it has been established that lasers are evil and the primary cause of link flaps in both ELS CPO and traditional transceivers, let’s take a look at the incredibly misleading and wrong slides from Terrahop/Innolight.

This slide pissed me off so much I had to point by point rebut it.

Red = they are completely wrong and intentionally misleading

Orange = they have some fair points but there are valid counterarguments

Green = they are correct

SiPho is reliable as long as you are not using GloFo process and have decent level of competence.

---

I have detailed modeling of both internal and external laser using their live demo and reasonable assumptions from past experience.

Ultra optimistic is me going out of my way to try and get 100 mW lasers to work. I absolutely do not think this is remotely realistic. The poor extinction ratio of the live demo makes me think they have already made major sacrifices to the MZI modulator design in an attempt to lower insertion loss.

In conversation with an Innolight employee, I expressed strong concerns of the link-flap risk of internal lasers in their Open CPX. There was a bit of a language barrier. He kept thinking I wanted to buy ELSFP from someone else and pair it with an Inno/Terra CPX.

Had to repeatedly tell him I wanted to buy everything from them. Willing to pay double for a version of Diablo that uses external lasers.

After texting someone, he responded that integrated lasers is ok because they have “four extra [redundant] lasers” inside Diablo.

**And that is a big aha moment. :)**

In my modeling, I see only the need for 4x discrete DFB in the ILS CPX, each of which are split x8 (3 stage splitter) on the PIC to get to the 32 lane density.

Four extra lasers means one cold spare for each active laser. These guys know the lasers are going to die and literally admitted this to me inadvertently.

There is a trick behind this. You are probably familiar with MZI modulators. The thing is, MZI is just a basic photonic structure. You can make lots of things with them. Filters and switches for example.

An MZI always has two inputs and two outputs. It’s just that in most cases, these are tied together. For a modulator, both inputs and both outputs are tied together respectivly.

For a switch or de-mux filter, you tie only one end together.

This failover MZI switch has maybe an insertion loss of 0.5 dB and trivial amount of heater/control tuning power draw. Its a clever trick to help with FIT but does nothing to help with link-flaps due to mode hop risk.

Also, this strategy makes the PIC much taller than it needs to be and requires double the active alignments, lenses, and isolators. Drives up cost a lot beyond the obvious “we need double the lasers now”.

---

**Overall I remain extremely bearish against integrated laser NPO/CPO.**

## [1.c] Glorious Investor Presentation by Capital Group

This presentation by Subu Subrahmanyan of Capital Group was excellent. Yes, he used Claude to make slop slides but the material and his delivery of said material was excellent. Of all the Claude-slop garbage slides I saw at the conference, this is the only one I choose to go out of my way and defend.

Admittedly I only care about layers 3-5 which is why I have massive volatility and drawdowns in my degen trading book.

My timeline is ~ 1 year ahead of his. You will see why in the OIF 448G SerDes section.

This idea of serviceable optics is stupid I hate it. LASERS NEED TO BE SERVICABLE. PIC AND DRIVE ELECTRONICS ARE RELIABLE. IF YOU WORRIED ABOUT FIBER DAMAGE/BURN/CONTAMINATION JUST USE A FIBER SHUFFEL AS A CONDOM.

## [1.d] LightCounting Market Forecast

LightCounting guy was basically calling the top of the bubble as it burst.

Presenter talked about how their original CPO number (~2018 publish) was completely wrong. This was because they did not consider backend at all. It was all based on frontend networking projections.

The point of a Venn diagram is to not duplicate stuff that goes in the middle…

NeoClouds are indeed captive Nvidia CPO “customers”.

SLOW AND WIDE. SLOW AND WIDE.

# [2] CPO + OCI-MSA

Not much here. NPO (Open CPX) stole the show.

There is often confusion between FIT (failure in time) and link flap. The former means device dead, the latter means an uncorrectable error in a packet forcing a re-tx.

OCI-MSA does not mandate a particular electrical channel or config. Spec is designed with ring modulators in mind but if you want to be stupid you can try to use MZI lol.

Guys… OCI is slow and wide. You are never going to run 400G direct-drive CPO. Literally opposite of your own roadmap…?

Optical modulators are limited by extinction ratio. Thus PAM4 is max practical modulation scheme. Forces gearboxing.

Electrically, I think 400G PAM4 is a non-starter. PAM6 is possible but my view is the cowards in standards bodies should just suck it up and goto PAM8. Trade the requirement for magic materials and connectors for a much heavier FEC to compensate for SNR penalty.

OCI gen2 doubles modulation speed while keeping wavelength the same. Gen3 almost certainly doubles wavelengths and moves to a 200GHz grid. This is my guess nothing is official.

# [3] LPO

Meta has a great presentation on LPO large scale test data.

Confused as to why they are not using de-coupled Tx FIR settings. The location of near-field reflections should be fairly consistent and depend largely on switch PCB and physical port.

I hate loopback testing. Does not account for PPM and jitter impairments properly. Artificially optimistic.

Again this does not count. PPM and jitter too optimistic in this setup.

Also means less thermal and electrical noise hitting the lasers and causing mode hops.

# [4] Slow-and-Wide

Slow-and-wide is defined as anything slower than 112G PAM4.

The idea is to use NRZ signaling at say 32-64Gbps per lane (uVCSEL, CW DWDM ring SiPho) or very slow (2-4 Gbps per lane) uLED.

From an electrical perspective, I am heavily biased towards 32-64Gbps per lane.

## [4.a] Credo Capitulation

For months I have been hearing rumors that Credo had given up on uLED and was pivoting to uVCSEL.

We finally got public confirmation of this capitulation.

Micro-LED got maybe two minutes of mention by Credo CEO in one slide. Rest of pres4entation was about how all of the PRODUCTS will be micro-VCSEL.

Literally what they demoed on the show floor will never be a product.

Bill made a great point that the long-reach SerDes used in NVL72 is very heavy. He said something to the effect of “truckload” or something. It’s true. Long-reach SerDes needs massive power burn on EQ and fine granularity Tx driver.

Another good point that power cost is more important than CapEx cost these days.

---

Here is the demo of the not-a-product uLED. Remember they are pivoting to uVCSEL and you will see why.

Let me zoom in to make this more clear.

This is unacceptably bad. 1e-6 pre-FEC BER and 1e-10 post-FEC BER. I asked a guy at the boot what FEC they were using. Maybe a simple 2-bit BCH? Turns out I guessed correctly. :)

Kinda cool you can see the uLED light bleed.

---

Overall I am very bullish Credo. Great companies realize when what they are working on is dead and pivot decisively. Good on Credo for recognizing their uLED is unviable and rapidly migrating to uVCSEL. Very excited to see the uVCSEL based slow-and-wide products from them both as a tech enthusiast and potential customer.

## [4.b] LightXcelerate

This is a uVCSEL startup. Unfortunately, their results are… quite bad.

You can see in the eye margin test (gray is excess margin), there is zero margin at 32G NRZ.

Their live demo was also bad.

There is no excuse for not getting a pattern lock. They also have the stupid fuzzy eye mode (no interpolation) enabled to try and make things look better.

Even after two layers of bullshit, it’s still fucking ugly.

## [4.c] Avicena Teaser

So… funny story. Avicena apparently reads this newsletter. A month ago, one of my finance friends pinged me and asked if I wanted to visit Avicena with them. My initial response was “are they aware of what I think of uLED…?”.

Apparently yes. This whole thing was Nigel Alvares (VP of product and marketing) idea. Assumed he was some mixture of suicidal and delusional.

Met him the day before the visit at Funda AI’s happy hour. Still was confused as to what madness made him think it was a good idea for me of all people to visit them and potentially write about them.

---

I went into this meeting has the #1 hater of uLED and left thinking… maybe Avicena has something. Towards the end I was sort of involuntarily grinning, thinking about how these guys had pretty good answers to almost every single line of (hostile) questioning I had. Believe me I was hostile for the first half of the meeting. Cut off people (CEO included lol) mid-sentence several times.

Strong opinions weakly held.

Unfortunately under NDA so I have no choice but to give them the writeup for pre-approval. No opinion changes but anything they want to strike and keep secret… well I have to cut it.

It was a fun ~90 minute meeting. There were like 10 people on their side. Technical people from all sub-disciplines, several co-founders, CEO, and of course the crazy person (Nigel) who set this up.

A lot of stuff was covered which is why the writeup will take at least 3 weeks. Probably need to go back and visit them one more time to follow up on a few things.

Again, under NDA but will give you some vague info.

* There was a very interesting discussion on electrical crosstalk that one of their engineers had great answers too. Complicated subject. Need to have a rather large dedicated section just on how DSP based SerDes works.
* Discussion on FEC and FEC striping was illuminating. (PUN INTENDED)
* Several interesting discussions on epi and fiber attach.
* They let me change the pre-FEC BER pass/fail threshold in their demo GUI and look at all the eye diagrams my black heart desired. Found some interesting patterns and tried to guess root cause with them.

Really excited for this one. If nothing else you will learn a lot about FEC algorithms. I have not covered that topic in proper depth and Avicena is the perfect vehicle for a mini-deep dive. FEC striping is quite important for Avicena.

# [5] 224G/lane (1.6T) AEC

Broadcom had a nice presentation on their version with Molex. Data is so well presented they get a dedicated section.

Skew between P and N of a single diff pair becomes really problematic at 200G per lane and above. Using a frequency-weighted average helps identify bad lanes correctly.

Funny how they don’t mention linearity as a problem. IMO that is main issue, not IL, crosstalk, or EMI.

Great example on how package design is ABSOLUTLY CRITICAL for making shit work at such high speeds.

I am hearing strong rumors everyone has failed to meet XAI hard spec of 6 meter 1.6T AEC. Notice how the slide is simulation only.

The resolution/granularity of this diagnostic frequency response is shockingly good. Almost handheld VNA quality. Very surprised by this. Not sure how they calibrate.

# [6] 448G Not Looking Great (OIF Workshop + S-param Tour)

Two years ago, I left SerDes world because it was clear that 224G barely works and 448G is going to be a disaster. The optimal SerDes speed (from a pure electrical design and complexity perspective) is 32-64G NRZ and direct-drive optics is the future. Re-timing is an admission of failure and skill issue.

These slides prove I am right.

Crossed out applications belong to slow-and-wide.

Visual approximation of OIF trying to claim continued relevance at short reach as slow-and-wide direct-drive optics replaces them.

I think they should go for PAM8 and make the FEC super strong. Would rather pay power and latency penalty than pray for magic connectors and mythical materials.

Correct, every reflection murders your signal.

Frankly I think CPC is a hard requirement for 400G.

This chart is revolting. Massive frequency-selective skew/delay.

I shudder to think what Keysight is going to charge for a VNA with 120 GHz bandwidth.

This is the most important slide. Many people don’t understand that the package core and BGA ball brutally murder your signal before it even makes it to the PCB. Horrific reflections.

IMO there is zero hope for using the traditional method. It is absolutely critical for 400G to use CPC connectors and bypass these two major reflections.

We now have a wonderful presentation by the legendary Cathy Liu who wrote that beautiful FEC paper at DesignCon a couple years ago.

Optical modulators lack the necessary extinction ratio to function properly at PAM6. Laser RIN is the other major issue.

Cathy Liu’s FEC paper will be covered in-depth for the Avicena post. Lots to cover on that front.

It’s funny. In Q&A someone asked Cathy if a decision has been made on PAM4 or PAM6 and still no commitment. These guys are stuck. Slow-and-wide will eat thier lunch.

---

Now for some connectors from the show floor.

Not great not terrible. Ripple is more than I would like to see.

This one is clearly better.

Very bad. Revolting.

# [7] Scale-Across (Coherent Optics, Ciena, Linktel)

Meta had some nice slides on how their backbone network is evolving.

Cisco also covered how scale-across is expanding long-haul demand.

Lots of densification efforts from both Cisco, Ciena, and Nokia.

Linktel had an excellent presentation.

Very interesting device to compensate for chromatic dispersion. In my mind I think of this as almost an oversample (DSP analogy) but it is analog.

<https://en.wikipedia.org/wiki/Gires%E2%80%93Tournois_etalon>

It seems that the integrated heater distorts the mirrors slightly to adjust the shape of the beam.

Impressive they went from unrecoverable signal (scope cannot measure TDECQ) to pretty good results with decent margin.

Very impressive FEC bin results!

Surprised the dispersion management thingy has such a wide temperature range. Assumed it would be much more sensitive.

This proof-of-concept is clearly not functional lol.

---

Ciena had a good presentation on the tradeoffs between different types of coherent optics.

Broadly this is a tradeoff between power and spectral efficiency.

There is only so much C and L band to go around.

Disappointed this slide does not mention spectral efficiency once. Missed oppertunity.

There are probably a shit tone of EDFA in the MUX/DEMUX.

# [8] Astera Labs

Astera Labs, a de-facto subsidiary of Amazon because nobody fucking buys stuff from them other than Amazon, and some stupid things demoed like PCIe over optics.

Their talks were also mostly silly.

I hate them so much. The cockroach of semiconductors. Won’t fucking die but impressive genetic resilience.

# [9] Power (800V DC, voltage regulator tech, reliability, safety)

800V // +/- 400V looks really far away. Yes I know Google is using +/- 400V for Ironwood (TPU V7). Broader adoption not looking great in near term. This Nvidia talk made that the most clear.

None of this is locked down…? We don’t have a plan here guys, just the beginnings of a concept of a plan? LOL

Usually skin effect shows up to ruin your high-speed SerDes. Kinda funny that power switching is going to be limited to < 1 KHz from SST to 800VDC power shelf.

I suppose this biases in favor of SiC strongly?

Not a great sign that input capacitance of this scale is a problem that needs to be modeled lol.

Oh joy, larger wire gauge.

---

Interesting. Looks a lot like what Nvidia showed at Hot Chips 2026.

Basically this is a block of supercapacitors controlled with high-performance transistors. Probably GaN?

---

Testing power supplies becomes challenging at this scale.

# [10] Storage Stuff

Let’s start with Meta QLC deployment update.

Isn’t software RAID supposed to prevent this?

Why would you even bin and entire drive over one bad block…?

This is software RAID, an existing well-known feature? What am I missing here?

Hmmmm maybe traditional RAID does not handle failures at such granularity.

Solution… turn on existing NVMe features by flipping some flags in firmware.

Really?

---

Next up is Sandisk with something that has to do with eliminating SLC cache on QLC.

Ok the problem statement is clear, but the solution just shows up with zero explanation. How does direct write work…?

# [11] Expo Showfloor Crawl (stuff not in other sections already)

Showfloor material has been sprinkled throughout the rest of this post in appropriate sections. Anything that did not make it into another section is here.

For example, Credo slow-and-wide ALC stuff gets it own section (presentations + booth demo) while other stuff from their booth such as optical DSP is here.

## [11.a] Marvell Legendary Incompetent Cheating

Marvell gave me a special gift this conference.

Yet another example of cheating using waveform averaging. But this time, the eye still looks like shit.

This scope is a DCA-X (highest end sampling scope Keysight offers) with a 120 GHz rated optical module.

Basically this is the worlds best sampling oscilloscope.

Marvell chose to use an external high-quality reference trigger which is fine. This is not cheating.

There is also a custom TDECQ that has settings hidden in the corner. Maybe these fools set up 100 FFE taps or something retarded.

So in summary, Marvell’s 400G SerDes demo setup:

* Uses external trigger (legal, acceptable)
* Uses a custom TDECQ configuration (possibly ok or might be uber cheating depending on what the settings are)
* **Uses waveform averaging (CHEATING)**
* Uses worlds best oscilloscope.

So what do we have as a result?

* They eyes is ugly as hell with clear linearity issues, especially the bottom eye.
* RLM (linearity measurement) catastrophically fails spec of 0.95. I have tested 112/224G SerDes with catastrophic ESD damage with better linearity that this shit.
* **TDECQ so bad the oscilloscope can’t even fucking measure it. Look at the gray text and question mark.**

This is a gift from the heavens. I don’t even need to explain to the finance people what TDECQ even is or what number is good or bad.

**Marvell’s 400G SerDes is so bad that even with significant cheating (waveform averaging) on the worlds best oscilloscope (prob $3-5M cost) the instrument cannot even measure TDECQ, a key figure of merit.**

I heard from a friend that a group of Keysight employees went to Marvell’s booth just to laugh at how dogshit this demo is.

We’ve had incompetent companies and cheater companies, but I don’t think we ever had a company **incompetent at cheating.**

What the fuck are you clowns doing? This is embarrassing.

## [11.b] Macom

Many investors ask me about Macom vs Semtech. I repeatedly tell them Macom sucks. Here is proof.

What the fuck is this? Cheating with massive waveform average of 64 and you get TDECQ of 7.4 dB anyway. This shit is broken why are you even showing it LOL.

S21 has significant ripple and they removed the y-axis. Garbage.

See this one has a proper y-axis because it is decent. Macom knows when their own part is dogshit and chooses to obfuscate. Losers.

Mediocre results across ACC and LPO. Far worse than what Semtech showed at analyst day or what Ciena showed (briefly) in one of their presentations.

## [11.c] Credo

I need to give Credo an award for not using scope averaging to cheat. Good job guys.

RLM of 0.975 is great. TDECQ of 1.99 dB is mediocre.

Stopped by on a different day and performance about the same.

Kinda strange for them to have a sign showing better numbers than the live demo.

---

For 1.6T AEC they had a short-ish (1.5-2.5 meter… I don’t remember) demo.

There are rumors that XAI is demanding a 6-meter 1.6T AEC or else they go to AOC. Multiple finance contacts tell me that everyone (Credo, Broadcom, Marvell) has failed this ask so far.

# [12] Ayar Labs: Schrodinger’s ELSFP

Ayar Labs showed their ELSFP that is powered by Lumentum lasers. Months ago, Lumentum cut them off. Ask around.

So on the one hand there is some great engineering here. On the other hand, none of it matters LOL.

Bro you sent me one email that I missed.

Let’s have some fun.

**I would like every single financial and industry analyst to go ask Ayar Labs management the following questions.** They are apparently trying to raise another round at $10B valuation so lets see if they are willing to provide potential investors real information.

1. Is the product roadmap based on CW-WDM-MSA wavelength grid (1x8, 200G spacing) or OCI-MSA wavelength grid (2x4, 400G spacing, bidi)?
2. Is the product roadmap based on UCIe signaling (32/64 G NRZ) or OCI-MSA signaling (53G NRZ)?
3. What is the minimum laser power needed for the Ayar Labs products ramping in 2028? Specifically power per wavelength per PM fiber.
4. Given that Lumentum has cut everyone small off, does Ayar Labs have any viable laser supplier for the 2028 ramp?
5. Ayar Labs presently only has Sievers as a laser partner on the website. Is this an endorsement of Sievers for the 2028 ramp? Is there any second source?
6. Were any Sievers lasers used in the ELSFP data shown at OCP 2026?

I know the answers to all of these questions. :)

Seivers cannot hit 23 dBm per wavelength. And I suspect “multi-vendor laser die” means a handful of crap lasers Sumitomo sold them that failed, supplementing the Lumentum lasers with Ayar Labs can no longer purchase.

I am suspicious of the linewidth. Seems too good to be true. They might be reporting intrinsic linewidth rather than effective linewidth. Everything else is quite good and plausible.

I feel like laser die and ELSFP surface temperature should be flipped…

# [13] Corning Magic Optical Connector

Don’t ask me how this works. I have no idea. They made an incredible connector in terms of reliability, cleaning need, and insertion loss. Saves a huge amount of time. I am painfully aware of how annoying and time consuming it is to clean fiber connnectors.

Somehow they print tiny lenses into the connector. This shit is fucking amazing. I realize most of you don’t know what the difference between 1.41 dB and 0.26 dB is but it’s AMAZING.

In Q&A, someone asked the Corning presenter about back-reflection. She said (slightly flustered and defensive) that the next gen version of the connector has a much better AR (anti-reflective) coating and won’t have problems. This implies the current version just presented has back-reflection problems.

Whatever this is amazing. Great job Corning!!!!!!

# [14] Point2 + AttoTude

Point2 had a decent 100G/lane demo.

But while discussing with friends over dinner, I was told their demo was shit and only got 1e-6. The above eye I too a picture of is not 1e-6.

My friend sent me this picture he took.

Yea this is terrible.

---

AttoTude has some interesting tech they recently pivoted to.

It is a hybrid dielectric and copper waveguide. Leads to really weird group delay (frequency dependent phase delay) problems and thus requires unusual EQ.

Essentially the high frequencies have very low loss (good) while the low frequencies have high loss (tolerable) but they arrive at very different times.

This is pretty cool. Would love to learn more. I may or may not have seen more charts and slides that were under NDA signed by someone else. :)

# [15] Lumentum OCS Presentation

This one was so boring I almost cut the section completely.

Insertion loss variation of +/- 0.15 dB. Pretty good.

That’s it rest of this presentation boring as hell.

# [16] Eliyan

Eliyan is a startup that made a bi-directional (Tx and Rx on same wire) die-to-die PHY and never seemed to have gotten a customer.

Now they are pivoting to optical. Let’s see what the got.

Ok… a tour of standards nobody uses in production. Care to share anything you guys are working on…?

What the fuck is this? Why would anyone be retarded enough to drive a PIC with UCIe-AP on a 1.6T link?

BoW has been dead for a long time. Why are you wasting my time? This crap was replaced by UCIe, another dead spec.

Literally nobody is asking for this asinine solution.

# [17] MISC Exotic

Interesting and exotic future technologies.

## [17.c] Wavelength-Granular OCS

Buddy nobody cares about OCS switching speed. You have to re-train the link which is far more latency than any intrinsic switching speed.

Interesting. Phased arrays. How does it work?

Did not answer the question…

Decent sidelobe suppression.

Bro you never tested this thing with multiple wavelengths? LOL

## [17.b] QD Comb Laser (Quintessent)

I have a bias against all comb lasers, especially QD comb lasers. You will see why shortly.

Power is unacceptably low. Less than 0 dBm.

SMSR is surprisingly good at ~36 dB. Usually that is a huge problem for QD comb lasers. Credit where credit is due.

Flatness (max WL - min WL) of ~2 dB is bad. It needs to be 1 dB.

This is unacceptably low power. Economically unviable. You need an SOA and that SOA will murder you RIN due to four-wave mixing.

The LI curve looks terrible. I see mode hops galore past 150 mA bias current.

Ah yes you added an SOA which destroyed SMSR due to FWM. That cope in the fine print won’t save you.

And at no point has RIN or linewidth (with or without SOA) been disclosed. I have to assume this laser is noisy as shit and unusable. Zero modulation results. I wonder why.

This is true. QD lasers are very tolerant to back-reflection.

Notice how they say RIN is -150 dBc/Hz (pretty good) but only for SINGLE WAVELENGTH. Not once did they mention RIN of the QD laser operating in comb (multi wavelength) region.

The spectrum on the right is clearly not a single comb. It is four single-wavelength seed lasers fed into dedicated SOA (four lasers + four SOA) then muxed at the output. You can tell because SMSR is excellent at 60 dB and there is a clear SOA-like ASE floor.

Massive cope. Lumentum execs reading this must be laughing their asses off.

## [17.c] Alibaba Revival of Phase-Change Memory

Alibaba is trying to bring back phase-change memory!!!!!

PCM for warm KV cache baybeeeee. The use case 3D XPoint was born too early for.

Wow they almost matched Optane DIMMs (ancient) in latency over a CXL bus. Very impressive given the PCIe SerDes and controller overhead.

Lat at the latencies. PCM effectivly 2x the latency of pooled DRAM while an order of magnitude lower latency than NAND flash. Everything is on a modern CXL interface here so it is reasonably fair apples to apples comparison.

PCM byte addressability (in this case 128 byte) is incredible for sparse attention.

# [18] Semtech Analyst Day

I managed to get into the Semtech analyst day because of a friend. It was a lot of fun and quite useful.

They started with a little (well deserved) self-deprication lol.

Semtech still has some work to do on customer engagement. Getting a datasheet out of these guys as a small fish is way more difficult than it needs to be.

Surprisingly, they did a good job explaining SI concepts in a beginner-friendly (bean-counter friendly) way. Some of the pod monkeys might have accidentally learned something, as they were furiously selling the stock over some bullshit guidance CAGR nonsense.

Really this presentation was so well done. Clear technical explanations and several great analogies to spoon-feed the spreadsheet enthusiests.

Semtech is one of the few companies that win in copper and optics. Its amazing. Like even if you value the HiFo InP fab (lasers, SOA) as a zero, the core analog SiGe portfolio has MASSIVE content in NPO, XPO, LPO, LRO, tranceivers…

I think the practical gain is less than 20 dB. I have not been able to convince them to let me read the datasheet and see the CTLE curves alongside noise figure.

None of the circled numbers make sense.

44% PCE is a miracle. I am convinced they have weird assumptions behind this calculation. Typical laser PCE is not 30%…

Like a good DFB is maybe 22-25% PCE at facet. Semtech is inflating their own and the competitions PCE. Really these numbers do not make sense at all.

Coupling loss depends on how many lenses and if coupling into PIC or fiber. Typical coupling loss is 0.8-1.2 dB. If you are cracked, 0.5 dB is possible.

I understand the argument Semtech is trying to make. Their lasers have better beam design that make coupling easier. It’s just the numbers are all off IMO.

They mention SOA several times which is interesting. I would like to know what output power SOA they have and the cavity length. If they can make a 400 mW SOA at say 4-5 mm cavity length, that would be a potentially very interesting product given the epic disaster that is UHP laser supply.

Also the RIN is OK (prefer -150 dBc/Hz) and linewidth is great. Although I believe Semtech is limited to 250 mW power class for now.

See that Jim Anderson? That is what a real high-performance laser looks like.

high-power laser is complete garbage and the public phase noise data they published (after I spent months harassing them) definitively proves this.

OCI-MSA spec for laser linewidth is < 1 MHz. Coherent’s UHP catastrophically fails this spec.

Jim Anderson is full of shit. He has nothing. I look forward to the next earnings call where this clueless idiot tries to bullshit his way out of an obvious disaster.

---

I am sorry Semtech friends, but in true CPO (TSMC COUPE), you have zero content.

In theory, Tower alternative to COUPE (65nm-class EIC, hybrid bonded) you might have content as an IP licensor.

But yes you guys do have lot of content opportunity in ALMOST every form factor. Particularly excited for on-PCB, ACC, and NPO (XPO + Open CPX).

Footprint limitations from form-factor density drive value to Semtech.

---

Now for the live demos.

2.5 meter ACC, max FEC bin of 3. Beats Macom garbage that was on expo show floor. (scroll up it is in earlier section)

FRO (fully retimed) transceiver demo.

To my knowledge, Semtech does not have any modulator offerings. Are they designing EMLs for the future?

You can see how tiny laser dice are.

100 mW demo is lame. I know you have a great 250 mW. Show that next time with live RIN and linewidth measurements.

Excellent. Once again, way better than Macom.

Almost all of these results are excellent. One link (5.5 meter ACC) hits FEC bin 6 which is still pretty good given the circumstances but surprising given the pre-FEC BER is very healthy at 1.4e-11. I would expect FEC bin 2 or 3 with such health pre-FEC BER.

One of the Semtech employees suggested that people may have bumped into the cable. This is a plausible explanate. Nitpicking here… the results are very good.

It is rather easy to bump into such a long and thick cable.

---

<https://en.wikipedia.org/wiki/LoRa>

LoRa is apparently similar in spirit to CDMA. Uses chirps as codes.

It runs on unlicensed spectrum. Neat.

---

Managed to get a couple question in at Q&A. Did not get an answer live because the questions were frankly too technically deep and autistic. But at least I got to ask them.

Afterwards, Semtech SI SVP and an engineer chatted with me for 10 minutes. I will write up the questions and conversation in one block. There are reasons why I asked the questions I did.

---

Semtech’s linear equalizer part is a CTLE, continuous time linear equalizer. This analog circuit exists in the receiver of almost every SerDes. There is a rather large design space.

You can have something simple that only lets you adjust peaking gain.

Or a very complex CTLE that allows for mid-band and low-band adjustment.

Semtech (and competitors) discrete SiGe CTLE all only have peaking adjustment. Because of this, I know roughly what the schematic looks like.

A handful (4-10) of transistors for the amplifier and a few variable capacitors or resistors to tune peaking (gain at Nyquist).

Semtech is the clear leader in this product category, and they charge high gross margins.

Gross margin == Value of product

So… how is this possible? The device is rather simple at a schematic level.

The answer they gave after Q&A was something along the lines of…

“managing noise really difficult”

Ok… so an obvious follow-up. Why not add more tuning options, particularly for DC-2GHz attenuation? In past experience, these tuning options are a life-saver for getting diverse/varying links to work.

Again their response was related to noise. To add such features, noise figure would likely be sacrificed. One comment the engineer made was frankly wrong and I have to call him out on it.

The Semtech engineer claimed that the SerDes CTLE needs to handle the complex shaping functions. This is not true.

Having more tuning knobs makes it a lot easier (more forgiving) to place these linear equalizers. Managed to get the Semtech engineer at analyst day to admit this. Made a different Semtech engineer at OFC also admit this.

# [19] Bubble Vibes…

Omitting the usual “incremental opinion” table because frankly that does not matter given what is going on.

You could say we have been on a bumpy road the last few weeks.

As a rare (financially) neutral person, a lot of different people are willing to talk to me. I know regular long/short, pods, family office, VC, crossover, industry, and more weird and interesting people.

You could say I have friends in high places, low places, and strange places.

Because of this, managed to get wind that Anthropic investor day was going to probably be a shitshow a few days early. The vibes were just off. Some intelligent investors were acting strange and in ultra cope mode.

Managed to de-lever Monday night while at dinner. To the friends who noticed I was on my phone a lot… yea I was selling like $2M worth of stocks in an account that had $3.6M in value and a negative $1.6M cash balance.

Glad I did. Saved $300-400K by delivering the risk-level-safe trading account when I did.

As to where we go from here…

Had the right instinct early (October 8th), but was too greedy to act until October 12th. That mistake cost me $300-500K.

Thank you Capital Group guy for making me feel better… slightly.

There are a lot of bad signs out there. It was rather obvious, but then again people tend to see what they want to see, myself included.

I met up with a journalist friend who I highly respect to catch up at OCP on the show floor. One of the break areas with fake greenery and a shitty, anemic fountain.

The conversation we had sounded a lot like the sub-prime mortgage crisis. Will leave it at that… don’t want to scoop his story.

On an entirely unrelated note…

<https://www.reuters.com/legal/transactional/nvidias-bet-that-its-chips-can-finance-ai-boom-gets-wall-street-reality-check-2026-10-01/>

Broadly speaking, coding ARR has plateaued, or at least slowed significantly.

OpenAI seems to have no plan, as Sam struggles to raise a new private round at $1.4T valuation. Middle East investors (of all people lol) are pushing back on the valuation.

Anthropic apparently thinks bio (drug discovery) is the next big market for them. Yes, the most regulated and slow-to-revenue industry is what will fund all those "compute commitments”.

I know several people who were at the private Antrhopic buyside investor day last week. It was apparently a shitshow. Nobody asked an intelligent question. Anthropic was vague and gave little information.

Original valuation plan was $2T, dropped to $1.6-$1.8T, and has been dropped again to $1.5T allegedly… in less than 10 days.

Meanwhile, there are rumors of several large institutional investors blowing up. Not Leopold this time, he already ate shit a few months ago and is de-levered.

List is VARA, Jane Street, and Hudson River Trading. Before any of you armchair experts jump in to tell me Jane Street is huge and they could not have blown up, these big firms have many internal departments. I am saying a subset of departments at Jane Street may have blown up.

For those of you with Bloomberg terminals, I suggest you poke around Neocloud bonds, particularly convertible notes. 3 uncorrelated contacts have told me there was some really weird and violent shit going on in that corner of the market.

I also recently got dinner (and excellent sake) with some friends. On the drive over to the restaurant, we debated neocloud debt. Backstop this, hyperscaler debt that…

Contracts are just pieces of paper. All of the arguments my friends made STRONGLY reminded me of the sub-prime mortgage // mortgage bond // CDO crisis. Same scenario, different words substituted in here and there.

One of the most concerning things I have recently seen is the Claude-slop AI adoption (aka ARR) model of a finance friend of mine.

Me and this guy agree on quite a lot. Over a two hour dinner conversation, we sort of realized we have very aligned world views and yet have almost opposing conclusions on the future. Anyway, this guy is very smart and I respect him a lot, but that Claude-slop model is total garbage. When I confronted him, his response was, *“it’s a need to believe analysis.”*

Bubbles don’t just refer to financial asset inflation.

Social bubbles are what really matter.

Tread lightly friends.
