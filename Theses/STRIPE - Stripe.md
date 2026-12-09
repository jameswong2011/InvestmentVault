---
publish: true
date: 2026-09-12
tags: [thesis, payments, fintech, STRIPE, agentic-commerce, stablecoins]
status: active
conviction: medium
sector: E-commerce Infrastructure
ticker: STRIPE
source: Stripe 2025 annual letter (Feb 2026), Sessions 2026, Bridge OCC charter, Tempo mainnet, OpenRouter acquisition; treated as listed at the Feb 2026 $159B tender
---
> [!question] 2026-09-12 → Addressed 2026-09-12
> **Prompt:** *What is the upside from Bridge/Tempo settlement if 100% of traditional rails are replaced by new crypto rails. What is the terminal take rate for Stripe under this scenario.*
>
> **Response:** Stripe does not inherit the ~200 bp interchange pool (already excluded from net revenue); 1.5% stablecoin acceptance is a land-grab price, not the terminal rate. Terminal take is corridor-specific: 15–25 bp domestic commerce, 30–80 bp cross-border, 50–150 bp only on sub-dollar agent tickets; blended 20–40 bp on today's TPV mix, with upside from Jevons volume and FCF conversion, not from recutting the $187B card-fee pool. Full scenario table in §Business Model & Product Description → Terminal take if crypto rails replace cards.


# STRIPE — Stripe

## Summary

Stripe is private: the February $159bn tender is a transaction reference, not a continuously observable public market capitalisation. Against the note’s ~$6.8bn estimate of 2025 net revenue this implies about 23×, requiring substantial non-processing growth; the company’s annual letter put businesses’ volume at $1.9tn, but TPV and the amount retained after network and partner costs are different denominators. [Stripe annual update and tender announcement](https://stripe.com/newsroom/news/stripe-2025-update)

## Key Non-consensus Insights

- **The 36 bp net take is an acquirer residual, not the business; duration sits in the mix shift the company does not report as segments.**
  - **Consensus:** Stripe is a high-quality payments processor growing TPV ~30% at a ~35–40 bp net take, to be compared with Adyen (17 bp, ~20% growth, 53% EBITDA) and paid a growth premium on the same P&L shape.
  - **Variant:** Net take on card TPV is the renter's leftover after V/MA interchange. The compounding P&L is Billing + Tax + Metronome (software, high incremental margin, $1B ARR path in 2026), Treasury float and Issuing interchange, Capital yield, and Bridge's 1.5% stablecoin acceptance fee that recuts the acquirer spread onto a rail that does not pay the card networks. As such we are underwriting a business-model transition from 'take-rate on cards' to 'operating system take on money movement', and the first public segment disclosure would re-rate the name the way Shopify Payments penetration re-rated SHOP without a headline price increase.
  - **First confirming observable [2027-02]:** 2026 annual letter (typically late February) disclosing Revenue suite ≥$1B ARR plus any Treasury/Issuing/Bridge volume or revenue line that is not bundled into 'payments'.
  - **Falsifier:** 2026 letter still reports only TPV + 'robustly profitable' with Revenue suite missing the $1B target and no money-management disclosure; take rate grinding toward Adyen's 17 bp as the SMB mix matures. Ties to → LOW.

- **Tempo plus Bridge is an internal settlement database sitting below SWIFT and cards, not a crypto side-bet.**
  - **Consensus:** Stripe bought a stablecoin startup (Bridge, $1.1B) and incubated an L1 with Paradigm (Tempo, $5B Series A) as optional crypto exposure, to be valued like every other fintech's USDC checkbox.
  - **Variant:** The architecture is rails-agnostic orchestration. Merchants integrate once; Stripe routes across cards, ACH, wire, stablecoin/Tempo and a future CBDC, keeping the merchant-facing UX. Bridge's February 2026 conditional OCC national trust charter (custody, issuance, reserves; not a deposit-taking bank) plus Open Issuance (any business launches a branded stablecoin, Stripe keeps distribution) plus Tempo mainnet (18 March 2026, sub-second finality, gas in stablecoins, Visa/Zodia/MoneyGram as validators) is the attempt to stop being a layer-renter on V/MA. Stripe already charges 1.5% to *accept* stablecoins. Bridge volume quadrupled in 2025 against a stablecoin payments market that doubled to ~$400B. Wirex went live for Tempo card settlement on 10 September 2026 after the chain processed >$1B of transfers in 30 days. The 2026–27 Shopify stablecoin-rail decision (Coinbase-exclusive vs Stripe/Bridge parallel vs Tempo) is the highest-leverage single competitive battle in [[Sectors/Blockchain & Stablecoins]].
  - **First confirming observable [2026-12]:** Tempo TPV mix showing Visa/MoneyGram/DoorDash-class volume rather than Stripe-captive recirculation, and/or Shopify disclosing USDC or Bridge as a real percentage of GPV (sector test: >1% by 2027).
  - **Falsifier:** Bridge charter remains conditional into 2027, Tempo TPV stays Stripe-captive, Shopify keeps Coinbase as the exclusive stablecoin orchestrator. Ties to → LOW.

- **Agentic capture is credential, fraud and metering, not winning ACP versus UCP.**
  - **Consensus:** Stripe's AI story is ChatGPT Instant Checkout / Agentic Commerce Protocol, a winner-take-all checkout standard with OpenAI that disintermediates storefronts and mints a new take-rate pool.
  - **Variant:** Instant Checkout launched 29 September 2025 and was demoted on 24 March 2026 because conversion was worse than native storefronts (Walmart ~3× worse, sales-tax holes). ACP survived as a discovery/feed pipe; Stripe simultaneously endorsed Google/Shopify's UCP and wired Gemini/AI Mode. Dual-protocol merchants already take 40% more agentic traffic per [[Theses/SHOP - Shopify]]. The primitives that actually meter agent economics are Shared Payment Tokens (work even if the merchant is *not* on Stripe), Radar's bot-versus-agent models, Issuing-for-agents (single-use virtual cards with MCC locks), Agentic Treasury MCP tools, Metronome usage rating, and OpenRouter's token gateway (10T+ tokens/day, ~$7.5–8B, August 2026). Protocol stewardship is open (ACP, x402, MPP, AP2/FIDO); Stripe is trying to be the Cisco on top of protocols it does not own. x402 lifetime settlement is still tens of millions of dollars against a $159B mark.
  - **First confirming observable [2027-03]:** Instant Checkout 2.0 or UCP-at-scale conversion within 10% of native storefronts, *or* disclosed agent-initiated TPV / SPT volume, *or* OpenRouter contribution to Metronome/Billing.
  - **Falsifier:** Agent checkout remains a discovery channel with no processing volume; x402/MPP stay sub-scale; OpenRouter is held as a disconnected $8B logo. Ties to → LOW.

- **Shopify mutual deterrence is load-bearing, and the PayPal bid was the moment Stripe almost broke it.**
  - **Consensus:** Stripe will inevitably build a storefront (Lemon Squeezy, Managed Payments, ACP) and eat Shopify, or Shopify's payments dependency is a chokepoint Stripe can squeeze.
  - **Variant:** Shopify Payments runs on Stripe; if Stripe builds a real storefront, Shopify migrates to Adyen and Stripe loses its largest volume relationship while competing for merchants from scratch. Lemon Squeezy is 18 months in with 10–18% effective fees and a muddy roadmap. Revealed preference runs the other way: UCP endorsement, Bridge stablecoin-agnostic, Tempo rails-agnostic. The July 2026 ~$53B PayPal approach (board rejected, wanted ~$70; consortium later dropped) was a consumer-wallet envelopment that would have made Stripe a branded checkout competitor and given every large merchant a reason to dual-source processing. That the bid died is the equilibrium holding; that it was attempted is the conglomeration flag.
  - **First confirming observable [2026-12]:** No storefront M&A of scale through year-end 2026, continued UCP support, Managed Payments remaining merchant-of-record for *digital goods* rather than a Shopify Plus substitute.
  - **Falsifier:** Stripe acquires or launches a general-purpose storefront, or Shopify names Adyen (or in-house) as primary processor. Ties to → CLOSE.

- **OpenRouter is the 'tokens are the central currency' envelopment of the metering layer Stripe already owns for dollars.**
  - **Consensus:** An $8B AI-gateway purchase three months after a $1.3B round is narrative M&A, 70× revenue optics, a Collison singularity letter, and a distraction from payments.
  - **Variant:** Payments is metering of dollars; OpenRouter is metering of tokens (400+ models, 10M developers, 10× annual inference growth); Metronome (OpenAI, Anthropic, Nvidia, Confluent) is the rating engine that already bills the AI labs. Buying the neutral routing layer while it is still a 90-person company is platform envelopment of the adjacent chokepoint, and Radar-for-token-abuse is the industrial logic. The capital-allocation risk is real (out of $3.2B FCF, against Databricks, with a public neutrality promise Stripe-the-parent must honour versus OpenAI/Anthropic/Google). The product logic is the same abstraction the company has run since 2010.
  - **First confirming observable [2027-02]:** OpenRouter closed, still model-neutral, wired into Metronome/Billing/Radar, with token volume still compounding rather than being internally redirected to a Stripe-preferred model.
  - **Falsifier:** Deal fails, neutrality is visibly broken, or the asset is written down / isolated. Ties to → LOW.

## Outstanding Questions

- **What is the actual mix of the $6.8B, and how much of the $3.2B FCF is payments versus software versus treasury versus Bridge?** Stripe does not report segments. The Revenue suite $1B ARR path is the only software number they have volunteered. Until a listing forces 10-K segments, we are modelling a mix-shift with one disclosed rung. A first 10-K that shows software + money-management still in the low-teens of net revenue would cap the duration story at 'Adyen with a billing add-on'; a 25%+ mix would justify a structural premium to Adyen's ~10× sales.

- **Does Tempo TPV ever leave Stripe's own merchant recirculation?** Validators include Visa, Zodia and MoneyGram, design partners include DoorDash, Shopify, OpenAI, Revolut, Nubank, Mastercard and Deutsche Bank, and Wirex has gone live for enterprise stablecoin-card settlement. If 2027 TPV is still >80% Stripe-captive, Tempo is a private settlement venue dressed as a public chain and the V/MA-bypass option is not real. Disclosure of third-party share, or Visa's own stablecoin-settlement pilot putting meaningful volume on Tempo rather than Arc/Base/Canton, answers this.

- **Can Bridge's conditional OCC trust charter convert, and does Open Issuance turn Stripe into Circle's distributor or Circle's replacement?** The charter is fiduciary (custody, issuance, reserves), not a deposit bank; ICBA opposed it. Open Issuance lets customers issue branded coins and keep reserve yield, which is structurally hostile to [[Theses/CRCL - Circle Internet Group]] if Stripe routes those coins across $1.9T of merchant relationships. The offset is x402's ~99% USDC settlement share, which currently does not flow through Bridge. Which token Tempo uses for gas and default settlement (USDC versus a Bridge-issued unit) is the tell.

- **Where does Instant Checkout 2.0 conversion land versus native storefronts?** The March 2026 retreat is the first hard data point that agent-hosted checkout loses to merchant checkout. A second-generation ACP or UCP flow within 10% of native conversion would reopen the 'agents eat storefronts' path and raise Stripe's processing claim on agent GMV; persistent 2–3× worse conversion keeps Stripe as the pipe under whoever owns the storefront ([[Theses/SHOP - Shopify]] dual-stack).

- **What does the PayPal bid say about capital allocation once this is a public company?** A ~$53B unsolicited approach, rejected, then dropped, is either disciplined (walked when the board wanted $70) or a founder-led consumer-wallet temptation that would have dual-purposed the merchant franchise against itself. Public-market governance (Diane Greene, Michael Moritz, Mark Carney, Christa Davies on the board today) will be tested the first time a similar cheque is available with a stock currency.

- **How much Shopify volume is actually at risk if deterrence fails?** Shopify GMV is $378B; Payments at 68% GPV is the single largest implied Stripe relationship we can see. Plus merchants already negotiate direct Stripe/Adyen/Worldpay rates. A SHOP processor diversification programme would show up in SHOP's Payments penetration stalling and in Stripe TPV growth decoupling from SHOP GMV. We do not have the contractual split.

- **Is OpenRouter's neutrality compatible with owning the payment relationship of the model labs?** OpenAI and Anthropic are Stripe billing customers. OpenRouter's promise is that routing stays user-best, not parent-best. The first quarter where OpenRouter's mix visibly tilts toward labs that process on Stripe, or away from a lab that dual-sources payments, is the credibility test.

- **What is the realistic displacement curve of the $187B US card-fee pool?** Even 5% to stablecoin rails is $9.4B of annual fee transfer, but that pool is mostly issuer interchange Stripe never kept (net is already post-interchange). The 100% replacement thought experiment (§Business Model → Terminal take if crypto rails replace cards) says terminal commerce take is 15–25 bp, not 1.5%; 1.5% is a land-grab price that holds only on sub-dollar agent tickets. Shopify-Stripe-Coinbase USDC is live in 34 countries with 0.5% merchant rebates and is still sub-1% of SHOP GPV. The curve is either a 2028–30 story or a feature checkbox.

## Business Model & Product Description

Stripe sells programmable financial services to internet businesses. The original product was seven lines of code that put a card form on a website; the current product is an operating system that incorporates the company (Atlas/Clerky), accepts money (Payments, Link, Terminal, Connect), bills for it (Billing, Invoicing, Metronome), taxes it (Tax), stores and moves it (Treasury, Global Payouts, Bridge, Tempo), spends it (Issuing, Stripe card), lends against it (Capital), and now meters the tokens that AI companies consume (OpenRouter). Analogise to AWS circa 2012: a developer default that compounds into the infrastructure layer because every adjacent capability is one API call away from a merchant who has already completed KYC. The difference versus AWS is that Stripe still pays rent to the layer below (card networks, partner banks) on the majority of TPV, which is why Tempo/Bridge exist.

**Revenue architecture (reconstructed; company does not report segments):**

| Layer | What the merchant buys | Economics | Scale markers |
|---|---|---|---|
| Payments / acquiring | Card, APM, Link, Terminal checkout | ~36 bp net on $1.9T TPV after interchange; sticker 2.9%+$0.30 on SMB | Core of the $6.8B; 578M BFCM 2025 transactions, >$40B TPV, >$10B Cyber Monday |
| Connect platforms | Marketplace / SaaS split payments, KYC, payouts | Take on platform GMV plus application fees | 16,000 platforms, 11M connected businesses (Shopify, DoorDash, Substack) |
| Revenue suite | Billing, Invoicing, Tax, Metronome usage rating | Software / subscription-like, high incremental margin | On track $1B ARR in 2026; 300k+ Billing companies, ~200M active subscriptions |
| Money management | Treasury accounts, Issuing cards, Capital advances, Global Payouts | Float, interchange, credit yield, payout fees | Treasury public preview US/UK; Capital via Celtic/Lead Bank; Issuing-for-agents in preview |
| Stablecoin stack | Bridge orchestration, Open Issuance, Tempo settlement, Privy wallets | 1.5% stablecoin acceptance + 0.5% FX; orchestration fees | Bridge volume 4× in 2025; Privy 110M+ wallets; Tempo >$1B/30d as of Sep 2026 |
| Agent stack | ACP/UCP suite, SPTs, MCP, MPP/x402, OpenRouter | Processing + metering; mostly preview / option | OpenRouter 10T+ tokens/day; x402 still tens of millions of dollars |

Net take of ~36 bp versus Adyen's ~17 bp is mix, not magic: Stripe's SMB and SaaS base pays flat-rate 2.9%+$0.30 (40–60 bp of markup above interchange-plus at small ticket), while Adyen's mega-merchants have bargained the acquirer fee to the floor. Enterprise net takes converge at 16–20 bp for both. The Stripe premium on blended take is therefore a cohort asset that fades as the 2025 vintage (which grew 50% faster than 2024, with twice as many companies hitting $10M ARR inside three months) scales into negotiated rates, unless software and money-management attach replaces the lost bps. That is the [G-12] cohort question in one line.

**Payments and fraud.** Radar is the under-discussed moat. Every authorisation on the network trains a fraud model that now sells as Signals off-Stripe, with custom models trained on the merchant's own metadata plus the network. Sessions 2026 added free-trial abuse, bot-versus-agent discrimination, pay-as-you-go abuse, multi-account abuse, and Issuing-authorisation scores for non-Stripe issuers. For agent commerce this is the product that has to work: an agent that cannot be distinguished from a card-testing botnet will be declined, and the PSP that can tell them apart takes the volume. Link (consumer credential network, now with an agent wallet, Pix, and stablecoins) is the Shop Pay analogue, weaker as a consumer brand than PayPal's 400M+ accounts, stronger as a merchant-side conversion tool inside Stripe Checkout.

**Connect** is the two-sided network. Platforms embed Stripe, onboard sellers, split funds, and now (preview) offer Treasury, Capital, Issuing and agent-ready storefronts to connected accounts from one integration. Networked onboarding and Accounts v2 (unified identity across products) raise switching costs at the platform layer, which is where Shopify-scale volume actually lives. Managed Payments (merchant-of-record, tax in 80+ countries) is the Lemon Squeezy-derived up-stack: real for digital goods, not yet a substitute for a Shopify Plus storefront.

**Revenue suite / Metronome.** AI companies bill by the token, the seat, the commit, and the burst, often in the same contract. Native Stripe Billing did not do this well, which is why Metronome (customers: OpenAI, Anthropic, Nvidia, Confluent) was bought rather than built. Combined with Tempo, Metronome is supposed to stream payment at the instant cost is incurred. Tax, Invoicing and the $1B ARR target are the unglamorous high-margin ballast that makes the mix-shift claim falsifiable.

**Treasury, Issuing, Capital, Atlas.** These are banking products that are not a bank. Treasury issues a `FinancialAccount` with an ABA number, ACH/wire, 15-currency storage (US/UK by year-end), USDC balances, free Stripe-to-Stripe instant transfers, and a Mastercard spend card with 2% cashback; funds sit at Celtic, Fifth Third and Lead Bank, Members FDIC. Issuing mints programmable cards; Issuing-for-agents mints single-use virtual cards with spend caps, MCC locks, webhook decline and auto-invalidation. Capital is receivables-based advances and, previewed, revolving lines (offer path $250k → $1M) underwritten off Stripe processing history, soon off imported non-Stripe data. Atlas incorporates Delaware C-corps (25% of new Delaware corporations) and, with Clerky (announced 26 August 2026, 23% of Silicon Valley seed financings, $140B of VC paperwork), closes the loop from formation to SAFE collection (ACH/wire/stablecoin into Treasury) to first charge (20% of 2025 Atlas startups billed a customer within 30 days, versus 8% in 2020). The customer sees a bank. The balance sheet is the partners'.

**Bridge, Tempo, Privy.** Bridge ($1.1B, announced October 2024) is stablecoin orchestration and Open Issuance, conditional OCC trust charter February 2026, on/off-ramp in USD/BRL/EUR/MXN/COP/GBP, Payoneer embedding for ~2M cross-border SMBs. Tempo (Stripe + Paradigm, $500M Series A at $5B, mainnet 18 March 2026) is an EVM L1 with ~0.6s finality, stablecoin gas, no native token, dedicated payment lanes and opt-in privacy (Tempo Zones). Global Payouts on Tempo: sub-second, $0.001, 100+ countries. Privy (acquired mid-2025) is 110M+ programmable wallets, custodial or self-custodial per wallet, agent CLI, DeFi earn on idle, and the wallet fabric under AWS Bedrock AgentCore Payments. One-third of new Privy developers are building agents.

**Terminal take if crypto rails replace cards (100% scenario).**

The load-bearing accounting fact is that Stripe's ~36 bp is *already net of interchange*. Gross is ~$19B because Stripe collects the issuer's ~150–200 bp and the scheme's ~10–15 bp and remits them; net of ~$6.8B is what Stripe keeps after that pass-through. If cards vanish, the ~$187B US card-fee pool (and its global analogue) is not a surplus Stripe inherits. It is mostly issuer interchange, and it dies with the card. Stripe-the-acquirer's COGS (scheme fees, partner-bank rent) also dies, which is the Tempo point: Global Payouts at $0.001 is 0.2 bp on a $50 average ticket versus the scheme-plus-bank residual sitting inside today's net. The 100% crypto P&L is therefore a *repricing of the 36 bp residual*, not a recut of the 200 bp that never belonged to Stripe.

The 1.5% Stripe already charges to *accept* stablecoins (plus 0.5% FX) is a land-grab price on a rail whose marginal cost is gas. Shopify is already rebating 50 bp of USDC checkout in 34 countries. Circle CPN is quoting bank partners at an inferred 1–5 bp settlement fee. Visa is embedding stablecoin settlement behind tap-to-pay so the merchant still sees a card. ACH/RTP/FedNow, the last time a cheaper rail replaced a dearer one, did not let processors keep cheque-era fees; take collapsed to pennies. Thus 150 bp is not a terminal competitive rate on commerce-sized tickets. It can persist only where cards never worked: sub-dollar agent micropayments (x402 average ~26–31c, 76% of tickets below the $0.30 card floor) and messy cross-border last-mile, where Bridge's on/off-ramp and compliance graph still have a cost-to-serve.

Split the $6.8B: Revenue suite on a $1B ARR path implies payments-plus-connect net of ~$5.8B, or ~30 bp on $1.9T, with the rest software. Software (Billing, Tax, Metronome) does not care which rail settles. Issuing interchange, by contrast, *does* die in a 100% crypto world unless a card remains as UX over a stablecoin wallet, which is a contradiction of the premise; Wirex-on-Tempo is that hybrid, and it only works while some merchants still take cards.

| Case | Payments take | Payments net on $1.9T | Software / treasury floor | Total net | vs $6.8B | What has to be true |
|---|---|---|---|---|---|---|
| Monopoly hold of 1.5% | 150 bp | $28.5B | ~$1.5B | ~$30B | ~4.4× | Connect lock-in + Radar let Stripe charge 4× today's net for a cheaper rail; merchants and Shopify do not dual-source |
| Cross-border-rich mix | ~40 bp blended | $7.6B | ~$1.5B | ~$9.1B | +34% | Domestic 15–25 bp, FX corridors 50–80 bp, mix like today's international slice |
| Competitive oligopoly (base) | 15–25 bp | $2.9–4.8B | ~$1.5B | $4.4–6.3B | −7 to −35% | SMB 2.9% sticker opacity dies; Adyen/CPN/Visa settlement compete the domestic rate to cost-plus-fraud |
| Commodity rail | 5–10 bp | $1.0–1.9B | ~$1.5B | $2.5–3.4B | −50 to −63% | On-chain transparency, $0.001 gas, Shopify rebate; Stripe keeps KYC/Radar only |
| Jevons (3× TPV at 20 bp) | 20 bp on $5.7T | $11.4B | ~$2B | ~$13.4B | ~2.0× | Cheaper rails mint micropayments, always-on cross-border, and agent tickets that cards could not price |

Corridor terminal rates, not a single number:

| Corridor | Terminal take | Why it holds or dies |
|---|---|---|
| Domestic same-currency commerce | **15–25 bp** | Radar + KYC + orchestration; ACH analogue; SMB markup gone |
| Cross-border / FX / last-mile off-ramp | **30–80 bp** | Bridge's actual product; compliance + conversion; CPN competes the floor |
| Agent / machine micropayments | **50–150 bp** | Only corridor where 1.5% can be equilibrium: cards have a $0.30 floor, Tempo does not |
| Software (Billing, Tax, Metronome) | n/a (ARR) | Rail-independent; the $1B floor |
| Open Issuance / Tempo gas | issuer yield to the coin owner; ~$0.001 gas | Stripe keeps distribution, not NIM, unless it issues the default Tempo token |

The honest 100% terminal is therefore **15–25 bp on the commerce stock of TPV, 30–80 bp on the cross-border slice, 50–150 bp only on the agent tail**, blending to **~20–40 bp** if today's TPV mix (mostly commerce, some FX) merely changes rail. That is flat to down versus 36 bp, with the P&L save coming from **FCF conversion**: Tempo COGS of ~0.2 bp versus scheme-and-bank residual, so a 20 bp take can produce more cash than a 36 bp take that still rents V/MA. The *upside* case is not the 4.4× monopoly table. It is Jevons: if cost of a payment falls by an order of magnitude, ticket sizes that were uneconomic (API calls, crawls, streaming Metronome, agent-to-agent) become TPV, and 20 bp on a 3× volume base is ~2× revenue with software still compounding. 100% replacement itself is a thought experiment, not a 2028 forecast; cards still have credit, rewards, and dispute, and even a bull 5-year displacement of 5% of the $187B US fee pool is $9.4B of *issuer* economics transferring, of which Stripe captures only the orchestration residual.

**Agentic products, stacked.** (1) Human-delegated commerce: ACP with OpenAI and Meta, UCP with Google, Agentic Commerce Suite in the Dashboard, Shared Payment Tokens. (2) Machine micropayments: x402 (Linux Foundation; Stripe a premier member) wrapping on-chain USDC as a PaymentIntent at 1.5%, and MPP (Stripe + Tempo) carrying stablecoins *and* cards/Klarna/Affirm in one HTTP flow. (3) Agents as economic actors: Link agent wallet (GA at Sessions, 29 April 2026), Issuing for agents, Agentic Treasury MCP, agent identities and approval gates, OpenRouter. Sessions shipped 288 products and features to 9,000 attendees and published a public roadmap through Q1 2027; the cadence is the culture.

**Unit economics versus Adyen, treated as the listed peer.**

| | Stripe (2025) | Adyen (2025) |
|---|---|---|
| TPV | $1.9T (+34%) | €1.39T (~$1.5T) |
| Net revenue | ~$6.8B (+33%) | €2.36B (+18% / +21% cc) |
| Net take | ~36 bp | ~17 bp |
| FCF / EBITDA | $3.2B FCF (+52%); Sacra EBITDA ~$1.2B does not reconcile with FCF, treat as unreliable | €1.25B EBITDA, 53% margin |
| Mark | $159B tender / ~$175–196B secondary | ~€29B (~10× sales, ~25× P/E) |
| Headcount | ~8,200 tracked (target ~10,000) | ~4,800 |
| Net revenue / employee | ~$830k | ~€495k |

Stripe is 1.3× Adyen's TPV, 2.9× the net revenue, 5.5× the equity value. The extra revenue is SMB take-rate plus software; the extra multiple is growth plus the optionality the public market already pays Adyen *less* for (Adyen's own Intelligent Money Movement, Adyen Agentic, Talon.One and Orb acquisitions in 2026 are the copy). If Stripe listed at $159B it would trade at ~23× trailing net sales against Adyen at ~10× and PayPal at ~1.4–2.5×, which is a quality-compounder price with the mix-shift and Tempo as the only unfinished work.

