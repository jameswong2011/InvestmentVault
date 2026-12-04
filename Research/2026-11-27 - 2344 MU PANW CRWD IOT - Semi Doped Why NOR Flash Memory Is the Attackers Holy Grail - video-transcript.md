---
date: 2026-11-27
tags: [research, Cybersecurity, Memory, NOR-flash, secure-flash, '2344', MU, PANW, CRWD, IOT, hardware-root-of-trust, supply-chain-attack, Cyber-Resilience-Act, post-quantum, LMS]
sector: Cybersecurity
ticker: '2344'
source: 'https://daily.semidoped.com/p/new-episode-why-nor-flash-memory'
source_type: video-transcript
title: 'NEW EPISODE: Why NOR Flash Memory Is the Attacker''s Holy Grail'
publication: 'Semi Doped (Austin & Vik)'
author: 'Austin Lyons (Semi Doped / Chipstrat) with guest Nir Tasher (Winbond)'
published: 2026-11-27
gmail_message_id: 1a21d66c6ee8a984
source_words: 7131
propagated_to: [MU, CRWD, PANW, IOT]
---

# NEW EPISODE: Why NOR Flash Memory Is the Attacker's Holy Grail

## Thesis Delta

Consensus treats NOR flash as the forgotten, commoditised corner of memory (Micron reports it as 'Other (NOR)' at about $0.19B, flagged immaterial in [[Theses/MU - Micron Technology]]), and treats device security as a software and endpoint-agent market owned by [[Theses/CRWD - CrowdStrike Holdings]] and [[Theses/PANW - Palo Alto Networks]]; this Semi Doped episode, in which Winbond's Nir Tasher argues that AI-lowered attack cost plus the EU Cyber Resilience Act (CRA, main obligations 2027) pull the root of trust down into a monolithic, hardware-only secure NOR die, implies that the security value in billions of connected devices (refrigerators, street lamps, routers, EV chargers, server boards) is migrating to a layer that no endpoint agent reaches and that the market still prices as a commodity part, so the mispriced variable is the secure-NOR attach rate and its price adder over standard NOR, not DRAM-style bit pricing. The beneficiaries sit outside the vault's coverage (Winbond 2344.TW as the sponsor-guest; Macronix, Infineon and GigaDevice as named-by-us peers the guest declined to credit), so the actionable output is a key question rather than a conviction change: does the CRA compliance clock convert secure NOR from a niche premium SKU into the default design-in for EU-sold connected products during 2027, and does that show up as a measurable ASP and margin uplift in Winbond's flash segment? Flag only: no conviction or status change, and no registered → HIGH/LOW/CLOSE trigger fires on this source alone.

Conviction-trigger touches (ingest identifies, `/sync` writes): none on held names. [[Theses/MU - Micron Technology]] is unaffected because NOR is immaterial to its mix, which is itself the point: the large-cap memory vendor has ceded the segment where the security re-rating would land. [[Theses/CRWD - CrowdStrike Holdings]] Insight #4 (the agentic-AI lead as a 'mindshare-capture moat') and [[Theses/PANW - Palo Alto Networks]] Insight #1 (unified telemetry flywheel) both assume that AI-era attacks are best met by AI-era software telemetry; Tasher's 'fighting fire with fire' argument is the opposite claim for the embedded and boot layer, which bounds rather than breaks those theses because neither company's agents run on refrigerators, lamps or BMCs in the first place. Mental-model triggers for a later `/sync`: Industry-Semis #2 (qualification-gate monopolies: a monolithic security die, security-certified fabs and per-device attestation keys are a qualification wall that share data on commodity NOR will not show), Industry-Semis #8 (architecture transition remaps the bottleneck: trust logic moves from a companion MCU or software stack into the flash die itself), Industry-Semis #14 (reclassification: a regulated security component can rerate out of the commodity-NOR bucket if attach is forced by law), Industry-Semis #16 (geopolitical bifurcation: the supply-chain-attestation pitch favours non-China vendors for Western critical infrastructure), Generalist [G-10] base rates (TPMs, secure elements and secure-boot features historically took far longer to reach default status than vendors forecast, and 'drop-in' rarely means zero software work, as Tasher himself concedes), Generalist [G-13] expectations (the price of NOR vendors embeds a commodity memory cycle; the single variable worth isolating is regulated attach rate).

## Summary

