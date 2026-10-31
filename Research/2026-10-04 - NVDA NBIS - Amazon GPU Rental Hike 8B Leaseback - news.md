---
date: 2026-10-04
tags: [research, Compute & AI, Neoclouds, NVDA, NBIS, AMZN]
sector: Compute & AI
ticker: NVDA
source: 'https://www.tikr.com/blog/amazon-will-raise-most-gpu-reservation-prices-15-or-more-on-october-7-heres-where-the-stock-could-go-by-2030'
source_type: news
second_source: 'https://finance.yahoo.com/technology/ai/articles/amazon-hiking-ai-chip-rental-122155988.html; https://siliconangle.com/2026/10/02/report-amazon-to-offload-8b-worth-of-ai-chips-lease-them-back/'
propagated_to: [NVDA, NBIS]
---

# 2026-10-04 — NVDA / NBIS — Amazon GPU Rental Hike + $8B Grace Blackwell SPV Leaseback

## Thesis Delta

Consensus still frames hyperscaler AI spend as a pure capex-intensity / "who can afford the GPUs" race and treats neocloud rental rates as a separate, glut-vulnerable tape; this source implies the transmission channel is already working the other way — AWS is raising reserved Nvidia Capacity Blocks ~15%+ (third hike of 2026) while simultaneously shopping an ~$8B Grace Blackwell SPV sale-leaseback so chip funding and chip pricing move together. For [[Theses/NVDA - Nvidia]] that is incremental confirmation of demand-side willingness-to-pay and of the off-balance-sheet financing wave that keeps GPU deployment velocity high without forcing hyperscalers to carry every accelerator on-BS; for [[Theses/NBIS - Nebius Group]] it is a hyperscaler list-price print that supports the "owned capacity still has pricing power" environment (distinct from the Sept glut-falsified / ClusterMAX notes) while also advertising the financing template neoclouds compete against when they fund halls with prepay rather than SPV debt.

## Summary

TIKR's 2 October 2026 note centers on Amazon's EC2 Capacity Blocks for ML pricing page: most reserved Nvidia GPU capacity rises 15% or more effective 7 October 2026 — the product's third increase of 2026 after ~15% in January and ~20% in July. Seven Nvidia instance types lift ~15% in U.S. regions (Blackwell Ultra P6-B300 cited from $14.04 to $16.146 per accelerator-hour); AWS is also collapsing commercial regions onto a single rate card, so some overseas list prices jump further (Tokyo H100 from $4.720 to $5.970, +26.5%). Existing reservations keep the rate in force when booked; GB200 UltraServer, Trainium, on-demand, and Savings Plans are explicitly spared. That Trainium carve-out is not incidental — holding Amazon's own chip flat while Nvidia Capacity Blocks reprice makes Trainium relatively cheaper on the reservation menu, against a backdrop where Anthropic and OpenAI already carry multiyear, multi-gigawatt Trainium commitments. CEO Andy Jassy's 30 July earnings framing is the mechanism: locked deals keep their contracted prices; new agreements "take current costs into account," with memory, HDDs, and SSDs named as inflated inputs. TIKR ties the hike to AWS's 39.3% Q2 operating margin story and to a depreciation ramp (~$66B → ~$86B → ~$111B company-wide D&A 2025–27 in TIKR consensus, ~30%/yr) that only stays margin-compatible if new AI contracts reprice with cost.