## Industry Context

Internet acquiring is a three-speed market. At the top, Adyen, Worldpay/FIS, JPM Payments and Checkout.com fight for global enterprise on interchange-plus and single-platform reliability; take rates compress as a matter of merchant bargaining power (Adyen's blended take has fallen from ~22 bp in 2018 to ~16–17 bp). In the middle and SMB, Stripe, PayPal/Braintree, Block/Square and a long tail of regional PSPs sell simplicity, and Stripe's developer default plus Connect platforms have taken the internet-native cohort. At the storefront, Shopify, Amazon, TikTok Shop and the remaining SaaS commerce vendors own demand or the merchant relationship and rent processing. Value-chain leverage today sits with (a) card networks on consumer identity, dispute and brand, (b) the merchant-of-record / storefront on customer relationship, and (c) the PSP that owns developer mindshare and fraud data on the internet-native flow. Stripe is (c) attempting to envelop (a) via Tempo/Bridge without becoming (b).

**Stablecoin regulation is the 2025–26 regime change.** GENIUS Act permitted-issuer pathways plus OCC national trust charters (Circle, Paxos, Ripple, BitGo, Fidelity, Bridge) turn issuance into a licensed oligopoly and force yield off the payment coin, which is why orchestration, wallets, and L1s (Arc, Tempo, Base, Canton) are where terminal value is migrating. Visa's response is embed-not-compete: 130+ stablecoin-linked card programmes, a settlement pilot that now includes Tempo, Arc, Base, Polygon and Canton, $7B annualised blockchain-settlement run-rate. Visa-as-Tempo-validator means the landlord is on the co-op board. Circle's CPN (Santander, Deutsche Bank, SocGen, StanChart) is the bank-direct counter to Stripe's merchant-direct Bridge. Coinbase+Base is the consumer/on-chain counter. JPM Kinexys/Canton is the wholesale walled garden. No single winner across surfaces; Stripe's edge is SMB and SaaS merchant distribution that none of the others have.

**Agentic commerce is a protocol war that is already settling into coexistence.** UCP (Google + Shopify + Walmart + Target), ACP (Stripe + OpenAI + Meta), AP2 (Google, donated to FIDO), MCP (Anthropic), x402 (Linux Foundation, 40 members including both card networks, both large PSPs, both hyperscalers). [[Sectors/E-commerce Infrastructure]] Q2 is coexistence versus winner-take-all; dual-protocol merchants taking 40% more traffic is early evidence for coexistence. Instant Checkout's conversion failure is early evidence that storefronts strengthen rather than die. Gartner-class forecasts (one in five digital-commerce transactions through AI platforms by 2030) are the TAM slide; the dollar pool on x402 is the measured present.

**Competitive map, Stripe-centric:**

| Competitor | Where they win | Where Stripe is exposed |
|---|---|---|
| **Adyen** | Enterprise, in-person (22% of volume), interchange-plus at scale, 53% EBITDA, now copying money-movement and agentic | Large-merchant wins and US share; any listing would invite the 'why 23× versus 10×' question immediately |
| **PayPal / Braintree** | 400M+ consumer accounts, branded checkout conversion, Venmo | Stripe's failed $53B bid is the admission that Link is not a consumer network of that scale |
| **Shopify** | Storefront, Shop Pay 200M credentials, 68% GPV on Stripe rails | Mutual deterrence; Payments penetration stall or Adyen dual-source is the volume shock |
| **Block / Square** | Card-present SMB OS | Different customer; Terminal is Stripe's in-person catch-up |
| **Checkout.com / Worldpay** | Performance / mega-retail | Price and coverage, not developer ecosystem |
| **Circle** | USDC issuance, CPN banks, 99% of x402 | Bridge Open Issuance and Tempo default-token choice |
| **Cloudflare** | Edge enforcement, ~20% of the web, agent identity | Complementary on x402, competitive on wallets (Privy vs cloudflare.pay) |
| **Visa / Mastercard** | Identity, dispute, scheme fees, 130+ stablecoin card programmes | Tempo makes them partners and potential captors of the settlement layer Stripe is building |

Pricing power is strengthening on software, fraud and Connect attach, and weakening on headline acquiring take as the cohort matures. That is the same shape as Shopify's Payments flywheel, run from the other side of the interface.

## Key Metrics

**9 December review.** No public closing price. The $159bn February employee tender is a completed transaction reference; [November discussions above $200bn](https://qz.com/stripe-tender-offer-valuation-200-billion-112426) are not a completed tender. Against the thesis estimate of $6.8bn FY25 net revenue the two references imply about 23× and over 29× equity value to net revenue, respectively; neither is a live EV multiple.

Earlier estimates and scenario inputs below retain their stated periods; they were not all rebased to this quote.


| Metric | Value | Notes |
|--------|-------|-------|
| Market Cap | $159B tender (24 Feb 2026); secondary ~$175–196B | Forge $72.45 / Hiive $70.14 as of 11 Sep 2026, versus $62.47 tender. Private transaction reference at $159B |
| EV/Revenue | ~23× 2025 net (~$6.8B); ~8× estimated gross (~$19B) | Adyen ~10× net sales; PayPal ~1.4–2.5×; Shopify ~15× TTM |
| Revenue Growth | +33% net (2025); TPV +34% to $1.9T | 2024 net $5.1B; 2023 $3.8B. 2025 cohort grew ~50% faster than 2024 |
| Gross Margin | Not disclosed on net | Net revenue is already post-interchange; Sacra ~$1.2B EBITDA does not reconcile with $3.2B FCF |
| FCF Yield | ~2.0% at $159B ($3.2B FCF, +52%) | 2024 FCF ~$2.1–2.2B. Cash conversion on net is Adyen-like even if EBITDA estimates are not |
| Net take rate | ~36 bp | $6.8B / $1.9T. Adyen ~17 bp. Mix (SMB flat-rate) not monopoly pricing |
| Revenue suite | On track $1B ARR in 2026 | Billing, Invoicing, Tax, Metronome. $500M run-rate as of Feb 2025 |
| TPV / GDP | $1.9T ≈ 1.6% of global GDP | 90% of DJIA, 80% of Nasdaq 100, 5M+ businesses |
| Rev / employee | ~$830k | ~8,200 tracked YE2025; company targeted ~10,000. Adyen ~€495k |
| Capital raised | $9.8B cumulative | Last priced round $50B Series I (Mar 2023, a down round). Re-rating has been tenders, not primaries |

## Management and culture

Patrick Collison (CEO) and John Collison (President) remain founder-operators with ~21% combined ownership (Dealroom, Feb 2026 marks), dual HQ in South San Francisco and Dublin, and a written, API-first culture that still ships like a company a tenth the size (350+ product updates in 2025, 288 at Sessions 2026, public roadmap through Q1 2027). Will Gaybrick runs product and business; Rahul Patil is CTO; the board mixes operators (Diane Greene, Christa Davies, Jonathan Chadwick) with long-duration capital (Michael Moritz, Matt Huang of Paradigm) and a former central banker (Mark Carney). Revealed behaviour that survives the halo check: they stay private because $3.2B of FCF funds the land-grab without a public-markets duration tax; they cut 14% in 2022 and another ~300 in January 2025 while targeting 17% headcount growth, which is entropy-fighting rather than empire; they walked from PayPal when the board wanted $70. Anti-signals to keep in view: OpenRouter at ~$8B three months after a $1.3B round, Lemon Squeezy's poor product-market fit still on the org chart, and headcount approaching the 8–10k band where [MC-7] says matrix form stops scaling. The Management & Culture lens names Stripe as a live vanguard of optionality-capture; Gate 2 of that same lens (pipeline priced at ≤0) fails at 23× sales versus Adyen at 10×, so culture here is a quality fact, not a mispricing.

## Bull Case

Stripe’s 24 November Deel Card rollout for contractor stablecoin spending, alongside Stripe Treasury for agents, gives Stripe more ways to participate in one merchant relationship, whether the transaction settles on a card or blockchain. A named partner or a live product reduces distribution uncertainty; retained fees and repeat paid usage determine how much incremental value accrues to Stripe. [Stripe product announcements](https://stripe.com/newsroom/news)

The private equity value could compound at high-20s net-revenue growth through 2028 as TPV grows mid-20s, Revenue suite and money-management mix lifts net take even as SMB acquiring bps fade, and FCF margin holds in the 40s because Radar, Billing and Connect are software on an already-paid KYC graph. Tempo and Bridge take a low-single-digit share of Stripe TPV onto a rail that does not pay V/MA; 1.5% stablecoin acceptance on that slice is a mix upgrade, not a forecast that 1.5% is the terminal rate if cards die (that thought experiment, §Business Model → Terminal take, blends to 20–40 bp on commerce TPV with the cash save in FCF conversion and Jevons volume). Agentic volume accrues to SPTs and Issuing-for-agents regardless of whether UCP or ACP 'wins', and OpenRouter plus Metronome become the default meter for the token economy the way Payments became the default meter for SaaS. Shopify deterrence holds, so the $378B GMV pipe stays. In that world $159B is 23× a number that is $12–14B of net revenue by 2028 with FCF $5B+, and the multiple compresses while the cash grows, which is how quality compounders pay from a full starting price. Adyen remaining at ~10× on 20% growth is the relative-value support: a public Stripe would be the growth-and-mix story US payments investors have not had since PayPal peaked.

## Bear Case

The company may grow payment volume without improving net take if large platforms bargain away processor economics or route transactions to more than one provider. A secondary indication above a prior tender is not a company financing, and private share classes, liquidity and information rights limit comparison with public Adyen.

The $159B mark already capitalises the Collison premium, the AI story, and the stablecoin option, and the next three years deliver Adyen's P&L shape: TPV growth into the high teens, blended take grinding from 36 bp toward 25 then 20 as the 2025 cohort negotiates, software stuck near $1B, Tempo a captive chain, x402 still a rounding error, OpenRouter an $8B cultural artefact. Instant Checkout already failed conversion; the next agent-commerce print is more of the same. Shopify dual-sources Adyen. Visa harvests Tempo as one of nine settlement networks and keeps identity and disputes. A public listing forces segment disclosure that shows the mix shift is small, and the multiple compresses from 23× toward Adyen's 10× on a slowing top line, which is a 40–50% drawdown without the operating story being 'broken'. OpenRouter plus a revived PayPal-class bid would be the capital-allocation tell that founders with $3.2B of FCF and no public-market constraint have started buying narratives. Base rates at $7B net revenue say few firms hold >20% CAGR for a decade ([G-10]); 33% is the outlier that has to keep being one.

## Catalysts

The HIGH test requires the FY2026 annual letter’s Revenue suite ARR, net revenue growth and a material disclosed Treasury/Issuing or Bridge/Tempo figure; those conditions are not established by product launches. The mid-2027 checkout-conversion test is future, not missed.

- **2026 annual letter / next tender (Feb 2027):** TPV, any segment mix, Revenue suite versus $1B, Tempo/Bridge volume, OpenRouter close. The single highest-signal print in a still-private (here: newly-listed) name.
- **Bridge charter conversion (2026–27):** Conditional → operating OCC trust. Product-launch speed and Open Issuance scale sit behind it.
- **Shopify Payments / USDC disclosure (SHOP earnings, 2026–27):** GPV penetration and stablecoin mix. Deterrence health check.
- **Tempo third-party TPV (2H 2026–2027):** DoorDash, Wirex, Visa settlement pilot, MoneyGram remittance. Distinguishes private chain from public rail.
- **OpenRouter close and first post-close routing mix (autumn 2026):** Neutrality test.
- **Instant Checkout / UCP conversion data (2026–27):** Second-generation agent checkout versus native storefront (sector test: within 10%).
- **Adyen H2 2026 / FY2026 (early 2027):** 21–23% cc guide, take-rate, any named Stripe wins/losses. Relative-value tape.
- **Negative:** Shopify processor diversification; a storefront acquisition; OpenRouter integration mess; GENIUS/OCC reversal on nonbank issuers; a consumer-wallet bid revival.

## Risks

**Thesis risks (the case is wrong):**
1. Mix shift does not happen. Software stalls at ~$1B, Treasury remains a preview, Bridge stays a crypto product, and Stripe is an SMB acquirer whose 36 bp take is a fading cohort artefact.
2. Open standards cap capture. ACP, UCP, x402, MPP and AP2 are all open; Stripe does not own the protocol layer and may end up Cisco-on-rented-land while V/MA and Cloudflare collect identity and enforcement.
3. Shopify deterrence breaks, from either side. Storefront M&A by Stripe, or SHOP migrating Payments, is a volume and narrative shock at the same time.
4. Tempo fails to leave the walled garden. A Stripe-captive L1 with Visa as validator is not a V/MA bypass.
5. OpenRouter is a bad cheque: neutrality broken, talent leaves, $8B of FCF earning a gateway multiple the public market will not pay.

**Position risks (the case is right and the stock still falls):**
6. Multiple compression from 23× toward 12–15× as the name lists and is forced into the Adyen/PayPal comp set, even if 25–30% growth continues.
7. Regulatory/political ceiling on payments + stablecoin issuance + a private L1 (interchange legislation, trust-charter conditions, BHC perimeter fights).
8. Secondary-to-listing air pocket: Hiive/Forge already ~15–25% above the $159B tender; an IPO priced at the tender would print a loss for the last tape.
9. Card TPV cyclicality with consumer spend. 2025's 34% is not a birthright.

## Conviction Triggers

- **→ HIGH if:** The 2026 annual letter (Feb 2027) prints Revenue suite ≥$1B ARR *and* net-revenue growth still ≥25% *and* a disclosed Bridge/Tempo or Treasury/Issuing figure that is material (Bridge-class volume still compounding, or money-management called out as a revenue line), without a Shopify processor-diversification headline.
- **→ LOW if:** TPV growth falls below 20% *and* blended net take compresses toward 25 bp without software/treasury mix offset; or Shopify names Adyen or in-house as primary processor; or OpenRouter closes into a visibly non-neutral router / is isolated / is written down; or Instant Checkout 2.0 still converts ≥2× worse than native with no SPT/Issuing-for-agents volume disclosed by mid-2027.
- **→ CLOSE if:** Stripe acquires or launches a general-purpose storefront that puts it into direct competition with Shopify Plus; or the Bridge OCC charter is denied or revoked; or net-revenue growth prints below 15% for two consecutive reported years.

## Mental Models

- **Models applied**: [[Mental Models/Generalist - Overview]] · [[Mental Models/Lens - Automation & AI Readiness]] · [[Mental Models/Lens - Value Layer Monopoly]] · [[Mental Models/Lens - Management and Culture]] (no Industry - Payments file exists; payments read through VLM + Automation overlays)
- **Triggers that fired**:
  - Generalist [G-6] · software-like monopoly characteristics — hypothesis: Stripe has developer-standard lock-in and Connect two-sidedness, but 36 bp net take and Adyen/PayPal/JPM coexistence say oligopoly-plus-mix, not monopoly pricing.
  - Generalist [G-7] · ROIIC × runway — hypothesis: existing mine is acquiring; new mines are Revenue suite, Treasury/Issuing/Capital, Bridge/Tempo, OpenRouter; the certainty coefficient on the new mines is the whole debate.
  - Generalist [G-10] · base rates — hypothesis: 33% growth at $6.8B net is an outlier that must keep being one; few firms hold >20% CAGR a decade at this scale.
  - Generalist [G-12] · cohort economics — hypothesis: 2025 vintage quality (50% faster, 2× $10M ARR in 90 days) supports duration only if attach (Billing, Treasury, Tax) replaces fading SMB take.
  - Generalist [G-13] · expectations investing — hypothesis: $159B embeds ~23× trailing net sales and high-20s growth; the mispriced variable, if any, is mix/Tempo, not TPV.
  - Value Layer Monopoly §1 · layer = merchant money-movement orchestration — hypothesis: WEAK-TO-STRONG FIT on payments OS; interface/standard control is weak because ACP/x402/MPP are open.
  - Value Layer Monopoly §2 · platform envelopment vs conglomeration — hypothesis: Treasury/Bridge/Tempo trace to the core layer (legitimate); OpenRouter and a PayPal bid are the stretch.
  - Value Layer Monopoly §2 · layer-renter — hypothesis: still pays V/MA on most TPV; Tempo/Bridge is the attempt to stop; Visa-as-validator is the landlord on the board.
  - Value Layer Monopoly §2 · political ceiling — hypothesis: payments + stablecoins + private L1 is politically salient.
  - Value Layer Monopoly §3 · AI overlay — hypothesis: infrastructure (rails, fraud, metering) widening; application (Lemon Squeezy, Instant Checkout) dissolving.
  - Value Layer Monopoly §4 · alpha — hypothesis: quality but largely priced versus Adyen; listed edge is mix-shift duration, not an unrecognised layer monopoly.
  - Automation Lens A · operator — hypothesis: written/API culture, 288-feature Sessions cadence, Radar data estate; rev/employee ~$830k is corroboration, not yet a disclosed automation P&L.
  - Automation Lens B · vendor — hypothesis: execution-path presence at checkout, billing, payouts, agent spend; Metronome + OpenRouter + Radar are the context layer for money and tokens.
  - Automation Lens C · flywheel — hypothesis: Radar/Signals and Connect KYC graph compound; agent-fraud discrimination is the new loop. Wrapper risk on OpenRouter if it is only a model multiplexer.
  - Management & Culture [MC-1] · optionality feed — hypothesis: payments × stablecoins × agents is a high-frequency feed.
  - Management & Culture Gate 2 · priced at ≤0 — **fails**: 23× versus Adyen 10× is an optionality premium already in the mark. Culture is quality, not psychosis.
  - Management & Culture [MC-2] · founder ownership / stay-private FCF recycling — hypothesis: ~21% founder stake and tenders-not-IPO are long-duration incentives.
  - Management & Culture [MC-7] · matrix scale ceiling — hypothesis: ~8–10k headcount is the band where matrix form stops scaling; watch product-org ossification.
- **Disconfirming check**: Almost every lens agrees this is a high-quality compounding OS with a real optionality pipeline, which per the READING PROTOCOL is the cue to distrust the bull draft. The bear is that $159B versus €29B Adyen already pays for Collison, AI and stablecoins, Instant Checkout has already failed its first conversion test, x402's dollar pool is tens of millions, and [G-10] base rates at this scale are for fading growth. Single falsifying datapoint: the 2026 annual letter with Revenue suite missing $1B *and* no Bridge/Tempo/Treasury number *and* TPV growth <25%. Outside view this thesis must beat: payments processors at $7B net do not sustain 30% growth, and 'economic infrastructure for AI' narratives (see [[Theses/NET - Cloudflare]] Act IV) have a poor base rate before disclosed take-rate.

## Related Research

- [[Theses/SHOP - Shopify]] — mutual deterrence, Payments-on-Stripe, UCP vs ACP, USDC mix
- [[Theses/CRCL - Circle Internet Group]] — Bridge/Tempo as the disintermediation case; x402 99% USDC
- [[Theses/NET - Cloudflare]] — x402 co-founding, agent wallets vs Privy, enforcement versus merchant checkout
- [[Theses/HOOD - Robinhood Markets]] — consumer brokerage fintech; different layer, same stablecoin/agent-adjacent tape
- [[Sectors/E-commerce Infrastructure]] — protocol wars, rails-pure vs storefront, $187B card-fee pool
- [[Sectors/Blockchain & Stablecoins]] — Bridge OCC, Tempo vs Arc, distribution surfaces
- [[Macro & Technology/Agentic Internet]] — 8-layer stack; Stripe at commerce-protocol and payments/settlement
- [[Macro & Technology/Stablecoin Regulation as Geopolitical Infrastructure]] — GENIUS / OCC charter perimeter
- [[Research/2026-04-15 - SHOP - Comprehensive Update April 2026 - deep-dive]]
- [[Research/2025-12-01 - CRCL - Circle Internet Group and USDC Dynamics]]
- [[Research/2026-06-09 - NET - Cloudflare 2026 Investor Day - deep-dive]]
- [[Research/2025-07-15 - Visa Mastercard Stablecoin Competition]]
- [[Research/2026-04-15 - BTC-CRYPTO - Comprehensive Digital Assets Update April 2026 - deep-dive]]

## Log

### 2026-09-12
- Initial thesis created. Conviction: medium — existing OS at 33% net-revenue growth and $3.2B FCF compounds even if Tempo/ACP print zero, while 23× versus Adyen already capitalises the Collison/AI/stablecoin premium the bull draft wanted to underwrite; HIGH waits on mix-shift and Tempo numbers, not Sessions slides.
- Addressed user callouts: STRIPE — 100% crypto-rail scenario: Stripe does not inherit interchange; terminal take 15–25 bp domestic / 30–80 bp FX / 50–150 bp only on agent micropayments (1.5% is land-grab, not terminal); body in §Business Model → Terminal take if crypto rails replace cards. Conviction unchanged.

### 2026-12-06
- Status change: status draft→active, set by rule (1 callout in the note) — conviction unchanged (status only)

### 2026-12-09
- Private tender distinguished from a listing; product integrations validate distribution, not net take — unchanged pending annual letter.
