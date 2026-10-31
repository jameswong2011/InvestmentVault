---
date: 2026-10-19
tags: [meta, daily-intel, event-sweep]
window: 2026-10-12..2026-10-26
---

# Event Sweep — week of 2026-10-19

10 events across 10 names · 1 transcript-bearing · 1 happened-no-transcript · 8 upcoming · watchlist drift: +0/−0 (44/44 active; monitoring 19/21 company-theses, BTC-CRYPTO and GLD have no Quartr entity)

Summaries are Quartr-generated pointers and Q&A extracts are triage, never evidence. Any figure destined for a thesis goes through `$transcript`.

Quartr MCP auth failed this run (`OAuth client not configured`; stored refresh token expired 2026-10-11). Event universe is the 12 Oct watchlist cache (30182/30271, window through 20 Oct) plus the 90-day catalyst cache for 21–27 Oct. TSM Q3 Q&A is from the Fool ingest already in the vault, not a live `get_event_summary` / `read_transcript`. Re-auth, then re-run, before treating any event id after 20 Oct as live.

## Thesis-touching highlights

1. **TSM · Q3 2026 (Oct 15)** — vault-active High, not a live-book line. [Fool transcript](https://www.fool.com/earnings/call-transcripts/2026/10/15/tsmc-tsm-q3-2026-earnings-call-transcript) (already ingested as [[Research/2026-10-16 - AMAT LRCX KLAC NVDA TSM SPCX - TSMC Q3 2026 Earnings Call Transcript - earnings]]) prints revenue [$46.7B](https://www.fool.com/earnings/call-transcripts/2026/10/15/tsmc-tsm-q3-2026-earnings-call-transcript) (+16.2% QoQ, +41.2% YoY), GM **66.4%**, Q4 [$52.3–54.3B](https://www.fool.com/earnings/call-transcripts/2026/10/15/tsmc-tsm-q3-2026-earnings-call-transcript) at 65–67% GM, FY26 USD growth ~44%, capex reiterated $60–64B. HIGH-reaffirm GM leg (≥66%) is observed; FY26 >40% is on track; 2027 capex ≥$70B is still pending (Huang: 2026–28 "even more significantly higher", no number). Trigger is not fired. LOW GM <63% is not touched (Q4 guide 65–67%). → `$transcript TSM --event 709077`
2. **TSM Q&A → OQ#1 / SPCX / NVDA / AMAT / LRCX / KLA / 000660** — Wei: no secondary wafer market, "we do not allow our customer to sublet or auction off the capacity"; 5x-reticle CoWoS "in the real-world production" with "excellent yield", 9x and 14x in development, TSMC will back up EMIB-T customers; back-end "a little bit shortage", GF interposers as supply. Terafab: "the fab has to be run by TSMC", which sits against Musk's 7 Oct build-and-run line. N2-family capacity more than doubles in 2027; extra Tainan N3 fab 1H28; A14 "bigger node" than N2. Cross-thesis: [[Theses/SPCX - SpaceX]] Terafab operator still unresolved, [[Theses/NVDA - Nvidia]] packaging governor, WFE sleeve ([[Theses/AMAT - Applied Materials]], [[Theses/LRCX - Lam Research]], [[Theses/KLA - KLA Corporation]]) on the 2026–28 capex step-up, [[Theses/000660 - SK Hynix]] HBM attach still CoWoS-gated. Consumer/price-sensitive demand "challenged" by rising component prices. → `$transcript TSM --event 709077`
3. **AMAT · SEMICON West Investor Breakfast (Oct 13)** — live-book Low. No Quartr transcript in the 12 Oct cache (expected report + audio). Investing.com write-up already ingested as [[Research/2026-10-14 - AMAT - SEMICON West 2030 54pct GM Services 12B HBM Packaging Share - news]]: 2030 nGAAP GM 54% / OM 40%, AGS >$12B, HBM packaging >60% SAM, HBM revenue ">$1B this year", DRAM 6F²→4F² SAM +40%. HIGH HBM $2B annualized run-rate is evidence-touched below the bar. OQ#6's $1.5B FY25 / $3B FY27 path needs a definition check at the 12 Nov print. EPIC founding roster was already closed 12 Oct. → `$slides AMAT --event 758726`

## By company

---

### TSM — Q3 2026 (Oct 15) — [event](https://web.quartr.com/companies/3677/events/709077/overview?utm_source=mcp&utm_medium=referral) · transcript via Fool ingest, not live Quartr

Earnings call. Quartr cache on 12 Oct still had `transcript: false` / expected report + audio. Vault already holds the Fool full call as [[Research/2026-10-16 - AMAT LRCX KLAC NVDA TSM SPCX - TSMC Q3 2026 Earnings Call Transcript - earnings]]. Quartr paragraph URLs were not pulled. Companion broker band: [[Research/2026-10-16 - TSM AMAT LRCX KLAC NVDA 000660 - Vocus TSMC Q3 Broker Views Capex Band and 2028 EPS Dispersion - deep-dive]].

**Print (Fool transcript, triage)**
- Revenue [$46.72B](https://www.fool.com/earnings/call-transcripts/2026/10/15/tsmc-tsm-q3-2026-earnings-call-transcript) / TWD 1,494B; GM 66.4% (−130bp QoQ, N2 ramp); OP margin 58.7%; EPS TWD 29.43 ($4.60/ADR)
- Node mix of wafer revenue: N2 8% (from 3% in Q2), N3 33%, N5 28%, N7 10%; ≤7nm 79%. HPC 68% (+22% QoQ)
- Q4 revenue $52.3–54.3B, GM 65–67%; FY26 USD growth ~44%; capex $60–64B reiterated
- N2-family capacity more than doubles in 2027; extra Tainan N3 fab, volume 1H28; A14 risk 2027 / volume 2028; Arizona Fab 2 N3 tool move-in, volume 3Q27
- Overseas-fab GM dilution "closer to 2%" now, 3–4pp later in the five-year period
- CoWoS 5x reticle in production; 9x and 14x in development; GF interposers because back-end is short

#### Q&A highlights
- **Q (Laura Chen, Citi): AI CAGR / overbuild?** **A (Wei):** prior mid-to-high-50s% AI-accelerator CAGR 2024–29 "probably will be higher"; "did not see any sign of slowdown". CSP capex, data-centre build, financing, power and components all modelled; demand still > supply
- **Q (Gokul Hariharan, JPM): Texas / Terafab?** **A (Wei):** Texas teams sent; discussing Terafab capacity; "the fab has to be run by TSMC". Unresolved vs Musk 7 Oct
- **Q (Krish Sankar, TD Cowen): secondary wafer market?** **A (Wei):** no sublet/auction; mask-licensing exceptions "very, very small". OQ#1's reservable-vs-locked CoWoS split is still not a number
- **Q (Charlie Chan, MS): packaging vs EMIB-T?** **A (Wei):** only producer at 5x reticle, yield excellent; will back up EMIB-T customers. LOW CoWoS-alternative win touched in the opposite direction
- **Q (Sunny Lin, UBS): 2027 capex / tool inflation?** **A (Huang):** no 2027 number; tool, material, labor inflation "real"; "the majority of the CapEx is always related to the long-term demand"; revenue growth still outpaces capex growth. HIGH-reaffirm 2027 ≥$70B leg pending until January
- **Q (Haas Liu, BofA): CPU vs accelerator?** **A (Wei):** agentic AI CPU demand rising, "far above our capability today to supply"; CPUs excluded from the published accelerator CAGR
- **Q (Arthur Lai, Macquarie): power / 2027 prudence?** **A (Wei):** US data-centre/power checks "so far so good"; consumer and price-sensitive segments "challenged" by rising component prices, so 2027 planning outside leading edge is prudent

`$transcript TSM --event 709077` when Quartr is back, if a speaker-tagged pull is wanted beside the Fool note. Do not `$sync` this sweep.

---

## Appearances without transcripts (happened — check IR if it matters)

- **AMAT** — SEMICON West 2026 Investor Breakfast (Oct 13) · [event](https://web.quartr.com/companies/5824/events/758726/overview?utm_source=mcp&utm_medium=referral) · expected report + audio on the 12 Oct cache; no transcript flag · colour already in [[Research/2026-10-14 - AMAT - SEMICON West 2030 54pct GM Services 12B HBM Packaging Share - news]] · `$slides AMAT --event 758726` if the deck is the payload
- **RELIANCE** — FMP earnings date 19 Oct (today). No Quartr event id in cache. Monitoring. `$transcript` waits on a Quartr id after re-auth

The next Monday sweep catches late conference transcripts.

## Upcoming week (Oct 19–26)

- **Oct 19**: RELIANCE FMP (monitoring; no Quartr id in cache)
- **Oct 20**: **NFLX** Q3 20:45Z (vault-active High; ~6% headcount cut already in the 14 Oct brief, FY guide said to hold) · [event](https://web.quartr.com/companies/3477/events/709778/overview?utm_source=mcp&utm_medium=referral) · **VICR** Q3 12:00Z (vault-active; `_hot.md` holds the >$186M guide check; two quarters of Advanced Products <10% YoY is → LOW if) · [event](https://web.quartr.com/companies/5326/events/711036/overview?utm_source=mcp&utm_medium=referral) · ISRG Q3 20:30Z (monitoring) · [event](https://web.quartr.com/companies/6078/events/709779/overview?utm_source=mcp&utm_medium=referral). **SPCX** is FMP 20 Oct / Quartr 90-day cache 3 Nov 20:30Z event 723936. Catalyst 18 Oct kept FMP. Live Med. Connectivity ~60% margin is the HIGH/LOW band; CSA duration and YE26 nameplate ≥2 GW are the other two HIGH legs. Do not print `$transcript SPCX` against a stale id
- **Oct 21**: **LRCX** Q1 FY27 21:00Z (live-book Low; China mix, GM vs 49–50%, 2027 DRAM tool-in language) · [event](https://web.quartr.com/companies/3483/events/718719/overview?utm_source=mcp&utm_medium=referral) · **NVDA** GTC Berlin keynote 09:00Z (live-book Med; Rubin / Feynman colour; NVDA has no Conviction Triggers section; cross-read TSM A16, VICR VPD, 000660 HBM, VRT thermal) · [event](https://web.quartr.com/companies/3624/events/679541/overview?utm_source=mcp&utm_medium=referral) · VRT Q3 is Quartr 21 Oct 15:00Z event 718594 vs FMP 28 Oct. Catalyst 18 Oct kept FMP. → LOW if is negative organic orders or OM <21% with mix commentary. META is FMP 21 Oct / Quartr 90-day 28 Oct 20:30Z event 718643
- **Oct 22**: BESI Q3 05:00Z · [event](https://web.quartr.com/companies/4102/events/655426/overview?utm_source=mcp&utm_medium=referral). SPOT is FMP 22 Oct / Quartr 90-day 3 Nov 17:30Z event 713119
- **Oct 23–25**: none on Vault Active or Vault Monitoring in cache
- **Oct 26**: **SPCX** Day-135 lock-up (legal date Sat 24 Oct). Thesis: up to 328.4M shares, first session with the stock above $135. Not a Quartr event. Live Med. Prior windows 9 Sep / 24 Sep / 9 Oct each moved the stock less than 1.5%

**Oct 27** (day after the window, inside `list_events` +1): **ASMI** Q3 17:00Z · [event](https://web.quartr.com/companies/11356/events/659269/overview?utm_source=mcp&utm_medium=referral). One HIGH leg is Q3 ALD bookings ≥10% vs consensus; the other is a quantified 1.4nm POR.

No Full or High live-book name prints inside the window. **000660** (live High) is 28 Oct, outside. Next dense cluster remains 27–30 Oct, then 2–5 Nov (PLTR Full on 2 Nov).

## Coverage gaps

Active: 44/44 on [Vault Active](https://web.quartr.com/watchlist/30182) (id 30182). Every `status: active` thesis has a `quartr_id` and that id is on the 11 Oct watchlist JSON.

Monitoring: 19 company-theses on [Vault Monitoring](https://web.quartr.com/watchlist/30271) (id 30271). Not on the list (no Quartr entity): BTC-CRYPTO, GLD. Naming drift: company id 5636 is the PSTG thesis but Quartr labels it Everpure / ticker `P`; still covered, do not treat as a miss.

FMP-only dates that disagree with the 90-day Quartr cache (from `$catalyst` 18 Oct; not live `list_events`): SPCX 20 Oct vs 3 Nov, META 21 Oct vs 28 Oct, SPOT 22 Oct vs 3 Nov, VRT 21 Oct Quartr vs 28 Oct FMP, SNDK FMP 29 Oct vs Quartr 5 Nov, 285A FMP 30 Oct vs Quartr 12 Nov, NET company+FMP 5 Nov vs Quartr 29 Oct. Re-auth and `$event-sweep` again before acting on those ids.
