---
publish: false
date: 2026-04-22
tags: [sector, moc]
status: active
---

# Mobile Advertising Technology

## Active Theses
- [[Theses/APP - AppLovin]]: AppLovin (Axon AI ad engine / gaming mediation monopoly / CTV + e-commerce TAM expansion / sentiment-driven drawdown vs record operations)

## Key industry questions

1. **Is the post-ATT "contextual/AI-signal" lead structural or cyclical?** AppLovin and Moloco built a 2022–2025 structural lead by training ML on ephemeral SDK signals while walled gardens lost IDFA. Meta Advantage+ tripled to $60B run-rate in seven months (Mar→Oct 2025); Google Gemini Marketing Platform launched at NewFront 2026; Privacy-Sandbox's October 2025 death entrenches the third-party-cookie identity graph. Does the AXON / Cortex / Moloco lead compound or compress over 2026–2028?

2. **Where does sustainable rent live in the ad-tech stack: mediation, demand-side ML, measurement, or attention surface?** Mediation take rates have flattened or fallen (MAX 5% unchanged since 2018; LevelPlay 10–12% losing share). Demand-side ML margins (60–80% incremental) are the real rent but are invisible on rate cards. ChatGPT Ads' $50K minimums + $15–60 CPMs price the new attention surface as scarce. Which layer's rent survives a CloudX-style architectural attack?

3. **Does the SEC identifier-bridging probe set a structural rule or a fact-pattern fine?** AppLovin's October 2025 probe alleges harvesting Meta/Snap/TikTok/Reddit/Google IDs to stitch cross-platform profiles violating platform TOS. A structural ruling would symmetrically hit AppLovin, Moloco, and Liftoff while relatively benefiting walled gardens that own native identity. A scoped fine leaves the moat intact. Resolution timing and breadth determine sector multiple compression.

4. **What is the right exit multiple for an ML-engine ad-tech leader?** TTD's -85% drawdown reset the software-infrastructure-premium ceiling. Liftoff's April 17 2026 IPO at ~7.5x P/S sets the marginal comp. AppLovin trades 18x on $7.5B revenue: the premium must be justified by AXON quality alone if Liftoff prints. Where does the comp grid settle once Moloco IPOs and the full stack reprices?

5. **Can mobile ad-tech ML cross-train into CTV?** CTV inventory is logged-in deterministic; mobile in-app is post-ATT probabilistic. Meta and Google own both ends. AppLovin must prove Wurl→AXON CTV-Connect (April 2026 Stagwell partnership) works as a one-way bridge: that mobile-install signal can train CTV bidding. Without it, AppLovin's CTV story is sub-scale next to TTD/Magnite/PubMatic and the second-leg TAM thesis cracks.

6. **Does e-commerce extension prove the ML engine generalizes beyond gaming, or expose its gaming dependence?** Axon Ads Manager went GA-pilot October 2025; consensus 2026 e-commerce revenue is $1.5B, BofA bull case $2.1B. Q1 ramp $34M → $90M is encouraging but tiny vs $7.5B total. The 57% go-live conversion rate is the bottleneck. If non-gaming RPI lift trails the +72–75% gaming benchmark, the engine narrative reverts to "gaming-specific", and the multiple anchors to Unity rather than to software platforms.

7. **Does generative-AI creative compression hand structural advantage to walled gardens or to ML-engine independents?** Advantage+ + Gemini + Axon GenAI all target the agency creative bottleneck. Walled gardens have richer deterministic signal for personalized creative; independents have wider auction-outcome data for creative selection. The advertiser-budget question (does Procter & Gamble shift another 5–10% of brand spend into algorithmic self-serve in 2026–2027) decides which side captures the rent.

8. **What is the geopolitical floor for China-origin ad tech in Western inventory?** Mintegral remains in CloudX's launch slate but Mobvista is reportedly selling. TikTok's January 2026 USDS divestiture (Oracle/Silver Lake/MGX managing, ByteDance 19.9%) sets the precedent. Will tier-1 publishers running US-government-adjacent inventory exclude Chinese-origin SDKs entirely, and does that asymmetrically benefit the AppLovin / Liftoff / Moloco trio or open space for Apple Ads to claim the displaced share?

## Industry history

The mobile ad-tech industry has cycled through five distinct power regimes since the iPhone launch, each driven by a platform-level event that reshuffled who captured the economic rent.

**Origin era (2007–2013): networks hold power through fragmentation.** Global mobile ad spend was ~$400M in 2007 (IAB). Apple's App Store (July 2008) created the inventory substrate. The first wave of ad networks (AdMob (founded April 2006 by Omar Hamoui; acquired by Google November 2009, closing May 2010 for $750M in stock after outbidding Apple), Quattro Wireless (acquired by Apple January 2010 for $275M and relaunched as the ill-fated iAd, which Apple shuttered June 2016), Millennial Media (IPO March 2012 at $13, peaked at $27, acquired by AOL September 2015 for $238M, ~18% of peak market cap), InMobi, Jumptap, and Mobclix) served fragmented display inventory at CPM pricing. When Zynga/Supercell/King proved install-driven unit economics, cost-per-install (CPI) bidding replaced CPM, and publishers stacked networks in **waterfalls**: call Network A at $8 eCPM, cascade unfulfilled impressions to Network B at $6, then C at $4. Waterfalls created arbitrage for networks that overpromised fill and starved publishers of price discovery.

**In-app bidding era (2013–2020): publishers gain leverage through unified auctions.** MoPub (founded 2010 by Jim Payne; acquired by Twitter September 2013 for $350M) became the neutral iOS mediation leader. AppLovin was founded 2012 in Palo Alto by Adam Foroughi, Andrew Karam, and John Krystynak; KKR took majority at $2B EV in 2018; IPO April 14, 2021 at $80 raising $1.8B at a $28.6B day-one valuation. ironSource (founded 2010 in Tel Aviv by seven co-founders led by Tomer Bar-Zeev) went public via Thoma Bravo Advantage SPAC in June 2021 at $11.1B. Facebook Audience Network and MoPub pioneered real-time in-app bidding (2016–2018), replacing waterfalls with unified auctions; by end-2020 ~60% of top-100 iOS games used bidding mediation and publishers captured 20–40% eCPM uplift.

