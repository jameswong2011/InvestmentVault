---
date: 2026-09-06
tags: [research, Neoclouds, AI-infra, NBIS, NVDA]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
propagated_to: [NBIS, NVDA]
source: 'https://shattered.io/h100-h200-b200-cloud-gpu-pricing-2026'
source_type: news
---

# 2026-09-06 - NBIS NVDA - H100 Rental Halves to 3.38 Median Specialist Tier - news

## Thesis Delta

Consensus tape (and BofA's August spot framing) still treats GPU-hour scarcity as near all-time-high *spot* tightness even on aging Hopper silicon; this source implies a two-market structure instead — AIMultiple median H100 ~$3.38/hr (half the early-2024 $7+ print) with Nebius explicitly inside the specialist mid-tier $3.19–$4.59 band, while hyperscaler on-demand still clears $6.88–$10.98 and memory (not die) is the binding constraint. For [[Theses/NBIS - Nebius Group]] that is a live read on the gpu-rerent / wholesale-vintage falsifier: the Microsoft live book (~$3.35) now sits *at* the tracked median rather than at a temporary trough, and the vault's working $10 Rubin going-forward rate lives above today's specialist H100 card — supportive of contracted mid-tier pricing power only if take-or-pay coverage survives the memory-driven premium on H200/B200. For [[Theses/NVDA - Nvidia]] the Huang/Kress "sold out / bottleneck through FY28" tape is reinforced on the demand side, but the price signal that markets should watch is HBM scarcity marking up the newest chips, not H100 list prices recovering to 2024 peaks.

## Summary

Shattered.io's September 2026 cross-tracker synthesis argues that cloud GPU rental has split into three products that share a chip name but not a clearing price. Marketplace / community floors (Vast.ai, RunPod community) advertise H100 80GB from about $1.49–$2.99/hr; specialist clouds — Lambda, **Nebius**, and Crusoe are named explicitly — sit in a $3.19–$4.59 mid-tier; hyperscaler on-demand (AWS/Azure/GCP) still posts $6.88–$10.98. The piece's headline number is AIMultiple's Cloud GPU Rental Price Index (updated 25 Aug 2026): median H100 across the tracked cohort ~$3.38/hr, down from more than $7/hr in early 2024 — a genuine >50% collapse on the aging chip even as Bank of America (Vivek Arya, mid/late August 2026 via TheStreet and TechFlowPost) describes H100 spot near ~$2.77–$2.80 and "near all-time highs" on a YoY +33% climb. Those two statements are not contradictory once the cohort is separated: the index median is a multi-provider blend that has rebased with supply; BofA's spot series is a scarcity/ATH framing on the same silicon that still rose through most of 2026 because any working GPU, old or new, outran additions.

The mechanism the article advances is memory-first, silicon-second. H200 (141GB HBM3e) and B200 command steeper premiums and thinner public rate cards precisely because HBM/DRAM redirected into data-center parts; Reuters/Morgan Stanley "chipflation" colour (memory prices ~6× over the prior year; DDR4 QoQ prints as high as 93–98% in early-2026 notes) sits alongside Nvidia CFO Colette Kress's Aug 26 2026 guidance that supply remains a bottleneck "at least through the end of fiscal year 28," and Jensen Huang's same-call line that supply covers confident 70% growth while demand runs higher. Specialist H100 at $4.59 converging with H200 at the same sticker is already pushing buyers to default to the newer memory-rich chip when cards meet — which, the piece argues, dumps residual H100 demand onto the marketplace floor and explains why sub-$2 peer-to-peer listings proliferated in 2026 even as BofA's spot series printed YoY gains.

For neocloud underwriting the market-impact section is the operational read: hyperscalers absorb memory cost inflation across reserved-instance books; specialist clouds (CoreWeave and Nebius named via a BofA/Seeking Alpha 17 Aug 2026 note as "taking advantage of stronger pricing dynamics") hold the mid-tier where reliability-seeking buyers land after rejecting oversubscribed $1.49–$2 floors; startups that need production uptime pay 2–4× the advertised marketplace headline. AMD MI300X undercuts Nvidia tiers ($1.85–$3.45 typical mid) and Google alone publishes a full TPU v6e rate card ($1.22 3-yr commit to $2.70 on-demand), but neither displaces the Nvidia three-tier structure the article maps. Forward colour through 2027: H100 marketplace drifting toward ~$1; B200 rate-card transparency rising; memory — not die — setting the new-chip floor through at least FY28 per Kress.

## Evidence

**Three-tier H100 / H200 / B200 rental grid (Sep 2026)** [web: shattered.io; Thunder Compute; RunPod; CloudZero]

| Chip | Marketplace / community floor | Specialist mid-tier (Lambda / Nebius / Crusoe named) | Hyperscaler on-demand |
|---|---|---|---|
| H100 80GB | $1.49–$2.99/hr | **$3.19–$4.59/hr** | $6.88–$10.98/hr |
| H200 141GB | $3.59/hr (RunPod Community) | $4.31–$4.59/hr | $5.58–$6.35/hr |
| B200 | Limited public data | $5.89/hr (RunPod tier via Hackceleration) | $8.64/hr (normalized Flex est.) |

**H100 path since 2024 vs BofA spot** [web: shattered.io → AIMultiple 25 Aug 2026; BofA / TheStreet 12 Aug; TechFlowPost 18 Aug]

| Period | H100 print | Provenance |
|---|---|---|
| Early 2024 | $7+/hr median | AIMultiple Cloud GPU Rental Price Index |
| Mid-2026 (index) | **~$3.38/hr median** (~half early-2024) | AIMultiple (25 Aug 2026) |
| Aug 2026 spot (BofA) | $2.77–$2.80/hr; +2% MoM; **+33% YoY**; A100 flat $1.65 (+17% YoY) | Vivek Arya via TheStreet / TechFlowPost |
| Thunder Compute (1 Sep 2026) | RunPod $2.89 → GCP a3-highgpu-8g $10.98 | Thunder Compute H100 blog |
| CloudZero (late Aug 2026) | Vast.ai $1.49 → Azure $6.98/GPU-hr | CloudZero H100 breakdown |

**B200 / Blackwell public-thin prints** [web: shattered.io → BofA]

| Print | Level | Note |
|---|---|---|
| BofA spot mid-Aug 2026 | ~$5.66/hr | Arya note |
| BofA ~1w later | $5.63/hr (−2% MoM, +7% YoY) | TechFlowPost-covered report |
| RunPod guide | $5.89/hr | Retail tracker |
| Normalized multi-GPU pod | up to $8.64/hr | Flex-style estimate |
| Blackwell Ultra / GB200 | No public $/hr | Direct hyperscaler / lab contracts |

**H200 specialist convergence with H100 top-of-mid** [web: shattered.io → RunPod / Hivenet / DeployBase / Flexprice]

| Config | Rate | Date cue |
|---|---|---|
| RunPod community H200 141GB | ~$3.59/hr | Held through most of 2026 |
| RunPod secure H200 | $4.39–$4.59/hr | Same card as specialist H100 ceiling |
| Hivenet H200 SXM cluster | up to $4.31/hr | Updated 28 Aug 2026 |

**Memory / supply bottleneck colour** [web: shattered.io → Reuters 3 Jun 2026; MS via Yahoo/CNBC; Nvidia FQ2'27 call 26 Aug 2026]

| Claim | Figure | Tag |
|---|---|---|
| Memory prices (MS / Reuters) | ~**6×** over prior year | [web: reuters.com via shattered] |
| DDR4 QoQ (MS / CNBC Jan 20 2026) | +93% to +98% 1Q26 | [web: cnbc.com via shattered] |
| DRAM May-qtr / Aug step (MS Micron/SanDisk) | +40% then +15% | [web: yahoo.com via shattered] |
| Kress FQ3'26 (19 Nov 2025) | "The clouds are sold out"; Hopper/Blackwell/Ampere "fully utilized" | [web: businessinsider.com via shattered] |
| Huang FQ2'27 (26 Aug 2026) | Supply for **70% growth**; "demand is much higher"; chain "challenged" | [web: fortune.com / marketbeat via shattered] |
| Kress FQ2'27 | Bottleneck "**at least through … fiscal year 28**"; customer forecasts ~2× next-year demand vs shippable | [web: investopedia.com / techtimes via shattered] |

**Competitive $/hr stack (cheapest tracked → typical mid)** [web: shattered.io]

| Vendor / chip | Floor | Mid-tier | Note |
|---|---|---|---|
| Nvidia H100 | $1.49 (Vast.ai) | **$3.38 median (AIMultiple)** | Down from $7+ early-2024 |
| Nvidia H200 | $3.59 (RunPod Community) | $4.31–$4.59 | Narrowing gap vs H100 |
| Nvidia B200 | $5.63–$5.66 (BofA spot) | $5.89–$8.64 | Thin public data |
| AMD MI300X | $1.85 (Vultr) / $1.99 (DigitalOcean) | $2.39–$3.45 | Undercuts Nvidia tiers |
| AMD MI355X | $2.59 (single provider) | n/a | Early cloud |
| Google TPU v6e | $1.22 (3-yr) | $2.70 on-demand | Only full public rate card |
| Google TPU v7 Ironwood | ~$1.60 Anthropic contract est. | No public O/D (est. up to $12) | Negotiated |

**Specialist-tier winners named** [web: shattered.io → Seeking Alpha / BofA 17 Aug 2026]: CoreWeave and **Nebius** "taking advantage of stronger pricing dynamics" as reliability demand holds in the mid-tier; startups needing uptime pushed from $1.49–$2 floors into **$4–$7 specialist** or **$7–$11 hyperscaler** bands (2–4× marketplace headline).

## Contradiction Check

**Supports [[Theses/NBIS - Nebius Group]] §Key Non-consensus Insights #5 and the sector DDTL bear transmission path — with a rate-level caveat on Insight #6 / working $10 book.** Insight #5's load-bearing claim is that CRWV-style second-cycle re-rent is the broken mechanic when GPU rental rates fall 50–70% from peaks against covenant marks; this source's AIMultiple median ($7+ → $3.38, ~half) is exactly that peak-to-now path and names Nebius inside the specialist $3.19–$4.59 band that still clears above the Microsoft live wholesale vintage (~$3.35 in the thesis Summary). That is **supportive** of NBIS's contracted mid-tier positioning versus marketplace floors, and of BofA's "stronger pricing dynamics" colour for Nebius/CoreWeave — but it is **not** a fire of any registered `## Conviction Triggers` (those remain Q3 active-MW ≥600MW / exit ARR / ClickHouse-Avride cash for HIGH; >20% power miss / >15% dilutive raise / AI-cloud adj EBITDA <35% for LOW; YE power miss / Meta flexible tranche / GPU-collateral debt for CLOSE). On Insight #6 / Key Metrics "Working Rubin hour **$10**": today's specialist H100 card tops out near $4.59 and BofA B200 spot ~$5.63–$5.66 — so the $10 working book is still a *forward Rubin density / signed $20–25M/MW* construct, not something this H100 median validates. Honest read: source confirms the 50%+ H100 reprice that makes GPU-collateral re-rent dangerous for peers, and places Nebius in the paid mid-tier; it does **not** confirm the $10 Rubin cash rate and does **not** substitute for the Q3 active-power print. **Do not change conviction/status.**

**Supports [[Theses/NVDA - Nvidia]] demand/sold-out narrative; challenges any residual "H100 ASP recovery to 2024 peaks" shorthand.** Huang/Kress FY28 bottleneck language and the memory-not-die framing align with NVDA's Data Center / HBM scarcity story and with the ASIC/efficiency Outstanding Questions (efficiency does not free HBM). The median halving is a *rental* path on aging Hopper, not a rebuttal of Nvidia's ship-constrained growth guide — but it does mean secondary-market H100 $/hr is no longer the scarcity thermometer; H200/B200 premiums and HBM inflation are. NVDA has no `## Conviction Triggers` section to touch.

**Sector cross-check [[Sectors/Neoclouds & GPU-as-a-Service]]:** reinforces the vault's pricing-floor pressure from sub-$2 aggregators and the specialist-vs-hyperscaler spread; Nebius named as mid-tier beneficiary is consistent with holding NBIS as the higher-quality pure-play inside a still-bearish sector frame.

## Source Excerpts

> "AIMultiple's Cloud GPU Rental Price Index, updated August 25, 2026, found that the median H100 rental price across its tracked cohort now sits around $3.38 an hour, down from more than $7 an hour in early 2024."

> "Specialist clouds such as Lambda, Nebius, and Crusoe occupy the middle, offering more reliability and support without hyperscaler markup."

> "| H100 80GB | $1.49–$2.99/hr | $3.19–$4.59/hr | $6.88–$10.98/hr |"

> "Bank of America analyst Vivek Arya … put H100 spot rental prices at roughly $2.80 an hour, describing GPU spot prices broadly as sitting near all-time highs even for older silicon."

> "Kress followed with a warning … supply would 'remain a bottleneck, at least through the end of fiscal year 28.'"

> "Specialist clouds like CoreWeave and Nebius sit in the middle, benefiting from the pricing dynamics that Bank of America flagged in an August 17, 2026 note … which found both companies 'taking advantage of stronger pricing dynamics.'"
