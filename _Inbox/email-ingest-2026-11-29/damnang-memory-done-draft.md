<!-- target: Research/2026-11-29 - 000660 MU NVDA - Damnang Is the Memory Industry Done - deep-dive.md -->
---
date: 2026-11-29
tags: [research, memory, dram, hbm, '000660', MU, NVDA]
sector: 'DRAM & HBM Memory'
ticker: '000660'
source: 'https://www.damnang.com/p/is-the-memory-industry-done'
source_type: deep-dive
publication: 'Damnang (Substack)'
published: 2026-11-28
---

# Is the Memory Industry Done? (Damnang)

*Damnang deep-dive, published 2026-11-28, subtitled "Exaggeration and truth in the memory downcycle and LTA FUD". The post takes the four bear claims that have circulated as memory stocks sold off and tests each one with numbers. The author says he may hold the stocks he mentions. In this note, **Damnang** marks the author's claims, "field" marks things he says he heard from industry contacts (unverified, single source), and **[VB read]** marks this vault's own inference. Related theses: [[Theses/000660 - SK Hynix]], [[Theses/MU - Micron Technology]], [[Theses/NVDA - Nvidia]]. Sector: [[Sectors/DRAM & HBM Memory]]. Cycle frame: [[Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects]].*

## Thesis Delta

**Consensus (as priced at the 27 Nov 2026 close):** with SK hynix 63% below its 52-week high, Samsung 52% below and Micron 48% below, the market is pricing a classic boom-bust. In that picture, prices have topped, LTAs (long-term agreements) are soft paper that customers will walk away from, and 2028 looks like 2023, with sell-side scenarios of commodity DRAM at half price and SK hynix operating profit down 89%. **This source implies** the downturn, if it comes, is a *plateau with a floor*. On the author's numbers, the price leg weakens from 2H27 but take-or-pay LTAs covering 50–70% of volume, once-a-year HBM pricing and a 2028 supply wave that only arrives late keep 2028 profit far above any past trough. Even the bear house's own worst case, ₩34.6T of operating profit, beats SK hynix's 2024. The market has mixed up a weaker *rate of change* with a broken *structure*.

**What this changes:** for [[Theses/000660 - SK Hynix]] the source does not touch the HIGH/LOW/CLOSE Conviction Triggers. Those are about HBM share, BESI hybrid bonding, Namics and CXMT, and the source is about price structure and contracts. It does give the Bear Case's "2028 commodity crash" leg a concrete falsifier, which is the first remaining performance obligations (RPO) disclosures from Samsung and SK hynix in their March 2027 annual reports. For [[Theses/MU - Micron Technology]], the $134B RPO versus $12.9B contract-liability gap restates the visibility case. It is adverse for HIGH leg 2 (LTA-cap removal), because the author's whole argument rests on prices moving *inside* floor/ceiling bands, which caps the upside as well as the downside. Flag only, no trigger fires. Mental-model triggers: Generalist [G-3] mean-reversion vs trend (the author argues the analysts who switched from trend to cycle logic were reacting to price, not fundamentals) and Industry Semiconductors #2 qualification gate (a qualification cycle of more than a year is what makes walking away from an LTA expensive). Both are hypotheses for `/sync`, not verdicts.

## Summary

Damnang's starting observation is that sentiment and analyst framing flipped with the share price. The same voices that pushed the "strong trend" logic a few months ago now argue the "cycle" logic, mostly because memory has always boomed and busted. He grants that stock prices discount expectations ahead of earnings, and he says plainly that memory is not "unconditionally only good". His method is to split the bear narrative into four specific claims (FUDs), test each one against disclosed numbers and what he hears in the field, and sort the worries that deserve attention from those that come from people "without knowing even the basics". Two of the claims are about price (prices have turned; 2028 halves) and two are about contracts (LTAs break when prices fall; LTAs are too small on the books to matter).

