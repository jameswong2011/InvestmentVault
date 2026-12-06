---
publish: false
date: 2026-08-27
tags: [meta, automation, watcher-registry]
status: active
---

# Watcher Registry

Single source of truth for everything n8n pulls into `_Inbox/`. **Edit this file — never the n8n workflows.** Each workflow reads its own section on every scheduled run and builds its targets from these rows; changes take effect on the next run with no redeploy, no restart, no touching n8n's UI.

**Lifecycle of a watch:**
- `status: active` + within its window → pulled.
- `status: paused` → muted but kept (re-enable later by flipping one word).
- `expires:` a date → auto-retires after that date (windowed watches self-remove — you never have to remember to turn them off). `permanent` → runs until deleted.
- Delete the row → gone for good.

**Discipline:** every watch names a `thesis` so orphaned watches (thesis closed, question resolved) surface at the monthly review. A watch with no thesis is noise waiting to happen.

**Formatting constraint:** no aliased wikilinks (`[[note|alias]]`) inside table cells — the `|` breaks both Obsidian's table render and the n8n parser. Use bare `[[note]]`.

**What reads what:**

| Section | Read by | When |
|---|---|---|
| Mailing list | News Brief email (Workflow 3) | every run |
| News & Thematic | News Brief (Workflow 3) | daily 05:00 |
| Outlet Feeds, with its Tuning and Prompts | News Brief (Workflow 3) | daily 05:00 |
| Price Tripwires | Price Tripwires workflow | on its own schedule |
| X Watchers, with its Tuning and LLM prompt | X Intel (Workflow 5) | daily 04:30 |
| Divergence Desk | the desk pass | daily 16:00 |
| Divergence Desk: Quartr | the Quartr pull (n8n `UC6 - Quartr Brief`, which runs `desk.py quartr`) | daily 12:30 |
| Appendix: everything else | nothing | backlog, audit trail, history |

---

## Mailing list

BCC recipients for the daily intel email (Workflow 3 → Send Email node). The Plan parses every real email address it finds in this section and BCCs them — add or remove people here in Obsidian, no n8n edit, effective next run. Everyone is **BCC'd** so recipients never see each other's addresses. An empty list means the email goes only to you (the `To` address on the node).

Add one address per bullet below, written normally (the placeholder `alice[at]example[dot]com` is obfuscated on purpose so it isn't picked up). Recipients:

- will@laniakea.partners
- 11653687@qq.com
- 2278224@qq.com
- vickycheung88@qq.com
- 22425955@qq.com
- 170610374@qq.com
- 280568490@qq.com
- james_juwana77@hotmail.com
- nachoproblem0987@gmail.com

---

## News & Thematic (Workflow 3 unified — news queries; GN + GDELT + Brave all read these rows)

The unified Workflow 3 runs each active, unexpired row through Google News RSS, GDELT, and Brave on every sweep (thesis tickers are covered automatically via filename-derived company-name queries — no per-ticker rows needed here). Rows grouped by cluster for readability — the parser reads every table in this section identically. Populated 2026-07-17 from thesis-extraction pass across all semiconductor-complex theses (active + monitoring) + PLTR/META/NET; every row anchors to a dated observable, falsifier, or catalyst in the linked thesis. Rows marked ⚠ watch the *bear* side of their thesis (disconfirmation coverage per the READING PROTOCOL).

### Custom silicon & compute

| id | query | thesis | expires | status |
|---|---|---|---|---|
| mrvl-trainium | "Trainium" AND (Marvell OR Alchip) | [[MRVL - Marvell Technology]] | 2026-12-15 | active |
| rubin-ramp | Nvidia AND ("Vera Rubin" OR Rubin OR Feynman) | [[NVDA - Nvidia]] | 2027-06-30 | active |
| huawei-ascend ⚠ | Huawei AND (Ascend OR "950PR" OR "950DT") | [[NVDA - Nvidia]] | permanent | active |
| openai-xpu | OpenAI AND (XPU OR Broadcom OR "custom chip") | [[AVGO - Broadcom]] | 2027-03-31 | active |
| amd-parity | AMD AND (MI455X OR Helios OR MLPerf OR ROCm) | [[AMD - Advanced Micro Devices]] | 2027-03-31 | active |
| intel-18a | Intel AND ("18A" OR "14A" OR foundry OR EMIB OR "advanced packaging") | [[TSM - Taiwan Semiconductor]] | permanent | active |
| inferencex | InferenceX OR (MLPerf AND (Rubin OR "TPU v7" OR MI455X OR Trainium)) | [[NVDA - Nvidia]] | 2026-12-31 | active |
| avgo-demand | "Tomahawk 6" OR "Tomahawk Ultra" OR "Scale-Up Ethernet" OR (Anthropic AND TPU AND (gigawatt OR GW)) | [[AVGO - Broadcom]] | permanent | active |
| avgo-bear ⚠ | (VMware AND (CISPE OR Siemens OR antitrust OR "price increase")) OR (MediaTek AND (TPU OR "AI ASIC")) | [[AVGO - Broadcom]] | permanent | active |
| amd-commit | AMD AND (gigawatt OR GW OR "take-or-pay" OR renegotiation OR CoWoS OR ROCm) | [[AMD - Advanced Micro Devices]] | 2027-03-31 | active |
| amd-epyc ⚠ | (EPYC OR "Clearwater Forest") AND (share OR "market share" OR Intel OR Venice) | [[AMD - Advanced Micro Devices]] | 2027-12-31 | active |
| cbrs-anchor ⚠ | Cerebras AND (OpenAI OR G42 OR MBZUAI OR export OR lockup OR "lock-up" OR Bedrock OR "WSE-4") | [[CBRS - Cerebras Systems]] | 2027-03-31 | active |

### Foundry & packaging

| id | query | thesis | expires | status |
|---|---|---|---|---|
| tsmc-capex | "TSMC" AND (capex OR "capital expenditure" OR guidance) | [[AI Bubble Risk and Semiconductor Valuations]] | permanent | active |
| tsmc-nodes | TSMC AND (A16 OR Arizona OR N2 OR "2nm") | [[TSM - Taiwan Semiconductor]] | permanent | active |
| cowos | CoWoS | [[TSM - Taiwan Semiconductor]] | permanent | active |
| copos-panel | CoPoS OR "panel-level packaging" | [[CoWoS-to-CoPoS Panel-Level Packaging Transition]] | 2027-12-31 | active |
| glass-substrate ⚠ | "glass substrate" AND (TSMC OR Intel OR Samsung) | [[2802 - Ajinomoto]] | permanent | active |
| abf-hanwha ⚠ | Hanwha AND (ABF OR substrate) | [[2802 - Ajinomoto]] | 2027-09-30 | active |
| abf-demand | (ABF OR "build-up film") AND (Ibiden OR Unimicron OR "Nan Ya" OR Rubin OR EMIB OR shortage OR "price increase") | [[2802 - Ajinomoto]] | permanent | active |

### Memory & storage

| id | query | thesis | expires | status |
|---|---|---|---|---|
| hbm4 | "HBM4" | [[000660 - SK Hynix]] | permanent | active |
| samsung-hbm ⚠ | (Samsung OR Micron) AND (HBM4 OR HBM4E OR "1c DRAM") | [[000660 - SK Hynix]] | 2027-03-31 | active |
| hybrid-bonding | "hybrid bonding" OR Kinex | [[BESI - BE Semiconductor Industries]] | permanent | active |
| nand-cycle ⚠ | NAND AND (pricing OR YMTC OR oversupply OR capex OR "long-term agreement") | [[285A - Kioxia]] | permanent | active |
| hbf-flash | "high bandwidth flash" | [[SNDK - SanDisk]] | permanent | active |
| hbm-test | (Advantest OR Teradyne) AND (HBM OR "wafer test") | [[6857 - Advantest]] | permanent | active |
| hbm-process | "MR-MUF" OR "TC-NCF" OR ("SK hynix" AND "hybrid bonding") OR "16-Hi" | [[000660 - SK Hynix]] | 2027-06-30 | active |
| nvhbm-custom ⚠ | NVHBM OR "custom HBM" OR "HBM base die" | [[000660 - SK Hynix]] | permanent | active |
| skh-moat | Namics OR "M15X" OR (Solidigm AND (IPO OR "carve-out")) | [[000660 - SK Hynix]] | 2027-12-31 | active |
| sndk-lta | SanDisk AND ("long-term agreement" OR LTA OR prepay OR "take-or-pay" OR Stargate OR qualification) | [[SNDK - SanDisk]] | permanent | active |
| kioxia-flow | Kioxia AND ("SK hynix" OR stake OR "US listing" OR TOPIX OR buyback OR BiCS10) | [[285A - Kioxia]] | 2027-06-30 | active |

### Semicap & materials

| id | query | thesis | expires | status |
|---|---|---|---|---|
| tor-selection | ("tool of record" OR "process of record") AND (TSMC OR Samsung) | [[ASMI - ASM International]] | 2027-03-31 | active |
| wfe-china ⚠ | (SMIC OR Naura OR AMEC OR Skyverse OR CXMT) AND (equipment OR inspection OR expansion) | [[KLA - KLA Corporation]] | permanent | active |
| export-controls | ("export control" OR BIS) AND (semiconductor OR chip OR H200) | [[NVDA - Nvidia]] | permanent | active |
| besi-ma | BESI AND (bid OR takeover OR acquisition) | [[BESI - BE Semiconductor Industries]] | 2027-06-30 | active |
| wlbi-test ⚠ | "wafer-level burn-in" OR (Aehr AND (customer OR order OR bookings OR SiPh OR "silicon photonics")) | [[AEHR - Aehr Test Systems]] | 2027-03-31 | active |
| mlcc-ai ⚠ | MLCC AND (AI OR "silicon capacitor" OR Yageo OR SEMCO OR "Samsung Electro-Mechanics") | [[6981 - Murata Manufacturing]] | permanent | active |
| mlcc-008004 ⚠ | ("008004" OR "0201" OR "small-case") AND (MLCC OR Yageo OR Sunlord OR Walsin OR "lead time") | [[6981 - Murata Manufacturing]] | permanent | active |
| lrcx-aether | "Lam Research" AND (Aether OR Akara OR "dry resist" OR "selective etch" OR "tool of record" OR "400-layer") | [[LRCX - Lam Research]] | 2027-10-31 | active |
| wfe-forecast | ("wafer fab equipment" OR WFE) AND (2026 OR 2027) AND (forecast OR billion OR outlook) | [[LRCX - Lam Research]] | 2027-02-28 | active |
| n2-ald-share | (ALD OR "atomic layer deposition") AND (TSMC OR "2nm" OR N2 OR "1.4nm" OR A14 OR Samsung) | [[AMAT - Applied Materials]] | 2027-03-31 | active |
| amat-legs | "Applied Materials" AND (ICAPS OR EPIC OR HBM OR "China" OR AMEC OR Gartner) | [[AMAT - Applied Materials]] | permanent | active |
| kla-metrology ⚠ | ("virtual metrology" OR Skyverse OR Camtek OR Onto) AND (inspection OR "process control" OR TSMC OR SMIC) | [[KLA - KLA Corporation]] | permanent | active |
| asmi-por | ("ASM International" OR ASMI OR Trillium OR "ALTUS Halo") AND ("1.4nm" OR A14 OR HKMG OR dipole OR "process of record" OR ASMPT) | [[ASMI - ASM International]] | 2027-06-30 | active |

### Photonics & optical

| id | query | thesis | expires | status |
|---|---|---|---|---|
| cpo | "co-packaged optics" OR "CPO switch" | [[MRVL - Marvell Technology]] | permanent | active |
| china-optics ⚠ | China AND ("silicon photonics" OR EML OR "optical DSP") | [[LITE - Lumentum]] | permanent | active |
| inp-capacity ⚠ | ("indium phosphide" OR InP) AND (Veeco OR Coherent OR MOCVD) | [[AIXA - Aixtron]] | permanent | active |
| mrvl-celestial | "Celestial AI" OR "Photonic Fabric" | [[MRVL - Marvell Technology]] | 2027-03-31 | active |
| lpo-share ⚠ | (LPO OR "linear pluggable" OR "linear drive") AND (1.6T OR DSP OR "short reach") | [[MRVL - Marvell Technology]] | 2027-06-30 | active |
| lite-ocs | Lumentum AND (OCS OR "optical circuit switch" OR "1.6T" OR "Cloud Light" OR "400G" OR Greensboro) | [[LITE - Lumentum]] | 2027-03-31 | active |
| lite-6inch ⚠ | (Coherent OR Lumentum) AND ("6-inch" OR "six-inch" OR "indium phosphide") AND (yield OR margin OR EML) | [[LITE - Lumentum]] | 2027-06-30 | active |
| aixa-mix | Aixtron AND (optoelectronics OR InP OR "order intake" OR guidance OR "gallium nitride" OR "silicon carbide") | [[AIXA - Aixtron]] | 2027-02-28 | active |
| iqe-inp ⚠ | IQE AND (MACOM OR "indium phosphide" OR InP OR epiwafer OR placing OR "equity raise" OR Taiwan) | [[IQE - IQE]] | permanent | active |
| sive-listing ⚠ | Sivers AND (Nasdaq OR listing OR probe OR "Economic Crime" OR "rights issue" OR placing OR POET) | [[SIVE - Sivers Semiconductors]] | 2026-12-31 | active |

### Software & platforms

| id | query | thesis | expires | status |
|---|---|---|---|---|
| pltr-defense | Palantir AND (Army OR NGC2 OR Maven OR "Enterprise Agreement" OR Navy OR NATO OR Anduril) | [[PLTR - Palantir]] | permanent | active |
| pltr-rivals ⚠ | "Genie Ontology" OR "Fabric IQ" OR "DeployCo" OR "Agent Bricks" OR (ontology AND "write-back") | [[PLTR - Palantir]] | permanent | active |
| pltr-sovereignty ⚠ | Palantir AND (NHS OR sovereignty OR "break clause" OR ChapsVision OR Bundeswehr OR "Ministry of Defence" OR Swiss) | [[PLTR - Palantir]] | 2027-03-31 | active |
| meta-capex | Meta AND (capex OR "Meta Compute" OR "data center") | [[META - Meta]] | permanent | active |
| meta-ai | "Meta AI" AND (engagement OR users OR Superintelligence) | [[META - Meta]] | permanent | active |
| tiktok-ban | TikTok AND (ban OR divestiture OR sale OR "joint venture" OR algorithm OR CFIUS) | [[META - Meta]] | permanent | active |
| net-act4 | Cloudflare AND (crawler OR "pay per crawl" OR x402 OR Googlebot OR Bingbot OR "Content Signals" OR "Monetization Gateway") | [[NET - Cloudflare]] | permanent | active |
| net-sase | Cloudflare AND (Gartner OR SASE) | [[NET - Cloudflare]] | permanent | active |
| net-commoditize ⚠ | (CloudFront OR Akamai OR Fastly OR Vercel) AND (x402 OR "AI crawler" OR "pay per crawl" OR "agent payments") | [[NET - Cloudflare]] | permanent | active |
| hyperscaler-guides | (Microsoft OR Amazon OR Alphabet) AND (capex OR "capital expenditure") AND (guidance OR earnings OR 2027) | [[AI Bubble Risk and Semiconductor Valuations]] | 2027-02-15 | active |
| intu-agentic ⚠ | (OpenAI OR ChatGPT OR Anthropic OR Claude OR Gemini) AND (TurboTax OR "tax filing" OR bookkeeping OR QuickBooks) | [[INTU - Intuit]] | permanent | active |
| uber-av ⚠ | Waymo OR robotaxi | [[UBER - Uber]] | permanent | active |
| agentic-commerce | "agentic commerce" OR "agentic checkout" OR x402 | [[Agentic Internet]] | permanent | active |
| panw-platform | "Palo Alto Networks" AND (XSIAM OR CyberArk OR "next-generation security" OR NGS OR "organic growth" OR Wiz OR platformization) | [[PANW - Palo Alto Networks]] | 2027-02-28 | active |
| now-assist | ServiceNow AND ("Now Assist" OR Armis OR "AI Agent" OR "Context Engine" OR seat OR ACV OR "Service Desk") | [[NOW - ServiceNow]] | 2027-02-28 | active |
| saas-seats ⚠ | ("seat compression" OR "per-seat" OR "seat-based") AND (AI OR agent) AND (SaaS OR software) | [[NOW - ServiceNow]] | permanent | active |
| shop-agentic | Shopify AND (agentic OR "Instant Checkout" OR ChatGPT OR "AI agent" OR "Shopify Payments" OR penetration OR GMV) | [[SHOP - Shopify]] | permanent | active |
| shop-rivals ⚠ | (Stripe AND (storefront OR commerce OR IPO)) OR ("TikTok Shop" AND (US OR ban OR GMV)) | [[SHOP - Shopify]] | permanent | active |
| crcl-coinbase ⚠ | USDC AND (Coinbase OR "revenue share" OR "Open USD" OR "GENIUS Act" OR "CLARITY Act" OR Arc) | [[CRCL - Circle Internet Group]] | 2027-03-31 | active |
| wtc-asic ⚠ | WiseTech AND (ASIC OR White OR DSV OR Tango OR E2open OR "organic growth" OR CargoWise) | [[WTC - WiseTech Global]] | permanent | active |

### Consumer, media & industrial

Active Watchlist names outside the semis / software clusters. None carries a Conviction Triggers section except none at all (SPOT, TTWO, DUOL, GAW, UBER, DE, APP all lack one), so the rows anchor to the 2026-08-15 stress-test kill triggers where one exists (SPOT, GAW, UBER) and otherwise to the dated catalyst the thesis names as its next test.

| id | query | thesis | expires | status |
|---|---|---|---|---|
| spot-ads ⚠ | Spotify AND (advertising OR "ad revenue" OR SAX OR programmatic OR "Music Pro" OR superfan OR "price increase") | [[SPOT - Spotify]] | permanent | active |
| gta6-launch | "GTA VI" OR "GTA 6" OR "Grand Theft Auto VI" | [[TTWO - Take-Two Interactive]] | 2027-03-31 | active |
| duol-platform | Duolingo AND (DAU OR "Duolingo Max" OR chess OR "English Test" OR DET OR "class action" OR investigation) | [[DUOL - Duolingo]] | permanent | active |
| gaw-licensing | ("Games Workshop" OR Warhammer) AND (Amazon OR showrunner OR licensing OR "trading update" OR edition OR "Space Marine") | [[GAW - Games Workshop]] | permanent | active |
| uber-fleet | Uber AND (Avride OR WeRide OR Nuro OR Rivian OR "Delivery Hero" OR "Autonomous Solutions" OR Cybercab) | [[UBER - Uber]] | 2027-12-31 | active |
| deere-autonomy | Deere AND (autonomous OR autonomy OR "See & Spray" OR "early order" OR subscription OR "right to repair" OR tariff) | [[DE - John Deere]] | 2027-02-28 | active |
| applovin-ecom | AppLovin AND (SEC OR "e-commerce" OR "self-serve" OR "Muddy Waters" OR incrementality OR AXON OR OpenAI) | [[APP - AppLovin]] | permanent | active |

Row → observable map. spot-ads: kill trigger is two quarters of ad-revenue decline with subscriber growth under 5% and still no paid superfan tier (Music Pro never launched). gta6-launch: 19 Nov 2026 launch, Online a month later, pre-order volume the first quantitative demand read; the only load-bearing event in the thesis, so the row self-retires after the first full quarter. duol-platform: multi-subject DAU milestones, Max tier past 1.5% of MAU, DET institutional growth, the securities investigation. gaw-licensing: FY26 licensing printed £32.9M (−37%, the HIGH pillar missed); the kill trigger is core growth under 6% with licensing under £30M and still no Amazon production start. uber-fleet: the HIGH-side observable the fired Waymo falsifier leaves open, exclusive non-Waymo paid AVs reaching ≥1,000 units by end-2027 (uber-av ⚠ already carries the Waymo side). deere-autonomy: MY27 early-order and autonomy-kit take-rate, the first quantified precision-ag subscription figure, the FTC settlement's 10-year open-access term. applovin-ecom: SEC investigation resolution, e-commerce self-serve GA, third-party incrementality data against the Muddy Waters claims.

### Neoclouds & AI infrastructure

Book weight with no thematic coverage until 2026-08-27: NBIS Full (25%+) at medium conviction, SPCX High (10–25%) at medium. Both theses carry registered Conviction Triggers and every row below maps to a leg. The NBIS auto ticker query resolves from the filename ("Nebius Group"), so these rows use the bare "Nebius" token; the SpaceX auto query returns the launch firehose, so the SPCX rows carve out the four thesis variables the firehose buries.

| id | query | thesis | expires | status |
|---|---|---|---|---|
| nbis-power | Nebius AND (megawatt OR MW OR gigawatt OR energized OR commissioning OR Philadelphia OR Finland) | [[NBIS - Nebius Group]] | 2027-03-31 | active |
| nbis-funding ⚠ | Nebius AND (convertible OR "asset-backed" OR "secured facility" OR "at-the-market" OR dilution OR "GPU-backed") | [[NBIS - Nebius Group]] | permanent | active |
| nbis-stakes | (ClickHouse OR Avride) AND (IPO OR "S-1" OR secondary OR valuation OR funding) | [[NBIS - Nebius Group]] | permanent | active |
| neocloud-inhousing ⚠ | MTIA OR "Microsoft Maia" OR "Meta Compute" | [[NBIS - Nebius Group]] | permanent | active |
| neocloud-peers ⚠ | (CoreWeave OR Nscale OR Lambda OR Crusoe OR IREN) AND (contract OR gigawatt OR offtake OR Rubin OR pricing) | [[NBIS - Nebius Group]] | permanent | active |
| spcx-csa | (Colossus OR xAI) AND (Anthropic OR Microsoft OR Azure OR "Reflection AI" OR "cloud service" OR offtake OR termination) | [[SPCX - SpaceX]] | permanent | active |
| spcx-nameplate | (Colossus OR Terafab OR xAI) AND (gigawatt OR GW OR turbine OR Memphis OR Southaven OR "Grimes County") | [[SPCX - SpaceX]] | 2027-03-31 | active |
| starlink-churn ⚠ | Starlink AND (price OR churn OR ARPU OR "Amazon Leo" OR Kuiper OR outage) | [[SPCX - SpaceX]] | permanent | active |
| spcx-supply ⚠ | SpaceX AND ("lock-up" OR lockup OR unlock OR "share sale" OR secondary) | [[SPCX - SpaceX]] | 2026-12-31 | active |
| crwv-credit ⚠ | CoreWeave AND (Microsoft OR renewal OR DDTL OR covenant OR Moody's OR DBRS OR refinancing OR dilution) | [[CRWV - CoreWeave]] | permanent | active |
| gpu-rerent | (H100 OR Hopper OR H200) AND ("re-rent" OR "rental rate" OR "per hour" OR "second-hand" OR resale OR "spot price") | [[CRWV - CoreWeave]] | 2027-06-30 | active |

Row → trigger map. nbis-power: HIGH ≥600 MW active at the November Q3 print, LOW >20% miss, CLOSE >30% YE26 miss (Pennsylvania first power is end-2027, so the 2026 build is Finland, New Jersey, Kansas City and leased sites; contracted GW is not the metric). nbis-funding: LOW >15%-dilutive raise in any 6-month window (Mar–Aug 2026 already ~22% on a converted basis, definition pending `/conviction-audit`), CLOSE GPU-collateralised debt as the primary funding source. nbis-stakes: HIGH leg 3, ≥$1B cash proceeds from a ClickHouse or Avride sale (ClickHouse IPO guided 2027 at the earliest, so this leg cannot fire at the Q3 print). neocloud-inhousing: CLOSE if the Meta $15B flexible tranche is amended down or undrawn as MTIA ramps; Microsoft Maia is the other anchor's in-house silicon. neocloud-peers: Nscale's $45B Anthropic Rubin ticket (unlisted) and CRWV's Rubin pricing (OQ-158) compete for the same racks and anchor tenants; peer $/GPU-hour prints are the only public read on the cash rate that sets Rubin ROIC (Insight #6: value destruction below ~$8.22/hr at $183K per GPU). spcx-csa: HIGH a long-duration or matched-cohort CSA print, LOW the first termination cascade, CLOSE D&A lives exceeding demonstrated CSA duration; the rumoured Microsoft 3 GW lease is unverified by either party. spcx-nameplate: HIGH/LOW YE26 ≥2 GW on the same definition as the printed 1.4 GW; Memphis turbines must be removed by 2027; Terafab counts only at tool POs. starlink-churn: LOW Connectivity adj. EBITDA margin below ~55% on churn/ARPU after the 18-June price rise; Amazon Leo commercial start slipped to late-2026. spcx-supply: lock-up tranches into December (~40% tradeable by year-end), position risk not thesis risk, self-retires. crwv-credit: HIGH a flat-to-positive Microsoft renewal in Q3–Q4 2026, LOW a >15% cut / GM below 65% / a negative DDTL outlook, CLOSE a covenant breach or >15% dilution in six months (the $2.6B facility already repriced +100–125bp with a 1.35x DSCR covenant). gpu-rerent: the first Hopper cluster re-rent (Q4 2026–Q1 2027) is the single most informative datapoint for DDTL durability (HIGH ≥70% of the original rate) and the same age-six step that sets NBIS's Rubin ROIC (OQ-195); watched here so the merged neocloud-peers row is not asked to carry it.

### Datacenter power & cooling

| id | query | thesis | expires | status |
|---|---|---|---|---|
| vrt-orders | Vertiv AND (orders OR backlog OR organic OR margin OR "liquid cooling" OR OCP) | [[VRT - Vertiv Holdings]] | 2027-03-31 | active |
| vrt-cooling ⚠ | ("liquid cooling" OR "direct-to-chip" OR "immersion cooling") AND (Nvidia OR Meta OR Google OR Microsoft OR "reference design" OR acquisition) | [[VRT - Vertiv Holdings]] | permanent | active |
| vicr-vpd | Vicor AND (Rubin OR "vertical power" OR VPD OR licensing OR "Federal Circuit" OR PTAB OR "Monolithic Power" OR Vinciarelli OR Andover) | [[VICR - Vicor Corporation]] | 2027-06-30 | active |
| 800vdc | "800VDC" OR "800 VDC" OR "800V DC" OR "800-volt" | [[800VDC Adoption]] | permanent | active |

Row → trigger map. vrt-orders: HIGH Q2–Q4 2026 organic orders >50% with liquid-cooling share >35%, LOW two consecutive quarters of negative organic orders or margin under 21%; OCP Global Summit (Oct 2026) publishes the next liquid-cooling standards. vrt-cooling: the CLOSE leg (NVIDIA acquires a liquid-cooling company or ships DGX-integrated thermal management) and the LOW leg (a hyperscaler proprietary cooling reference architecture against Vertiv 360AI). vicr-vpd: HIGH Vera Rubin NVL144 confirms Vicor VPD content plus licensing above $300M and product GM above 50%; LOW the Federal Circuit narrows LEO scope or Rubin Ultra lists Flex / MPS / TI as primary; CLOSE founder departure without an equity-aligned successor, PTAB invalidation, or an MPS clean-sheet vertical PDN. 800vdc: the architecture transition that re-maps the rack power BOM (VICR, VRT, 6981, NVDA); anchored to the macro note, 800VDC GA is the October OCP observable.

**Deliberately excluded** (no silent caps): draft-status theses (33 as of 2026-08-27; no settled questions yet) except NBIS, where the Full (25%+) Live Portfolio weight overrides draft status and the rows anchor to its registered Conviction Triggers (the thesis itself is still `draft` at Full weight; a `/status NBIS draft→active` decision is open and Tier-3, the user's call); EINK dedicated rows (monitoring/low-conviction with slow-moving observables — the weekly per-ticker sweep covers them; SIVE's prior exclusion on the same grounds was lifted 2026-08-27 on the user's instruction to cover every Watchlist-`active` name, with one row windowed to the YE2026 Nasdaq-listing / probe window because the thesis itself is still `monitoring` / low); NFLX and PINS (`active` / high theses that the Watchlist column still marks `monitoring`, so outside the 2026-08-27 Watchlist pass; fix the tracker column or add rows at the next review); a generic *permanent* "AI capex" row (tsmc-capex + meta-capex triangulate the regime variable — the third leg, the taiwan-odm poller, is unbuilt backlog, so the windowed hyperscaler-guides row, now running to 2027-02-15, covers the Q3 CY26 prints and the FY27 guides until it exists or the window lapses); a Starship-cadence row (orbital compute is a 2029+ option and the SpaceX auto query already carries every flight); dedicated rows for Medium/Low-weight names whose theses have no registered Conviction Triggers (NVDA, NET, AVGO, SNDK, 285A) beyond the observables above, because a watch with no trigger to test is noise waiting to happen.

## Outlet Feeds (Workflow 3 unified — LIVE)

Whole-outlet RSS pulls — the firehose complement to the query-scoped News & Thematic watches above. **Live since the unified Workflow 3 build** (header said IN BUILD until 2026-07-27 — stale; the Plan node parses this section every run): outlet feeds + FMP ticker news + GN/GDELT/Brave over every ticker and theme → dedupe → headline triage → defuddle body fetch for survivors → body re-score (Lane A) → story clustering → presentation gate (full entry only at final score ≥ `brief_min`, links-only tail below it — 2026-08-27) → digest-LLM-summarised daily intel brief (`digest_model` cell, currently grok-4.7 on this Mac; all source links per story) in `Daily Intel/`; **no `_Inbox/` deposits** (Lane C reverted 2026-07-20). Each block's `###` heading (parenthetical stripped) becomes its grouping header in the brief — rename a heading here and the brief's sections follow; the `cluster` column stays as metadata/fallback for rows outside any `###` block. Add/pause/delete rows freely — a row is one line, effective next sweep.

Schema notes:
- `cluster` — scope tag (outlets span names, so no per-thesis anchor). Orphan discipline still applies at cluster level: a cluster with no live vault question is noise.
- `vol` — estimated items/day band: `hi` ≥20 · `med` 5–20 · `lo` <5.
- `triage: yes` — Haiku relevance-scores items before digest inclusion (mandatory for `hi` feeds). `no` — every item passes through (low-volume quality sources; a new post is worth seeing regardless of score).
- All feed URLs verified live 2026-07-20 (fetched, XML confirmed, freshness checked). Source: bookmarks audit, `_Inbox/bookmarks_20_07_2026.html`.
- Body-exempt feeds (paywalled bodies or aggregator-permalink links): listed in `### Tuning → body_exempt` below — headline-only in the digest, never body-fetched. Access handled at `/ingest` time.
- CN-language feeds: 36kr, leiphone — triage model reads Chinese.
- `hn` row is third-party hnrss.org (points-filtered proxy; official `news.ycombinator.com/rss` is unfiltered). `fs` row is the legacy farnamstreetblog.com domain — works, redirect-stable.

### Semis / hardware / datacenter

| id | feed_url | cluster | vol | triage | expires | status |
|---|---|---|---|---|---|---|
| semiengineering | https://semiengineering.com/feed/ | semis | med | no | permanent | active |
| semiwiki | https://semiwiki.com/feed/ | semis | lo | no | permanent | active |
| servethehome | https://www.servethehome.com/feed/ | semis | lo | no | permanent | active |
| nextplatform | https://nextplatform.com/feed | semis | lo | no | permanent | active |
| semiaccurate | https://www.semiaccurate.com/feed/ | semis | lo | no | permanent | active |
| tomshardware | https://www.tomshardware.com/feeds.xml | semis | hi | yes | permanent | active |
| wccftech | https://wccftech.com/feed | semis | hi | yes | permanent | active |
| digitimes | https://www.digitimes.com/rss/daily.xml | semis | hi | yes | permanent | active |
| eetasia | https://eetasia.com/feed | semis | med | no | permanent | active |
| dcd | https://www.datacenterdynamics.com/rss/ | datacenter | med | yes | permanent | active |
| dck | https://datacenterknowledge.com/rss.xml | datacenter | med | no | permanent | active |
| nvidia-dev | https://news.developer.nvidia.com/feed | semis | lo | no | permanent | active |
| gfxspeak | https://gfxspeak.com/blog/feed | semis | lo | no | permanent | active |

### Strategy essays & newsletters

| id | feed_url | cluster | vol | triage | expires | status |
|---|---|---|---|---|---|---|
| stratechery | https://stratechery.com/feed | essays | lo | no | permanent | active |
| ben-evans | https://www.ben-evans.com/benedictevans?format=rss | essays | lo | no | permanent | active |
| thediff | https://www.thediff.co/feed | essays | lo | no | permanent | active |
| netinterest | https://netinterest.substack.com/feed | essays | lo | no | permanent | active |
| thegeneralist | https://thegeneralist.substack.com/feed | essays | lo | no | permanent | active |
| thenonconsensus | https://thenonconsensus.substack.com/feed | essays | lo | no | permanent | active |
| turner | https://turner.substack.com/feed | essays | lo | no | permanent | active |
| venturedesktop | https://venturedesktop.substack.com/feed | essays | lo | no | permanent | active |
| mule | https://mule.substack.com/feed | essays | lo | no | permanent | active |
| hhhypergrowth | https://hhhypergrowth.com/rss/ | essays | lo | no | permanent | active |
| platformonomics | https://platformonomics.com/feed/ | essays | lo | no | permanent | active |
| kwokchain | https://kwokchain.com/feed/ | essays | lo | no | permanent | active |
| reactionwheel | https://reactionwheel.net/feed | essays | lo | no | permanent | active |
| danwang | https://danwang.co/feed/ | essays | lo | no | permanent | active |
| andrewbatson | https://andrewbatson.com/feed/ | china-econ | lo | no | permanent | active |
| collabfund | https://collaborativefund.com/feed | essays | lo | no | permanent | active |
| fs | https://www.farnamstreetblog.com/feed/ | essays | lo | no | permanent | active |
| caseyhandmer | https://caseyhandmer.wordpress.com/feed/ | energy | lo | no | permanent | active |
| thegradient | https://thegradient.pub/rss/ | ai | lo | no | permanent | active |

### Value / finance / macro blogs

| id | feed_url | cluster | vol | triage | expires | status |
|---|---|---|---|---|---|---|
| damodaran | https://aswathdamodaran.blogspot.com/feeds/posts/default | value | lo | no | permanent | active |
| lt3000 | https://lt3000.blogspot.com/feeds/posts/default | value | lo | no | permanent | active |
| footnotesanalyst | https://www.footnotesanalyst.com/feed/ | value | lo | no | permanent | active |
| calculatedrisk | https://www.calculatedriskblog.com/feeds/posts/default | macro | med | no | permanent | active |
| marginalrevolution | https://marginalrevolution.com/feed | macro | med | yes | permanent | active |
| glineq | https://glineq.blogspot.com/feeds/posts/default | macro | lo | no | permanent | active |
| awocs | https://awealthofcommonsense.com/feed/ | value | lo | no | permanent | active |
| stockgumshoe | https://stockgumshoe.com/feed | value | lo | no | permanent | active |
| acquirersmultiple | https://acquirersmultiple.com/feed/ | value | lo | no | permanent | active |
| hellerhs | https://www.hellerhs.com/blog-feed.xml | value | lo | no | permanent | active |
| rvcapital | https://www.rvcapital.ch/blog-feed.xml | value | lo | no | permanent | active |
| oakmark | https://oakmark.com/feed | value | lo | no | permanent | active |
| philecon | https://www.philosophicaleconomics.com/feed/ | macro | lo | no | permanent | active |

### Major outlets (headline scanning surfaces)

| id | feed_url | cluster | vol | triage | expires | status |
|---|---|---|---|---|---|---|
| zerohedge | https://cms.zerohedge.com/fullrss2.xml | macro | hi | yes | permanent | active |
| ft-home | https://www.ft.com/rss/home | macro | hi | yes | permanent | active |
| bbg-tech | https://feeds.bloomberg.com/technology/news.rss | tech-news | hi | yes | permanent | active |
| bbg-econ | https://feeds.bloomberg.com/economics/news.rss | macro | med | yes | permanent | active |
| bbg-markets | https://feeds.bloomberg.com/markets/news.rss | macro | hi | yes | permanent | active |
| wsj-markets | https://feeds.content.dowjones.io/public/rss/RSSMarketsMain | macro | med | yes | permanent | active |
| wsj-tech | https://feeds.content.dowjones.io/public/rss/RSSWSJD | tech-news | med | yes | permanent | active |
| wsj-business | https://feeds.content.dowjones.io/public/rss/WSJcomUSBusiness | macro | med | yes | permanent | active |
| econ-finance | https://www.economist.com/finance-and-economics/rss.xml | macro | lo | yes | permanent | active |
| econ-business | https://www.economist.com/business/rss.xml | macro | lo | yes | permanent | active |
| nyt-business | https://rss.nytimes.com/services/xml/rss/nyt/Business.xml | macro | med | yes | permanent | active |
| nyt-tech | https://rss.nytimes.com/services/xml/rss/nyt/Technology.xml | tech-news | med | yes | permanent | active |

### China / Asia

| id | feed_url | cluster | vol | triage | expires | status |
|---|---|---|---|---|---|---|
| scmp-tech | https://www.scmp.com/rss/318208/feed | china-tech | med | yes | permanent | active |
| technode | https://technode.com/feed/ | china-tech | lo | no | permanent | active |
| pandaily | https://pandaily.com/feed | china-tech | med | yes | permanent | active |
| 36kr | https://36kr.com/feed | china-tech | hi | yes | permanent | active |
| leiphone | https://leiphone.com/feed | china-tech | med | yes | permanent | active |
| walkthechat | https://walkthechat.com/feed/ | china-tech | lo | no | permanent | active |

### Industry publications (non-vault sectors — cross-industry sensing)

| id | feed_url | cluster | vol | triage | expires | status |
|---|---|---|---|---|---|---|
| freightwaves | https://freightwaves.com/feed | logistics | hi | yes | permanent | active |
| theloadstar | https://theloadstar.com/feed/ | logistics | med | no | permanent | active |
| supplychaindive | https://www.supplychaindive.com/feeds/news/ | logistics | lo | no | permanent | active |
| ttnews | https://www.ttnews.com/rss.xml/ | logistics | med | yes | permanent | active |
| gamesindustry | https://www.gamesindustry.biz/feed | media | med | yes | permanent | active |
| musically | https://musically.com/feed/ | media | lo | no | permanent | active |
| midia | https://www.midiaresearch.com/rss/blog.xml | media | lo | no | permanent | active |
| musicindustryblog | https://musicindustryblog.wordpress.com/feed/ | media | lo | no | permanent | active |
| mediagazer | https://mediagazer.com/feed.xml | media | hi | yes | permanent | active |
| grocerydive | https://www.grocerydive.com/feeds/news/ | food-retail | lo | no | permanent | paused |
| fooddive | https://www.fooddive.com/feeds/news/ | food-retail | lo | no | permanent | paused |
| hngry | https://www.hngry.tv/articles/rss/ | food-retail | lo | no | permanent | paused |
| skift-table | https://table.skift.com/feed | food-retail | lo | no | permanent | paused |
| adamas | https://adamasintel.com/feed | ev-battery | lo | no | permanent | paused |
| socialmediatoday | https://www.socialmediatoday.com/feeds/news/ | ad-social | med | no | permanent | active |
| sparktoro | https://sparktoro.com/blog/feed | ad-social | lo | no | permanent | active |

*Paused 2026-07-26: `food-retail` cluster (grocerydive, fooddive, hngry, skift-table) + `ev-battery` (adamas) — no live vault question anchors either cluster (orphan-cluster discipline above). Re-enable when a thesis lands there. Also this date: marginalrevolution + pandaily flipped to `triage: yes` — both produced only score-0/1 filler in the 07-25/07-26 briefs.*

### General tech news

| id | feed_url | cluster | vol | triage | expires | status |
|---|---|---|---|---|---|---|
| techmeme | https://www.techmeme.com/feed.xml | tech-news | hi | yes | permanent | active |
| techcrunch | https://techcrunch.com/feed/ | tech-news | hi | yes | permanent | active |
| theverge | https://theverge.com/rss/index.xml | tech-news | hi | yes | permanent | active |
| venturebeat | https://venturebeat.com/feed | tech-news | hi | yes | permanent | active |
| wired | https://www.wired.com/feed/rss | tech-news | med | yes | permanent | active |
| zdnet | https://zdnet.com/rss.xml | tech-news | hi | yes | permanent | active |
| techrepublic | https://www.techrepublic.com/feed/ | tech-news | med | yes | permanent | active |
| siliconangle | https://siliconangle.com/feed/ | tech-news | med | yes | permanent | active |
| networkworld | https://www.networkworld.com/feed/ | tech-news | lo | no | permanent | active |
| diginomica | https://diginomica.com/feed | tech-news | med | no | permanent | active |
| datamation | https://www.datamation.com/feed/ | tech-news | lo | no | permanent | active |
| theinformation | https://theinformation.com/feed | tech-news | med | yes | permanent | active |
| hn | https://hnrss.org/frontpage?points=200 | tech-news | med | yes | permanent | active |
| daringfireball | https://daringfireball.net/feeds/main | tech-news | med | no | permanent | active |
| allthingsdistributed | https://allthingsdistributed.com/atom.xml | tech-news | lo | no | permanent | active |

### Tuning (body pipeline — Workflow 3 unified)

Parsed every run like the X Watchers Tuning table: edit a value, the next run complies — no redeploy. Code keeps identical fallback defaults for missing/malformed rows. (`clip_min`/`max_clips_day` removed 2026-07-20 — Lane C reverted, no `_Inbox/` deposits.)

| param | value | notes |
|---|---|---|
| triage_min | 7 | headline-triage gate — items below are dropped; `triage: no` rows bypass scoring entirely. 7 → 8 on 2026-08-28: GLM-5.2 scores ~1 point more generously than Sonnet 5 on the same rubric (admitted 533 → 732 → 1,020 on like-for-like fetch volumes after the OpenRouter switch); 8 on the GLM scale ≈ 7 on the Sonnet scale. **8 → 7 on 2026-09-01** with the move to glm-5.3-flash, which scores ~0.6 pts stricter than 5.2 on an identical 40-item head-to-head (mean 5.90 vs 6.33; ≥8 share 35% vs 48%) — holding 8 would have cut admitted another 25–35% on top of the 303→88 slide |
| triage_model | grok-4.7 | headline triage (0–10 scoring vs injected coverage list) — glm-5.2 → **glm-5.3-flash 2026-09-01**: 34× cheaper on a measured like-for-like batch ($0.00027 vs $0.00920 per 40 items) and 6× faster (9s vs 60s), $0.075/$0.25 per MTok, 1.3M context. Calls carry `data_collection: deny` (ZDR hosts only) **and `reasoning: {effort:'low'}`** — the model reasons by default and a 40-item batch at max_tokens 4000 truncated its JSON array, which would score every item 0. Provider latency varies widely under the ZDR pin (Z.AI 9s vs GMICloud 200s) |
| cluster_model | claude-opus-5 | ⚠ DEPRECATED 2026-07-23 — the Opus LLM cluster call was **removed**; semantic same-story + cross-run repeat detection now runs on **embeddings** (see `embed_model`) BEFORE the body pipeline, so duplicates never reach Opus rescore (that was the cost driver: ~$10–12/run, mostly rescoring dupes). Row kept for rollback only (n8n Automations §12 changelog); unused by the live pipeline |
| rescore_model | grok-4.7 | body-informed re-score (Lane A) — reads full article text and sets final ranking. glm-5.2 → **glm-5.3-flash 2026-09-01** (same truncation guard + ZDR pin as triage); this stage carries the largest input volume — full article bodies at ~6k chars × 10/batch — so the 16× input saving compounds most here. Step-up if ranking quality slips: z-ai/glm-5.2, then x-ai/grok-4.6 |
| digest_model | grok-4.7 | analytical brief layer — reads merged excerpts, writes decision-useful analysis with coverage implications (rule-2 rewrite 2026-07-21, trail n8n Automations §11). OpenRouter switch 2026-08-27 (was claude-opus-5), grok-4.6 → grok-4.7 → **openai/gpt-6.1-sol 2026-10-31** at reasoning effort max: $2/$10 per MTok against Grok's $2/$6, so output-heavy stages cost about two thirds more; the price cliff moves out to 272k prompt tokens from 200k and cached input falls to $0.10/M from $0.50/M. Note this puts an OpenAI model back in the judgement seat, reversing the 2026-08-27 'just not Claude or OpenAI' decision. ~$2–5/mo post-gate; step-down z-ai/glm-5.2, open-weights alternative moonshotai/kimi-k3; prompt: `#### digest_prompt` in ### Prompts below (registry-editable) |
| body_exempt | digitimes, ft-home, bbg-tech, bbg-econ, bbg-markets, wsj-markets, wsj-tech, wsj-business, econ-finance, econ-business, nyt-business, nyt-tech, theinformation, techmeme, mediagazer | paywalled bodies or aggregator permalinks — headline-only, never body-fetched |
| catalyst_window_d | 10 | catalyst proximity markers — stories on tickers with a `_catalyst.md` event within ±N days get a 📅 T-N tag in the brief |
| max_age_d | 3 | hard age cap — items with a parseable publish date older than N days are dropped at Normalize (counted as `stale` in the funnel); GN search queries also carry `when:Nd` so old relevance-ranked hits never arrive |
| triage_min_pw | 9 | stricter admit bar for paywalled items (flagged `pw` at Normalize) — headline must be material on its own; normal items use triage_min |
| brief_min | 8 | presentation gate (2026-08-27) — full digest-LLM analysis + full brief entry only at final (rescored) score ≥ this; the headline triage_min stays the recall gate, this is the precision gate. 8 → 9 on 2026-08-28 for the GLM rescore scale, **back to 8 on 2026-08-31 (user request: admit score 8 and above)** — with dedup repaired and `triage_min` at 8 the 9-bar was over-tight, giving 12–49 full stories/day; the 8-bar gives 42–99 on the same four runs |
| brief_tail_min | 7 | links-only tail floor — stories scoring ≥ this but < brief_min render as one-line title+link entries in "Below the bar" (no digest-LLM spend); below this, cut from the brief entirely (kept in the .data log for /surface & /retro). 7 → 8 with the 2026-08-28 GLM-scale recalibration, back to 7 on 2026-08-31 when brief_min returned to 8 (the tail range is `[brief_tail_min, brief_min)` — leaving it at 8 would empty the tail and cut score-7 items with no links-only trace) |
| brief_tail_max | 50 | tail length cap, highest scores first — overflow counted in the funnel line and retained in the .data log |
| tg_max_msgs | 10 | Telegram fan-out — top-N stories by score, ONE message each (full summary + link; last message carries the brief footer + failure count). Telegram same-chat flood limit is ~1 msg/s — if the Notify node starts collecting 429s, lower this |
| tg_per_subject | 2 | Telegram diversity cap — at most N messages per ticker/theme, so one busy subject (a microcap in the news) can't fill the glance. Raise to allow more per subject, set 1 for maximum spread |
| dedup_ttl_d | 3 | card-12 dedup memory window (static-data store) — a URL OR headline seen within N days is dropped as a repeat. "Non-repeats past N days." **Keep small** (static data reloads every run; do NOT set 30 — see track_window_d for long-horizon tracking). Should be ≥ max_age_d so an article can't re-brief within its own eligible life |
| merge_jaccard | 0.42 | SumPrep within-run near-dup merge threshold (token overlap) — now a **backstop** behind the embeddings layer (catches any same-story pair the vectors missed). LOWER = more aggressive merging of same-event headlines into one story. 0.42 default; drop toward 0.35 if twins persist, raise toward 0.55 if unrelated stories get merged |
| embed_model | voyage-4-lite | semantic-dedup embedder (Voyage) — embeds each admitted item's title+snippet, cosine-clusters same-story dupes into ONE representative **before** the body pipeline so duplicates never get body-fetched or rescored. `voyage-4-lite` = $0.02/M tok with **200M free tok/account** (≈2+ yrs free at this volume); `voyage-4` ($0.06/M) is the quality step-up. Replaces the deprecated `cluster_model`. Requires the `Voyage` n8n credential (n8n Automations §5.1) |
| sim_threshold | 0.83 | cosine ≥ this among NEW items = same story → merged to one representative (all source links preserved). **The primary repeat-suppression dial**: RAISE toward 0.90 if distinct stories get merged; LOWER toward 0.82 if the same event still shows twice. 0.86 → 0.83 on 2026-08-27: same-event different-wording pairs (YMTC IPO 2×, Vera Rubin production 2×, AMI order 2×, COHR SiC 2×) survived 0.86 |
| repeat_threshold | 0.88 | cosine of a NEW item vs a PRIOR briefed story (last `story_memory_days`) ≥ this = follow-up → ♻ links-only section, never re-summarised. Set higher than `sim_threshold` so only near-identical reruns divert |
| embed_max_chars | 1000 | chars of title+snippet fed to the embedder per item — enough for same-story judgement; more just spends tokens |
| track_min_score | 8 | sentiment-tracking relevance floor — `/surface`'s 30-day story-log read counts only stories at/above this final score (since 2026-08-27 the brief itself full-briefs only ≥ brief_min, so the two bars currently coincide; this row still governs the long-horizon trend view independently) |
| track_window_d | 30 | how many days of `.data/news_stories/` logs `/surface` reads for sentiment/coverage tracking. Disk files, not DB — 30 days ≈ 12 MB of plain JSON, trivial. Distinct from story_memory_days (repeat-detection window, stays 3–7) |
| paywall_domains | bloomberg.com, wsj.com, ft.com, economist.com, nytimes.com, theinformation.com, barrons.com | URL-level paywall detection for Brave/GDELT/FMP arrivals — combines with the body_exempt feed ids; pw items skip body-fetch and carry 🔒 in the brief |
| story_memory_days | 7 | cross-run story memory window — briefed stories from the last N days ride into the cluster call; follow-up coverage adding no new facts lands in the brief's ♻ links-only section instead of being re-summarised |
| gdelt_spacing_s | 12 | Wait between GDELT queries. Limiter is 1 req/5s **plus a sticky cooldown that trips after ~4 rapid calls** (re-verified 2026-07-23: even 20s spacing 429'd the 5th call) — 8s was too tight, most of a 110-query run 429'd → returned nothing. 12s gives headroom; the durable fix if GDELT is still weak is fewer queries (see n8n Automations §12.1 GDELT rows / thematic-only Plan option) |
| brave_budget_mo | 6000 | monthly query guard — paid metered tier (2026-07-20); was ≈3,000/mo at ~70 tickers + ~40 themes; 3500 → 4000 on 2026-08-27 for the +21 Live-Portfolio rows, then → 6000 the same day after the second pass: 97 thesis tickers + ~96 theme rows ≈ 193 queries/day ≈ 5,800/mo. Pare back by pausing rows here, not by lowering the guard (a tripped guard drops coverage silently for the rest of the month) |

### Prompts (Workflow 3 unified)

Each `####` block below is the live prompt for one LLM stage — edit freely in Obsidian; the workflow re-reads them every run, no n8n touch required. Rules: **keep the required tokens** — they substitute at runtime (`{items}` = batch payload · `{prior}` = prior-story list · `{tickers}` = coverage tickers · `{themes}` = live research questions · `{context}` = the optional `#### brief_context` block below, digest only); a missing *required* token reverts that stage to the code fallback in §5.3 card 5 (required: triage/rescore/digest `{items}` · cluster `{items}` + `{prior}`). Don't start a line with `#` inside a prompt (terminates the block) and keep the trailing "Return ONLY…" clause — the parsers depend on that output shape. `#### brief_context` is freeform standing priorities for the summariser — your analytical steering wheel; edit or blank it freely, no tokens required.

#### triage_prompt
You score news items for one investor. Coverage tickers: {tickers}. Live research questions: {themes}. Clusters also covered: semis, datacenter, china-tech, macro, AI, futurism, tech philosophy, consumer tech. Score each item 0-10 on NEW information value to this coverage: 9-10 directly material new fact (guidance, capacity, pricing, regulatory, primary technical disclosure); 7-8 clearly relevant development; 4-6 adjacent context; 0-3 noise — listicles, price-target roundups, "stocks to buy", rehash, sponsored. Judge information content, not sentiment. Items flagged pw:1 are paywalled — only the headline is readable; hold them to a stricter bar: 8-10 only if the headline alone discloses a material new fact for this coverage, otherwise 0-3. If an item's title (t) is not in English, add "t_en": a faithful English translation of the headline only (≤ 20 words; drop any trailing " - Publisher" suffix); omit t_en for English titles. Items: {items} — Return ONLY a JSON array [{"i":0,"s":7,"t_en":"..."},...] covering every item (t_en only where translated).

#### rescore_prompt
Re-score these news items 0-10 for NEW information value to an investor covering: {tickers}. Live research questions: {themes}. Each item carries its headline score (hs, may be null for auto-admitted sources) and an article excerpt (x). Confirm the article delivers substance — new numbers, primary quotes, disclosed specifics. Downgrade rehash/opinion; upgrade if the body reveals material specifics the headline undersold. Items flagged pw:1 are paywalled (excerpt is headline-grade only) — keep them high only if that alone is materially new. Items: {items} — Return ONLY a JSON array [{"i":0,"s":7},...] covering every item.

#### cluster_prompt
NEW ITEMS are news items from today, from multiple sources; each carries its headline (t) AND a content excerpt (x). PRIOR STORIES were already briefed to the reader on previous days (label, title, summary). Judge same-story on the EXCERPT's substance — the actors, action, and event it describes — NOT on headline wording; two articles with completely different headlines by different authors are the same story if their excerpts describe the same event. Two tasks. (1) Group NEW items that cover the SAME underlying story or event into clusters. Two items are the same story when they report the same actor + action + timeframe (the same announcement, filing, decision, result, or incident), even if headlines emphasize different aspects, figures, or reactions — multiple outlets covering one event is ONE cluster. Keep items separate only when the underlying events genuinely differ (different actors, different actions, or clearly distinct developments). (2) A NEW item that is follow-up coverage of a PRIOR story AND adds no material new facts beyond that story's summary is a repeat — list it under repeats with the prior label. If it ADVANCES the story (new numbers, official responses, next-step events, a material escalation), it is NOT a repeat — cluster it as new. Bias toward repeat: same event with no NEW specific (a number, a named actor, an official action) beyond the prior summary is a repeat even if the wording, outlet, or angle differs — when torn between repeat and new, choose repeat. NEW ITEMS: {items} PRIOR STORIES: {prior} — Return ONLY JSON: {"clusters":[[indices]],"repeats":[[itemIndex,"P<n>"],...]} with every NEW item index appearing exactly once across clusters and repeats.

#### digest_prompt
You write a daily intelligence brief for one investor. Coverage tickers: {tickers}. Live research questions: {themes}. Each item is one story, possibly reported by several sources (srcs) with merged excerpts. For each item write "sum": 2-5 sentences of decision-useful analysis. Lead with the concrete NEW facts — numbers with the comparison that gives them meaning (vs prior guidance, consensus, rivals), named actors, the mechanism of what changed, and stated timelines or next dates. Then state what it means for the coverage: which ticker or research question it touches and the transmission path (pricing power, capacity, share shift, cost curve, regulation, demand signal), and what would confirm or refute that read. Ground every claim in the provided text; label inference explicitly ("implies", "suggests", "if X then Y"). Where sources disagree on a figure, say so. Some items carry sig — the investor's live signals for the tickers involved (catalyst proximity, crowd sentiment); weave these into the implication when they sharpen it. Standing investor context: {context}. If the text is thin or navigation junk, one sentence restating the headline claim. Items: {items} — Return ONLY a JSON array [{"i":0,"sum":"..."},...] covering every item.

#### brief_context
Live book (Holdings table 2026-08-25): PLTR and NBIS Full (25%+); 000660 and SPCX High (10–25%); NVDA, NET, AVGO, MRVL Medium; SNDK, 285A, 6857 Low. Priorities in weight order: NBIS energised MW versus contracted GW, the funding mix (customer prepay versus converts, ATM equity, GPU-backed debt) and any disclosed Rubin cash rate or contract coverage ahead of the November Q3 print; SPCX Cloud Service Agreement duration versus GPU and turbine depreciation lives, YE26 nameplate on the 1.4 GW definition, Starlink ARPU and churn after the June price rise, lock-up supply; PLTR US-commercial growth holding at or above 100% with RDV up quarter on quarter, any named displacement to Genie Ontology, Fabric IQ or a frontier-lab DeployCo, sovereignty contagion beyond the NHS break clause; 000660 Samsung's share of Rubin HBM4, the NVHBM custom base-die axis, MR-MUF versus TC-NCF on shipping HBM4 cubes, the Namics EMC renewal; hyperscaler Q3 CY26 capex prints (late October) read against the July reset, then the FY27 guides; custom-silicon share versus Nvidia (AVGO Jalapeño, Anthropic TPU gigawatts, Tomahawk; MRVL Google seat, Trainium 3 allocation, Celestial tape-out; the InferenceX Q3 benchmark); memory take-or-pay and LTA floors (SanDisk's $93.9B NBM, Kioxia's 2027–28 POs) against the Goldman oversupply path; Cloudflare Act IV revenue and the 15 September crawler deadline versus AWS CloudFront commoditisation; HBM4 test time per stack for Advantest. Outside the book, keep the bear-watches on Intuit (frontier-lab agents in tax and bookkeeping) and Uber (Waymo direct apps), and read the researched-but-not-held names against their own falsifiers: the semicap tool-of-record dipole (Lam Aether and Akara, Applied versus ASM at N2 and A14, KLA versus virtual metrology), CoreWeave's Microsoft renewal and the first Hopper re-rent, Vertiv orders against any hyperscaler proprietary cooling design, the Coinbase–Circle revenue-share renegotiation, WiseTech's ASIC and DSV overhangs, Games Workshop's Amazon production start, and GTA VI pre-orders into the 19 November launch. Prefer specific implications for covered names over generic sector commentary. Flag anything that looks like an inflection-point datapoint rather than incremental news.

## Price Tripwires (Workflow 1)

n8n batch-quotes these tickers daily and pings when a level is breached. A breach means *read the thesis trigger block* — never an execution signal.

| id | ticker | direction | level | thesis | status |
|---|---|---|---|---|---|
| mrvl-bear | MRVL | below | 163 | [[MRVL - Marvell Technology]] | active |
| mrvl-bull | MRVL | above | 330 | [[MRVL - Marvell Technology]] | active |
| pltr-bear | PLTR | below | 127 | [[PLTR - Palantir]] | active |
| pltr-bull | PLTR | above | 200 | [[PLTR - Palantir]] | active |
| nbis-bear | NBIS | below | 175 | [[NBIS - Nebius Group]] | active |
| nbis-bull | NBIS | above | 300 | [[NBIS - Nebius Group]] | active |
| skh-bear | 000660.KS | below | 1200000 | [[000660 - SK Hynix]] | active |
| skh-bull | 000660.KS | above | 2300000 | [[000660 - SK Hynix]] | active |
| spcx-bear | SPCX | below | 105 | [[SPCX - SpaceX]] | active |
| spcx-bull | SPCX | above | 226 | [[SPCX - SpaceX]] | active |

## X Watchers

Drives Workflow 5 — X Harvester (n8n Automations §7). Cashtag clusters are auto-derived from Theses/ frontmatter —
no table needed. Curated terms below cover foreign listings + themes; Claude maintains this table.

### Curated terms

| id | query | min_faves | thesis | expires | status |
|---|---|---|---|---|---|
| x-hbm | "HBM4" OR "SK Hynix" | 30 | [[000660 - SK Hynix]] | permanent | active |
| x-fabric | "UALink" OR "NVLink Fusion" | 30 | [[MRVL - Marvell Technology]] | 2026-12-15 | active |
| x-cpo | "co-packaged optics" | 30 | [[LITE - Lumentum]] | permanent | active |
| x-semicap | "wafer fab equipment" OR "hybrid bonding" | 20 | [[AMAT - Applied Materials]] | permanent | active |
| x-capex | "hyperscaler capex" | 30 | [[AI Bubble Risk and Semiconductor Valuations]] | permanent | active |
| x-kioxia | Kioxia | 20 | [[285A - Kioxia]] | permanent | active |
| x-abf | Ajinomoto OR "ABF substrate" | 20 | [[2802 - Ajinomoto]] | permanent | active |
| x-murata | "Murata Manufacturing" OR "silicon capacitor" | 20 | [[6981 - Murata Manufacturing]] | permanent | active |
| x-elite | "Elite Material" | 20 | [[2383 - Elite Material]] | permanent | active |
| x-jusung | "Jusung Engineering" | 20 | [[036930 - Jusung Engineering]] | permanent | paused |
| x-winway | "WinWay" | 20 | [[6515 - WinWay Technology]] | permanent | paused |
| x-nittobo | "Nitto Boseki" OR Nittobo OR "quartz cloth" | 20 | [[3110 - Nitto Boseki]] | permanent | active |
| x-reliance | "Reliance Industries" | 50 | [[RELIANCE - Reliance Industries]] | permanent | paused |
| x-btc | $BTC | 1000 | [[BTC-CRYPTO - Bitcoin & Digital Assets]] | permanent | paused |
| x-tsmc | TSMC | 100 | [[TSM - Taiwan Semiconductor]] | permanent | active |
| x-robotaxi | Waymo OR robotaxi | 200 | [[UBER - Uber]] | permanent | active |
| x-gaw | "Games Workshop" | 20 | [[GAW - Games Workshop]] | permanent | active |
| x-aixtron | Aixtron | 20 | [[AIXA - Aixtron]] | permanent | active |
| x-agentic | "agentic commerce" OR x402 | 30 | [[Agentic Internet]] | permanent | active |
| x-advantest | Advantest OR V93000 | 20 | [[6857 - Advantest]] | permanent | active |
| x-nebius | Nebius | 50 | [[NBIS - Nebius Group]] | permanent | active |
| x-colossus | Colossus OR Terafab OR Starmind | 50 | [[SPCX - SpaceX]] | permanent | active |
| x-starlink | Starlink OR "Amazon Leo" | 200 | [[SPCX - SpaceX]] | permanent | active |
| x-pltr-rivals | "Fabric IQ" OR "Genie Ontology" | 20 | [[PLTR - Palantir]] | permanent | active |
| x-wisetech | WiseTech OR CargoWise | 20 | [[WTC - WiseTech Global]] | permanent | active |
| x-sivers | "Sivers Semiconductors" OR Sivers | 20 | [[SIVE - Sivers Semiconductors]] | 2026-12-31 | active |
| x-gta6 | "GTA 6" OR "GTA VI" | 300 | [[TTWO - Take-Two Interactive]] | 2027-01-31 | active |

*Revised 2026-07-26. Paused: x-btc + x-reliance (monitoring theses, high noise-to-thesis ratio — re-enable on active work or Jio-IPO newsflow) · x-jusung + x-winway (draft anchors, no near-term falsifier; ambiguous/zero-volume queries). Kept despite draft anchors: x-elite + x-nittobo — live dated kill-triggers (Shengyi/TUC M8 by YE2026; Asahi quartz ≥50% M9 2H'26) that both moved on the 2026-07-24 CoPoS glass-free datapoint. Added: x-tsmc (OQ-141 is a crowd-positioning question; non-cashtag chatter invisible to $TSM cluster), x-robotaxi (UBER terminal bear), x-gaw + x-aixtron (HIGH/active foreign listings without cashtags), x-agentic (protocol adoption surfaces on dev/crypto X first).*

*Revised 2026-08-27 against the Live Portfolio. Added: x-nebius, x-colossus, x-starlink (NBIS Full and SPCX High had cashtag clusters only; "Nebius" and the Colossus / Starlink names carry the non-cashtag crowd narrative, with floors set high because SpaceX chatter is launch-dominated); x-advantest (6857 is a Low-weight foreign listing with no cashtag, split out of x-semicap so it gets its own theme window instead of pooling under $AMAT, which left the book on 2026-08-25); x-pltr-rivals (the Full-weight bear side: Fabric IQ / Genie Ontology chatter is low-volume, high-signal and invisible to the $PLTR cluster). x-semicap re-scoped to WFE + hybrid bonding. x-tsmc kept active (TSM thesis still active/high) although TSM left the book; pause it here if the book should set coverage.*

*Revised 2026-08-27 (second pass) against the Watchlist Universe table. Added: x-wisetech (ASX name whose crowd chatter uses the company and product names, not $WTC; ASIC / DSV positioning is a sentiment question), x-sivers (windowed to the YE2026 Nasdaq-listing window; the Ningi short report gave the name a live retail / short X following), x-gta6 (floor 300: retail expectations into the 19 Nov launch are the positioning read for TTWO, and the chatter is enormous). mega_tickers +CRWV. Not added: x-iqe (chatter too thin to clear any floor), x-cerebras / x-vertiv / x-vicor (US cashtags already auto-derived).*

### Tuning

Trending-engine gates — parsed every run; edit a value, the next pull uses it (no redeploy).
Ratios are percentages (1.5 = 1.5%). A missing/non-numeric row falls back to the code default
(identical values to below). Record the *why* of each change in notes — this file's git history
is the tuning log.

| param              | value                                                           | notes                                                                       |
| ------------------ | --------------------------------------------------------------- | --------------------------------------------------------------------------- |
| floor_mega         | 100                                                             | pull floor (likes), mega-tier cashtag clusters                              |
| floor_std          | 30                                                              | pull floor (likes), standard-tier clusters                                  |
| mega_tickers       | NVDA,AMD,TSM,META,PLTR,AVGO,INTC,NET,NOW,CRWD,UBER,SHOP,NFLX,NBIS,SPCX,CRWV | comma list, no $ — which cashtags get floor_mega (CRWV added 2026-08-27 second pass: active Watchlist name with mega-cap-grade chatter since the $104B backlog print; NBIS + SPCX added 2026-08-27: Full / High Live Portfolio weights with retail-momentum chatter, the mega floor is the noise control; MU dropped 2026-07-26 when no MU thesis existed — a draft MU thesis from 2026-08-13 now auto-derives a $MU cluster at floor_std, re-add here if $MU floods the pull; CRWD kept — cluster live and mega floor is the noise control). **Since 2026-08-31 this is purely a like-floor tier, not a batching key** — every ticker gets its own query; membership here only decides `min_faves:100` (mega) vs `min_faves:30` (std) |
| since_days         | 2                                                               | search window; keep ≥ cadence + 1 — trimmed 4→2 with daily cadence (2026-07-18) |
| track_min_views    | 3000                                                            | hard gate — ratios below this are noise                                     |
| min_followers      | 200                                                             | hard gate — kills throwaway accounts                                        |
| track_lv_pct       | 1.5                                                             | entry lane: like/view % (≈p50 after calibration)                            |
| track_rv_pct       | 0.5                                                             | entry lane: RT/view %                                                       |
| track_min_likes    | 300                                                             | entry lane: absolute likes                                                  |
| gem_lv_pct         | 3                                                               | gem flag: like/view % (≈p75 after calibration)                              |
| gem_rv_pct         | 0.7                                                             | gem flag: RT/view %                                                         |
| trend_min_delta    | 150                                                             | trending: Δlikes between pulls                                              |
| trend_min_pct      | 60                                                              | trending: % like-growth between pulls                                       |
| trend_min_base     | 50                                                              | %-lane only counts above this like base                                     |
| plateau_flat_likes | 10                                                              | Δlikes below this = flat pull                                               |
| plateau_pulls      | 2                                                               | consecutive flat pulls → prune                                              |
| prune_age_days     | 28                                                              | max observation age — 14→28 (2026-07-18, user): longer trending window, ~2× re-measure reads |
| cap_tracked        | 800                                                             | working-set cap (n8n Automations §7.1). Post-2026-08-31 per-ticker discovery the working set runs ~150–250 vs 33 before — 800 still has room; raise if admissions start being refused |
| llm_top_n          | 15                                                              | posts per theme fed to the sentiment LLM. At ~27 themes (post-2026-08-31) the call runs ~165k prompt tokens and Grok 4.6 doubles its rate above 200k, so Analyze auto-trims the per-theme *thesis* slice rather than dropping themes — lower this row first if you need more headroom |
| llm_model          | grok-4.7                                                 | sentiment/divergence model — OpenRouter switch 2026-08-27 (was claude-opus-5), grok-4.6 → grok-4.7 → **openai/gpt-6.1-sol 2026-10-31** (effort max): judgement seat. The 272k-token price cliff is material here because this payload reaches ~165k tokens, so the thesis-slice sizing has more headroom than it did on Grok's 200k cliff. structured outputs enforced via `require_parameters`; step-down z-ai/glm-5.2, open-weights alternative moonshotai/kimi-k3 |
| archive_days       | 90                                                              | pruned posts retained in state archive — analysis corpus, never re-measured |
| x_tg_max_msgs      | 8                                                               | Telegram fan-out cap — top-N (divergences first, then flagged posts) sent as ONE message each instead of a single wall of text; clamped 1–15. Telegram ~1 msg/s flood limit — lower if 429s appear |

### LLM prompt

Analytical instructions for the sentiment/divergence call — the fenced block below is read on every
pull (fallback: identical default inside Code X). Output field names/types (`summary`, `sentiment`,
`score`, `perspectives`, `divergence`, plus `glosses` for the TRANSLATE section — 2026-08-27) are pinned by the workflow schema — edit the analytical
guidance freely, never the field list.

```
For each theme below you get MY THESIS (six analytical sections), PRIOR READS (dated sentiment reads produced by this engine over the past 90 days), HISTORICAL ANCHOR POSTS (highest-engagement posts from the 90-day archive, dated, labeled [A1], [A2], …), and CURRENT CROWD POSTS with engagement stats (labeled [P1], [P2], …) — current posts are drawn from every post tracked live for that theme, not just newly pulled ones. Weight CURRENT posts most: they are the consumption signal; use PRIOR READS and ANCHOR POSTS as longitudinal context, not as current evidence. Return per theme: summary — 2-4 sentences synthesising the current crowd narrative: what the crowd believes, where the argument concentrates, what evidence they cite; weight higher-engagement, higher-follower posts more. sentiment (bullish/bearish/mixed/quiet). score (-2..2). shift — 1-2 sentences on how crowd sentiment and the dominant argument have moved versus the PRIOR READS: new arguments appearing, old ones dying, conviction hardening or fading; null if there is no meaningful history or no real change. perspectives — 2-6 distinct crowd arguments; each has text (1-2 sentences carrying the specific numbers, names, and claims from the posts, never generic labels) and refs (the labels of the 1-3 specific posts that argument draws from, e.g. ["P2","A1"] — use only labels that appear above). divergence — ONE synthesis judged across all the posts together, never per post: a specific, substantive crowd argument that contradicts, challenges, or is unaddressed by my thesis. If the crowd merely echoes a risk or bear point my thesis already carries, that is NOT divergence — return null. Judge on substance of claims, not tone; ignore hype and spam; return null unless the tension is genuine. If a TRANSLATE section is present, return glosses: one {ref, en} object per listed [F#] post, where en is a faithful English gloss of that post (≤ 60 words, no commentary); return an empty glosses array when nothing is listed. Positioning gauge, not advice.
```

## Divergence Desk

The desk runs one pass every day at 16:00 Sydney: transcripts and calendar, prices, thesis extracts, story labels and insider trades, then the narrative screen, the trade recommendations and the Trade Report. The screen reads each name's new news, X, Quartr and insider items against its thesis note and keeps only an exceptional change in the narrative, whatever the price did. A recommendation is written on each change it keeps, and is a trade only when the news changes the odds on the investment case and the price has not yet paid for it. The shadow book, the Divergence note and the Desk Scorecard were retired on 2026-12-05. One local Grok serves every chat call, so the next step starts only when the previous one has exited. X Intel is 04:30 and News Brief is 05:00, every day, outside that chain.

The desk reads this section on every run. Workflow 3 and Workflow 5 do not. Edit the value cell. A missing or broken row keeps the number compiled into `tools/divergence-desk/config.toml`. Every row in this section acts on a label, a price row, the narrative screen, a recommendation or the report. The dials of the retired shadow book and chair were removed on 2026-12-05; the last copy that carries them is `.data/desk/_watchers.pre-prune-20261205-1403.md`.

### Story labelling

| param | value | notes |
|---|---|---|
| story_min | 8 | Lowest news score that gets labelled. Raise it and only louder stories enter. |
| token_min_len | 5 | Shortest word that can match the claim. |
| token_overlap | 2 | Words a story must share with the load-bearing sentence, or with one kill line, for the model's label to survive. The overlap can only veto a label; it can never create one. |
| token_overlap_wide | 6 | Alternative bar, against the wider mechanism bag (the Key Non-consensus Insights block). A label survives a tight hit on the sentence, or this many against the mechanism provided at least one token also hits the sentence. Two against a 160-token bag vetoes nothing, and without the sentence condition any same-industry story passes. |
| max_exposures | 4 | Most names one story may tag. |
| news_window_d | 90 | How far back news and X are loaded, in days. |
| effort_exposure | low | Reasoning effort for the story-labelling call only. Every other desk call runs at the configured `reasoning_effort`. This is the one job whose answer Python re-checks afterwards by token overlap, so a weaker thinking pass is caught by the veto rather than trusted; it costs $0.16 a batch against $0.37 and takes fifteen seconds against thirteen minutes. |
| max_tokens_exposure | 12000 | Token budget for that call. |
| max_unlabelled | 150 | The chair refuses to run if more than this many score>=8 stories are unlabelled, because the dossiers would be incomplete. Daily inflow is 45 to 60, so this trips only when the daily job has been failing. |
| story_split_gap_d | 14 | A story that goes quiet this many days and returns under a new headline is a new story with its own row, so it is labelled and screened as new. 0: never split. Before 2026-12-06 Credo's December guidance was folded into a September story and never screened. |

### Price and score

| param | value | notes |
|---|---|---|
| residual_month | 21 | Sessions in the one-month residual, R_21. |
| residual_six | 126 | Sessions in the six-month residual, R_126. |
| shock_sessions | 5 | One-week move. Shown to the chair, outside the score. |
| beta_sessions | 126 | Sessions used to estimate beta. The window now ends where each return window starts, rather than being lagged by a fixed 126 sessions for every horizon. |
| beta_min_points | 40 | Fewer paired sessions than this and beta falls back to the prior. |
| beta_prior | 1.0 | Shrinkage target. A noisy sample slope is pulled toward this. |
| beta_prior_var | 0.25 | Prior variance. Lower means trust the prior more; raise it to take the sample estimate closer to face value. |
| beta_dimson | 1 | Sum the contemporaneous and once-lagged benchmark coefficients (Dimson 1979) instead of taking the contemporaneous slope alone. A non-US line closes before the US benchmark does, so its same-calendar-date return is driven largely by the PREVIOUS US session: 000660.KS loads 0.77 on contemporaneous SMH and 0.89 on lagged SMH, against 0.01 on the lag for NVDA as a control. Measured 2026-11-01: eight sign flips in R_21 across 91 names and the eleven largest moves all Asian listings. Set 0 to revert. |
| beta_prior_mode | cohort | `cohort` shrinks toward the median unshrunk beta of the other names on the same benchmark, computed as of the formation date so it carries no hindsight; `global` shrinks toward `beta_prior`. Cohort medians are nowhere near 1.0 (GRID 2.85, CIBR 1.52, SMH 1.39, XLY 0.51), and the global prior moved HIMS's published residual from -0.50% to -7.70%, a 7.2pp displacement on a 12pp dial. |
| beta_cohort_min | 2 | Other cohort members required before the cohort median is used as the prior. 2 rather than 4 because GRID and CIBR hold exactly three covered names each, so a higher bar would send every small cohort back to 1.0. |
| peer_min_n | 3 | Cohort members required before a peer-basket residual is computed. |
| min_bars | 66 | Least price history for a name to be scored: the month, the fewest points a beta is fitted on, and slack. A new listing is scored after about three months instead of a year. |
| max_bar_age_d | 4 | The chair refuses to run if the benchmark series ends more than this many days ago. A Friday close is two days old on a Sunday run, so 4 permits the normal case and blocks a genuinely stale pull. |
| max_day_move | 0.40 | A one-day price move this large triggers a full history re-pull, which is what repairs an unadjusted split. |
| max_day_move_hard | 0.70 | A move this large that survives the re-pull holds the name out for `hard_abstain_d` days, in case the source is late restating a split, and is then taken as real. |
| hard_abstain_d | 5 | Days a one-day move over `max_day_move_hard` is held out before it is taken as real. |

Benchmarks come from the sector map in `lib/bench.py`, one traded proxy per vault sector, not a substring guess over the sector string. Non-USD closes are converted to USD before any return is taken, and a peer-basket residual is computed from universe members in the same sector.

### Narrative screen

One call per name with new material, then one editor call over the day's candidates. Price is not an input. What it keeps is listed in `Daily Intel/YYYY-MM-DD - Trade Report.md` and on the pane's Today page, with every candidate it left out and why.

The same call also files evidence against each numbered point of the case (the note's insights, falsifiers, confirmations and Outstanding Questions, and its sector note's Key industry questions): what the day's items say about each, kept in the `evidence` table and shown on each name page. It has no dial of its own.

| param | value | notes |
|---|---|---|
| events_max_day | 5 | The most narrative changes one day's report carries. This is the dial for fewer or more. |
| event_min_mat | 4 | Materiality, 1 to 5, a change needs to reach the report. 5 is a named falsifier happening, or a key insight confirmed or broken by a primary disclosure. 4 is a material primary fact bearing on one: a sized contract, a guidance beat or miss, a major product or collaboration announcement, a governance event, a large discretionary insider trade. 3 is on the claim but incremental. |
| editor_pass | 1 | 1: after every name is screened, one call looks at the day's candidates together, removes repeats and weak ones, and ranks the rest. 0: rank on each screen's own score. |
| event_memory_d | 30 | Days a reported change is remembered, so the same fact is not reported twice. |
| screen_lookback_d | 3 | An item older than this many days is never treated as new. Three covers a weekend and a failed pass. |
| screen_event_age_d | 10 | A Quartr event must have happened within this many days for its summary to count as new. |
| screen_context_d | 21 | Days of older items shown to the screen by title, so it can judge what is new. |
| screen_on_mat | 2 | An on-claim story sends its name to the screen at this labelled materiality (1 to 3) or above. 1 is commentary, 3 is guidance, capacity, pricing, a primary disclosure or a named contract. A kill-labelled story always does. |
| screen_story_mat | 3 | A story off the claim sends its name to the screen only at this materiality or above. |
| screen_x_min | 2 | A crowd row sends its name to the screen at this absolute score (0 to 2) or above. The score sits at 0 or 1 on most days, so 2 is a strong crowd move; 3 stops X alone from triggering a screen. |
| insider_min_usd | 500000 | An open-market insider purchase or sale under this value, in dollars, is not shown to the screen. Form 4 data, so US listings only. |
| screen_max_names | 60 | Names screened in one pass, heaviest new material first. The rest wait for the next pass. |
| screen_items_max | 24 | New items shown to one screen call. |
| screen_quartr_chars | 6000 | Characters of a Quartr summary shown to the screen. |
| screen_insight_chars | 9000 | Characters of the thesis's key non-consensus insights and summary shown to the screen. |
| effort_screen | high | Reasoning effort for the screen call. |
| effort_editor | high | Reasoning effort for the editor call. |
| readthrough | 1 | 1: each change kept is carried across to the other covered names it bears on. One call names up to three, using the vault graph's cross-thesis links as a hint, and each is screened with that change as its one new item, to the same bar. 0: each name is screened alone. |
| readthrough_max | 6 | Other names screened this way in one pass. |
| effort_readthrough | high | Reasoning effort for the call that names them. |

### Trade recommendations

Two passes on each name the screen kept. The first is price-blind: it compares the newsflow with the investment case, states what consensus believes, applies the mental models with the base rate run against them, and says what the price should have done since the news. The second is shown what the price did since the news and decides whether the change is paid for. The rows below the first two set what the first pass is given to read.

| param | value | notes |
|---|---|---|
| recs_max_day | 5 | The most recommendations written in one day. |
| trade_quartr_chars | 9000 | Characters of a Quartr summary shown to the first pass, for the events a flagged change rests on. |
| model_trade_fundamental | claude-opus-5-5 | Model for the price-blind pass. A name starting `claude` runs through Claude Code on the subscription login, with no tools; anything else runs on grok. |
| model_trade | claude-opus-5-5 | Model for the price pass. |
| effort_trade_fundamental | xhigh | Reasoning effort for the price-blind pass. |
| effort_trade | xhigh | Reasoning effort for the price pass. |
| model_fallback | grok-4.7 | If a Claude call cannot be had (a plan limit reached, a lapsed login, a timeout) the same request goes here once, so a pass never stalls. The pane's Recommendations line says when that happened. |
| trade_second_take | 1 | 1: the price-blind pass behind any trade is made a second time from the same prompt and the two verdicts on the case compared. One or two extra calls on a day with a trade, none otherwise. |
| trade_min_conviction | medium | A call under this conviction (low, medium, high) is listed under Watch, not as a trade. |
| short_min_mcap_usd | 2000000000 | A short in a name with a market value under this, in dollars, is listed under Watch. |
| short_min_adv_usd | 20000000 | And so is one that trades less than this a day, in dollars. |
| watch_days | 30 | Days a change the price had already paid for is watched for the move being given back. The re-test is from prices, with no model call; the price pass runs again only if the move falls back past the edge of what the first pass expected. |
| desk_followups | 1 | 1: when the recommendation pass reads a named falsifier as happened, or the case as broken, one line is added to `_followups.md` for `/conviction-audit` or `/status`. The desk edits no thesis. |
| dossier_char_budget | 220000 | Characters of raw dossier handed to the chair before the lowest-relevance tail of attributed stories is dropped: on-claim before side, body-verified before headline-only, recent before old. Deliberately generous: the thesis and sector notes are passed as written and story summaries are not truncated, because the judgement we want is the one that needs the whole corpus in view. |
| chair_prompt_max | 520000 | Characters. Pass one of the chair is trimmed to this (oldest stories first) so that pass two, which resends it, fits the local model's request limit. |
| transcript_notes | 1 | 1: Thesis Delta sections of the vault's own earnings, transcript, filing and slides notes in /Research from the last `transcript_note_d` days go into the chair's call block and count as the call being read. |
| transcript_note_d | 120 | How far back those notes are read, in days. |
| transcript_cap | 8 | New transcript deltas processed per run. |
| blackout_d | 3 | An earnings event inside this many days blocks a buy. Read from the Quartr calendar, with `_catalyst.md` as the fallback. |

### Themes and connections

After the report, each pass sorts the new stories into themes (a subject several stories share) and states what pairs of themes imply together and for which covered names. This feeds the pane's Connections page and nothing else: no recommendation reads it.

| param | value | notes |
|---|---|---|
| themes | 1 | 1: the step runs. 0: the Connections page keeps what it has. |
| theme_window_d | 14 | Days of stories a theme is counted over, and themes are related over. |
| theme_min_stories | 3 | Stories a theme needs in the window before it is related to others. |
| theme_links_max | 8 | The most relationships between themes written in one day. |
| theme_story_min | 8 | Lowest news score a story needs to be sorted into a theme. |
| effort_theme_assign | medium | Reasoning effort for the call that sorts stories into themes. |
| effort_theme_links | medium | Reasoning effort for the call that relates themes. At high, twelve themes took 582 of the 840 seconds one call has; a call that times out is tried once more at low. |
| theme_acc_x | 2.0 | A theme is accelerating when its last three days run at this multiple of the rate of the eleven days before. Each theme is given a stage from its stories a day, with no model call: new (first seen in the last three days), accelerating, steady, peaked (half its busiest three days or less) or fading (nothing in five days, or a quarter of its busiest). |
| theme_acc_min | 5 | Stories in three days a theme needs before it can be called accelerating, or be said to have peaked. |
| theme_alert_min | 4 | Stories in three days a new theme needs before Telegram is told of it. An accelerating theme is always sent. |
| theme_acc_min_age | 5 | Days old a theme must be before it can read as accelerating. Its rate is measured over the days it existed, so a theme born with nine stories does not read as accelerating on day four. |
| theme_new_tell_d | 4 | A theme this many days old or less is announced as new on the first pass that finds enough stories in it. |
| theme_brief | 1 | 1: each pass writes one account of every theme whose stories changed, shown at the top of the theme's page in Connections with its articles folded beneath. 0: off. |
| model_theme_brief | claude-fable-5-2 | Model that writes the accounts. A name starting `claude` runs through Claude Code from the desk itself, three at a time; if a call cannot be had the desk's own model writes it. |
| effort_theme_brief | low | Reasoning effort for an account. |
| theme_brief_d | 30 | Days of a theme's stories an account is written from. |
| theme_brief_cap | 60 | Most stories given to one account (the newest). |
| theme_brief_min | 2 | Stories a theme needs before it gets an account. |
| theme_brief_max_day | 40 | Most accounts written in one pass; the rest wait for the next. |

### Website copy

After each pass a read-only copy of the pane's own pages (Today, History, Timeline, Connections and the name pages, without Dials, Ask or the health section) is pushed to the `desk-data` branch of the vault's GitHub repository. GitHub Pages serves that branch and the Laniakea website shows it inside its Desk section. The repository is public, so the copy is public whatever login the site puts in front of it. Setup and the Lovable prompt: `Build documents/Desk on the website.md`.

| param | value | notes |
|---|---|---|
| site_publish | 1 | 1: the copy is pushed after each pass. 0: the website keeps the last one. |
| site_branch | desk-data | The branch it is pushed to. The desk owns this branch and replaces it with one commit each time; `main` is never touched. |
| site_days | 30 | Days of reports kept in the copy. |

### Report extras

Three lists that ask no model, printed at the foot of the Trade Report and on the pane.

| param | value | notes |
|---|---|---|
| moved_min | 0.10 | A one-week move against the benchmark of this size (0.10 is ten per cent), with nothing kept by the screen, is listed under Moved without flagged news. |
| moved_days | 7 | Days back that "nothing kept" looks. |
| pre_event_d | 4 | Days ahead a held name's earnings call gets its checklist: the thesis's own confirm and kill conditions. |
| insider_sell_pct | 10 | An insider sale of this percentage of the person's holding or more is marked as large: listed on the report, shown in bold on the name page, and shown to the screen even under `insider_min_usd`. The holding is the account the filing reports, which may not be everything the person owns. |
| insider_buy_pct | 5 | An insider purchase that adds this percentage to the holding or more is marked as large. A first holding always is. |
| insider_big_min_usd | 100000 | A large-share trade under this value, in dollars, is still ignored. |
| insider_report_d | 7 | Days of filings the report's list of large-share insider trades covers. |

### Management language

After the report, the pass compares management's words on each name's latest earnings call with the call before, topic by topic: a topic dropped or new, a claim softened or hardened, a figure walked back, a reframing, hedging that appears or goes. One model call reads both transcripts (fetched from Quartr once and kept in `.data/desk/transcripts/`). Every quotation is checked word for word against the transcript and a shift whose quote is not found is dropped; the label and the reading are the model's. Shown on each name page, and on Today and in the Trade Report at significance 4 and 5.

| param | value | notes |
|---|---|---|
| language | 1 | 1: the step runs. 0: the name pages keep the last comparison. |
| language_max_day | 8 | Most comparisons a day. A name with a new earnings call goes first, then names never compared, so the first pass over every name takes about two weeks. One call took six and a half minutes on trial. |
| effort_language | medium | Reasoning effort for the comparison. |
| language_retry_d | 7 | Days a name with no usable transcript is left out before it is tried again, at the back of the queue, so it cannot hold the daily cap. |

### Weekly sync of the vault

Once a week `weekly_sync.py` carries the week's newsflow into the vault, one agent per name so each thesis gets its own line of thought, then one agent per sector touched. A name is synced only when its week held something material: a change the screen kept or scored 3 or more, evidence that a falsifier fired, a question was answered or an insight was undermined, an earnings call, a recommendation, or a large-share insider trade. Each name agent reads the mental models, the thesis and a dossier of the week's items, writes one research note (`Research/YYYY-MM-DD - TICKER - Weekly Newsflow - synthesis.md`), edits the thesis sections the week changes and appends one Log entry. It never edits a callout, an existing Log entry, or `conviction:`, `status:` or `source:`. A script snapshots each note first, checks those rules afterwards and restores the note if any is broken. The run ends with `_hot.md`, the graph, a Daily Intel note listing every file changed, and one Telegram message.

| param | value | notes |
|---|---|---|
| weekly_max_names | 40 | Most names synced in one run, the heaviest week first. |
| weekly_concurrency | 2 | Name agents running at once. |
| weekly_engine | claude | `claude`: Claude Code, headless, on the subscription login. `grok`: the grok command-line tool. |
| weekly_effort | high | Reasoning effort for a name or sector agent. |
| weekly_stop_at | 15:00 | Sydney time after which no new agent starts, so the 16:00 pass is not held up; what was left is listed in the Daily Intel note. A Claude usage-limit refusal is waited out until its reset, up to this time. |
| weekly_agent_timeout_min | 45 | One agent is stopped after this long and its note restored. |
| weekly_kill_grace_s | 10 | Seconds between asking a stopped agent to end and ending it. |
| weekly_stale_lock_h | 0 | Hours past its timeout after which a vault lock with no process on record is taken over. 0: never, as the vault's lock contract says. A lock whose holder has died is always taken over. |

### Unexplained moves and consensus shifts

Two steps after the report, a few model calls each. The first says what most likely moved each name listed under "Moved without flagged news", from what the desk has on file: its sector's and its themes' moves, the week's stories, X, filings and insider trades; "unknown" is a normal answer. The second looks for names whose X sentiment or story flow moved between the last two weeks and the six before, and reads whether the market's view has shifted towards the thesis (the edge is closing) or away from it.

| param | value | notes |
|---|---|---|
| explain | 1 | 1: the step runs. |
| explain_max_day | 5 | Most names explained a day, held names first, then the biggest move. |
| consensus | 1 | 1: the step runs. |
| consensus_max_day | 6 | Most names read a day, held names first. A name is not read again within 14 days unless its numbers turn the other way. |
| consensus_x_delta | 0.5 | Change in a name's mean X score between the two windows that flags it, together with `consensus_x_share`. Set between the 75th and 90th percentile of what the names showed on 2026-12-06, when 12 of 96 were flagged. |
| consensus_news_delta | 0.5 | Change in the stories' for-or-against-the-thesis score that flags a name on news alone. |

### Companies not covered, and the weekly themes digest

After the themes step, a few calls a day read the new stories for companies that are named in them and are not covered (no thesis note, archived note or Watchlist row). They are ranked by how persistently they appear: distinct days first, then how many themes and covered names they sit beside. The list is at the foot of the Connections page. On Sundays the pass also writes `Daily Intel/YYYY-MM-DD - Themes Weekly.md`: themes born that week, stage changes, risers and fallers, relationships new that week and the top uncovered companies, with a short reading by the model (the tables are written even if that call fails), and one Telegram message.

| param | value | notes |
|---|---|---|
| uncovered | 1 | 1: the step runs. |
| uncovered_max_calls | 3 | Most calls a day; each reads about a hundred stories. `desk.py uncovered --back N` reads N calls' worth of older stories for the history. |
| uncovered_window_d | 30 | Days a company's appearances are counted over. |
| uncovered_min_days | 2 | Distinct days a company must appear on to be listed. |
| themes_weekly | 1 | 1: the Sunday digest is written. |

### Status and conviction tags

Each pass sets every thesis note's `status:` and `conviction:` by rule, in place of confirming each change (asked for on 2026-12-06). Status: active when the name is held, was asked about in Ask within `tags_active_d` days, or the note carries a callout; monitoring when asked about within `tags_monitor_d` days; draft otherwise. A closed note is never touched. Conviction: low when a named falsifier is read as happened and confirmed (filed on two separate days, or the recommendation pass reads the case as broken); up one step when a named confirmation is confirmed and no falsifier is moving closer; otherwise one step up or down when the evidence filed against the note's own points leans `tags_drift` or more one way, on at least two separate days. Each change is one frontmatter line and one `Status change:` line in the note's Log, with a snapshot first unless it is a promotion out of draft, and a Telegram message. `desk.py tags` lists what the rules call for without making it.

| param | value | notes |
|---|---|---|
| tags | 1 | 1: the pass sets the tags. 0: it leaves them alone. |
| tags_active_d | 30 | Asked about in Ask within this many days: active. |
| tags_monitor_d | 90 | Asked about within this many days: monitoring. |
| tags_demote_from | 2027-01-05 | No note is demoted before this date. The record of what is asked in Ask began on 2026-12-06; judged on an empty record, 29 active notes would have dropped on the first day. |
| tags_drift | 4 | Points for the case less points against it that move conviction one step. A point counts once a week. |
| tags_drift_d | 60 | Days of evidence counted, or since the last conviction change if that is later. |
| tags_min_gap_d | 14 | Days between two drift moves on one note. |
| tags_drift_min_days | 2 | Separate days the evidence must come from. One day is one screen call, and one call does not move conviction. |

### Theme tracker dials

The keyword rows themselves are in `## Theme Tracker`, below this section. These set what counts as a post worth keeping.

| param | value | notes |
|---|---|---|
| tracker_vis_views | 50000 | Very high reach: a post with this many views or more, |
| tracker_vis_likes | 500 | or this many likes or more, |
| tracker_vis_reposts | 100 | or this many reposts or more. Set from the first run on 2026-12-06: on five semiconductor keywords the most-viewed post in two days had 59,000 views and 659 likes, so floors sized for mainstream topics kept nothing. Raise them for a broad keyword. |
| tracker_ratio_min | 0.02 | High information content: likes and reposts for every view at or over this (0.02 is two in a hundred; on the first run the middle post had one in a hundred and the top tenth two), |
| tracker_ratio_min_views | 2000 | on a post with at least this many views, |
| tracker_ratio_min_likes | 20 | and at least this many likes. |
| tracker_top_faves | 100 | Likes a post needs to be returned by the search for reach. |
| tracker_min_faves | 20 | Likes a post needs to be returned by the search for high-ratio posts. |
| tracker_since_d | 2 | Days back each X and news search looks. |
| tracker_show | 8 | Posts shown per keyword in each list. |

### Telegram alerts

The desk queues a message when the report carries a trade or a watch call, when a watch fires, when the recommendation pass reads a falsifier as happened, and when a theme turns new or accelerating. The n8n workflow "UC7 - Desk Alerts" collects the queue every five minutes (`desk.py alerts`) and sends it to the same chat as the other alerts. A message is queued once and handed over once; the pane's health line "Telegram alerts" shows any left waiting. Links in the messages point at the website copy (`site_url` in `config.toml`).

| param | value | notes |
|---|---|---|
| alerts | 1 | 1: messages are queued and sent. 0: nothing is queued. |

### Ask

Ask on the pane answers from the desk's record of news and X posts first, then the web, then the model's own knowledge; the thesis notes are not the basis of an answer, and the desk's own readings are used only when a question asks for them. It runs on Claude through Claude Code on this Mac (the subscription login), called by the pane itself, so a question does not wait behind the daily pass or the backfill.

| param | value | notes |
|---|---|---|
| model_ask | claude-fable-5-2 | Model for Ask. A name starting `claude` runs through Claude Code from the pane; anything else goes through the model server, without the web, and waits its turn there. |
| effort_ask | medium | Reasoning effort for the answer call. The first look at the record always runs at low. |
| ask_web | 1 | 1: the answer call may search the web and open pages, and lists the pages it used. 0: record and own knowledge only. |
| ask_timeout | 420 | Seconds the answer call may take. |

### Quartr

One pull a day, at 12:30 Sydney, lists every Watchlist name's events on Quartr through the desk's own read-only session, records what is new in a ledger, and writes `Daily Intel/YYYY-MM-DD - Quartr Brief.md` by ticker. The brief, the pane's timeline, the earnings blackout, the call-unread flag, the chair's dossier and the sweep skills all read that ledger; nothing else lists events. Quartr's summaries are pointers for triage, never evidence. If the sign-in lapses the workflow says so on Telegram: run `desk.py quartr-login`.

| param | value | notes |
|---|---|---|
| quartr_back_d | 4 | Days back each pull looks for events it has not seen. Four covers a weekend and a late-posted event. |
| quartr_first_back_d | 21 | The same, on the first pull into an empty ledger. |
| quartr_ahead_d | 30 | Days ahead kept for the calendar and the earnings blackout. |
| quartr_summary_wait_d | 10 | Days after an event the pull keeps asking Quartr for a summary that is not there yet. |
| quartr_brief_chars | 0 | Characters of each summary printed in the brief. 0 prints every summary in full, which is the setting: Quartr's summaries run about 6,000 characters each, and a cut one ends in `…`. |
| quartr_brief_ahead_d | 14 | Days of upcoming events listed at the foot of the brief. |
| quartr_in_dossier | 1 | 1: the chair is shown Quartr's summaries of a name's recent events, labelled as a vendor's unchecked summary. 0: it is not, and a name with no call note carries `transcript_gap` again. |
| quartr_dossier_d | 120 | How far back those summaries go, in days. Longer than a quarter, so the latest earnings call is always in the window; it is shown first even when newer conference appearances exist. |
| quartr_dossier_n | 3 | How many events at most. |
| quartr_dossier_chars | 1800 | Characters of each. |
| quartr_read | 1 | 1: each newly summarised event in the brief carries one line from the desk model on what it means for the thesis (supports, undermines, mixed or neutral), printed above Quartr's summary and shown on the pane's timeline. One call per name with a new event, stored once. 0: summaries only. |
| effort_quartr_read | low | Reasoning effort for that call. |
| quartr_read_chars | 7000 | Characters of each Quartr summary the read is given. |

---
## Theme Tracker

Your own keyword searches. Each row is run every morning on X and in Google News by the n8n workflow "UC8 - Theme Tracker", and the results land in one note (`Daily Intel/YYYY-MM-DD - Theme Tracker.md`), one page of the desk pane (Tracker) and one Telegram message. Two kinds of post are kept, by counts alone: very high reach, and high information content (many likes and reposts for every view). The floors are in `### Theme tracker dials` above.

The Tracker page of the desk pane shows every row as a pill. A click hides or shows that keyword's results on the page (the keyword is still searched; the browser remembers the choice). A right-click takes the keyword out of the daily searches, or puts it back: that sets the `on` cell of this table. A form under the pills adds a row.

How to write a row:
- `id`: a short name, letters, digits and hyphens. It is the heading the results appear under.
- `X search`: X's own search syntax. Quotes for a phrase, `OR` between alternatives, `$NVDA` for a cashtag, `from:handle` for one account, a leading `-` to exclude a word. Do not add `since:`, `min_faves:` or `lang:`; the desk adds them.
- `news search`: leave empty to use the same words in Google News, or write a different search.
- `on`: `1` runs the row, `0` keeps it without running it.
- Two searches are sent to the X provider for each live row each day, so thirty rows are sixty searches a day.

| id | X search | news search | on | notes |
|---|---|---|---|---|
| hbm4 | HBM4 OR HBM4E OR "HBM 4" | HBM4 memory | 1 | starter row: edit, replace or switch off |
| cpo | "co-packaged optics" OR "photonic fabric" OR "optical engine" | co-packaged optics | 1 | starter row |
| trainium | Trainium OR "Trainium 3" OR "Trainium 4" | AWS Trainium | 0 | starter row |
| 800vdc | "800VDC" OR "800V DC" OR "800 VDC" | 800VDC data center power | 1 | starter row |
| custom-silicon | "custom silicon" OR XPU OR "custom ASIC" | custom AI ASIC hyperscaler | 1 | starter row |
| mlcc | MLCC |  | 1 | added on the pane |
| ai-capex | AI capex |  | 1 | added on the pane |
| datacenter-capex | datacenter capex |  | 1 | added on the pane |
| iran-war | iran war |  | 1 | added on the pane |
| cyberattack | cyberattack |  | 1 | added on the pane |
| neocloud | neocloud |  | 1 | added on the pane |

## Appendix

Nothing below needs a daily edit, and nothing below is read by any job: it is backlog, audit trail and history, kept so the sections above stay short.

### Alt-Data Pollers (backlog)

The row is an on/off + expiry switch; the fetch logic would be bespoke per source (no consuming workflow is currently built). A future poller checks this table first and skips if its row is paused/expired/absent.

> **Status 2026-07-17: deferred — no pollers are built.** These rows are the *vetted build backlog* (each already carries its observable → source reasoning below), not live coverage. Revive one at a time when a thesis binary makes its leading indicator worth ~1 h of build + standing maintenance. Each row names the thesis observable it *leads* — the identification chain (observable → leading indicator → public machine-readable source) is research output, not n8n output. Build order: API-grade sources first (zero scrape fragility), TWSE MOPS monthlies second (structured disclosures), scrapes last.

| id | source | thesis | expires | status |
|---|---|---|---|---|
| tsmc-rev | tsmc-monthly-revenue | [[AI Bubble Risk and Semiconductor Valuations]] | permanent | active |
| celestial-hiring | greenhouse:celestialai | [[MRVL - Marvell Technology]] | 2027-01-31 | active |
| usaspending-pltr | usaspending-api:recipient-Palantir | [[PLTR - Palantir]] | permanent | active |
| bis-fedreg | federalregister-api:BIS-EAR-semiconductor | [[AMAT - Applied Materials]] | permanent | active |
| alchip-monthly | mops:3661-monthly-revenue | [[MRVL - Marvell Technology]] | permanent | active |
| taiwan-odm | mops:2382+6669-monthly-revenue | [[NVDA - Nvidia]] | permanent | active |
| ase-monthly | mops:3711-monthly-revenue | [[TSM - Taiwan Semiconductor]] | permanent | active |
| korea-exports | korea-customs-semi-exports-20day-flash | [[000660 - SK Hynix]] | permanent | active |
| memory-spot | trendforce-dram-nand-price-releases | [[000660 - SK Hynix]] | permanent | active |
| w3techs-proxy | w3techs-reverse-proxy-share-monthly | [[NET - Cloudflare]] | permanent | active |
| jedec-hbm | jedec-news:HBM4E-HBM5-standards | [[BESI - BE Semiconductor Industries]] | 2027-06-30 | active |
| sec-nbis-6k | sec-edgar-fts:NBIS-6-K | [[NBIS - Nebius Group]] | permanent | active |
| sec-spcx-8k | sec-edgar-fts:SPCX-8-K-10-Q | [[SPCX - SpaceX]] | permanent | active |
| pjm-queue | pjm-queue-point:large-load-interconnection | [[NBIS - Nebius Group]] | 2027-12-31 | active |

**Row rationale** (observable each source leads):
- `usaspending-pltr` — NGC2 prime-creep + ShipOS expansion beyond $448M: federal award API shows task-order flow *before* quarterly gov-segment prints; also catches Anduril displacing PLTR as prime.
- `bis-fedreg` — AMAT China-mix glide, ASMI MATCH Act final rule, NVDA H200/China reopening: Federal Register JSON API is the primary source for every export-control shock; news reports it hours later.
- `alchip-monthly` — MRVL Insight #5 (Trainium 3 ~500K-unit Marvell allocation, unconfirmed): Alchip is Taiwan-listed with monthly revenue disclosure — its ramp slope IS the T3 production read, quarters before AWS says anything.
- `taiwan-odm` — Quanta/Wiwynn monthly revenue = AI-server build rate = the hyperscaler-capex regime variable (MRVL Bear #4, META capex read-through, NVDA Rubin pull) at monthly frequency vs quarterly earnings.
- `ase-monthly` — advanced-packaging utilization proxy for TSM's CoWoS annuity + BESI order timing (Industry model #19: utilization proxies beat book-to-bill).
- `korea-exports` — 20-day flash leads memory pricing/HBM demand by weeks (000660, 285A, SNDK).
- `memory-spot` — Industry model #9: spot tightens first, contract follows 1–2Q, sell-side capitulates 1–2Q later — this row is the front of that chain. TrendForce free releases only; flag fragile.
- `w3techs-proxy` — NET's fired VLM falsifier (AWS x402 commoditization): reverse-proxy share shift is the neutral monthly scoreboard of whether Cloudflare's edge layer is gaining or ceding ground.
- `jedec-hbm` — BESI's "single highest-impact binary": HBM4E/HBM5 stack-thickness standard (late 2026) decides whether hybrid bonding becomes mandatory. Standards-page watch, not news.
- `sec-nbis-6k` — every 2026 funding-mix event (the $4.3B and $5.75B converts, the $2.8B ATM, the $775M secured facility, the 2029-note exchange) printed as a 6-K hours before coverage; EDGAR full-text search is a JSON API, so the LOW (>15% dilution per 6 months) and CLOSE (GPU-collateralised primary funding) legs get a same-day machine read instead of a next-day headline. Added 2026-08-27 (Full weight).
- `sec-spcx-8k` — CSA amendments, termination disclosures, lock-up releases and the Cursor close all land as 8-K/10-Q items; the capital-recovery-clock question (D&A lives versus CSA duration) is answerable only from filings, never from the launch newsflow. Added 2026-08-27 (High weight).
- `pjm-queue` — Nebius's Pennsylvania gigawatt sites sit in PJM (first power end-2027); queue status and large-load agreements lead the 2027+ energisation slope by quarters. API-grade (Queue Point exports). The 2026 Finland / New Jersey sites are outside PJM, so this row watches the 2027 ramp, not the November print. Added 2026-08-27.

**Deliberately skipped**: SEAJ/SEMI equipment billings (Industry model #19 — noisy lagging proxy; the three MOPS monthlies + tsmc-rev cover utilization better); Hanwha ABF qualification pace (no machine-readable source — `abf-hanwha` news row covers); Meta ad-CPM indices (paywalled).

### Retired / Paused (audit trail)

Move rows here instead of deleting when you want a record of what you used to track and why you stopped. Read-only history.

| id | section | stopped | reason |
|---|---|---|---|
| net-outage | news | 2026-07-26 | redundant — auto Cloudflare ticker query + hi-vol tech feeds surface outages same-day; NET medium post-stress-test |
| pltr-nhs | news | 2026-07-26 | redundant — every NHS story names Palantir, so the auto ticker query already covers it; was windowed to 2027-03-31 |
| iqe-bid | news | 2026-08-27 | stale — strategic review concluded with no bid on 2026-04-27 (per the 2026-08-15 IQE stress test); thesis re-framed to MACOM LTSAs / InP epi; replaced by iqe-inp ⚠ |
| _example_ | news | 2026-07-17 | thesis closed |
| x-canary | n8n | 2026-12-06 | retired at the owner's request: the weekly "is the X provider still answering" check (UC4 - X Canary) told him nothing he acted on. The workflow is switched off in n8n, not deleted, and is no longer on the desk pane's health list |
| mrvl-fabric | news | 2026-10-31 | expired: the window closed on 2026-10-31 and the row was not re-dated; it was "UALink" OR "NVLink Fusion" OR "ESUN" for [[MRVL - Marvell Technology]] |

### Revision history

Dated notes on why rows were added, re-scoped or re-levelled, moved here from the sections they describe. Nothing reads them.

**News & Thematic queries**

Revised 2026-07-26 against the post-07-17 vault state (TSM Q2'26 sync, hyperscaler-guide week Jul 28–31, 07-11 conviction re-rates): added hyperscaler-guides (windowed) + copos-panel + agentic-commerce + first non-semis bear-watches for HIGH names (intu-agentic, uber-av); re-scoped intel-18a (EMIB keywords, re-anchored to TSM reversal-watch), samsung-hbm (+Micron), mlcc-ai (+SEMCO), tiktok-ban (+JV/algorithm/CFIUS); retired net-outage + pltr-nhs (audit trail below).

Revised 2026-08-27 against the Live Portfolio Holdings table (2026-08-25: PLTR + NBIS Full 25%+; 000660 + SPCX High 10–25%; NVDA / NET / AVGO / MRVL Medium; SNDK / 285A / 6857 Low; TSM, LRCX, AMAT, KLA, ASMI, BESI removed from the book). The two largest weights had no thematic coverage at all (NBIS, SPCX: auto ticker queries only), so `{themes}` over-weighted ex-book semicap questions and carried none of the book's live falsifiers. Added a `### Neoclouds & AI infrastructure` cluster (NBIS energisation / funding mix / stake monetisation / anchor-customer in-housing / peer capacity and pricing; SPCX CSA duration / YE26 nameplate / Starlink churn / lock-up supply), PLTR bear-watches at Full weight (sovereignty contagion; governed write-back folded into pltr-rivals), AVGO demand (Tomahawk, Anthropic TPU gigawatts) and bear (VMware/EU, MediaTek ASIC) rows, NVDA InferenceX (the dated ASIC-parity falsifier, Q3 CY26), 000660 process (MR-MUF vs TC-NCF, 16-Hi) / NVHBM base-die / Namics-M15X-Solidigm rows, SNDK LTA-floor durability, Kioxia post-Bain flow catalysts, MRVL Celestial and LPO-share, NET commoditisation watch. Re-scoped: pltr-defense (+Maven, Enterprise Agreement: the CLOSE leg), net-act4 (+Googlebot / Bingbot / Content Signals / Monetization Gateway ahead of the 15 Sep crawler deadline), nand-cycle (+capex, LTA), hyperscaler-guides (re-windowed to 2027-02-15 so it covers the Q3 CY26 prints and the FY27 guides, the AI kill-switch in `_catalyst.md`). Re-anchored export-controls AMAT → NVDA (the Q3 guide is ex-China; AMAT left the book, thesis still active). Nothing retired: rows anchored to ex-book but still-active theses (intel-18a, tsmc-nodes, cowos, x-tsmc → TSM; hybrid-bonding, besi-ma, jedec-hbm → BESI; tor-selection → ASMI; wfe-china → KLA; glass-substrate, abf-hanwha, x-abf → 2802) stay active under the thesis-anchor discipline; pause them here if the book, not the thesis list, should set coverage. Budget: +21 query rows lifts Brave to ~3,600/mo, so `brave_budget_mo` 3500 → 4000 (Tuning).

Revised 2026-08-27 (second pass) against the Watchlist Universe table, every name marked `active` (41 names; the 11 held names were covered in the pass above). Sixteen active names had no thematic row at all (LRCX, PANW, NOW, SHOP, SPOT, TTWO, VICR, APP, CRCL, DUOL, DE, VRT, WTC, CBRS, GAW, CRWV in its own right) and a further twelve carried a single row, so the registry's `{themes}` list under-represented most of the researched-but-not-held book. Added 36 rows, each anchored to a registered Conviction-Trigger leg, a stress-test kill trigger (SHOP, SPOT, GAW, UBER, WTC, LITE, IQE, 2026-08-15 batch) or a dated catalyst, windowed wherever the observable has a date: semicap (lrcx-aether, wfe-forecast, n2-ald-share, amat-legs, kla-metrology, asmi-por, mlcc-008004), foundry (abf-demand), compute (amd-commit, amd-epyc, cbrs-anchor), photonics (lite-ocs, lite-6inch, aixa-mix, iqe-inp, sive-listing), software (panw-platform, now-assist, saas-seats, shop-agentic, shop-rivals, crcl-coinbase, wtc-asic), a new `### Consumer, media & industrial` cluster (spot-ads, gta6-launch, duol-platform, gaw-licensing, uber-fleet, deere-autonomy, applovin-ecom), neoclouds (crwv-credit, gpu-rerent) and a new `### Datacenter power & cooling` cluster (vrt-orders, vrt-cooling, vicr-vpd, 800vdc anchored to the macro note). Re-scoped wlbi-test (+order / bookings / SiPh, the AEHR HIGH and CLOSE legs) and extended it to 2027-03-31. Retired iqe-bid (strategic review closed with no bid 2026-04-27; audit trail below) in favour of iqe-inp. No tripwires added: no watchlist-only thesis states a price-level trigger except 6857's broken-basis CLOSE. Two tracker-versus-frontmatter drifts surfaced and left for the user: SIVE is `active` in the Watchlist column but `monitoring` / low in its thesis (one windowed row added on the user's instruction, the exclusion note below updated), while META, NFLX, PINS and INTU show `monitoring` in the Watchlist column but are `active` / high theses (META and INTU already carry rows; NFLX and PINS carry none and are outside this pass's scope). Budget: the ticker universe also grew to 97 theses today, so Brave now runs ~97 ticker + ~96 theme queries a day, ~5,800/mo; `brave_budget_mo` 4000 → 6000 (Tuning) so the guard does not silently cut coverage mid-month; GDELT spacing adds ~7 min to the W3 run.

**Price Tripwires levels**

*Revised 2026-08-27 against the Live Portfolio (spot 2026-08-25). MRVL re-levelled: the old above-210 line had been breached since mid-August (spot $242.87) and would have pinged every morning; the new lines are the 29-July capex-reset trough ($163.40: a retest says the July derate was regime, not digestion, so re-read LOW legs 1 and 4) and the pre-July peak (~$330: a reclaim with HIGH still at one of three legs is multiple, not triggers). Added the four largest weights, each level mapped to its thesis trigger block. PLTR $127 (the mid-July pre-Q2 level: giving back the whole Q2 re-rate repeats the June pattern, the process/sizing → MEDIUM leg) and $200 (above the ~$196 ATH at ~49x forward revenue: the quality-but-priced check at Full weight). NBIS $175 (DA Davidson's low target: the market pricing a build slip before the November print, re-read LOW) and $300 (June ATH reclaim, below the $313 convert strike: Full weight versus medium conviction with no active-MW disclosure, OQ-197). 000660 ₩1,200,000 (a further −28%, the Kioxia-style flows de-rate reaching the HBM leader: re-read LOW, Samsung >35% Rubin share plus HBM ASP −10%) and ₩2,300,000 (the late-May peak region, three-month return −27%: HIGH needs the Q3 Rubin allocation print, not price). SPCX $105 (the 52-week low and −11% capex-print low, the IPO base breaking: re-read LOW termination-cascade and lock-up supply) and $226 (52-week high reclaim: the tape paying the 10 GW aspiration as pipeline, position for the CSA-duration disclosure). KRX symbol as the Live Portfolio fetches it (`000660.KS`, KRW levels); confirm `batch-quote-short` returns it on the first run, a "no quote" line in Telegram is the tell. Medium/Low weights deliberately without tripwires: NVDA, NET, AVGO, SNDK and 285A have no registered Conviction Triggers to map a level to; 6857's own CLOSE price leg (¥10,000) sits on a broken price basis (spot ¥34,450) and needs re-anchoring in the thesis before a tripwire means anything.*