**Privacy earthquake (2021–2023): mediation platforms capture the vacuum.** Apple launched App Tracking Transparency on April 26, 2021 (iOS 14.5). Opt-in rates stabilized at ~25% globally by 2022 (ranging to ~35% in more recent AppsFlyer data); Meta quantified a **$10B 2022 revenue headwind** on February 2 2022 earnings, triggering a 26% one-day drop ($232B market-cap loss). Facebook Audience Network's in-app share collapsed from ~30% pre-ATT to <10% by 2023. AppLovin acquired MoPub from Twitter October 2021 for **$1.05B** (closing January 2022) and sunset the platform March 31 2022, forcing ~90 days of migration onto MAX; **apps monetizing via MAX rose 60%+** within a year and MAX absorbed MoPub's 60% iOS mediation share. SKAdNetwork (2021) → SKAN 4 (iOS 16.1, October 2022) → SKAN 5 (iOS 17.4, March 2024) progressively restored partial attribution on Apple's privacy-first terms, but none of these replaced the IDFA-era signal density, creating the structural opening for machine-learning-based predictive bidding.

**Consolidation wave (2021–2024): mediation oligopoly forms.** Unity announced a $4.4B all-stock merger with ironSource July 13 2022; AppLovin countered August 9 2022 with a $17.54B ($20B+ headline) hostile bid for Unity contingent on terminating the ironSource deal; Unity's board rejected and closed November 2022. Unity's subsequent runtime-fee debacle (September 2023, $0.20/install, rescinded January 2024), 25% workforce cut to 4,987 employees costing $214M, and mass 2023–2024 developer defections gave AppLovin an 18–24 month head start. Digital Turbine executed $1B+ in acquisitions (Fyber $600M, AdColony $400M, Appreciate, all 2021) and saw its stock fall from ~$96 (Nov 2021) to sub-$4 today. Blackstone merged Liftoff + Vungle + JetFuel + GameRefinery (2021). Chartboost was acquired by Zynga (August 2021, $250M) then absorbed into Take-Two's Zynga deal (January 2022, $12.7B).

**AI-engine era (2023–2026): data-flywheel winners re-rate, middle tier consolidates out.** AppLovin's AXON 2.0 (Q2 2023) replaced heuristic LTV lookalikes with deep-learning predictive models trained across billions of devices; Software Platform revenue inflected from ~$200M/quarter (Q4 2022) to ~$1.66B (Q4 2025); APP stock moved from $11 (Dec 2022) to $745 ATH (Sep 2025), a ~68x move, the most extreme fundamental re-rating in ad-tech history. Global mobile ad spend reached **~$470B in 2025** (eMarketer/IAB blended) from $170B in 2018 and $9B in 2012: 15% CAGR 2018–2025 decelerating to ~9% 2022–2025 as the market matures. Mobile now represents ~70% of the ~$670B global digital ad market.

## Competitive dynamics

The stack has polarized into a mediation oligopoly (MAX, AdMob, LevelPlay control ~90% of mobile gaming mediation per GameBiz/Gamesforum) paired with a fragmenting demand-side where ML-native DSPs (Moloco, Liftoff Cortex, Apple Ads) are taking share from legacy walled gardens.

**AppLovin.** Dual-side control is the moat competitors cannot replicate: MAX sees competitor bid prices and clearing rates in real time, feeding AXON's predictive models at 2M+ auctions/second. Wedbush (April 2026) notes "training data learned exponentially more" vs peers, raising PT to $725. MAX's ~5% fee is charged to advertisers, not publishers, and sits **below Unity LevelPlay's 10–12% rev-share**: AppLovin is the cheapest major mediation option, inverting the standard "incumbent rent extraction" narrative. The vulnerabilities are regulatory (SEC identifier-bridging probe since October 2025) and tying-style (MAX refuses to run ROAS optimization for non-MAX users, a defensive mechanic that creates antitrust exposure).

**Google AdMob.** Ecosystem leverage and AdWords demand aggregation. Outperforms LevelPlay on top-downloaded iOS by ~2x (GameBiz 2025). Weaknesses: ATT dependency on a rival platform (Apple), DMA enforcement accelerating, not first in performance ROI rankings.

**Meta Audience Network.** Off-Meta inventory fill drawing on Meta's ad demand. Had the most to lose from ATT and the most to gain from recovery. The January 28 2026 "Chained Ads" event spiked iOS revenue 5–7x overnight at eCPMs +36% to +295% (mean +125%), then vanished by January 31 (Felix Braberg).

