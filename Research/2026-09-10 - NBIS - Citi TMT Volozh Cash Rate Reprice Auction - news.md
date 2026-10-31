---
date: 2026-09-10
tags: [research, AI-infra, neoclouds, NBIS]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://streetsignal.substack.com/p/nebius-not-nebulous-at-citi-conference'
source_type: news
propagated_to: [NBIS]
---

# Nebius (NBIS) at Citi Conference — Volozh Cash Rate Reprice Auction

## Thesis Delta

Consensus marks [[Theses/NBIS - Nebius Group]] to the multi-year signed band of ~$20–25m/MW (thesis working ~$10/GPU-hr on Rubin density) or to Nscale’s ~$7.30 lighthouse discount — treating those as *the* clearing price for incremental capacity. Volozh at Citi’s 2026 Global TMT Conference (2026-09-09) instead discloses a **three-tier waterfall discovered manually this year**: legacy bare metal ~$10–15m/MW → retail/consumer-level contracts reprice to ~$20–25m/MW → urgent short-term demand from customers unwilling to wait until 2027–28 clears at ~$40–50m/MW, with Nebius building an **auction price-discovery system** (ad-auction / ride-hailing surge DNA) as the next layer. The non-consensus read is not “rebase the book to $40–50” — that would conflate scarcity rents on residual/short-duration capacity with committed multi-year ACV — but that **uncommitted and near-term capacity is clearing well above the working $10 path**, and that management is institutionalizing that discovery via auctions rather than treating $20–25 as a static ceiling. Secondary delta: Meta and Microsoft are explicitly **financing anchors, not the core franchise** — the sweet spot is mid-market buyers of thousands to tens of thousands of GPUs on 1–3 year contracts who need the software stack, which reframes the hyperscaler concentration narrative toward a deliberate build-then-mix-shift.

## Summary

StreetSignal’s transcript notes capture Arkady Volozh’s Q&A with Citi’s Tyler Radtke at the 2026 Global TMT Conference (dated 2026-09-09). The demand section is the load-bearing disclosure: supply remains scarce while AI niches grow exponentially, so the imbalance is “getting more and more severe” and is already visible as rising prices “across the entire waterfall.” Volozh walks through how Nebius discovered that waterfall operationally — last quarter bare metal at roughly $10–15m per MW, then a manual reprice into the $20–25m/MW retail/consumer tier once demand proved higher, then a further step into $40–50m/MW for customers who need capacity *now* and will not wait for 2027–28 availability. The analytical move is from manual discovery to system: drawing on twenty years of consumer-market auction and surge-pricing experience (internet advertising, ride-hailing), Nebius claims to be among the first to build an automated auction mechanism for GPU capacity, expecting the broader B2B GPU-cloud industry to converge on commodity-/financial-market-style price discovery rather than static list rates.

On contract mix, Volozh refuses the analyst’s ask for a hard percentage split of the next gigawatt between auctions/short-term (Token Factory) and multi-year committed deals. Instead he offers a three-bucket customer framework and an optimization/de-risking logic: putting *everything* on short-term auction at $50–60m/MW would maximize near-term revenue but leave the book unprotected if demand softens. The **middle bucket — mid-range customers buying thousands to tens of thousands of GPUs on one-, two-, or three-year tenors — is named as the sweet spot and main market**, with “dozens and hundreds” of companies already in that set. Meta and Microsoft are acknowledged as great, profitable customers but explicitly **not core**: they buy bare metal “like from everybody else” and do not need Nebius software; those hyperscaler contracts were used to finance build-out of the independent cloud layer. Capacity cadence is restated as close to ~1 GW this year, ~1 GW/year going forward (eventually 1.5–2 GW/year), toward the known 5 GW by-2030 framing, against an industry Volozh sizes at ~15–20 GW/year built in ’27–’28 (up from ~5 GW a couple of years ago and ~10 GW more recently) — implying ~5–10% global share. He frames GPU cloud as potentially a ~$1 trillion revenue business, “ten times larger” than classical cloud in his comparison.