The episode is a sponsored-guest conversation, lightly edited for clarity, between Austin Lyons (Semi Doped co-host; Vik Sekar does not appear in the transcript) and Nir Tasher of Winbond, the Taiwanese specialty-memory house that, in Tasher's words, 'sells billions of such devices every year' into everything from earbuds to data centres. Austin opens with a news hook from earlier in November (remote attacks that cycled the temperature of supermarket refrigerators so that food spoiled) and with the observation that LLMs and agentic coding have made writing malicious code as easy as writing any other code, then asks why anything running software is vulnerable and why a memory component should matter. Tasher's answer frames NOR flash as the place where everything starts: in modest devices the flash holds all of the software, in complex ones it holds the boot code that brings up the operating system, and in both it stores the credentials (Wi-Fi passwords, serial numbers) that must persist across power cycles. Because the flash is non-volatile, it is also, he says, 'a very good place to put malicious code' if the attacker wants that code to survive a reboot, which is why he calls a 'dormant and resilient' compromise of the flash the attacker's holy grail.

The central argument has three legs. First, remote attacks dominate ('99.9% of the time, it's a remote attack'), so the attacker's economic problem is persistence: after months of effort, a power cycle that restores a clean image wastes the work, whereas a modified flash survives reboots, is invisible to antivirus software that does not run on routers, televisions or refrigerators, and forces a physical reflash (a technician climbing every street lamp, or touching every one of tens of thousands of server boards in a data centre) to remove. The payload need not be large; Tasher says modern flash attacks mostly insert a small stub that opens an external TCP port, a persistent 'window open' through which the attacker can return at will. Second, software cannot defend software in an AI world: the old barrier of needing rare, experienced hackers to find vulnerabilities has collapsed because AI tools find 'very creative ways around those protections', and since no software is perfect, Winbond chose to implement the protection as fixed hardware logic on the flash die, where the attack surface is small enough to be exhaustively verified, a CPU or microcontroller cannot be repurposed, and the security adder stays small enough to make secure flash price-competitive with standard flash. Third, physical and supply-chain attacks are addressed by monolithic integration (no inter-die signals to probe after decapping) and by built-in cryptographic device attestation that lets a customer interrogate each part at any point in its life to prove it is a genuine Winbond die carrying unmodified code.

Around those legs Tasher layers the regulatory and future-proofing case. The EU's CRA, which he describes as mandatory from 2027, requires that any product processing data be updatable when vulnerabilities are found, so firmware updates move from a rare event to a routine one, which multiplies the number of moments at which flash content changes and therefore the number of opportunities to subvert it; Winbond's flash checks that update commands are signed, that the image itself is signed by the code owner's key held in the device, and that the new version is newer than the old (blocking downgrade attacks). Too many failed authentications lock the device, and Winbond deliberately prefers a halted system to one that continues after any unexplained content change, malicious or not. The cryptography is described as quantum-safe from the start, using LMS (Leighton-Micali Signatures, a hash-based scheme) for signing, firmware update and supply-chain attestation, on the logic that RSA and elliptic-curve schemes rest on factoring and discrete-log problems that a future quantum computer could shorten from billions of years to hours or days.

The scope of the claims matters for how much weight we give them. Tasher is explicit that the product is a drop-in replacement for standard NOR that takes a device 'from zero hardware security to almost a hundred percent hardware security', but he also concedes that software changes are needed to use the full feature set, that monolithic dies are not impossible to attack (only limited to state actors with billion-dollar budgets), that Winbond cannot fully control its own employees, and that he knows 'absolutely nothing' about quantum computing beyond what he has read and heard. He asserts that 'there are other secure flash vendors out there' but that he has not 'seen anything concrete from them'; that is a sales line from the sponsor rather than a market fact. The episode carries no unit, revenue, ASP, attach-rate or design-win numbers for secure flash, so everything investable in it is mechanism and regulatory timing rather than quantified demand.

## Framework / Mental Model

Tasher implicitly lays out an attacker-economics framework for embedded security, which we name here the 'identification versus reuse' frame, because it is the most reusable idea in the episode and applies well beyond flash.

- **Identification cost versus reuse cost.** Any attack has an identification phase (reverse-engineering a device, finding vulnerabilities) and a reuse phase (applying that knowledge to other units of the same make and model). The dangerous asymmetry is a high identification cost paired with near-zero reuse cost: buy the best-selling router on Amazon, spend a couple of months reverse-engineering it, then compromise millions of installed units in seconds each. The defensive goal is thus to make the effort to attack each device roughly equal, so that breaking one unit does not break the fleet; Tasher argues that per-device keys in hardware achieve this, whereas a software vulnerability, once found, generalises across every unit until it is patched.
- **Persistence value.** The value of a compromise to the attacker scales with how long it survives and how hard it is to remove. Volatile compromises (RAM) die on reboot; non-volatile ones (flash) persist, evade antivirus that does not run on the device class, and impose physical remediation cost on the victim (technician visits per device). Flash therefore concentrates attacker value and should concentrate defensive spend.
- **Attack-surface verifiability.** Software defences have combinatorially large state spaces and can be repurposed; fixed-function hardware logic has a small, enumerable state space that can be verified 'right up to a hundred percent of possible combinations'. The heuristic is that the defence layer must be less expressive than the thing it protects.
- **Physical-attack tiering by package architecture.** Multi-die packages (standard flash plus a security controller in one plastic body) can be decapped and the inter-die bus probed by modestly resourced attackers, which leaks secrets and enables fleet-wide reuse; monolithic dies push physical extraction up to state-actor budgets. Tasher's methodology is to classify attackers by budget and code of conduct (state actors, constrained in what they do with knowledge, versus non-state actors with no such constraint) and to place the cost of extraction above the budget of the less constrained class.
- **Substitution-point analysis for supply-chain attacks.** Ask which component in a system is cheapest to counterfeit with a malicious twin. Counterfeiting a GPU or CPU from a known vendor is a multi-billion-dollar effort; counterfeiting a standard NOR part (same package, same marking, same behaviour until a trigger) is within reach because the design knowledge is widespread across many flash vendors. The weakest link is thus the cheapest plausible substitute sitting on the boot path, and the defence is cryptographic attestation of that specific part across its life cycle rather than more supervision of human logistics.

Applied to a new device class, the frame asks four questions in order: where does the boot code and credential store live, what is the reuse cost once one unit is broken, which package architecture protects the trust logic, and which part on the boot path is cheapest to counterfeit. Any vendor or product failing more than one of those is, on Tasher's logic, a fleet-scale persistence risk.

## Evidence

| Data point | Value | Provenance |
|---|---|---|
| Winbond flash shipments | 'billions of such devices every year' (no unit figure given) | [1×: Semi Doped / Winbond] |
| Share of attacks that are remote | '99.9% of the time' (rhetorical, not a measured statistic) | [1×: Semi Doped / Winbond] |
| Recent DRAM price move cited by guest | 'three, five, tenfold' spike | [1×: Semi Doped / Winbond] |
| Micron NOR revenue | ~$0.19B, 'Other (NOR)', immaterial | [vault: MU thesis] |
| EU Cyber Resilience Act | mandatory requirements 'starting 2027'; firmware must be updatable for any data-processing product | [1×: Semi Doped / Winbond] |
| Typical PC BIOS reflash duration (historic) | 2–5 minutes | [1×: Semi Doped / Winbond] |
| Phone firmware update cadence cited | once or twice a month | [1×: Semi Doped / Winbond] |
| Supermicro PCB implant case | 'almost 10 years ago', device between flash and SoC | [1×: Semi Doped / Winbond]; underlying 2018 report was denied by the named companies and never independently confirmed [est.] |
| Truck-driver bribe illustration | ~$500/month wage, $100 bribe (illustrative) | [1×: Semi Doped / Winbond] |
| Cost to counterfeit a CPU/GPU with a backdoor | 'billion dollar or multi-billion dollar effort' | [1×: Semi Doped / Winbond] |
| Physical extraction from monolithic die | limited to state actors with ~$1B yearly budgets | [1×: Semi Doped / Winbond] |
| Router reverse-engineering time in example | 'a couple of months', then seconds per additional device | [1×: Semi Doped / Winbond] |
| Signature algorithm | LMS (Leighton-Micali), hash-based, used for signing, firmware update and attestation | [1×: Semi Doped / Winbond] |
| Classical crypto break time | 'billions of years' classically versus 'hours, maybe days' with quantum algorithms | [1×: Semi Doped / Winbond] |
| AI autonomous cyber attack disclosure | attributed by guest to 'Google … last week' (attribution unverified) | [1×: Semi Doped / Winbond] |
| Secure-flash ASP premium, revenue, design wins, attach rate | not disclosed | n/a |

| Secure-flash feature | Attack it targets | Mechanism (per guest) |
|---|---|---|
| Authenticated commands | Remote modification of flash content | Every write/erase command must carry a cryptographic signature from a long key |
| Signed firmware images | Malicious updates | Device checks image signature against the code owner's key provisioned in the flash |
| Anti-rollback | Downgrade to a vulnerable version | Device refuses images with an older version number |
| Retry lockout | Brute-forcing authentication | Device locks after repeated failures |
| Fail-stop on content change | Silent corruption, malicious or accidental | System halts and requests human intervention |
| Monolithic die | Decap and inter-die probing | Security logic and storage on one silicon die |
| Device attestation | Counterfeit or swapped parts in logistics | Per-device key and serial prove genuine Winbond origin and unmodified code at any life-cycle point |
| LMS signatures | Future quantum attacks on RSA/ECC | Hash-based scheme not reliant on factoring/discrete-log hardness |

| Target market named in episode | Why flash matters there |
|---|---|
| Refrigerators, supermarket chains | Centrally controlled, networked, no antivirus; recent remote temperature attacks |
| Street lamps / city networks | Fleet-scale remediation requires a technician per pole |
| Home routers | Linux, ample RAM, strong processors, ideal denial-of-service bots |
| Smart TVs, earbuds, appliances | Whole software image in flash; no endpoint security |
| EV chargers, cars | Named as drop-in candidates for existing designs |
| Data centres / server boards | Boot code in flash; tens of thousands of boards to reflash; supply-chain substitution risk |

## Contradiction Check

[[Theses/MU - Micron Technology]]: no thesis element is challenged; the 'Other (NOR) $0.19B, immaterial' line in §Business Model & Product Description stands. The second-order read is that if secure NOR does rerate on regulation, Micron has effectively left that value on the table to specialists, which is consistent with the thesis's HBM-and-data-centre focus and does not touch any Conviction Trigger.

[[Theses/CRWD - CrowdStrike Holdings]] (status monitoring, conviction medium) and [[Theses/PANW - Palo Alto Networks]] (status active, conviction medium): the episode argues against the generalised version of CRWD Insight #4 (the 12–24 month agentic-AI lead) and PANW Insight #1 (the unified telemetry flywheel), namely that AI-era threats are best answered by AI-era security software, because Tasher's claim is that any software defence is 'fighting fire with fire' and will eventually be out-searched by AI-assisted attackers. For the theses as written, though, the conflict is narrow: both companies' moats are built on enterprise endpoints, identity, cloud and network telemetry, and neither runs an agent on a refrigerator, a lamp, a BMC or a router, so the episode describes a layer outside their served market rather than a substitute inside it. The honest read is that this source neither strengthens nor weakens either thesis; it does, however, add a qualifier to the [[Sectors/Cybersecurity]] macro-shift that geopolitical escalation is converting cyber from discretionary to compliance spending, since the CRA routes part of that compliance spend into the hardware bill of materials (a component-vendor revenue line) rather than into security subscriptions.

[[Theses/IOT - Samsara]] (status monitoring): the 'hardware-embedded 3-year contracts' insight assumes Samsara-supplied gateways and cameras are a switching-cost asset; the CRA's updatability and verifiable-firmware requirements make those gateways a compliance liability that Samsara must engineer against before EU obligations bite, which is a cost item, not a thesis break. No registered trigger touched.

[[Sectors/DRAM & HBM Memory]]: the sector note lists Winbond only as a legacy-DDR4 capacity adder; this episode shows the other half of Winbond's identity (specialty NOR with a security premium) that the vault does not track. That is a coverage gap, not a contradiction.

The low-signal caveat applies. The guest is the vendor, the episode is effectively a product explainer with no financial data, the 'other vendors have nothing concrete' claim is contradicted by our own knowledge that Macronix (ArmorFlash), Infineon (Semper Secure) and others market secure NOR [est.], and the Supermicro anecdote rests on a 2018 report that the named companies denied and that was never substantiated [est.]. The mechanisms (persistence value, reuse-cost asymmetry, substitution-point analysis, fail-stop design) are sound and transferable; the commercial claims (drop-in, near-100% security, competitors absent) should be discounted until secure-NOR attach or pricing appears in a vendor's reported numbers.

## Source Excerpts

> "So the holy grail for most attackers, I'd say, is to mount what we call dormant and resilient attack or attack vector that will stay in the system, even through power cycles. And in many cases will be almost impossible to remove." (Nir Tasher)

> "It's much easier to just open some external TCP port and allow those attackers to engage at any given time with the system." (Nir Tasher)

> "However, today with AI, the barrier is so low. And there is nothing like a perfect software." (Nir Tasher)

> "If we do this with software, it's like fighting fire with fire." (Nir Tasher)

> "The security is an add-on. The smaller we can make it, the smaller the price adder is going to be and the price to the end customer. And we want secure flash to replace standard flash." (Nir Tasher)

> "If you have a multi-die package, it's much easier for an attacker to open that the package up, you will call it decapping." (Nir Tasher)

> "What you can do is find a vulnerable place, which is much easier to counterfeit. And that is the flash device because there are flash device vendors other than Winbond. There is one US based and many that are based in other geographies." (Nir Tasher)

> "When security research groups lists the the most, say, the highest threats, supply chain attack always comes first place... even before AI-based attacks." (Nir Tasher)

> "Just by replacing existing flash with our secure flash, you can go from zero hardware security to almost a hundred percent hardware security. Obviously there are some software changes that needs to take place." (Nir Tasher)

> "The algorithm that we use for the signing and the supply chain protection and firmer update is called LMS." (Nir Tasher)

Austin said the image of an intruder plugging a USB stick into a data-centre rack "doesn't make as good of a movie" as the reality of remote compromise, and closed by telling device designers, from data centres down to earbuds, to talk to Winbond or "some other third party expert, unbiased expert" about moving to secure flash.