On **price**, his argument is that the falling spot data is DDR4, an old chip, and that spot is a small slice of memory-company revenue. Revenue is earned at contract prices, which are still rising, and the server DRAM part of those contracts now moves inside LTA floor/ceiling bands. TrendForce's 25 Nov cut lowers the *slope* (2027 quarterly contract increases fall from +5–10% to +0–5%). It still has the first decline in 1Q28, and that decline depends on slower server shipments, with no size given. The 2018–19 analogy fails, he says, because back then contract prices reset every quarter and nothing stopped customers from pushing them down. Today HBM takes wafers away from commodity DRAM, and LTA floors stop the slide. On the 2028 half-price and −89% scenarios, he attacks the inputs. Field checks say customers are getting only 60–70% of the volume they ask for. NVIDIA's supply commitments jumped $279B → $390B in one quarter, mostly multi-year memory procurement. Even the Chinese broker behind the half-price scenario models 2028 DRAM 4% *short*. The "phantom demand" premise behind the Korean broker's −89% call does not fit how customers are buying: they are paying deposits on take-or-pay contracts, and order cuts outside the LTAs (Chinese clouds at the start of 4Q) were picked up straight away by North American clouds.

On **contracts**, the first argument is that breaking an LTA only makes economic sense once the market price falls *below the floor*. Above the floor the LTA price already floats down with the market, so a customer who breaks the contract saves nothing and loses its deposit. Micron says even selling at the floor would leave gross margin well above its 2018 peak of 61%. The second, stronger argument is that HBM ties customers in. HBM is co-designed with the accelerator and takes more than a year to qualify, and SK hynix says its DRAM and HBM are practically sold out until 2029. A customer who breaks an LTA gives up HBM allocation it cannot easily replace, and today rival buyers would take that volume (hyperscalers paying large advances to claim volume that used to go to NVIDIA first; 2027 HBM moving from NVIDIA to ASICs as Rubin slips). On the claim that LTAs are too small on the books, he points out an accounting confusion: contract liabilities only show cash received in advance, while the uninvoiced contract value appears separately as RPO in the notes. Letters of credit, and deposits held by third parties (as reportedly at SK hynix), never reach the balance sheet at all.

His **conclusion** is a measured bull case. Prices will struggle to keep climbing steeply after 2H27. Cloud and PC customers may run down this year's inventory, consumer weakness is already hitting DDR4, and new Micron, SK hynix and Samsung fabs begin producing wafers in order from mid-2027, though meaningful volume comes only in 2028. Against that, LTAs, annual HBM pricing, agentic AI's heavier need for memory bandwidth and capacity (including CPU-server DRAM), and Physical AI demand that is not yet in anyone's forecast should stop a sharp collapse. He thinks valuation already prices in fear: SK hynix trades at 2.4× annualised 3Q operating profit and is doubling its daily buyback. He sees a possible rebound in early to mid 2027, when 1Q/2Q earnings show contract prices still rising and the March annual reports disclose Samsung and SK hynix RPO. He names five things that would change his view, listed under Contradiction Check below.

## Framework / Mental Model

**Damnang's three-tier memory pricing stack** (how to read a price headline):

| Tier | Definition (per source) | Speed | Share of maker revenue | What it tells you |
|---|---|---|---|---|
| Spot price | Price at which distributors trade with each other day to day | Fastest; first to show demand change | Small | Sentiment and marginal demand, mostly legacy parts (DDR4) |
| Contract price | Price a maker sets with a large customer, usually each quarter | Medium | Most of revenue | Actual revenue and margin direction |
| Long-term contract (LTA) price | Price attached to a multi-year minimum-volume agreement | Follows the market, but only inside a floor and ceiling | Large and rising share (50–70% of volume per field) | Floor on downside, cap on upside |

**Method:** a falling spot print counts as a top signal only if it reaches contract prices *and* the contract price falls through the LTA floor. In 2018 there was no floor and contracts reset every quarter, so spot passed straight through to contract. The author's test for each bear claim is whether its mechanism gets through all three tiers.