Execution/permitting risk is addressed as a moat as much as a headache: physical-world friction means “not too many people can do it.” Mitigation is geographic diversification (US, Europe — where Nebius claims to be the largest builder — Middle East, India, Japan) plus an open community-engagement model (booths, education, local unions) contrasted with NDA-stealth US builds. A France Bridgestone brownfield conversion is the illustrative case. The Palantir partnership (announced the week of the conference, both CEOs quoted) is framed as an **enterprise channel** into large commercial customers who want data sovereignty and full-stack visibility to the ground; Token Factory supplies open models (including Chinese models / Nimatron), and Palantir’s instrumentation supports iterative enterprise fine-tuning — with a public Shopify example of an open model, after several data cycles, beating a proprietary model in-domain. Origins close the session: summer-2024 separation with hundreds of engineers, a 10 MW data center, and ~$2.5B cash; since then ~$40B raised and 5 GW contracted, positioned as a small full-stack hyperscaler peer to AWS/Azure/GCP. No conviction or status change is implied by this note.

## Evidence

| Claim | Figure | Provenance |
|---|---|---|
| Legacy bare-metal cash rate (last quarter) | ~$10–15m / MW | [web: streetsignal.substack.com] Volozh Q1 |
| Repriced retail / consumer-level contracts | ~$20–25m / MW | [web: streetsignal.substack.com] Volozh Q1 |
| Short-term / urgent capacity (need before 2027–28) | ~$40–50m / MW | [web: streetsignal.substack.com] Volozh Q1 |
| Hypothetical all-auction ceiling (not strategy) | ~$50–60m / MW | [web: streetsignal.substack.com] Volozh Q2 |
| Price-discovery mechanism | Auctions (ad-auction / surge-pricing DNA) | [web: streetsignal.substack.com] Volozh Q1 |
| Core customer sweet spot | Mid-market; thousands–tens of thousands GPUs; 1–3y tenor | [web: streetsignal.substack.com] Volozh Q2 |
| Hyperscaler role (Meta, Microsoft) | Financing / build enablers; **not core**; bare metal only | [web: streetsignal.substack.com] Volozh Q2 |
| Capacity this year | ~1 GW (“close to a gigawatt”) | [web: streetsignal.substack.com] Volozh Q2 |
| Build cadence forward | ~1 GW/yr; eventually 1.5–2 GW/yr | [web: streetsignal.substack.com] Volozh Q2 |
| Long-term capacity target (context) | 5 GW by 2030 (analyst preamble; contracted 5 GW) | [web: streetsignal.substack.com] Q2 preamble + Q5 |
| Industry annual build (’27–’28) | ~15–20 GW/yr (was ~5; recently ~10) | [web: streetsignal.substack.com] Volozh Q2 |
| Implied Nebius share | ~5–10% of world build | [web: streetsignal.substack.com] Volozh Q2 |
| GPU-cloud TAM framing (mgmt) | ~$1T revenue business | [web: streetsignal.substack.com] Volozh Q2 |
| Capital raised since separation | ~$40B | [web: streetsignal.substack.com] Volozh Q5 |
| Contracted capacity | 5 GW | [web: streetsignal.substack.com] Volozh Q5 |
| Starting position (summer 2024) | ~$2.5B cash + 10 MW DC + hundreds of engineers | [web: streetsignal.substack.com] Volozh Q5 |
| Palantir | Enterprise channel; sovereignty + full-stack to ground; Token Factory open models; Shopify in-domain fine-tune example | [web: streetsignal.substack.com] Volozh Q4 |
| Geographic build footprint | US, Europe (claims largest), ME, India, Japan | [web: streetsignal.substack.com] Volozh Q3 |
| Mix % auction vs multi-year (next GW) | **Not disclosed** — strategic rationale only | [web: streetsignal.substack.com] StreetSignal “Not addressed” |

**Cross-check vs thesis working book (not new primary):** [[Theses/NBIS - Nebius Group]] already takes **$20–25m/MW** as the signed multi-year ACV band and **~$10/GPU-hr** as the working going-forward Rubin rate inside that band; Outstanding Q#1 already flagged not to absorb a prior $40–50m/MW print as signing ACV. This Citi disclosure **separates tiers**: $20–25 stays the retail/multi-year consumer-level print Volozh himself names; $40–50 is explicitly the short-term urgency tier — consistent with keeping the multi-year working book at $20–25 / ~$10, while acknowledging scarcity optionality on residual capacity and Token Factory short-duration sales.

**Mechanism (auction):** Volozh’s argument is that in a chronically demand-exceeds-supply market, manual list-price discovery is inferior to automated auctions; prior Yandex-era consumer businesses (ads, ride-hailing) taught that auction/surge systems start simple and become the industry’s price-discovery infrastructure. He expects GPU cloud — though B2B — to converge on that pattern “probably like commodities or financial markets.”

## Contradiction Check

- **Supports [[Theses/NBIS - Nebius Group]] §Key Non-consensus Insights #4 (Yandex / full-stack software) and the mid-market climb:** naming Meta/Microsoft as bare-metal financing vehicles “not our core business,” and locating the franchise in 1–3y mid-market customers who need software, is management confirmation of the vault’s software-differentiation edge versus commoditized bare metal. The Palantir channel (brief: enterprise sovereignty + Token Factory open models + iterative fine-tuning; Shopify cited) is consistent with that climb but **does not answer Outstanding Q#10** (Token Factory attach vs multi-cloud API) — no mix, ARR, or default-runtime disclosure.
- **Does not rebase §Insight #6 / working $10 path / signed $20–25m/MW band:** the $40–50m/MW print is short-term urgency pricing, not a new multi-year ACV. Absorbing it as the book’s clearing rate would contradict both Volozh’s own three-bucket de-risking logic and the thesis rule already stated under Outstanding Q#1. Upside from auctions/short-term is **mix/optionality on residual MW**, not a wholesale mark of the committed book to $40–50.
- **Does not clear Outstanding Q#1 (active / energized MW):** “close to a gigawatt of capacity this year” restates the known YE2026 guide; no Q3 active-MW, firm/commissioned, or Philadelphia/Finland commissioning print. Execution binary unchanged.
- **Sector frame ([[Sectors/Neoclouds & GPU-as-a-Service]]):** Volozh’s ~$1T GPU-cloud / 5–10% share framing is management ambition, not independent TAM evidence; it does not falsify the vault’s bearish sector heuristics (NVIDIA pin, in-housing, DDTL-style credit risks on peers). Capacity cadence (~1 GW/yr → 5 GW) is consistent with the thesis’s modelled path, not a new acceleration signal.
- **Conviction / status:** no change. Medium conviction and active status unchanged; this is pricing-waterfall and mix color, not a trigger fire on active power, exit ARR, funding path, or GPU-collateralized debt.

## Source Excerpts

> “We reported last quarter that we were selling bare metal at around $10 to $15 per million dollars per megawatt, and we realized demand was much higher, so we manually adjusted pricing until we found the next level at $20 to $25 million dollars per megawatt for more consumer-level, retail-level contracts. On even shorter-term contracts the demand is even higher still — people who need capacity now and are not ready to wait until it’s available in 2027 or 2028 are ready to pay $40 to $50 million dollars per megawatt.” — Arkady Volozh [web: streetsignal.substack.com]

> “Our main business is in the middle bucket — mid-range customers who buy thousands and tens of thousands of GPUs for one, two, or three years; that is our sweet spot and our main market… We became well known for our contracts with Meta and Microsoft, which are great customers and profitable, but that’s not our core business — they don’t need our software, they just need bare metal like from everybody else.” — Arkady Volozh [web: streetsignal.substack.com]

> “Now we have that built and are close to a gigawatt of capacity this year, and we want to build something like a gigawatt a year going forward… the industry today builds maybe 15 gigawatts a year… probably this year will be 15 to 20 gigawatts a year built in ‘27 and ‘28 — so we are probably 5 to 10% market share in the world.” — Arkady Volozh [web: streetsignal.substack.com]

> “It was formed with several hundreds of very well-educated and experienced engineers, a small ten-megawatt data center, and some pocket cash of $2.5 billion… Since then, we have raised $40 billion and contracted five gigawatts.” — Arkady Volozh [web: streetsignal.substack.com]

> “Palantir chose us specifically because we provide this full-stack infrastructure, which gives them full visibility and control right down to the data center, racks, and software.” — Arkady Volozh [web: streetsignal.substack.com]