*Scale & financial contribution to Meta*: Meta stopped breaking out Audience Network in detail post-2021, but disclosure history and sell-side triangulation put it at ~$8B in 2020 (~5% of Meta ad rev), collapsing to ~$3–4B post-ATT (~2% of Meta's ~$170B 2025 ad revenue). Operating-profit contribution is lower-margin than core feed because Meta passes ~85–90% of gross spend through to third-party publishers, leaving Audience Network at <2% of Meta operating profit, strategically a sideshow next to **Advantage+ (~$60B run-rate on Meta-owned surfaces, October 2025, tripled from $20B in March 2025)**. The relevant Meta-vs-AppLovin comparison is Advantage+ (intra-Meta closed-loop) vs AXON (cross-publisher closed-loop), not Audience Network vs MAX.

*Signal advantage from Family of Apps*: Meta's structural moat is 3.4B+ daily-active people across Facebook / Instagram / WhatsApp / Threads, the deepest deterministic first-party identity graph in private hands. ATT does not apply within Meta's own apps (Apple's rule targets cross-app tracking, not within-app behavior), so Meta retains full user-level signal on every Reel watched, story tap, commerce action, group join, and DM-link click across its surfaces. Advantage+ trains on this graph at a density no third-party-data buyer can match, explaining the 3x run-rate growth in 7 months despite a saturated walled-garden ad market.

*Vs Google*: Google has the broader signal stack: Search query intent + Chrome cookies + Android OS telemetry + YouTube watch graph + Workspace + Maps + Gmail. Meta has narrower but deeper social/commerce surfaces. On mobile-gaming UA specifically, Google AdMob aggregates more demand in absolute dollars but Meta's user-level signal on individual gamers is richer (most gamers are also Instagram/WhatsApp users; Google sees them mostly through Search/YouTube). Net: **Google wins on commercial-intent breadth, Meta wins on social-graph depth, AppLovin wins on cross-publisher game-specific telemetry**: three orthogonal data assets, three different ML moats, no single winner-take-all.

eMarketer projects Meta's 2026 worldwide ad growth at 24.1% (vs Google's 22.1%), with Meta overtaking Google in digital ad revenue for the first time. The walled-garden recovery is further along than AppLovin bulls model.

> [!question] 2026-04-27 → Addressed 2026-04-27
> **Prompt:** *How important is Audience Network to Meta's business. What is its revenue/OP contribution as a proportion of Meta as a whole. What is its advantage / disadvantage vs. competing products at Google. How does Meta's signal advantage from its own family of apps affect its competitiveness in the AdTech market.*
>
> **Response:** Audience Network is ~2% of Meta ad revenue (~$3–4B post-ATT) and <2% of operating profit — a sideshow next to Advantage+ at ~$60B run-rate on Meta-owned inventory. Meta's signal moat is the 3.4B-DAP Family of Apps identity graph (immune to ATT, which only governs cross-app tracking) — broader-but-shallower than Google's commercial-intent stack, deeper than AppLovin's cross-publisher gaming telemetry, and the reason Advantage+ tripled in 7 months. Full breakdown in §Competitive dynamics → Meta Audience Network (financial contribution + signal advantage + Google comp).

**Unity (LevelPlay + Vector).** Vector AI platform is the gap-closer: +53% YoY growth through Q3 2025, on pace for $1B+ run rate end-2026, +15–25% ARPDAU lift in early publisher tests (below AXON's reported +40–60%). ironSource network has shrunk to <6% of Unity revenue and is declining. LevelPlay mediation is losing ground to MAX (GameBiz: "falling behind"). Margin profile ~25% EBITDA vs AppLovin's 82% reflects technical catch-up without scale leverage.

**The Trade Desk.** CTV/brand programmatic leader (~26% DSP share, CTV >50% of revenue), but minimal mobile in-app exposure. Collision with AppLovin comes through Wurl's CTV expansion and Amazon DSP's 1% take-rate assault on TTD's 20% fee. TTD market cap has collapsed from $58B (Jan 2025) to ~$10B (April 2026), **-85% from high**, on Publicis audit findings of Kokai fees/AI behavior issues, board-member resignations, and Amazon's $80M auto-brand share shift in Q1 2025. Ad-tech's prior category leader has become the cautionary tale on software-infrastructure-premium compression.

**Moloco.** AppsFlyer Performance Index rise from #15 (2023) to #5 (Q1 2026), the most rapid independent rise in the industry. Last private valuation $2B (Bloomberg reported IPO talks January 2026). Participates within AppLovin's MAX as a bidder, which structurally caps its threat but validates competitive pressure on AXON's demand-side.

**Market share shifts 2023 → 2026**: MAX gained to ~60%+ mediation (from ~50%); AdMob stable at #2; LevelPlay lost ground; ironSource collapsed; Moloco surged; Meta Audience Network latent; legacy networks (Chartboost, Fyber, InMobi) consolidating. **Ad spend concentration is accelerating**: top-5 platforms grew 60% YoY in 2025 while ranks 11–20 grew only 30% (Singular ROI Index 2025); Apple Ads entered the top tier in 2026, pressuring mid-tier DSPs.

### Value chain & rent capture (2018 → 2026)

> [!question] 2026-04-27 → Addressed 2026-04-27
> **Prompt:** *What exactly is mediation in this value chain*
>
> **Response:** Mediation is the auction-runner SDK on the publisher side of the stack — one integration handles all the competing networks/DSPs, replacing the old waterfall with a unified real-time auction. The position is strategically decisive (sees every competing bid, sets auction rules, captures publisher telemetry) and is why AppLovin paid $1.05B for MoPub. In-app mobile term; the web/CTV equivalent is SSP. Full definition + role in the four-stage data loop in §Competitive dynamics → Value chain & rent capture (opening paragraph).

**What "mediation" means in the chain**: a publisher (mobile app) has a finite number of ad slots per session and many networks/DSPs competing to fill them. **Mediation is the auction-runner sitting on the publisher side of the stack**: the publisher integrates one mediation SDK, and that SDK handles all the demand. In the waterfall era (2007–2016) it called networks sequentially at fixed eCPMs ("call AdMob first at $8 floor; on no-fill cascade to Unity at $6, then InMobi at $4"). In the bidding era (2016–) it runs a unified real-time auction across all participating networks for every impression and awards to the highest bidder. The web/CTV equivalent term is **SSP** (supply-side platform); "mediation" is the in-app mobile term and the two are functionally analogous. The strategic position is decisive because the mediation layer (a) sees every competing bid in real time → information asymmetry, (b) sets auction rules and price floors → controls rent extraction, and (c) captures publisher SDK telemetry → first-party-data flywheel. AppLovin MAX, Google AdMob, and Unity LevelPlay collectively run >90% of mobile-gaming mediation; whoever owns the mediation owns the auction-outcome data that trains the demand-side ML, which is why MoPub's $1.05B price tag in 2022 was a bargain relative to the moat AppLovin extracted from it.

The pre-ATT value chain (advertiser → agency → DSP → exchange → SSP → mediation → publisher) distributed ~30–40% of the gross-spend dollar to intermediaries. By 2026, two structural shifts collapsed it: 

1. **Vertical integration of mediation + DSP + measurement under a single first-party-data flywheel** (AppLovin: MAX + AXON + Adjust; Meta: Audience Network + Advantage+; Google: AdMob + AdWords). The ad-tech tax dropped to ~15–20% inside vertically integrated stacks while rising past 25% across orphan intermediary chains (TTD → Magnite → Comscore).
2. **Self-serve AI creative + bidding disintermediating agencies.** Publicis/IPG/Omnicom organic growth decelerated 2024–2026 while platform self-serve (Advantage+, Axon Ads Manager, Gemini Marketing Platform) ramped. Stagwell's April 2026 partnership with AppLovin to push Axon directly into agency CTV spend signals agencies negotiating capitulation rather than fighting integration.

Rent today accrues to the layer owning both auction outcome data and user-level signal: AXON (MAX outcomes + SDK telemetry), Advantage+ (Meta auction + social graph), AdMob (AdWords auction + Chrome/Android signal). Pure-play exchanges (Magnite, PubMatic) and pure-play DSPs (TTD) increasingly resemble 2018-era networks awaiting vertical absorption or multiple compression; TTD's -85% drawdown is the early data point.

### Pricing power & take-rate structure

| Layer | Platform | Take rate | Direction 2018 → 2026 |
|---|---|---|---|
| Mediation | AppLovin MAX | ~5% (advertiser-side) | Flat — unchanged since launch; cheapest major option |
| Mediation | Unity LevelPlay | 10–12% (publisher rev-share) | Sticky high; losing share partly *because* of price |
| Mediation | Google AdMob | ~5% | Cross-subsidized by AdWords demand; effectively zero marginal |
| DSP | The Trade Desk (Kokai) | ~20% | Under siege from Amazon DSP and Publicis Kokai-fee audit |
| DSP | Amazon DSP | ~1% on retail-media adjacency | Loss-leader rate to capture commerce data |
| DSP | Moloco / Liftoff Cortex | ~10–15% (managed-service-style) | Stable; bundles ML for performance UA |
| Attention surface | ChatGPT Ads (StackAdapt) | $50K min, $15–60 CPM | New scarce inventory premium |

**Pricing-power trajectory**: Mediation take rates have converged downward (LevelPlay excepted) because mediation is commoditizing: the rent moved demand-side into the ML engine. AppLovin's 5% MAX fee has not raised since 2018 despite the share grab, because raising it would invite CloudX-style architectural attack; Unity's 10–12% is the antithesis (high price, declining volume). The durable rent sits in the demand-side ML take embedded in CPI bidding spreads, invisible on rate cards, observable only via net-revenue-per-installation (AppLovin's RPI +72–75% in 2025 is the most direct read).

**Forward**: Whichever platform extends ML-engine retraining velocity to CTV and e-commerce inventory captures the next pricing-power leg. Mediation fees are cosmetic; AXON-equivalent demand-side margins (60–80% incremental) are where the rent compounds.

### Regional dynamics

- **US (~45% of global ad spend):** performance-mobile core; SEC probe into AppLovin sets 2026 regulatory tone; Apple Ads' top-tier entry redistributes mid-tier DSP share. Marginal advertiser dollar shifting from social/search to retail media (Amazon).
- **China-origin players:** Mintegral (Mobvista), Bigo Ads, AdTiming. US national-security overhang persists post-TikTok divestiture (Jan 22 2026); Mintegral remains in CloudX's launch bidder slate but Mobvista weighs Mintegral sale (Bain Capital reportedly diligencing). Geopolitical fragmentation favors AppLovin / Liftoff / Moloco for tier-1 publishers running US-gov-adjacent inventory.
- **Israel cluster:** ironSource (Tel Aviv), Liftoff, AppsFlyer measurement leadership, and Moloco's Israeli supply-side talent flow. The 2023–2025 operational disruption to Tel Aviv had no observable competitive impact; the cluster's depth absorbed the shock and the IPO pipeline (Liftoff April 17 2026, Moloco talks January 2026) re-confirms it.
- **EU:** DMA enforcement layer; Meta January 2026 consent flow precedent; Google final decision on data access expected July 27 2026; Commission pegs collective gatekeeper exposure at €100B+. Walled-garden compliance cost is the friction, not advertiser substitution.
- **APAC ex-China:** Moloco's structural strength; Korea/Japan IAP dominance; SEA CPM range $0.50–$2 (vs US $5–15) caps ML-engine LTV signal density. Apple Ads' Search-Ads expansion penetrates strongly here as the dominant non-walled-garden ML-native option.

## Product level analysis

### Why mobile-ad bidding is not market clearing — the actual ML problem

A naive market-clearing rule (highest bid wins) only works if every buyer already knows what each impression is worth. In mobile UA, the value of an impression is unknown ex ante and must be predicted: that prediction is the ML problem, and it is where the moat lives.

**The bidder's optimization**: a UA advertiser is bidding on the **expected lifetime value of the user who would install from that impression**, not on an ad slot. The bid equation is roughly:

`bid = P(install | impression, user, context) × E[LTV | install, user] × ROAS_target`

Each term is a learned probability, conditioned on hundreds of features (device class, ad creative, recent in-app behavior, time of day, geo, app category, prior ad exposures, session depth). The advertiser's profit is the gap between predicted LTV and realized LTV: over-predict and the advertiser overpays; under-predict and a smarter competitor wins the user. This is what AXON, Vector, Cortex, and Moloco actually do: predict expected per-user LTV at impression-level granularity, millions of times per second.

**Why AppLovin's lead is hard to replicate.** The model only improves if it observes the closed loop *bid → win/lose → install (or not) → conversion (or churn) → retrain*. AppLovin owns every leg of that loop:

| Loop stage | AppLovin asset | What it observes |
|---|---|---|
| See competitor bids | MAX mediation | Real-time clearing prices across all participating bidders, ~2M auctions/sec |
| Place the bid | AXON DSP | Wins ~30%+ of MAX auctions; sees own win-rate per bid level |
| Confirm install | SDK in publisher app | Deterministic in-app install confirmation, no ATT dependency |
| Measure post-install LTV | Adjust attribution (~85K apps) | Day-1, day-7, day-30 retention, IAP, ad-revenue signals |
| Retrain | AXON 2.0 deep-learning + RL pipeline | Updates probability distributions on near-real-time cadence |

A pure-play DSP (Moloco, Liftoff Cortex) sees only its own won impressions and outcomes, blind to the clearing dynamics on the auctions it lost. A pure-play mediator (LevelPlay before Vector) sees auction outcomes but has no demand-side prediction model to feed them into. A walled garden (Meta Advantage+, Google AdMob) closes the loop on its own inventory but cannot observe cross-publisher gaming behavior. **Vertical integration of mediation + DSP + measurement under one entity is the structural prerequisite**: the algorithm itself (deep-learning + reinforcement learning over predicted-LTV regression) is reproducible from public research, but the labeled data and the loop-closure are not.

**The cold-start barrier**: a new entrant needs (a) auction outcomes at scale, (b) post-install conversion data on the same users, and (c) advertiser budget willing to lose money during model training. CloudX attempts to bypass (a) via federated learning across third-party bidders and to compress (c) via SDK-less integration speed, both unproven at scale as of April 2026. Moloco and Liftoff substitute by buying Adjust/Singular attribution data and operating as managed-service DSPs, accepting lower margins to compensate for narrower closed-loop data. Unity Vector closes the loop only across LevelPlay-mediated apps, a fraction of MAX's reach. **The +72–75% RPI lift AppLovin reported in 2025 is the empirical readout of how much closed-loop ML beats partial-loop ML**: data completeness rather than algorithmic genius.

**Why this is not market clearing**: a market-clearing match assumes prices are exogenous. In UA, the price each bidder names is itself a model output, and bidders with better models systematically outbid bidders with worse models even on the same impression. The auction is the surface mechanism; the LTV-prediction model is the actual product, and the data that trains it is the moat.

> [!question] 2026-04-27 → Addressed 2026-04-27
> **Prompt:** *What exactly is the ML required in 'matching' bids and asks between buyers and sellers of mobile ads. Isn't this just a standard market clearing rate between lowest ask and highest bid. What is the secret sauce that someone like Applovin has built that is difficult to replicate.*
>
> **Response:** Bidding is not market clearing because the price each bidder names is itself a model output — advertisers bid on predicted per-user LTV, not on ad slots, so the bidder with the better LTV model wins systematically. AppLovin's secret sauce is not the algorithm (deep-learning + RL is public research) but closing the loop end-to-end across MAX (sees competitor bids) + AXON (places bids) + SDK (confirms installs) + Adjust (measures LTV) + retrain. Pure-play DSPs and pure-play mediators are blind to the legs they don't own; walled gardens close the loop only on their own inventory. Full mechanism walkthrough + closed-loop table + cold-start barrier in §Product level analysis → Why mobile-ad bidding is not market clearing.

| Product | Owner | Technical Architecture | Market Purpose | Why It Wins (or Lost) |
|---|---|---|---|---|
| **AXON 2.0** | AppLovin | Deep-learning + reinforcement-learning predictive bidding; processes 2M+ auctions/second; trained on first-party SDK telemetry across billions of devices; uses ephemeral contextual signals not persistent IDs | Predict long-term user LTV for UA and retargeting campaigns | Efficiency Paradox: total mobile installs grew modestly in 2025 but AppLovin's Net Revenue Per Installation rose **72–75%** — the engine finds *better* users, not more. Continuous retraining on MAX auction outcomes creates compounding data advantage |
| **MAX mediation** | AppLovin | Unified real-time in-app bidding across publisher ad slots; 5% fee on third-party winning bids; ~60%+ mediation share | Publisher yield management with bidding transparency | Inherited MoPub's 60% iOS share post-2022 migration; fee charged to advertisers (not publishers) at half of LevelPlay's rev-share; see-through visibility into competitor bids feeds AXON |
| **Adjust** | AppLovin | Mobile attribution + analytics across SKAN 4/5, probabilistic, and modeled conversions; 85,000+ apps | Measurement ground truth for marketing spend | Acquired for ~$1B (April 2021) pre-ATT; central to closing the AXON → attribution → retraining loop |
| **Wurl** | AppLovin | CTV ad delivery and content distribution; 300M+ TVs / 30M users/month | Extend AXON optimization into CTV inventory | Acquired $430M February 2022; launched "CTV-Connect" linking mobile installs to smart-TV ads; April 2026 Stagwell partnership tests Axon on agency CTV spend |
| **Axon Ads Manager** | AppLovin | Self-serve e-commerce DSP with Shopify direct plugin, Dynamic Product Ads, piloted GenAI creative tools | Move from sales-led DTC onboarding to platform-led e-commerce | Referral-only launch October 1, 2025; GA targeted H1 2026; 57% go-live conversion rate; $10K → $1B run-rate in 12 months |
| **Vector** | Unity | ML-based predictive UA targeting; launched Q4 2024, built internally (not ironSource legacy) | Counter AXON on demand-side for gaming UA | +53% growth; on pace $1B+ run rate; +15–25% ARPDAU lift in early tests (below AXON's +40–60%) |
| **LevelPlay** | Unity / ironSource | Bidding-era mediation platform; ~10–12% rev-share on publisher earnings | Gaming-adjacent to Unity engine integration | Losing share to MAX post-2022 merger pain; stronger in small/mid-cap studios than professional publishers |
| **AdMob** | Google | Google Ads demand aggregation + real-time bidding mediation | Fill rate + Android-ecosystem dominance | Highest fill rates due to Google Ads demand; strong on top-download iOS; weak on performance ROI rankings |
| **Audience Network** | Meta | Off-Meta inventory fill from Meta's ad demand; reliant on Meta's social graph for targeting | Extend Meta advertiser reach outside walled garden | Structurally damaged by ATT; "Chained Ads" January 2026 spike showed latent capability but no durable recovery; Advantage+ AI creative automation ($60B run rate) is the more relevant Meta vehicle |
| **Cortex (Liftoff)** | Liftoff / Blackstone | Neural-net bidding + creative optimization across 140K+ apps, 1.4B DAU reach | Performance UA DSP | Blackstone-backed roll-up; General Atlantic minority at $4.3B (May 2025); IPO refiled April 17 2026 targeting up to $5.17B valuation, $762M raise, $686M FY25 revenue — the largest ad-tech IPO filing since 2021 |
| **Moloco Ads** | Moloco | ML-first DSP; APAC strength; "Commerce Media" product for retail DSP as-a-service | Performance UA outside walled gardens | #5 AppsFlyer Performance Index Q1 2026; 904 employees; Fidelity + Tiger Global backed; IPO talks reported January 2026 |
| **CloudX** | CloudX | SDK-less "monetization as code"; Anthropic Claude-orchestrated AI agents for SDK integration, ad formats, line items; Trusted Execution Environments for auction transparency | Federated-learning/mid-tier alternative to AXON-scale capex | Launched GA February 4 2026 with seven bidders (Meta, Unity, Liftoff, Magnite, InMobi, Mintegral, Moloco); $30M Series A led by Addition; no named major publisher migration from MAX as of April 2026 |
| **SingleTap / Ignite** | Digital Turbine | On-device pre-install via carrier partnerships; ~500M device footprint | Alternative app distribution bypassing App Stores | Three of top-10 global mobile game developers signed December 2025; defensible niche but sub-scale |
| **Chartboost** | Take-Two / Zynga | Gaming-native cross-promo + direct-deals platform | Captive adtech for Take-Two's mobile portfolio | Absorbed into Zynga (Aug 2021 $250M) → Take-Two (Jan 2022 $12.7B); no longer independent market force |

## Acquisitions and new entrants

**The defining acquisitions of the ATT era were AppLovin's three-deal stack: Adjust (April 2021, ~$1B; measurement), MoPub (January 2022 close, $1.05B; mediation), and Wurl (February 2022, $430M; CTV).** Together they cost ~$2.5B and created a vertically integrated software platform that today generates $4B+ annual FCF at 82% EBITDA margin. The MoPub deal is the most strategically consequential ad-tech acquisition of the decade: AppLovin paid ~$1.05B for what had been purchased for $350M in 2013, then sunset the platform and forced 90 days of migration to MAX, capturing the information asymmetry moat that now underpins AXON. The **Tripledot divestiture** (closed June 30 2025, $400M cash + ~20% equity of Tripledot, headline $800M including equity for 10 gaming studios) completed AppLovin's pure-play transformation.

**The Unity–ironSource merger (closed November 2022, $4.4B all-stock) is the cautionary tale.** Unity's board rejected AppLovin's $17.54B counter, then absorbed ironSource as AppLovin paid $1.05B for MoPub and captured the real strategic prize. Unity's subsequent runtime-fee rollback (January 2024), 25% workforce cut ($214M cost), and 15% US-advertiser defection cost Unity both its performance edge and developer trust. **Digital Turbine's $1B+ 2021 roll-up (Fyber $600M, AdColony $400M, Appreciate) is the second cautionary tale**: carrier-channel and DSP/SSP/on-device integration complexity collapsed the investment thesis; stock fell ~96% from 2021 peak. **Chartboost → Zynga → Take-Two** shows the path of an ad-tech asset absorbed into a gaming captive, no longer independent.

**Current new-entrant threats cluster around three architectures:**

1. **SDK-less / agentic AI (CloudX).** Launched February 2026 by the original MoPub and MAX founder (Jim Payne). Uses Anthropic's Claude to orchestrate agents that manage line items, ad-format testing, and SDK integration in 15 minutes. Seven bidders at GA. No named MAX publisher migration through April 2026. Historical SDK-less bidding attempts have failed, but Payne's insider knowledge of mediation-stack friction makes this the most credible architectural challenge AppLovin has faced. SEC identifier-bridging probe implicitly validates the "transparency-native" pitch.

2. **ML-native DSPs (Moloco, Liftoff Cortex).** Moloco's rise from #15 to #5 in the AppsFlyer Performance Index is the fastest independent DSP climb on record. Liftoff's April 2026 IPO refile at $5.17B target valuation on $686M revenue = **~7.5x P/S**: if it prices there, it sets the comparable benchmark for Moloco's likely 2026 IPO. Both participate inside MAX as bidders, constraining structural threat but raising demand-side competitive intensity.

3. **AI-chat monetization (OpenAI/ChatGPT).** ChatGPT Ads launched February 9 2026 (US Free tier + Go plan); passed **$100M annualized revenue** within first two months. StackAdapt DSP courting advertisers at $15–60 CPMs, $50K minimums. This is the first genuinely new attention surface since TikTok, and it threatens mobile ad-tech indirectly by pulling time-spent away from social/gaming apps.

Retail media convergence (**Amazon Ads $56B 2024, +18% YoY, ~$69B run rate**) threatens mobile ad-tech asymmetrically: it pulls commerce advertiser budgets from performance-mobile to retail media but complements gaming publishers without Amazon inventory.

## Macro shifts

1. **Privacy-Sandbox reversal (October 2025) removes the Damocles sword**. Google officially retired the entire Privacy Sandbox project after six years; third-party cookies stay in Chrome indefinitely (April 22 2025 decision). Only CHIPS / FedCM / Private State Tokens survive as privacy primitives; no targeting replacements. Implication: the walled-garden identity graph is not being dismantled by the Android ecosystem. The ATT/IDFA asymmetry between iOS (broken) and Android (intact) widens, favoring whichever platform scales identity-graph + AI-creative fastest on Android. Meta and Google are both structurally better-positioned post-Sandbox-death than pre-.

2. **EU DMA enforcement accelerating (2026).** Preliminary findings against Google on data access April 2026; final Google decision expected July 27 2026. Meta implemented January 2026 consent choice; non-compliance risk is 5% daily global revenue fines. Commission pegs collective gatekeeper exposure for Apple/Google/Meta/Amazon/Microsoft at **€100B+**. Fragmentation pressure on global ad stacks: regulatory arbitrage between EU/US becomes material.

3. **Generative AI ad creative automation.** Meta Advantage+ run-rate tripled in 7 months to $60B (October 2025); Google Gemini Marketing Platform integration unveiled at NewFront 2026; AppLovin GenAI creative pilot with 100+ advertisers targets the 57% go-live bottleneck. **The creative-agency layer is compressing**, and platforms with proprietary first-party data (MAX telemetry, Meta's social graph) have the highest retraining velocity.

4. **Mobile gaming saturation: attention, not supply, is the constraint**. Global mobile gaming ~$307B in 2025; IAP 77% of consumer spend; user-acquisition spend $25B in 2025. **Downloads fell 7% to 49B installs in 2024** while impressions rose 20% (AI creative glut). Paid installs grew 10% despite fewer total installs: the bifurcation favors platforms that can extract more revenue per declining install (the Efficiency Paradox that AXON's +72–75% RPI exemplifies).

5. **TikTok divestiture closed January 22, 2026.** US operations transferred to TikTok USDS Joint Venture LLC (Oracle/Silver Lake/MGX as primary managing partners; ByteDance retains 19.9% below legal threshold; algorithm licensed and retrained via Oracle cloud). Mintegral (Chinese-owned) operates with residual geopolitical overhang; Mobvista parent weighs Mintegral sale (Bain Capital reportedly interested).

6. **SEC Cyber and Emerging Technologies Unit precedent.** The October 2025 AppLovin probe into alleged "identifier bridging" (harvesting user IDs from Meta/Snap/TikTok/Reddit/Google to stitch cross-platform profiles violating platform TOS) sets the regulatory template. A structural limit on cross-platform identifier bridging would hit AppLovin, Moloco, and Liftoff symmetrically, a relative win for walled gardens (Meta, Google) that don't need to bridge because they own the identity graph outright.

7. **Interest-rate regime.** 2022–2024 tightening compressed ad-tech multiples broadly; only pure-play leaders (AppLovin, TTD pre-2026) recovered. 2026 softer rate environment favors growth re-rating in names that can demonstrate margin and FCF durability.

8. **CTV / mobile convergence.** ~$30B+ CTV ad market growing ~15% CAGR; Netflix ad-tier ~70M Q4 2025 subs, Amazon Prime Video ads default-on since Jan 2024 (~200M global), Disney+ ad tier ~150M+, Roku-Walmart commerce partnership operational. Convergence point is **deterministic identity**: CTV inventory is logged-in by default, mobile in-app is post-ATT probabilistic; whichever platform bridges them captures the largest signal asymmetry of the decade. AppLovin Wurl + April 2026 CTV-Connect (Stagwell) tests whether mobile-install signal can train CTV bidding, a one-way bridge AppLovin must prove because Meta/Google already own logged-in inventory at both ends. TTD remains incumbent at ~26% DSP share but CTV thesis is bleeding multiple alongside Kokai issues. **Pure-play CTV exposure** sits in mid-cap SSPs: Magnite (CTV >50% of rev), PubMatic (CTV >50% growth), trading at 2–3x P/S vs APP's 18x and TTD's prior 20x+.

## Investor heuristics

**Consensus is priced for AppLovin-as-AI-software-infrastructure at mid-30s forward P/E, but the narrative has cracked.** APP fell from ATH $745 (Sep 2025) to ~$411 (April 2026), a ~45% drawdown. Sell-side is bruised but not broken: 24 Buy / 4 Hold / 0 Sell of 36 covering analysts; median PT $655, range $340 (Hedgeye short) to $860 (Jefferies); Benchmark "2026 Top Idea" at $775; Wells Fargo cut Feb 13 2026 from $735 → $543. **No Sell ratings despite the 45% drawdown is notable**: this is a classic divergence setup where sell-side anchors on the AI-infrastructure multiple while buyside trims. Institutional ownership fell 13% from December 2024; Whale Rock holds but retail is the marginal long.

**Three non-consensus insights:**

1. **"Post-ATT winner" is cyclical, not structural.** The consensus stratifies winners (AppLovin, Moloco) vs losers (Meta, Google) on ATT exposure. But Meta's Advantage+ AI creative automation tripled to $60B run rate in 7 months, and eMarketer projects Meta overtaking Google in 2026 worldwide ad revenue. **The walled-garden recovery is further along than AppLovin's multiple implies, and Privacy-Sandbox death (Oct 2025) entrenches Google/Meta identity-graph value** rather than dismantling it. AppLovin's widest AXON lead was 2023–2024; the gap is compressing in 2026, not expanding.

2. **Mediation ≠ demand-side moat.** Consensus conflates MAX dominance (~60% mediation) with AXON demand-side dominance. The MoPub-absorbed information asymmetry is a durable structural moat; AXON's algorithmic lead is not. Unity Vector's $1B run-rate trajectory, Moloco's #5 AppsFlyer rise, CloudX's SDK-less architecture, and Meta's Chained Ads all attack the demand-side where AXON's lead is narrowing. **If the SEC forces AppLovin off identifier bridging, the MAX moat holds but AXON's delta compresses**, and the stock de-rates toward the Unity multiple (which is structural, not temporary).

3. **Liftoff's IPO prints the sector's marginal comp.** Liftoff filed April 17 2026 for up to $5.17B valuation on $686M revenue (**~7.5x P/S**). If it prices there, it establishes the benchmark for Moloco's 2026 IPO and creates a gravitational anchor for AppLovin's multiple (currently ~18x P/S on $7.5B 2026E revenue). Sell-side treats Liftoff/Moloco IPOs as noise; they are the marginal-buyer repricing events for the entire sector. TTD's 85% drawdown is the precedent: ad-tech's software-infrastructure premium compresses fast when growth decelerates and AI-disruption narratives land.

**Re-rating metrics to watch (in order of signal strength):**
- E-commerce net revenue run-rate + QoQ retention (Q1 $34M → $90M ramp; 2026 consensus $1.5B, BofA bull case $2.1B)
- MAX take-rate stability under SEC probe resolution
- Advertiser count growth (proxy for TAM expansion)
- Liftoff/Moloco IPO multiples (sector-wide comp floor)

**Sector valuation comparables (April 2026)**:

| Name | Mkt cap | 2026E rev | P/S | EBITDA % | Rev growth | Comment |
|---|---|---|---|---|---|---|
| AppLovin (APP) | ~$135B | ~$7.5B | ~18x | ~82% | +30% (Software Plat) | ML-engine + first-party-data leader; 45% off ATH |
| Meta (META) | ~$1.5T | ~$210B | ~7x | ~60% | +24% (eMarketer 2026) | Advantage+ run-rate $60B Oct 2025 |
| Google (GOOGL) | ~$2.0T | ~$390B | ~5x | ~35% | +22% (eMarketer 2026) | Privacy-Sandbox death entrenches identity graph |
| The Trade Desk (TTD) | ~$10B | ~$3.0B | ~3x | ~35% | +5–10% | -85% from Jan 2025 high; Kokai audit overhang |
| Unity (U) | ~$8B | ~$2.0B | ~4x | ~25% | +15% | Vector $1B run-rate target FY26; mediation lost |
| Liftoff (filing) | ~$5.2B target | ~$0.8B (FY25 $686M) | ~7.5x | n/a | n/a | April 17 2026 IPO refile sets sector comp |
| Moloco (private) | ~$2B (last) | n/a | n/a | n/a | n/a | IPO talks Jan 2026; AppsFlyer #5 |
| Magnite (MGNI) | ~$2B | ~$0.7B | ~3x | ~30% | +12% | CTV >50% rev; pure-play CTV at fraction of APP |
| PubMatic (PUBM) | ~$0.8B | ~$0.35B | ~2x | ~25% | +10% | CTV >50% growth |
| Digital Turbine (APPS) | ~$0.4B | ~$0.5B | <1x | ~5% | -20% | -96% from 2021 peak; cautionary tale |

**The spread between top quartile (APP 18x) and bottom quartile (APPS <1x) is the widest in ad-tech history**, and the polarization itself is the story. ML-engine + first-party-data winners get software multiples; orphan intermediaries (DSP-only, SSP-only, network-roll-ups) get distressed multiples. Liftoff IPO at ~7.5x P/S is the sector's marginal-buyer tell: if it prices there with $686M of revenue and meaningful EBITDA, AppLovin's 18x at $7.5B revenue must justify a ~2.5x premium to the comp on engine quality alone, which is the bull case in numerical form.

**Positioning data**: APP short interest rose to ~7% of float by April 2026 (from 3% in Sept 2025). Hedgeye flagged $340 PT (Feb 2026), Muddy Waters Q4 2025 short report cited identifier bridging. Options skew is heavily put-side through July 2026 expiry (post-DMA decision), unwinding into Q4 2026. Whale Rock 13F still held through Q4 2025; institutional ownership down 13% from Dec 2024 peak. Retail is the marginal long.

**Historical parallel is 2022-era cloud software.** Snowflake, Datadog, MongoDB sustained 80%+ premiums during ZIRP, then compressed 50–60% as growth decelerated AND AI-disruption narratives emerged simultaneously. AppLovin is in the early innings of that compression, not the end. TTD's -85% from high is the sector's worst-case demonstration; APP's -45% is mid-compression. The asymmetric upside requires both SEC resolution AND e-commerce execution; the asymmetric downside only requires one of CloudX adoption, Meta recovery, or SEC structural finding.

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this sector. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the sector evidence above, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied**: <!-- [[Generalist - Overview]] (always) · the matching Industry note (e.g. [[Industry - Semiconductors]]) · any relevant Lens note (e.g. [[Lens - Automation & AI Readiness]], [[Lens - Value Layer Monopoly]]) -->
- **Triggers that fired**: <!-- For each pertinent trigger/test/lens: name it, the model it came from, and the one-line read it produced for this sector — held as a hypothesis to test -->
- **Disconfirming check**: <!-- Where multiple models agree, treat it as a trigger to disconfirm: the bear case, the single falsifying datapoint, and the base-rate / outside view sector consensus (or a thesis here) must beat -->

## Related Research
- [[Research/2026-02-26 - APP - AppLovin AI Ad Platform Deep Dive]]: Grok deep-dive on AppLovin business model, AXON 2.0 architecture, competitive dynamics, investor sentiment
- [[Research/2026-03-09 - APP - Gemini Business Analysis Canvas]]: Gemini Canvas: AXON dominance, Tripledot divestiture, CloudX challenge, financial performance deep-dive
- [[Research/2026-03-19 - AppLovin AXON Engine Differentiation]]: Claude research on AXON differentiation, "Golden 9" competitive field, e-commerce incrementality evidence, SEC probe context

## Log
### 2026-04-22
- Initial sector note created via subsector split from [[_Archive/Sectors/Consumer & Digital]] — pending prompt-fill of sector analysis sections.
- Reordered sections: Active Theses moved to first position per Sector Template / CLAUDE.md §Sector Notes (MOC navigation goes first).
- Filled all 8 analytical sections via web research (industry history 2007–2026; competitive dynamics 2026; product-level stack; M&A + new entrants; macro shifts incl. Privacy-Sandbox death, DMA, TikTok divestiture, ChatGPT Ads; investor heuristics with three non-consensus insights). Status flipped draft → active.

### 2026-04-27
- Manual edit: filled template-mandated subsections that the 2026-04-22 build had skipped — Value chain & rent capture (vertical-integration thesis, 2018→2026 ad-tech tax compression, agency disintermediation), Pricing power & take-rate structure (table + downward-convergence trajectory + forward read), Regional dynamics (US / China-origin / Israel cluster / EU / APAC ex-China). Conviction unchanged — these are structural framings of existing positioning, not new data.
- Manual edit: expanded Macro shift #8 (CTV/mobile convergence) with Netflix/Prime/Disney+/Roku sub data and the deterministic-vs-probabilistic-identity bridge framing — clarifies why AppLovin's Wurl→AXON CTV-Connect is one-way work (Meta/Google own both ends).
- Manual edit: added Sector valuation comparables table (10 names) + APP positioning data (short interest, options skew, institutional ownership) to Investor heuristics — gives the Liftoff IPO comp the numerical anchor the prior text only narrated.
- Manual edit: expanded Key industry questions from one mega-question to eight discrete driving questions — ATT lead structural-vs-cyclical, rent-layer sustainability, SEC probe scope, exit multiple post-Liftoff, CTV cross-training, e-commerce generalization, GenAI creative compression, China-origin geopolitical floor.
- Addressed user callouts: 3 fresh `[!question]` callouts on Meta Audience Network sizing/signal advantage, mediation definition, and ML-mechanism-vs-market-clearing. Body integrations: (1) expanded Meta Audience Network paragraph in §Competitive dynamics with rev/OP contribution (~2% of Meta ad rev, <2% of OP), Family-of-Apps signal moat (3.4B DAP, ATT-immune within own apps), and three-way Google/Meta/AppLovin orthogonal-data-asset framing; (2) prepended mediation-definition paragraph to §Value chain & rent capture (auction-runner SDK on publisher side, waterfall→bidding evolution, SSP analogy, three structural advantages); (3) added new subsection §Why mobile-ad bidding is not market clearing covering the predicted-LTV bid equation, the four-stage closed-loop table (MAX→AXON→SDK→Adjust→retrain), cold-start barrier, and why pure-play DSPs/mediators/walled-gardens each miss a leg. Conviction unchanged — these are pedagogical/structural framings of existing positioning.

### 2026-08-20
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged
