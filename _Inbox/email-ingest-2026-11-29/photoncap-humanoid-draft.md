<!-- target: Research/2026-11-28 - ISRG - PhotonCap Where Can a Humanoid Work Medical Robot Engineer Dialogue - deep-dive.md -->
---
date: 2026-11-28
tags: [research, Surgical Robotics, ISRG, humanoid-robotics, dexterous-hands, tendon-drive, harmonic-reducer, force-feedback, instrument-life, physical-ai]
sector: Surgical Robotics
ticker: ISRG
source: 'https://photoncap.net/p/where-can-a-humanoid-work-a-dialogue'
source_type: deep-dive
publication: 'PhotonCap (Substack)'
title: 'Where Can a Humanoid Work? A Dialogue With a Medical Robot Engineer'
source_words_basis: '7,733 words, opening paragraph through Acknowledgment; excludes the web-view line, the contents list, the pledge promo line, six figure-caption lines, the closing legal disclaimer, the share line and the email footer'
capture_note: 'Full article text captured from the 2026-11-28 email edition (Gmail 1a2205ef0a583585, sent 2026-11-28 15:16 AEDT; paid post, user is a paid subscriber). Author data as of 2026-11-26. Staged extract: _Inbox/email-ingest-2026-11-29/photoncap-humanoid-source.md.'
---

# Where Can a Humanoid Work? A Dialogue With a Medical Robot Engineer

## Thesis Delta

