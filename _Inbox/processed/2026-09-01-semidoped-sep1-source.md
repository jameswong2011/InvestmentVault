---
source: 'https://semidoped.substack.com/p/daily-update-september-1st-2026'
title: 'Daily Update - September 1st, 2026'
---

# Daily Update - September 1st, 2026

Hello world, it’s Tuesday, September 1st.
China’s CXMT has begun small-batch HBM3E production with a 2027 mass-output target, making it the first Chinese manufacturer to reach even trial-stage output of the memory that powers AI accelerators. ASML’s High-NA EUV tool has entered high-volume logic production for the first time, and Kioxia and SanDisk are committing a joint $31 billion to expand NAND capacity in Japan.
Let’s get into it.
— Austin & Vik
Quick hits, high signal. Takes from semi industry experts. Sign up for free daily updates!
Subscribe
Be sure to check out the
Semi Doped podcast
on YouTube or your favorite podcast player!
Tell us how to make Semi Doped better!
Give us your feedback
! ❤️
China’s CXMT Enters HBM3E Risk Production With 2027 Mass-Output Target
Chang Xin Memory Technologies has begun small-batch production of HBM3E chips, according to reporting from Seoul Economic Daily and Korea JoongAng Daily, marking the first time a Chinese manufacturer has reached even trial-stage output of the high-bandwidth memory that powers AI accelerators.
Alibaba is
reportedly in early testing of the chips
, making it the first named customer for a Chinese-made HBM product.
SK Hynix, Samsung, and Micron currently hold the entire commercial market. Tom’s Hardware
puts a mass-production timeline at 2027
, a date that would give CXMT roughly two years to close a yield and stacking-process gap that took Korean firms years to narrow. Risk production means usable parts come out, not that the economics work yet.
Vik
:
The Information reported that CXMT might be 3-5 years away from have HBM3e ready for mass market. China does not pose a threat to HBM any time soon. In the era of custom base die, the gap gets even wider if China does not access to EUV-class logic nodes.
Architect Labs Claims AI-Designed Accelerator Beats Jetson Orin Nano 3.4x on Performance Per Watt
Architect Labs has published a paper describing Redwood, an AI accelerator it says was designed, verified, and deployed end-to-end by an AI system from a high-level specification provided by two human architects. The system autonomously generated RTL, UVM environments, formal proofs, firmware, and compute kernels in under two weeks, with every block reaching 95% coverage. Redwood Nano, the FPGA variant running on an AMD Versal VPK180 at 250 MHz, ran Qwen3-0.6B inference and, when projected onto Samsung 8 nm, is claimed to deliver 1.75x the decode throughput at 1.9x lower power than a measured Nvidia Jetson Orin Nano baseline, a 3.4x performance-per-watt gain. The paper also notes that Qwen running on Redwood was used to help design the next-generation Redwood, which the team describes as an early step toward recursive self-improvement.
Sources:
architectlabs.com
Austin:
A proof-of-concept running on an FPGA, but still the fact this was designed in two weeks with only the specs and guidance from the architects is incredible.
Vik:
Everybody be vibe codin chips these days. Never would have thought this would have ever been possible 10 years ago. Great times we live in.
ASML High-NA EUV Enters High-Volume Logic Production for First Time
ASML confirmed that its High-NA EUV lithography tool has
reached its first high-volume logic product
, marking the technology’s transition from development and early qualification into full production deployment.
The milestone validates the manufacturing path chipmakers have mapped toward sub-2nm process nodes, where High-NA’s tighter numerical aperture enables the finer patterning that conventional EUV cannot achieve at scale. The gap this creates looks durable: UBS Group analysts
predict China is unlikely to develop a viable alternative
to ASML’s top lithography tool within the next decade, citing the depth of engineering complexity involved. That’s a long runway for chipmakers already running the machines.
Vik:
Who’s buying these things that cost $400M? TSMC has been against high-NA EUV if I remember right, because they consider it too expensive. I’m guessing Intel then; they won’t want to miss this bus like they missed the EUV bus at 10nm.
Samsung Electro-Mechanics Lands $780 Million MLCC Deal for AI Servers
Samsung Electro-Mechanics disclosed a
1.07 trillion won MLCC supply contract
with a global customer, a figure Korea Times converts to roughly $780 million, making it the largest single passive-component order the company has publicly reported.
The buyer hasn’t been named, but multiple Korean outlets describe the counterparty as a major global tech company with AI server procurement at the center of the deal. MLCCs, the small ceramic capacitors that filter power across every circuit board in a server rack, typically attract none of the attention lavished on GPUs or HBM, yet this contract lands at a scale that sits comfortably alongside significant logic and memory supply agreements. 매일경제 identifies Samsung Electro-Mechanics as
the leading MLCC supplier for AI server applications
, a position this contract would reinforce considerably.
Vik:
MLCC is a classic bottleneck trade. Nobody ever cared for these small capacitors on boards. All of a sudden everybody wants it to power their GPU boards. Hilarious!
Kioxia and SanDisk Commit $31 Billion to Expand Japan NAND Capacity
Kioxia and SanDisk have
announced a joint $31 billion investment
in Japan to expand NAND flash memory production, one of the largest single capacity commitments the sector has seen.
The two companies, long-standing partners in Yokkaichi and Kitakami fab operations, plan to channel the funds into building out manufacturing capacity at those sites. The scale of the spend reflects sustained confidence in storage demand, particularly from AI infrastructure buildout, where data centers require ever-larger volumes of NAND for both training and inference workloads. Together the partners control a substantial share of global NAND supply, so output from this expansion will carry real weight when it hits the market.
Vik
:
NAND will continue to be important in the age of AI. Everything just cannot live on DRAM, and
we know of ways to make NAND fast
.
Sector Watch
Foundry & Packaging
TSMC
1.4nm fab expansion in Taichung is running ahead of schedule, accelerating the N14 node ramp toward volume production. (
Taiwan News
)
JCET
raises its 2026 capital expenditure plan to CNY10 billion (~$1.4B) as AI advanced-packaging demand outpaces earlier forecasts, per DigiTimes. (
digitimes
)
LG Electronics
taps Samsung Foundry for AI home chips through a CoAsia SEMI-led consortium under South Korea’s K-On-Device AI program. (
The Elec
)
Memory
SK Hynix
$4 billion U.S. HBM advanced-packaging facility advances as the company targets domestic production of high-bandwidth memory for American customers. (
EE Times
)
Micron
Taiwan factory unions threaten strike over unresolved bonus dispute, raising near-term supply-continuity risk at a key DRAM site. (
Reuters
)
OpenAI
compresses its Jalapeno custom-chip design cycle to just nine months, signaling an aggressive push toward proprietary AI silicon. (
digitimes
)
Data Centers & Cloud
Nscale
closes approximately $3 billion in debt financing for two US AI campuses in Texas and North Carolina totaling up to 315 MW of capacity. (
PR Newswire UK
)
Microsoft Azure
and
AWS
launch Azure Multicloud Interconnect, a direct cross-cloud networking link marking the first formal hyperscaler interconnect between the two largest cloud platforms. (
Microsoft Azure
)
Anthropic
signs a reported $35 billion multi-year cloud infrastructure agreement with Nvidia-backed Lambda, anchoring capacity at Hut 8’s 1 GW Beacon Point campus in Texas. (
Data Center Dynamics
)
Compute & Edge
AWS
launches EC2 R9g and R9gd instances powered by Graviton5, its first memory-optimized instances on the new in-house Arm processor. (
AWS Blogs
)
Qualcomm
raises chip prices starting September 1, a broad-based increase affecting Snapdragon and related product lines across mobile and edge markets. (
MacRumors
)
Renesas
joins the Autoware Foundation to bring open-source end-to-end AI software to its ADAS and autonomous-driving silicon platforms. (
PR Newswire
)
Optics & Networking
THine
launches new VCSEL drivers and TIAs targeting ultra-low-latency, high-density scale-up networks for next-generation large-scale AI data centers. (
Business Wire
)
EV Group
releases a process solution addressing critical wafer-bonding and lithography manufacturing challenges specific to co-packaged optics production. (
PR Newswire
)
Credo Technology
Toucan PCIe 6.x retimer achieves PCI-SIG compliance and joins the official PCIe 6.x Integrators List, clearing the path to data-center deployment. (
Investor Relations
)
Power
GE Vernova
launches a medium-voltage UPS system engineered for AI data centers and other energy-intensive facilities requiring stable power protection. (
energiesmedia.com
)
Fervo Energy
signs a record 396 MW geothermal power deal with
Google
for a Utah data center campus targeting a 2028 launch. (
Bloomberg Tech
)
Diodes Incorporated
completes its $250 million all-cash acquisition of ElevATE Semiconductor, expanding its power and analog product portfolio. (
bisinfotech.com
)
Tell us how to make Semi Doped better!
Give us your feedback
! ❤️
Thanks for reading! This post is public so feel free to share it.
Share
10
1
Share
Discussion about this post
Comments
Restacks
Nishi
2d
Liked by Semi Doped
Worth adding on Kioxia/Sandisk: that $31bn is conditional, and the release says so in its own first sentence — “anticipated significant investments in Japan, totaling over $31 billion (approximately 5 trillion yen) contingent upon government support.”
In Iwate itself, what has begun is site preparation. The construction schedule and the equipment investment are both listed as undecided.
Four years ago, announcing the building next door on the same site, Kioxia wrote the opposite: 「今回の建設投資は営業キャッシュフローの範囲内で行う計画です」 — within the range of operating cash flow.
Wrote it up this morning:
https://nishijp.substack.com/p/kioxias-new-fab-depends-on-government?r=88jslp