**The LTA-break test (when does a rational customer walk?):** (1) market price must be below the LTA floor, or breaking saves nothing; (2) the saving must outweigh the lost deposit or called guarantee; (3) the customer must be willing to lose HBM allocation, given a qualification cycle of more than a year, sold-out supply to 2029 and rival buyers ready to take the volume. All three have to hold together. The author argues that today (1) fails, so the test fails, and that even when (1) holds, (3) stops hyperscaler and accelerator customers.

**The book-vs-contract reconciliation (how to size an LTA from filings):** contract liabilities = cash received before delivery. RPO (notes) = uninvoiced contract value, which Micron calculates as committed volume × *floor* price. Off-balance-sheet = letters of credit plus deposits held by third parties. Judging LTA size from contract liabilities alone understates it by about 10× in Micron's case.

## Evidence

**Market and price data**

| Item | Figure | Tag |
|---|---|---|
| SK hynix share price vs 52-week high (27 Nov close) | −63% | [1×: Damnang] |
| Samsung Electronics vs 52-week high | −52% | [1×: Damnang] |
| Micron vs 52-week high | −48% | [1×: Damnang] |
| DDR4 8Gb spot, 27 Oct → 24 Nov | $47.04 → $43.32 (−7.9% in 4 weeks) | [1×: Damnang] |
| TrendForce 2027 DRAM contract increase per quarter (25 Nov revision) | +5–10% → +0–5% | [1×: Damnang citing TrendForce] |
| TrendForce first DRAM contract decline | from 1Q28; size not given; based on slower 2028 server shipments | [1×: Damnang citing TrendForce] |
| Report's SK hynix DRAM ASP change, 1Q27 | about +8% | [1×: Damnang citing Korean broker] |

**Bear scenarios as quoted**

| Scenario | Figure | Tag |
|---|---|---|
| Chinese broker, commodity DRAM 2028 vs 2027 average | $16/GB → $8/GB (−50%); worst case $4 (−75%) | [1×: Damnang citing Chinese broker] |
| Same broker, 2028 DRAM supply vs demand (with continued expansion) | about 4% short | [1×: Damnang citing Chinese broker] |
| Same broker, industry gross margin at $4/GB | about 60% | [1×: Damnang citing Chinese broker] |
| Korean broker (20 Nov), SK hynix 2028 OP vs 2027 | −89% | [1×: Damnang citing Korean broker] |
| Same broker, SK hynix 2028 OP (worst case) | ₩34.6T, vs ₩23.5T actual 2024 | [1×: Damnang] |
| Same broker, SK hynix 2027+2028 cumulative OP | ₩348T (44% of the ₩787T market cap) | [1×: Damnang] |
| Implied 2027 OP from the broker figures (348 − 34.6) | about ₩313T; 34.6/313 ≈ −89%, so the figures are internally consistent | [est.] |

**Demand, supply and contracts**