Consensus on humanoids assumes the hardware is basically done and the rest is AI, so the market sizes it by human wages and dates it by Tesla's schedule: Optimus in Fremont production now, handed to outside companies around end-2027. PhotonCap's dialogue with a medical-robot engineer argues the hand is the binding constraint, not the brain. Surgical robots have run cable-driven wrists for decades and still cap instrument life with a chip (about 10 uses by default, 12–18 for some since 2020). Tip force sensing took nearly 24 years from first da Vinci clearance (July 2000) to the force-feedback instrument clearance (March 2024), and grip force and touch are still not conveyed. So dexterous-hand work will spread more slowly than company roadmaps say, and single-purpose robots make money first. For [[Theses/ISRG - Intuitive Surgical]], consensus files humanoids as a long-tail threat to da Vinci (Risk #11, the industrial-robotics + humanoid convergence vector). This source argues the threat goes the other way. Automating da Vinci is technically faster than teaching a humanoid to operate, and the humanoid's real advantage is price and setup, not capability. That supports the Risk #11 "7–15yr horizon" framing and the I&A razor-blade model, which the author ties to a durable industry practice of use-count replacement. The source also flags two competitive facts that make the thesis's Competitive Dynamics insight stale. Medtronic Hugo expanded to general surgery on Nov 17, and J&J Ottava received De Novo authorization in July; the thesis still describes Hugo as urology-only and Ottava as not cleared. Conviction-trigger touches (flag only, for $sync): the ISRG thesis has no formal Conviction Triggers section yet. The closest named observables are the Q4 print (Jan 26, 2027: force-feedback instrument utilisation and I&A trend) and the Hugo/Ottava indication expansion pace. Mental-model triggers: [G-10] base rates (surgical-instrument history as the reference class for humanoid hand reliability) and bottleneck migration (brain → hand → reducer/actuator cost). Nothing here changes conviction or status.

## Summary

The piece starts from Tesla's Q3 2026 materials (Oct 21). Optimus production has started at Fremont, but on the call Musk put the handover to outside companies at around end-2027. When asked where the design was still changing, he said mostly the hand, and within the hand the fingers. He said a hand that holds up to long wear and is still soft enough for delicate objects is hard to build, and that a human hand heals itself while a robot's does not. Tesla's Optimus engineering lead added that the hand is more complex than the walking actuators. Musk said something similar a year earlier, in October 2025: the hand and forearm are electromechanically harder than all the rest of the robot. Figure, after more than 1,250 hours at BMW, reported few hardware failures but named the forearm as the weakest point (dense packaging, a three-axis wrist, heat rejection) and reworked the wrist electronics for the next generation. Body production is scaling: Figure says it built 350+ third-generation units through April and went from one robot a day to one an hour. But no one publishes how long a hand lasts in delicate work. The author describes himself as long robots-after-LLMs and frames this piece as the body-side follow-up to his May "20 Companies in the Humanoid Cycle" investment map. That map covered who supplies which part. This one asks how far hand durability and force sensing limit real work.

The method matters for how much weight to put on it. The interviewee is a PhD medical-robot engineer and founder who has designed endoscope robots and blood-draw robots. They describe themselves as a mechanism designer rather than a controls person, they have never built a humanoid, and they say optics and learning algorithms are outside their field. PhotonCap checked each answer against filings, FDA documents and papers, and sided with the public record where the two differed. Factories and warehouses were not covered in the dialogue and were researched separately from company announcements and news. The area ordering and the outlook for Korean humanoid makers are the author's own judgment. The opening premise from the engineer: the hardware is not done, the hand "still seems far off," and AI is hard too because of how many degrees of freedom it has to coordinate.

The mechanical core is degrees of freedom (DoF) and how you drive them. A human arm has about 7 DoF and a hand twenty-some, roughly three times the arm's packed into a palm. Most designs put the finger motors in the forearm and pull the fingers with cables (tendon drive), as the human hand does. 1X NEO does this, and Tesla's 2024 hand was reported to. Unitree instead puts small motors and reducers inside the hand. Surgical robots chose cables for diameter: a 7.5 Fr (~2.5mm) ureteroscope leaves steel wire as the only way to bend the tip. But cables stretch under tension and rub in their conduit, which causes hysteresis. Pull 10 and the tip bends 90°, release 10 and it stops about halfway back. With 0.3–0.5mm wire, small elongation shows up as visible tip-angle error, even in new instruments. The literature agrees: a 2014 NTU Singapore paper and a November 2026 robot-hand survey preprint both list friction, creep and slack, which need tension adjustment and calibration. There are two fixes: sense the tip and correct in control, or build in a pre-tension mechanism that pulls the predicted extra. The engineer chose the sensorless route.

From there the author finds the number the dialogue missed. Intuitive's 10-K says a memory chip in each instrument stops it working past a set number of uses. The author compares surgical use counts, published humanoid-hand cycle claims and warehouse grasp rates, then ranks four work areas. Factories and warehouses come first and are already paid (Agility at GXO). Home has passed the demo stage, with Figure's 56% success across 30 unseen homes, but its revenue path is the least certain. Hospital procedures stay with single-purpose robots for some time, and humanoids operating directly on patients come last. His conclusion: dexterous-hand work spreads more slowly than company schedules imply. Jobs grow "little by little as hand lifespan and task success rates improve," much as surgical robots have advanced by version since the 1990s. On investing, he says the most useful number was the engineer's rough cost of one joint (~2M won per axis). It explains why OEMs insource motors and why the harmonic reducer is the one part they find hard to make. But Harmonic Drive Systems' order growth is still coming from semicap and surgical robots, not humanoids. He also expects humanoids to end up priced by China, as solar and batteries did. He lists what would change his mind: Tesla handing over early with field-measured hand life, factory finger-work failure statistics over several months, and home-use data showing fewer interventions at a bearable upkeep cost.

## Framework / Mental Model

**Framework: the four-area humanoid deployment order, scored on what the hand must survive.** PhotonCap builds an area map. The rows are four work areas. The columns are (1) what the area demands of the hand: cable life, tip force sensing, sealing; (2) whether a purpose-built robot already does the job; (3) the engineer's judgment; and (4) public evidence. Adoption order is set by how fixed the objects and motions are, whether a task-specific gripper can replace fingers, and the barriers outside the hand: clearance, sterilisation, and the price gap against incumbent machines.

| Area | Hand demands | Incumbent purpose-built robot | Public evidence | Author's order |
|---|---|---|---|---|
| Factories & warehouses | Low with grippers; rises sharply once fingers are used (cycle life) | Conventional automation; humanoids with swappable grippers | Agility Digit paid at GXO since Jun 2024, 100k+ totes | 1st, already earning |
| Home | High: unstructured objects, water, tiny forces | Single-task cleaning robots | Figure 56% success in 30 unseen homes; 1X US deliveries | 2nd on activity, most uncertain on revenue |
| Hospital repetitive procedures | Precision on a few axes, not finger DoF | Vitestro blood-draw robot (FDA, Aug 2026) | Per-intended-use clearance burden | Stays with single-purpose robots for a while |
| Operating room (operating on a patient) | Sterilisation (132°C steam), tip sensing, sealing | da Vinci, Hugo, Ottava | UCSD humanoid pig cholecystectomy, only partially done by the robot | Last |

**Three hand-limiting mechanisms** the author carries over from surgical robotics:
- **Cable hysteresis and wear.** Tendon drive moves mass off the hand but brings elongation, friction, creep and slack, which need calibration or pre-tension compensation. This is separate from wear-out and is present in new parts.
- **Sensing at the point of contact.** A sensor at the fingertip or instrument tip has to survive the environment. In surgery that means repeated steam sterilisation of the element, wiring, adhesive and seal. In a humanoid it means real-use lifespan: Figure built its own 3g tactile sensor because off-the-shelf ones did not survive. The author reads this as a lifespan problem more than a sensitivity problem.
- **Sealing at motion-transmission points.** Drapes cannot close the interface that passes motion to the tool. A finger has many such interfaces, which matters for water-heavy home work.

**Use-count economics as the template for hand maintenance.** Surgical robots solved wear with a fixed replacement count, enforced by a chip, and turned it into a large I&A revenue line. Humanoid makers are already designing for part swaps: 1X one-day hand service, Unitree individually replaceable fingers, a reported Tesla glove-type sensor. If hands get swapped, the hand becomes a running operating cost on top of the purchase price. The author is explicit that no humanoid maker has said it will sell hands as consumables. The analogy is his inference, and whether swaps happen at a fixed count, or become meaningful recurring revenue, is unknowable today.

**How to apply it:** for any new humanoid deployment claim, ask four things. Are the objects and motions fixed? Can a task gripper stand in for fingers? What does a hand failure cost (downtime, damage, safety)? What regulatory or sterilisation gate sits outside the hand? The further a task sits toward fingers + unstructured + regulated, the more the timeline should be benchmarked to surgical-instrument history ([G-10] reference class) rather than to OEM roadmaps.

## Evidence

**Humanoid hand and production status**

| Data point | Value | Tag |
|---|---|---|
| Optimus production start | Fremont, disclosed Q3 2026 materials, Oct 21, 2026 | [1×: PhotonCap citing TSLA Q3 deck] |
| Optimus external handover target | ~end-2027 | [1×: PhotonCap citing third-party call transcript] |
| Figure hours at BMW before forearm finding | 1,250+ hours | [1×: Figure via PhotonCap] |
| Figure Gen-3 robots built through Apr 2026 | 350+ | [1×: Figure via PhotonCap] |
| Figure build rate | 1/day → 1/hour (demonstrated) | [1×: Figure via PhotonCap] |
| Figure fingertip tactile threshold | ~3 g | [1×: Figure via PhotonCap] |
| Human hand DoF / arm DoF | twenty-some / 7 | [1×: PhotonCap] |
| Humanoid major joints | 25–30 | [1×: PhotonCap, June piece] |

**Surgical-robot reference class**

| Data point | Value | Tag |
|---|---|---|
| da Vinci instrument default use limit | 10 uses; some extended to 12–18 in 2020 | [10-K via PhotonCap] |
| da Vinci SP endoscope use count | raised to 50 (2025 clearance) | [1×: PhotonCap citing FDA] |
| Force-feedback instrument use counts | raised in Mar 2026 clearance (count not given) | [1×: PhotonCap citing FDA] |
| ISRG FY2025 revenue | ~$10B; ~60% I&A; systems ~25% | [10-K via PhotonCap] |
| I&A per procedure | $900–$3,700 | [10-K via PhotonCap] |
| da Vinci procedures FY2025 | 3M+; ~half general surgery | [10-K via PhotonCap] |
| First da Vinci FDA clearance → force-feedback clearance | Jul 2000 → Mar 2024 (~24 yrs); R&D for that generation 10+ yrs | [1×: PhotonCap citing FDA/ISRG] |
| Force-feedback preclinical result | peak tissue force −30% to −50% by task, 28 surgeons | [1×: ISRG-supported paper via PhotonCap] |
| Esophagectomy vocal-cord dysfunction | ~1 in 7 (dV5 FF) vs ~1 in 3; single-surgeon retrospective, Oct 2026 | [1×: paper via PhotonCap] |
| dV5 share of new placements, Q3 2026 | more than half; FF instrument utilisation undisclosed | [1×: PhotonCap citing ISRG] |
| Sterilisation tray steam cycle | 132°C, 4 min, 30 min drying | [1×: FDA clearance doc via PhotonCap] |
| Instrument cable diameter | 0.3–0.5 mm | [1×: engineer via PhotonCap] |
| Ureteroscope outer diameter | 7.5 Fr ≈ 2.5 mm | [1×: engineer via PhotonCap] |
| da Vinci setup time | 30+ min (drape, ports, instrument docking) | [1×: PhotonCap, "reportedly"] |
| Korean device clinical-trial cost (engineer's experience) | hundreds of millions of won | [1×: engineer via PhotonCap] |

**Competitive and regulatory events**

| Event | Date | Tag |
|---|---|---|
| Vitestro autonomous blood-draw robot FDA authorisation (adult outpatients; 1 phlebotomist : up to 3 units) | Aug 2026 | [1×: PhotonCap citing FDA] |
| Medtronic Hugo indications expanded to general surgery | Nov 17, 2026 | [1×: PhotonCap] |
| J&J Ottava US marketing authorisation via De Novo | Jul 2026 | [1×: PhotonCap] |
| UCSD teleoperated humanoid cholecystectomy on live pigs (Nature) | Jul 2026; 2 cases; clipping and artery ligation done by a human | [1×: Nature via PhotonCap] |
| Johns Hopkins autonomous clip-and-cut on da Vinci research platform | 2025; 8/8 ex vivo pig gallbladders | [1×: PhotonCap] |
| Samsung Medical Center two-humanoid scrub/laparoscope demo (simulated, no patients) | Sep 2026 | [1×: PhotonCap] |

**Factories, warehouses, home**

| Data point | Value | Tag |
|---|---|---|
| Agility Digit at GXO | paid since Jun 2024; 100k+ totes | [1×: Agility via PhotonCap] |
| Agility next-gen (tool-swap) availability | select customers 1H27; GA by end-2027 | [1×: Agility via PhotonCap] |
| Leading robot-hand life (Geek+ R&D head) | 300k–500k cycles, low-DoF hands | [1×: Yicai via PhotonCap] |
| Warehouse grasp load | 8,000–10,000/day → failure in ~1 month | [1×: Yicai via PhotonCap] |
| Robot-hand maker loaded test | 1M cycles | [1×: Yicai via PhotonCap] |
| 1X NEO tendon-drive spec | 2M cycles at nominal load; one-day hand service | [1×: 1X order page via PhotonCap] |
| Figure home evaluation (30 unseen homes; tidy, towels, beds) | 56% combined; towels ~60% | [1×: Figure via PhotonCap] |
| Ingress ratings | Atlas IP67; 1X hand IP68; Figure / Tesla none found | [1×: PhotonCap] |
| DeepMind origami demo | Mar 2025; 4-fold fox head | [1×: PhotonCap] |

**Joint cost and reducer supply**

| Data point | Value | Tag |
|---|---|---|
| Motor + reducer + encoder per axis | ~2M won, "bought cheaply" (rough) | [est.: engineer via PhotonCap] |
| Talked-about humanoid price point (Korea) | ~30M won | [1×: PhotonCap] |
| Harmonic Drive Systems (6324.T) 1H order growth | ~+70% YoY; driven by semicap, North America surgical robots | [1×: HDS 1H results Nov 11 via PhotonCap] |
| HDS 1H medical orders | ¥7.9B (~3× YoY) | [1×: HDS Nov 19 briefing via PhotonCap] |
| HDS 1H AI + humanoid orders | ¥1.5B; latest quarter ¥200M range | [1×: HDS Nov 19 briefing via PhotonCap] |
| HDS assumed humanoid mass production by large customers | 2028–2030; hand actuators at concept stage | [1×: HDS briefing via PhotonCap] |
| Leaderdrive (688017.SS) humanoid share of backlog | >40%; capacity to 1.5× by end-2026 | [1×: 36Kr via PhotonCap] |
| 1-yr share price | Leaderdrive ~+60%; HDS ~+30% (as of 2026-11-26) | [1×: TradingView via PhotonCap] |
| BofA China humanoid BoM | $35k (2025) → <$17k (2030); actuators ~half in 2030 | [1×: BofA via PhotonCap] |
| ROBOTIS (108490.KQ) timeline | founded 1999 for humanoids; paused 2015 (DYNAMIXEL); restarted 2024; biped deliveries 2027 | [1×: Chosun Biz via PhotonCap] |

**Author's watch dates:** ISRG Q4 Jan 26, 2027 (FF instrument use, instrument revenue); TSLA Q4 Feb 3, 2027 (hand-design talk, handover timing); HDS FQ3 Feb 5, 2027 (AI/humanoid orders vs the ¥200M-range quarter; gap vs medical) [1×: TradingView expected dates via PhotonCap].

## Contradiction Check

**[[Theses/ISRG - Intuitive Surgical]], Risk #11 (industrial-robotics + humanoid long-tail convergence, 7–15yr horizon): supports, and sharpens the mechanism.** The engineer's view is that automating da Vinci beats a humanoid on technology, because the surgical body already exists and only judgment and motion need adding. The humanoid adds a layer (its body holds the tool that does the work). Its only credible wedge is price ("two humanoids… a fraction of da Vinci's price") plus setup time and staffing. The UCSD Nature result shows how far away that is: a human did clipping and ligation, a second humanoid helped only briefly, sterility relied on gloves over the arms, and the authors say no commercial humanoid has parts that survive high-temperature sterilisation. This backs the thesis's Disaggregating-the-entry-barrier answer (regulation and evidence bind before mechanics). It also adds a concrete physical barrier the thesis lacks: 132°C steam cycles on any tip electronics. One change worth carrying to $sync: the threat vector to watch is cost and setup pressure on hospital purchasing, not capability parity. Fold it into Risk #11 rather than treating it as a new risk.

**[[Theses/ISRG - Intuitive Surgical]], Key Non-consensus Insight #1 (usage-based I&A pricing; ~$1,860/procedure): supports, with a caveat on attribution.** The 10-K's chip-enforced use limit, $900–3,700 of I&A per procedure, and ~60% of ~$10B revenue all match the thesis's razor-blade read. Extending some instruments from 10 to 12–18 uses (2020) and SP endoscopes to 50 is a direct per-procedure I&A headwind the company chose to accept. That fits the thesis's Business-Model-Transition framing (I&A per procedure trades off against utilisation), but it is also the lever Restore Robotics attacks (Risk #3). The author is careful to note that Intuitive does not say cable wear sets the count, and that I&A includes staplers, energy and drapes. So the "cables wear out → recurring revenue" story is inference, not disclosure. Do not upgrade the moat narrative on it.

**[[Theses/ISRG - Intuitive Surgical]], Key Non-consensus Insight #3 (dV5 force feedback as a data and training moat; "up to 43%" force reduction): mixed.** The 30–50% preclinical peak-force reduction and the early esophagectomy signal (~1 in 7 vs ~1 in 3 vocal-cord dysfunction) support it. Against it: the engineer reports surgeons around them say force feedback "isn't needed," the instrument conveys no grip force or touch, and Intuitive has not disclosed FF instrument utilisation even though dV5 is now more than half of new placements. That makes the Jan 26 Q4 print a named test: if utilisation stays undisclosed, the training-pipeline-expansion leg of #3 is still unproven. Small correction for the thesis: the engineer guessed FF was measured indirectly (motor current or cable strain). The public record (an ISRG-supported paper and a patent) shows a distal-end sensor, which is consistent with the thesis's force-sensing-patent moat.

**[[Theses/ISRG - Intuitive Surgical]], Key Non-consensus Insight #2 (Competitive Dynamics: Hugo/Ottava need 5–10+ years of sequential FDA expansions): challenges the stale facts, not the conclusion.** The thesis still says Hugo is "FDA-cleared Dec 2025, urology only" and Ottava "De Novo submitted Jan 2026, not cleared globally." Per this source, Hugo got general-surgery indications on Nov 17, 2026, and Ottava received De Novo authorisation in July 2026. General surgery was about half of da Vinci's FY2025 procedures, so Hugo reaching that indication within about a year of first US clearance is faster than the 5–10-year sequence implies. It deserves its own verified news ingest before $sync edits the thesis. The engineer's per-indication framing ("you have to get it separately for each surgery") still supports the regulatory-moat mechanism. The author's US-pathway correction (510(k) clinical data isn't always required, and one clearance can cover several procedures) softens it.

**[[Macro & Technology/Humanoid Robotics Supply Chain]], Layer 1 (Harmonic Drive "humanoid orders inflecting") and Layer 2 (hands as the frontier subsystem): challenges Layer 1, supports Layer 2.** The macro note lists HDS 6324.T as a watchlist add on humanoid order inflection (¥2.5B expected FY3/26, possible 2–3× FY3/27). Per the Nov 19 briefing, 1H humanoid + AI orders were ¥1.5B against ¥7.9B medical, the latest quarter was only in the ¥200M range, mass production is assumed 2028–2030, and hand actuators are at the concept stage. The 1H order surge is semicap plus surgical robots. That is a better result for the ISRG/surgical-robot demand read than for the humanoid read. The president's comment that the hand is "running late" in customers' prototype-to-production flow supports the Layer 2 claim and the adoption framework's "pre-chasm" call. Adoption marker #1 (any OEM publishing MTBF or fleet-uptime data) is still unmet, and the author's change-my-mind list asks for the same field data. Figure's 56% home success rate is the first third-party-style task metric, but it is company-run and not a reliability statistic.

**[[Theses/TER - Teradyne]] (UR cobots) and [[Theses/NVDA - Nvidia]] (physical-AI option value): weak match, no change.** Agility's tool-swap design and the "grippers first" ordering suggest cobot-plus-end-effector automation keeps winning fixed-object work for longer, which mildly supports the incumbent cobot position. For NVDA, the piece confirms the brain side moves weekly while the body gates deployment, which is consistent with the macro note's "option value, not earnings."

Honest read: low-to-moderate signal for the live book. Nothing here touches holdings directly. The most useful outputs are (a) the Hugo/Ottava status corrections for the ISRG thesis, (b) the HDS order-mix datapoint against the macro note's inflection claim, and (c) a surgical-instrument reference class for dating humanoid dexterity.

## Source Excerpts

> "The conclusion of the dialogue is that spreading into work that needs dexterous hands will take longer than the schedules the companies talk about, and that in the meantime robots built for a single job make money first."

> "Each instrument contains a programmed memory chip, and this chip prevents the instrument from being used once it passes a set number of uses. The default used to be 10 uses, and in 2020 the company extended some instruments to between 12 and 18."

> Engineer: "On technology alone, automating da Vinci is faster. The hardware that can do surgery already exists, and it's a situation where you only need to add judgment and motion… a humanoid has to move its own body to hold the surgical tool and move it. There's one more layer."

> Engineer: "Two humanoids come in, one holds the endoscope, and they work together on their own to do the surgery, and the price is a fraction of da Vinci's. Then of course it gets replaced."

> Engineer, on partial surgical automation: "like me driving the whole highway and having the car do only the parking."

> "Robot hands at the leading companies last 300,000 to 500,000 cycles… Warehouse work means 8,000 to 10,000 grasps a day, so a hand could break down after about a month of use." (Geek+ R&D head, via Yicai; one person's remark, conditions unstated.)

> "First-half orders for the medical application, which includes surgical robots, were 7.9 billion yen… The application combining AI and humanoids was 1.5 billion yen… the hand seems to be running late." (Harmonic Drive Systems Nov 19 briefing, via PhotonCap.)

> Engineer, on price competition: "Unless you have deep technology of your own like Harmonic Drive Systems, or a machine like Intuitive's da Vinci that's technically excellent, expensive, and takes so long to learn that surgeons don't want to learn a new one… you can be caught up. Especially on the humanoid side."

> "If Tesla starts handing robots to outside companies earlier than the end of next year and publishes hand lifespan as numbers measured in the field, I'd have to drop the view that the hand problem lasts a long time."
