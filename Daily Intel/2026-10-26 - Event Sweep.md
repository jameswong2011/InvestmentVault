---
date: 2026-10-26
tags: [meta, daily-intel, event-sweep]
window: 2026-10-19..2026-11-02
---

# Event Sweep — week of 2026-10-26

30 events across 30 names · 3 transcript-bearing (vault earnings ingest, not live Quartr) · 6 happened-no-transcript · 21 upcoming · watchlist drift: +0/−0 (44/44 active; monitoring 19/21 company-theses, BTC-CRYPTO and GLD have no Quartr entity)

Summaries are Quartr-generated pointers and Q&A extracts are triage, never evidence. Any figure destined for a thesis goes through `$transcript`.

Quartr MCP auth failed this run (`invalid_client` / client not registered; stored token dated 2026-10-11). Event ids are the 13 Sep 90-day cache plus the 4–20 Oct watchlist cache (30182/30271). Prints that already landed (SpaceX 20 Oct, Meta 21 Oct, Spotify 22 Oct) are scored from vault earnings notes and Daily Intel briefs, not `get_event_summary` / `read_transcript`. Several cache dates still disagree with the 25 Oct FMP catalyst (Meta 28 Oct vs printed 21 Oct; SpaceX/Spotify 3 Nov vs printed 20/22 Oct; Vertiv 21 Oct vs FMP 28 Oct; Cloudflare 29 Oct vs FMP 5 Nov; Pinterest 3 Nov vs FMP 29 Oct; SanDisk 5 Nov vs FMP 29 Oct; Kioxia 12 Nov vs FMP 30 Oct; Aehr 5 Oct vs 2 Nov). Re-auth, then re-run, before treating any event id after 20 Oct as live.

## Thesis-touching highlights

1. **SPCX · Q3 2026 (Oct 20)** — live-book Medium. [CNBC live blog](https://cnbc.com/2026/10/20/spacex-spcx-earnings-live-updates-q3-2026html.html) already ingested as [[Research/2026-10-20 - SPCX NVDA NBIS - SpaceX Q3 2026 Earnings AI Overtakes Starlink Q1 Guide 33-37B - earnings]]: revenue [$14.58B](https://cnbc.com/2026/10/20/spacex-spcx-earnings-live-updates-q3-2026html.html) vs $12.72B LSEG, Super Intelligence $7.56B (52% of sales, OP $431M, ~5.7% margin), Connectivity $5.25B / OP $2.37B (~45%), Q1 2027 guide $33–37B vs $22.2B Street, capex $19.6B of which >$16.4B AI. HIGH needs Connectivity adj. EBITDA ~60% and CSA duration and YE26 nameplate ≥2 GW: operating margin on Connectivity is ~45%, CSA tenor is still "visibility over the next six months", and GW is unprinted (200k Grace Blackwell/month is a unit claim). LOW <55% Connectivity adj. EBITDA is not scorable from OP. ARPU $69 vs the OQ's $66 Q2 print. Cross-thesis: [[Theses/NVDA - Nvidia]] (200k GB/month, $40B chip SPV) and [[Theses/NBIS - Nebius Group]] (Starlink cash vs neocloud cost-of-capital). Quartr still dates this print 3 Nov event 723936. Do not run `$transcript SPCX` against that id.
2. **LRCX · Q1 FY27 (Oct 21)** — live-book Low. [IR](https://newsroom.lamresearch.com/2026-10-21-Lam-Research-Corporation-Reports-Financial-Results-for-the-Quarter-Ended-September-27,-2026) ingested as [[Research/2026-10-21 - LRCX AMAT KLAC SNDK 285A 000660 - Lam Research Q1 FY27 Results Dec Guide 8p6B 2027 WFE Over 200B - earnings]]: revenue [$8.22B](https://newsroom.lamresearch.com/2026-10-21-Lam-Research-Corporation-Reports-Financial-Results-for-the-Quarter-Ended-September-27,-2026) (+22% QoQ, +54% YoY), nGAAP GM 52.4% / OM 40.2%, EPS $2.20, Dec guide $8.60B ± $400M. China 35% (from 26%) is above the LOW 32% line, but that line is pinned to the June/Q4 FY26 print, so it is not fired. CY26 WFE mid-$150B observes the ≥$140B HIGH leg; CY27 WFE >$200B is new. Aether cumulative ~$2.5B by decade-end; OQ#1's second TOR (TSMC/Micron/Samsung) is still un-named. Cross-thesis: [[Theses/000660 - SK Hynix]] DRAM-led 2027 WFE, [[Theses/AMAT - Applied Materials]] / [[Theses/KLA - KLA Corporation]] SAM, [[Theses/SNDK - SanDisk]] / [[Theses/285A - Kioxia]] NAND conversions. → `$transcript LRCX --event 718719`
3. **NVDA · GTC Berlin keynote (Oct 21)** — live-book Medium; NVDA has no Conviction Triggers. [[Research/2026-10-21 - NVDA NBIS 6857 VRT - Nvidia GTC Berlin DSX Pods Seven Rubin NVL72 Racks per Container - news]]: DSX Pod = 7 liquid-cooled Vera Rubin NVL72 racks, arrival-to-tokens ~4–5 months → ~1 month, partners deliver from early 2027, Nvidia does not sell the Pods. Test capacity 2x CY26→27 (KYEC named) and SPIL CPO engines 15x by mid-2027 sit on [[Theses/6857 - Advantest]] (28 Oct print) and the 23 Oct surface OQ. Vertiv is a logo-slide "Vertiz", unverified for [[Theses/VRT - Vertiv Holdings]] (FMP 28 Oct). Cross-thesis: [[Theses/NBIS - Nebius Group]] (power stays scarce, integration skill commoditises). → `$transcript NVDA --event 679541`
4. **META · Q3 2026 (Oct 21)** — vault-active High, not a live-book line. [IR](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/default.aspx) ingested as [[Research/2026-10-21 - NVDA 000660 DRAM NBIS META - Meta Q3 2026 Results Capex Guide Implies Q4 Step-Up Class C Stock - earnings]]: revenue $64.60B, 2026 capex narrowed to $135–145B which still implies Q4 ~$49–59B after 9M $85.8B, FCF −$2.1B, Class C stock created for capital raising. No META trigger fires on a guide inside consensus. Cross-thesis: 2027 volume for [[Theses/NVDA - Nvidia]] / [[Theses/000660 - SK Hynix]], and the same external-funding channel [[Theses/NBIS - Nebius Group]] already carries. Cache still dates this 28 Oct event 718643. → `$transcript META --event 718643`
5. **VICR · Q3 2026 (Oct 20)** — vault-active, not live-book. Semi Doped in [[Research/2026-10-21 - VICR 000660 SPCX NVDA NBIS - Semi Doped Daily Update October 21 - news]]: revenue [$197.1M](https://web.quartr.com/companies/5326/events/711036/overview?utm_source=mcp&utm_medium=referral) (+78.5% YoY) vs the >$186M guide check in `_hot.md`, EPS $1.33, blended GM ~68%, backlog up, throughput now the constraint. HIGH-c (Q4 product-only GM >50%) is untestable with no product/licensing split. LOW (two quarters of Advanced Products <10% YoY) is touched in the opposite direction on total revenue; the AP line itself is still un-split. → `$transcript VICR --event 711036`
6. **BESI · Q3 2026 (Oct 22)** — vault-active, not live-book; no Conviction Triggers section. News-brief colour, not a research note: revenue €283.4M (+114% YoY), orders €342.6M (+96% YoY, vs ~€298M consensus), HB at 23 customers / >215 cumulative systems, YTD HB orders more than doubled vs FY25, Q4 revenue guided flat ±5%. Blickman: memory shortage delayed HB in HBM and extended lower stack heights; volume timing set by GPU customers; ASML dismissed as a D2W rival. That delay is the 000660 MR-MUF / 16-Hi clock, not a BESI order miss. Cross-thesis: [[Theses/000660 - SK Hynix]] 28 Oct stack-height language. → `$transcript BESI --event 655426`

## By company

---

### SPCX — Q3 2026 (Oct 20) — printed; Quartr cache still [3 Nov event 723936](https://web.quartr.com/companies/22710/events/723936/overview?utm_source=mcp&utm_medium=referral) · transcript via CNBC ingest, not live Quartr

Earnings call. Vault holds [[Research/2026-10-20 - SPCX NVDA NBIS - SpaceX Q3 2026 Earnings AI Overtakes Starlink Q1 Guide 33-37B - earnings]]. Quartr paragraph URLs were not pulled. Companion colour: [[Research/2026-10-21 - SPCX NVDA - SpaceX 10GW 2027 Compute Target 440k Vera Rubin Cluster - news]], [[Research/2026-10-24 - SPCX NVDA NBIS - SpaceX 40B Chip SPV Debt Prices Above 8pct Junior 7.75pct Secured - news]].

**Print (CNBC live blog, triage)**
- Revenue $14.58B vs $12.72B LSEG (+161% YoY); adj. EPS $0.45 vs $0.13; OP $2.8B; NI $4.4B (NI − OP ≈ +$1.6B unexplained)
- Super Intelligence $7.56B / OP $431M; Connectivity $5.25B / OP $2.37B (~45%); Space $1.77B / OP −$7M
- Starlink 13.6M subs (from 12.0M), ARPU $69 (from $66); consumer $3.12B, gov+enterprise $2.13B
- Q1 2027 revenue guide $33–37B vs $22.2B LSEG; Musk ARR $500B–$1T by end-2027
- Capex $19.6B, >$16.4B AI; 200k Grace Blackwell/month through YE2026; Cursor $60B closed in-quarter
- Tesla and SpaceX boards formed merger committees; Musk recused. Terafab volume-chip target Q3 2028

No speaker-tagged Q&A this run. `$transcript SPCX` waits on a live event id after re-auth. Do not `$sync` this sweep.

---

### LRCX — Q1 FY27 / Sep-26 qtr (Oct 21) — [event](https://web.quartr.com/companies/3483/events/718719/overview?utm_source=mcp&utm_medium=referral) · transcript via IR ingest, not live Quartr

Earnings call. Vault holds [[Research/2026-10-21 - LRCX AMAT KLAC SNDK 285A 000660 - Lam Research Q1 FY27 Results Dec Guide 8p6B 2027 WFE Over 200B - earnings]].

**Print (IR + call colour, triage)**
- Revenue $8.22B, nGAAP GM 52.4%, OM 40.2%, EPS $2.20; Dec $8.60B ± $400M, GM 52.5%, OM 40.5%, EPS $2.33
- China 35% (~$2.88B) from 26%; Korea 20%, Taiwan 18%; ex-China ~+7% QoQ. Management: China "significantly lower" in December, total still up ~5%
- Memory 46% of systems (NAND 26%, DRAM ~20%), foundry 46%, logic/other 8%. Memory systems +120% YoY
- CY26 WFE mid-$150B; preliminary CY27 WFE >$200B; CY26 systems "well over 40%"
- Aether ~$2.5B cumulative by decade-end (~$1B above prior); CSBG ~$2.49B, fourth record, CY26 >30%
- After-hours ~−6%; CFO: December "would have been a little bit higher" without supply constraints

No Quartr Q&A this run. `$transcript LRCX --event 718719` when auth is back.

---

### META — Q3 2026 (Oct 21) — printed; Quartr cache still [28 Oct event 718643](https://web.quartr.com/companies/4109/events/718643/overview?utm_source=mcp&utm_medium=referral) · transcript via IR ingest, not live Quartr

Earnings call. Vault holds [[Research/2026-10-21 - NVDA 000660 DRAM NBIS META - Meta Q3 2026 Results Capex Guide Implies Q4 Step-Up Class C Stock - earnings]].

**Print (IR, triage)**
- Revenue $64.60B (+26%); ads $63.06B; DAP 3.64B; OP $12.99B (20% margin) after $9.89B teen-mental-health G&A charge; EPS $3.83 / $7.40 ex-charge
- Q3 capex incl. leases $34.91B; 9M $85.82B; FY guide $135–145B (prior $130–145B) → implied Q4 ~$49–59B
- Q3 FCF −$2.12B; 9M buybacks $0; LTD $80.92B vs cash+securities $82.45B; Class C non-voting stock from 19 Jan 2027
- Q4 revenue $73–76B; 2027 capex: "continue investing aggressively", no number; Reality Labs 2026 loss $18–19B, ~$15B in 2027
- Headcount ~66,000 (−12% QoQ); Muse >10M US/Canada setups in ~6 weeks

No Quartr Q&A this run. `$transcript META --event 718643` only after re-auth confirms the id.

---

## Appearances without transcripts (happened — check IR if it matters)

- **NFLX** — Q3 2026 (Oct 20) · [event](https://web.quartr.com/companies/3477/events/709778/overview?utm_source=mcp&utm_medium=referral) · vault-active High, not live-book · 21 Oct brief: revenue $12.87B (+12%), EPS $0.87 vs $0.82, NI $3.7B (+44%); FY ad revenue cut to $2.7B from $3.0B; FY revenue $51.1B (low end of $51–51.4B); Q4 $13.4B; shares −5% after hours · no research note · `$transcript NFLX --event 709778`
- **VICR** — Q3 2026 (Oct 20) · [event](https://web.quartr.com/companies/5326/events/711036/overview?utm_source=mcp&utm_medium=referral) · colour in the Semi Doped note above · `$transcript VICR --event 711036`
- **ISRG** — Q3 2026 (Oct 20) · [event](https://web.quartr.com/companies/6078/events/709779/overview?utm_source=mcp&utm_medium=referral) · monitoring · 25 Oct brief: revenue $3.05B, $450M antitrust charge cut EPS to $1.49; US da Vinci growth "lowest since COVID", shares −6% · `$transcript ISRG --event 709779`
- **NVDA** — GTC Berlin 2026 Keynote (Oct 21) · [event](https://web.quartr.com/companies/3624/events/679541/overview?utm_source=mcp&utm_medium=referral) · news ingest, not a speaker-tagged transcript · `$transcript NVDA --event 679541`
- **BESI** — Q3 2026 (Oct 22) · [event](https://web.quartr.com/companies/4102/events/655426/overview?utm_source=mcp&utm_medium=referral) · news-brief colour only · `$transcript BESI --event 655426`
- **SPOT** — Q3 2026 (Oct 22). Printed. Quartr 90-day cache still [3 Nov event 713119](https://web.quartr.com/companies/4267/events/713119/overview?utm_source=mcp&utm_medium=referral). 23 Oct brief: revenue €4.97B (+16%), 306M paid subs (+6M), 788M MAUs, GM 33.0%, OP €672M, FCF €735M; Q4 316M Premium / 818M MAUs / €5.2B / OP €820M. Catalyst: EPS $2.81 vs $3.18. Do not run `$transcript SPOT` against the Nov id

The next Monday sweep catches late conference transcripts.

## Upcoming week (Oct 26–Nov 2)

- **Oct 26 (today)**: **SPCX** Day-135 lock-up (legal date Sat 24 Oct). Thesis: up to 328.4M shares, first session with the stock above $135. Not a Quartr event. Live Medium. Q3 already printed; HIGH/LOW still key off Connectivity margin, CSA duration and YE26 GW, not the unlock. **RELIANCE** FMP earnings (monitoring; no event id in cache). Jio IPO was subscribed >5× in the 23 Oct brief; that is the listed-sub funding signal, not this print
- **Oct 27**: **ASMI** Q3 17:00Z · [event](https://web.quartr.com/companies/11356/events/659269/overview?utm_source=mcp&utm_medium=referral) · vault-active High; one HIGH leg is Q3 ALD bookings ≥10% vs consensus, the other a quantified 1.4nm POR / ASMPT stake sale. CSGP Q3 (monitoring, FMP, no event id in 90-day cache). TER Q3 (monitoring; HIGH = first merchant GPU customer named Nvidia; LOW = Compute SoC mix <35% for two quarters; FMP, no event id in 90-day cache)
- **Oct 28**: **000660** Q3 01:00Z · [event](https://web.quartr.com/companies/15483/events/717350/overview?utm_source=mcp&utm_medium=referral) · **live High**. HIGH is Rubin HBM share ≥60% on the Nvidia 18 Nov print, not this P&L; score OP vs the ₩77.2–80.1T band and 12-Hi vs 8-Hi language, plus Solidigm capex after the 23 Oct IPO halt. **6857** Q2 FY27 06:00Z · [event](https://web.quartr.com/companies/15570/events/705732/overview?utm_source=mcp&utm_medium=referral) · live Low; Nvidia test 2x is the 23 Oct surface OQ. **KLA** Q1 FY27 21:00Z · [event](https://web.quartr.com/companies/5111/events/717314/overview?utm_source=mcp&utm_medium=referral) · live Low; HIGH still quotes Q4 FY26 AP ≥$1.4B / service ≥$1.05B, a quarter that has passed. NOW Q3 21:00Z · [event](https://web.quartr.com/companies/5954/events/712904/overview?utm_source=mcp&utm_medium=referral). **VRT** FMP 28 Oct (cache still 21 Oct event 718594); → LOW if is two quarters of negative organic orders or OM <21% with mix commentary. FORM, STNG (monitoring, FMP, no ids). FOMC decision 14:00 ET, no SEP
- **Oct 29**: AIXA Q3 06:30Z · [event](https://web.quartr.com/companies/12503/events/660047/overview?utm_source=mcp&utm_medium=referral) · HIGH was written for the 30 Apr Q1 print (≥40% optoelectronics). **SNDK** FMP (live Low; cache 5 Nov event 725299). PINS FMP (vault-active High; cache 3 Nov event 723966; HIGH is Q4 international ARPU +30%). INTC, EDEL (monitoring, FMP). PCE and Q3 GDP advance the same morning. NET is FMP 5 Nov / cache 29 Oct event 726816; keep FMP
- **Oct 30**: **6981** Q2 FY27 06:30Z · [event](https://web.quartr.com/companies/15060/events/660176/overview?utm_source=mcp&utm_medium=referral) · HIGH needs 5,000+ MLCC per Rubin and 008004 utilisation ≥95%. **285A** FMP (live Low; cache 12 Nov event 720937). CCJ (monitoring, FMP)
- **Nov 2**: **PLTR** Q3 22:00Z · [event](https://web.quartr.com/companies/3538/events/722806/overview?utm_source=mcp&utm_medium=referral) · **live Full**. MEDIUM-if is a guide cut to ≤50% or a named commercial loss; score US commercial ≥100% YoY, RDV still up QoQ, FY26 ≥$8.0B, Rule of 40 ≥130%. **AEHR** FMP (live Low; CLOSE-if was the Sep Q1 FY27 bookings <$15M AND backlog <$40M, a window that has passed; cache still 5 Oct event 708298, Oct 12 sweep moved it to 2 Nov)

**Nov 3** (day after the window, inside `list_events` +1): AMD, SHOP, UBER, LITE on the 90-day cache. SPOT/SPCX/PINS on that cache are already printed or pulled forward by FMP. Next Full print after Palantir is **NBIS** 10 Nov (event 731219 in the 90-day cache).

Live Full inside the window: **PLTR** 2 Nov. Live High: **000660** 28 Oct. No Full or High live-book name has a transcript in this sweep.

## Coverage gaps

Active: 44/44 on [Vault Active](https://web.quartr.com/watchlist/30182) (id 30182). Every `status: active` thesis has a `quartr_id` and that id is on the 11 Oct watchlist JSON.

Monitoring: 19 company-theses on [Vault Monitoring](https://web.quartr.com/watchlist/30271) (id 30271). Not on the list (no Quartr entity): BTC-CRYPTO, GLD. Naming drift: company id 5636 is the PSTG thesis but Quartr labels it Everpure / ticker `P`; still covered, do not treat as a miss.

FMP-only dates that disagree with the 90-day Quartr cache (from `$catalyst` 25 Oct; not live `list_events`): SPCX printed 20 Oct vs cache 3 Nov, META printed 21 Oct vs cache 28 Oct, SPOT printed 22 Oct vs cache 3 Nov, VRT FMP 28 Oct vs cache 21 Oct, NET FMP 5 Nov vs cache 29 Oct, SNDK FMP 29 Oct vs cache 5 Nov, PINS FMP 29 Oct vs cache 3 Nov, 285A FMP 30 Oct vs cache 12 Nov, AEHR FMP 2 Nov vs cache 5 Oct. Re-auth and `$event-sweep` again before acting on those ids.