| Item | Figure | Tag |
|---|---|---|
| Volume makers supply vs customer requests | 60–70% | [1×: Damnang field] |
| NVIDIA supply commitments, one quarter | $279B → $390B (+$111B, mostly multi-year memory) | [1×: Damnang citing NVIDIA] |
| SK hynix capacity under contract | >50% of 2027–28 | [1×: Damnang] |
| Micron volume under contract | >75% of shipments for 12 months from Sep 2026 | [1×: Damnang] |
| Maker sales volume under LTA with a floor | 50–70% | [1×: Damnang field] |
| HBM pricing frequency | once a year | [1×: Damnang field] |
| SK hynix HBM market share, 2Q26 | about 50% | [1×: Damnang] |
| New-supplier HBM qualification time | >1 year | [1×: Damnang] |
| SK hynix DRAM + HBM sold out | "practically" until 2029 (October earnings call) | [1×: Damnang citing SK hynix] |
| Micron gross margin at LTA floor price | "much higher" than 61% (2018 peak) | [1×: Damnang citing Micron] |
| Micron RPO vs contract liabilities | $134B vs $12.9B (about 10.4×) | [1×: Damnang citing Micron] |
| Samsung contract liabilities, end-2025 → end-Sep 2026 | ₩14.0T → ₩24.1T (+₩10.1T, about +72%) | [1×: Damnang; % est.] |
| First Samsung / SK hynix RPO disclosure | March 2027 annual reports | [1×: Damnang] |
| 2028 revenue sensitivity | volume +20–30% with price −20% ≈ flat vs 2027 (0.96–1.04×) | [1×: Damnang; range est.] |
| Ford–LG Energy Solution battery contract cancelled (bear's analogy) | ₩9.6T | [1×: Damnang] |

**Valuation and capital return**

| Item | Figure | Tag |
|---|---|---|
| SK hynix market cap (20 Nov) | ₩787T | [1×: Damnang] |
| 3Q26 OP annualised | ₩333T; market cap ≈ 2.4× | [1×: Damnang] |
| 2026 shareholder return (dividends + buybacks) | about ₩100T (13% of market cap) | [1×: Damnang] |
| Daily buyback order (from 27 Nov) | about 350k → about 700k shares | [1×: Damnang] |
| Daily buyback value at ₩1.11M close | up to about ₩777B/day | [1×: Damnang] |

## Contradiction Check

**[[Theses/000660 - SK Hynix]]: supports §Bear Case pushback, does not touch any Conviction Trigger.** The thesis's main non-consensus pillar is structural HBM share loss to Samsung (#1). This source does not address it, and it gives SK hynix's 2Q26 HBM share as about 50%, below the 57% figure in the thesis §Summary. That gap should be reconciled at `/sync` (it may be a different tracker or quarter) and not overwritten. The author's line that "NVIDIA has no choice but to go with SK hynix until the end" leans the other way from Insight #1. He also notes that Samsung, "pushing the industry's fastest speed", supplies HBM4 to both NVIDIA and Google and "can choose better conditions". **[VB read]** That supports the thesis's share-erosion view more than his own tie-in argument. A better reading of the HBM point is that HBM ties customers to the HBM *industry*, not to any one vendor. The trigger-level read is unchanged: LOW still needs Samsung >35% of Rubin, and HIGH still needs the BESI/Namics legs. The new testable falsifier for the thesis §Bear Case / §Risks "2028 commodity roll-over" leg is March 2027 RPO. If SK hynix's disclosed RPO is small relative to the "more than half of 2027–28 capacity" claim, the LTA-floor argument weakens.

**[[Theses/MU - Micron Technology]]: mixed, and adverse at the margin for HIGH leg 2.** The RPO/contract-liability gap ($134B vs $12.9B, RPO computed at *floor* price) is the cleanest quantitative evidence yet for MU's visibility case. But the bull mechanism here is pricing *inside bands*. That is exactly why "LTA-cap removal on the SKH 2 Jul pattern" (HIGH leg 2) remains unlikely: the same ceiling that the source treats as stability is the cap the trigger needs removed. The CLOSE trigger (two consecutive DRAM contracts −20%+ with rising OEM days) is not touched. TrendForce still shows contract prices rising through 2027. Conviction stays low.

**[[Theses/NVDA - Nvidia]]: weak, two-sided.** The $279B → $390B supply-commitment jump, read as mostly multi-year memory procurement, shows NVIDIA locking in input supply. The field reports that hyperscalers are paying advances to take memory once allocated to NVIDIA first, and that 2027 HBM is moving to ASICs as Rubin slips, are a small adverse signal for NVIDIA's allocation priority. Single source, unverified, flag only.

**[[Macro & Technology/DRAM Memory Cycle - Duration, Peak Timing and Second-Order Effects]]: challenges the Call's Downcycle row.** The base case (55%) has "prices roll H2 2027, capitulation 2028–29". Damnang agrees on the timing of the roll (steep increases are hard after 2H27) but rejects *capitulation*. His 2028 is the "Partial structural reset (25%)" row: "shallow correction, trough margins above prior peaks". Even the bear brokers' own numbers (60% industry GM at $4/GB; ₩34.6T SKH OP > 2024) fit that row better than a capitulation. **[VB read]** This is a meaningful push toward the 25% scenario. It is not decisive, because the source's two strongest supports, the field 60–70% fill rate and 50–70% LTA volume, are single-source field claims, and the TrendForce cut, Goldman's 2028 conventional roll-over and the consumer demand losses already in the dashboard point the other way. The dashboard row "QoQ DRAM contract increments fall to single digits → begin staged exit" is relevant here. TrendForce's revised +0–5% per quarter for 2027 would trip that signal through 2027. Damnang's framework says that tell matters less when the floors are contractual. The vault should decide explicitly whether the band structure changes the meaning of that exit rule, rather than let it lapse.

**What the source does not settle (low-signal caveats).** (a) It does not show that LTA floors are set high enough to protect margin. Micron's "much higher than 61%" is management talk with no floor price disclosed. (b) The equity call is about valuation and sentiment ("look for opportunity when it is full of fear"), and the valuation multiple (2.4× annualised 3Q OP) uses peak-quarter earnings, which is the one denominator a cycle bear rejects. (c) Its buyback argument ("would it buy stock like this?") infers management's view from an action, which is suggestive but has failed before at cycle tops. (d) The Physical AI demand leg rests on one CEO podcast remark (Figure). It is optionality, not evidence.

**The author's own falsifiers (his list, worth tracking):** major customers delaying deliveries; customers with weak credit breaking contracts; 2028 HBM prices falling back to the 2026 level; makers continuing to expand while prices fall; and LTA renegotiation, which he named in his 15 Sep post "Is the 2028 Memory Downcycle Real?" as the condition for a downcycle and which "has not happened yet either".

## Source Excerpts

> "The DDR4 spot price fell 7.9% over four weeks, but the contract price, which accounts for most of the revenue of memory companies, is still going up."

> "Now, when memory companies can only supply 60 to 70% of the volume that customers want, it is difficult for the price to go down by half."

> "For this claim to be right, the market price has to become lower than the LTA floor. Before that, the LTA price also goes down following the market price, so even if a customer breaks the contract, there is no money to save, and it only loses the deposit it left."

> "Phantom demand comes from duplicate orders that can be canceled, but now big customers have signed LTAs under which they pay even if they do not take the goods, and they even paid deposits."

> "Actually, at the start of the fourth quarter, some Chinese cloud companies reduced 2027 server DRAM orders outside LTAs, but North American cloud companies took that volume right away."

> "Micron's remaining performance obligations are $134 billion, but the contract liabilities on the books are $12.9 billion. If you look at only the books, the LTA looks like it is not even one tenth of its real size."

> "Even NVIDIA, the biggest HBM customer, cannot change the supplier easily, so for a customer that broke an LTA, getting HBM again is more difficult."

> "By what I heard in the field, memory companies have set 50 to 70% of their sales volume as LTAs with a price floor, and the HBM price is decided only once a year. New fabs also take time to build the cleanroom and fill it with equipment, so meaningful volume comes out only in 2028."

> "If DRAM sales volume increases 20 to 30% in 2028, revenue is similar to 2027 even if prices go down 20%."

> "The company that knows the LTA terms with customers and the 2027 to 2028 orders the best is buying its stock like this with its own money. If the company saw 2028 profit decreasing 89%, would it buy stock like this?"

> "If even the LTA size of Samsung Electronics and SK hynix is confirmed in the March annual reports, the basis of the claim that LTAs break and of the 2028 crash forecast becomes weak."