The same day Bloomberg relayed the Financial Times report that Amazon is exploring a deal to move about $8 billion of Nvidia chips off its balance sheet — the second half of the same funding-and-pricing packet. Quartz (via Yahoo Finance) and SiliconANGLE fill in the FT/Reuters structure: Grace Blackwell accelerators already operating across more than a dozen sites in five U.S. states (Nevada and Virginia among them) would transfer into an SPV funded by outside-investor debt, with Amazon retaining up to ~10% equity and leasing the chips back for continued use. Some of the accelerators are owned, some already leased; the point of the vehicle is to remove both the chip assets and the associated financing burden from Amazon's own balance sheet. SiliconANGLE back-solves Modal's $60–70k Grace Blackwell unit cost into roughly 114k–133k accelerators at an $8B transfer value, and situates the deal inside a broader hyperscaler off-BS pattern (WSJ: Amazon/Google and peers ~$3T combined off-balance-sheet obligations tied heavily to AI infra; Meta's Hyperion stake sale as a parallel campus structure). Context for why Amazon is doing both at once: 2026 capex guided ~$200B (from $131B in 2025), a $17.5B term loan in June, a debut £4.25B sterling bond, and cumulative hyperscaler-leading bond issuance near $100B equivalent this year — plus the August agreement to buy ~2 million additional Nvidia GPUs through 2028 spanning Blackwell Ultra, Rubin, and Rubin Ultra.

Read as a package, not as two unrelated headlines: reserved Nvidia capacity on AWS is still scarce enough to take a third list-price hike in nine months, while the physical Grace Blackwell fleet is large enough that Amazon wants third-party balance sheets to carry a mid-teens-of-billions slice of it. That is hyperscaler financing / GPU-cloud pricing transmission into the live book (NVDA Medium, NBIS Full), with only soft SPCX adjacency via the same AI-infra funding complex — not a ClusterMAX rating print and not a re-litigation of the September "glut falsified" neocloud spot tape.

## Evidence

All figures from the TIKR primary unless tagged to a second_source.

### Capacity Blocks price hike (effective 7 Oct 2026)

| Item | Figure | Tag |
|---|---|---|
| Capacity Blocks Nvidia reserved hike | ~15%+ on most reserved Nvidia GPU capacity; effective 7 Oct 2026 | [web: tikr.com / AWS pricing page] |
| 2026 hike cadence | 3rd increase of 2026 (~15% Jan; ~20% Jul; ~15%+ Oct) | [web: tikr.com] |
| U.S. instance scope | 7 Nvidia instance types lift ~15% in U.S. regions | [web: tikr.com] |
| Blackwell Ultra (P6-B300) accelerator-hour | $14.04 → $16.146 | [web: tikr.com] |
| Tokyo H100 (single-rate convergence) | $4.720 → $5.970 (+26.5%) | [web: tikr.com] |
| Spared from hike | GB200 UltraServer; Trainium; on-demand; Savings Plans; grandfathered existing reservations | [web: tikr.com] |
| Example H100 8-GPU instance list (pre-hike color) | p5.48xlarge $41.528/hr major U.S. regions | [web: finance.yahoo.com / Quartz] |
| Capacity Blocks fee structure | Upfront reservation fee + OS fee | [web: finance.yahoo.com / Quartz] |
| Chip range on Capacity Blocks | Older A100 through newer B300 | [web: finance.yahoo.com / Quartz] |

### AWS margin / depreciation context (why the hike)

| Item | Figure | Tag |
|---|---|---|
| AWS Q2 operating income / revenue | $16.6B OI on $42.2B rev; ~39.3% op. margin | [web: tikr.com] |
| AWS margin YoY | +650 bps YoY; +520 bps ex energy-contract accounting gain | [web: tikr.com / Olsavsky] |
| Jassy AI returns framing | AI margins/returns "tracking what we saw with core… actually, a little ahead" | [web: tikr.com / Jassy] |
| Jassy pricing mechanism (30 Jul call) | Signed deals keep contracted prices; new agreements price current costs (memory/HDD/SSD cited) | [web: tikr.com / Jassy] |
| AMZN D&A consensus path | ~$65.76B (2025) → ~$86B (2026) → ~$111B (2027); ~30%/yr | [web: tikr.com consensus] |
| Consolidated EBIT margin path (TIKR) | ~11.2% → ~15% over that span (depends partly on AWS repricing) | [web: tikr.com] |
| Q3 test (TIKR frame) | AWS margin ≥~38% ex energy gain = pricing covering D&A; mid-30s = costs winning | [web: tikr.com] |
| AMZN Q3 OI guidance band | $22.5B–$26.5B consolidated | [web: tikr.com] |

### $8B Grace Blackwell SPV leaseback (reported)

| Item | Figure | Tag |
|---|---|---|
| Transfer size | ~$8B Nvidia Grace Blackwell chips into SPV; lease back | [web: tikr.com / FT via Bloomberg]; [web: finance.yahoo.com / FT via Reuters]; [web: siliconangle.com / FT] |
| SPV funding | Outside-investor debt; Amazon equity interest up to ~10% | [web: finance.yahoo.com / FT]; [web: siliconangle.com / FT] |
| Chip type | Grace Blackwell (2× Blackwell GPU + 1× Grace CPU; NVLink-C2C) | [web: siliconangle.com] |
| Deployment footprint | Already operating; >12 sites across 5 U.S. states (incl. Nevada, Virginia) | [web: finance.yahoo.com / FT]; [web: siliconangle.com] |
| Ownership mix | Some owned by Amazon, some already leased; continue use via leaseback | [web: siliconangle.com]; [web: finance.yahoo.com] |
| Unit-cost back-solve | Grace Blackwell ~$60–70k (Modal est.) → ~114k–133k chips at $8B | [web: siliconangle.com / Modal] |
| Amazon 2026 capex | ~$200B (from $131B in 2025); DC/chips/hardware bulk | [web: finance.yahoo.com] |
| Recent Amazon financing | $17.5B term loan (Jun); debut £4.25B sterling bond; ~$100B equiv. cumulative bond sales YTD (largest among major hyperscalers) | [web: finance.yahoo.com] |
| Forward Nvidia purchase | Aug agreement: ~2M additional GPUs through 2028 (Blackwell Ultra / Rubin / Rubin Ultra) | [web: siliconangle.com] |
| Off-BS peer context | Amazon/Google + 7 peers ~$3T combined off-BS obligations (WSJ); Meta Hyperion ~80% stake sale parallel | [web: siliconangle.com / WSJ] |
| Status | Reported talks / exploring; Amazon and Nvidia did not comment (Reuters) | [web: finance.yahoo.com / Reuters]; [web: tikr.com] |

### Soft adjacency (not holdings-primary)

| Item | Figure | Tag |
|---|---|---|
| SPCX | Soft only — same AI-infra third-party funding complex; no SpaceX-specific claim in sources | [est. adjacency] |

## Contradiction Check

**Supports [[Theses/NVDA - Nvidia]] — demand + financing-velocity seats; does not fire a named HIGH/LOW/CLOSE print.** The Capacity Blocks third hike of 2026 is a hyperscaler list-price observation that customers will pay more for reserved Nvidia silicon even as Trainium is held flat — consistent with the thesis's "pricing power / Jevons" and "hyperscaler capex committed" stack, and orthogonal to the ASIC share-erosion debate (this is reserved Nvidia SKUs repricing, not Trainium winning the reservation). The ~$8B Grace Blackwell SPV is a concrete instance of the off-balance-sheet / third-party capital pattern already mapped in the thesis's financing seats and in [[Macro & Technology/AI Datacenter Financing Mechanism Design]] / the $500B platform MOU complex: chips stay energized and in service while debt and assets sit in a vehicle. Temple-8 underwriting caveats still apply (useful life, residual value, unprofitable counterparties) — this is Amazon as IG tenant/operator, not a pure neocloud SPV — but the structure is demand-affirming for Nvidia unit volume, not demand-destructive. **No conviction/status change.**

**Supports [[Theses/NBIS - Nebius Group]] environment print on pricing power; distinct from glut/ClusterMAX notes; does not fire active-MW or Rubin-cash-rate triggers.** NBIS thesis Risk #5 ("Upstream NVIDIA pricing… compress neocloud rental economics") and the non-consensus that owned capacity commands seller's-price premiums both read this the same way the Sept glut-falsified note did on direction — hyperscaler reserved Nvidia is still hiking — but the mechanism here is Amazon's own Capacity Blocks card + SPV funding, not GetDeploying medians, ClusterMAX tiers, or NBIS auction prints. Transmission to NBIS is indirect: (1) AWS reserved Nvidia up ~15%+ validates that GPU-hour willingness-to-pay has not rolled over at the largest cloud; (2) Amazon's SPV leaseback advertises the competing funding template (third-party debt on chip residual) against which NBIS's prepay-led stack is supposed to stay cleaner. Soft risk read: if hyperscalers institutionalize SPV leasebacks at scale, merchant GPU-cloud pricing power could eventually face more owned hyperscaler supply returning via lease structures — but that is speculative and not what this FT talk alone shows. Soft [[Theses]] SPCX adjacency only (funding complex), not a thesis touch. **No conviction/status change.** Prior notes this does *not* duplicate: [[Research/2026-10-02 - NBIS - GPU Cloud Sept 2026 Rates Glut Falsified - deep-dive]], [[Research/2026-09-23 - NBIS NVDA SPCX - SemiAnalysis ClusterMAX 3.0 GPU Cloud Rating - deep-dive]], [[Research/2026-08-31 - NBIS CRWV NVDA - SemiAnalysis Neocloud Security ClusterMAX - deep-dive]].

## Source Excerpts

> "Amazon (AMZN) will raise prices on most reserved Nvidia GPU capacity by 15% or more starting October 7, according to its Capacity Blocks pricing page. It is the product's third increase of 2026." — TIKR, 2 Oct 2026

> "Blackwell Ultra (P6-B300) capacity rises from $14.04 to $16.146 per accelerator-hour… H100 capacity in Tokyo goes from $4.720 to $5.970, a 26.5% increase." — TIKR

> "GB200 UltraServer, Trainium, on-demand, and Savings Plans prices stay unchanged, and customers keep the rate in effect when they booked." — TIKR

> "the deals that you sign, those will be the prices and those will be the agreements that we have over the duration of that contract." — Andy Jassy, 30 Jul earnings call, via TIKR

> "Amazon has approached outside investors about a deal that would transfer roughly $8 billion in Nvidia Grace Blackwell chips into a special-purpose vehicle and then lease those chips back… Amazon would hold an equity interest of as much as 10% in the vehicle." — Quartz / Yahoo Finance citing FT via Reuters

> "Modal Inc.… estimates that a Grace Blackwell accelerator costs between $60,000 to $70,000. Given the expected $8 billion price tag… between 114,000 and 133,000 chips." — SiliconANGLE

> "Amazon's capital expenditure budget for 2026 is set at $200 billion, up from $131 billion in 2025… cumulative sales equivalent to nearly $100 billion" in bonds YTD among major hyperscalers. — Quartz / Yahoo Finance
