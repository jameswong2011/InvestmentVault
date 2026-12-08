---
date: 2026-12-08
tags: [research, Neoclouds & GPU-as-a-Service, Data Center Power & Cooling, NBIS, CRWV, IREN, NVDA, ANT, '000660', Nscale, MSFT, OpenAI, Bloomberg-Intelligence, neocloud-capex, permitting, datacenter-moratorium, asset-backed-debt, Gartner]
sector: Neoclouds & GPU-as-a-Service
ticker: NBIS
source: 'https://www.datacenterdynamics.com/en/news/bloomberg-intelligence-revises-neocloud-spending-forecasts-down-by-40/'
source_type: news
publication: 'DatacenterDynamics (DCD), free'
authors: 'Barney Dixon'
title: 'Bloomberg Intelligence Revises Neocloud Spending Forecasts Down by 40%'
source_words_basis: '598 words: headline, standfirst, byline and article body; excludes image caption, nav and DCD footer'
propagated_to: ['NBIS', 'CRWV', 'IREN', 'ANT', 'NVDA', '000660']
---

# Bloomberg Intelligence Revises Neocloud Spending Forecasts Down by 40%

*DatacenterDynamics, Barney Dixon, published 7 Dec 2026, reporting a new Bloomberg Intelligence (BI) forecast. Ingested 2026-12-08 (Sydney). Primary read: [[Theses/NBIS - Nebius Group]] (held, Full), which the article uses as its worked example. Secondary: [[Theses/CRWV - CoreWeave]], [[Theses/IREN - IREN Limited]], [[Theses/NVDA - Nvidia]], and the customer side via [[Theses/ANT - Anthropic]] (held, Full). Second-order HBM read-through to [[Theses/000660 - SK Hynix]] (held, Full).*

## Thesis Delta

Consensus on neoclouds has treated the autumn sell-off as a sentiment and Nvidia-headline problem: demand for GPU capacity is still there, so the 2027–30 build should land roughly on plan once stocks stabilise (the article notes a partial rebound in December). This source implies the binding constraint has moved from demand to supply-side execution. BI cut its 2027–2030 neocloud spend forecast about 40%, from $1.27tn to $754.8bn, and attributes the cut to financing, permitting and construction, not to weaker demand. For [[Theses/NBIS - Nebius Group]] that shifts the question from "is there demand for $40bn of 2027 capex?" to "can the capex be funded and permitted on schedule?" No conviction or status change is implied here; this is a Risks and Bear Case input for `/sync`, not a trigger touch.

## Summary

Bloomberg Intelligence now expects neocloud spending of $754.8bn across 2027–2030, down from $1.27tn previously, roughly a 40% reduction. The estimate covers capex by specialised GPU cloud providers, with CoreWeave, Nebius, Nscale and Iren named, and also includes data center developers delivering high-performance AI compute infrastructure. BI's stated reasons are difficulty financing, permitting and building data centers. The article is explicit that AI infrastructure demand "remains high"; the cut is about the ability to deliver, not the appetite for capacity.

DCD lays out the mechanism in layers. First, permitting and politics: US opposition has grown, anti-data center candidates were elected in the recent midterms, multiple moratoriums are being considered, and even friendly jurisdictions such as Virginia have started blocking new facilities and studying local effects. Energy availability, and the knock-on cost of power for ordinary households, compounds this. Second, the balance sheet: neoclouds largely spend far more than they earn and lean on asset-backed debt, which pushes up net debt and interest costs. Nebius is the example: Q3 2026 revenue beat estimates at $980.8m, yet 2026 spending was raised to $27bn and $40bn is projected for 2027. Because most funding is debt, neoclouds are especially exposed to any sour turn in sentiment on AI valuations.

Third, customer concentration and discipline. Neocloud revenue relies on leasing to hyperscalers and to AI labs such as Anthropic and OpenAI, and the article says these customers are "beginning to tighten their belts", citing reports that Microsoft is moving away from risky projects and debating whether to sign new neocloud deals. Fourth, Nvidia: it is the sector's bellwether (swings in its stock, such as those around the recent Jensen Huang scandal, drag neocloud stocks with it), and it is also a financier that invests in neoclouds, backstops their loans and commits to buy their compute. On its Q3 earnings call Nvidia said it will now require neoclouds to secure funding, deploy infrastructure and obtain Nvidia's approval before purchase commitments kick in. The article concludes that this combination has raised investor doubts about AI returns, which in turn makes it harder for neoclouds to raise the financing the earlier buildout assumed. Neocloud stocks were sold off steeply over recent months with a partial December rebound, and Gartner predicts 80% of neocloud providers will cease independent operations by 2030.

The scope is narrow: the piece reports BI's headline number and DCD's framing, with no per-company breakdown of the $754.8bn, no year-by-year path, and no BI methodology. The Nebius figures are DCD's, not BI's.

## Evidence

| Data point | Value | Provenance |
|---|---|---|
| BI neocloud spend forecast, 2027–2030 (new) | $754.8bn | [1×, web: datacenterdynamics.com, citing Bloomberg Intelligence] |
| BI neocloud spend forecast, 2027–2030 (prior) | $1.27tn | [1×, web: datacenterdynamics.com, citing Bloomberg Intelligence] |
| Size of revision | ~40% cut | [1×, web: datacenterdynamics.com, citing Bloomberg Intelligence] |
| Stated drivers of cut | financing, permitting, building | [1×, web: datacenterdynamics.com, citing Bloomberg Intelligence] |
| Neoclouds named in BI universe | CoreWeave, Nebius, Nscale, Iren (+ AI DC developers) | [1×, web: datacenterdynamics.com] |
| Nebius Q3 2026 revenue | $980.8m (beat; "up $146.1m YoY" per DCD, see note) | [1×, web: datacenterdynamics.com] |
| Nebius 2026 spending (raised) | $27bn | [1×, web: datacenterdynamics.com] |
| Nebius 2027 projected spending | $40bn | [1×, web: datacenterdynamics.com] |
| Nvidia neocloud supply conditions (Q3 call) | funding secured + infrastructure deployed + Nvidia approval before purchase commitments apply | [1×, web: datacenterdynamics.com, citing Nvidia Q3 call] |
| Gartner: neoclouds ceasing independent operations by 2030 | 80% | [1×, web: datacenterdynamics.com, citing Gartner] |

Note on the Nebius revenue line: DCD writes that revenue increased "by $146.1 million Year-on-Year to $980.8 million". That phrasing may conflate the prior-year base with the increase; reconcile against the vault's NBIS Q3 2026 earnings note before reusing either number.

## Contradiction Check

- **[[Theses/NBIS - Nebius Group]] §Risks / §Bear Case (financing and capex-funding leg):** supports the bear leg, does not break the bull leg. The article confirms the demand side (revenue beat, demand "remains high") but puts a third-party number on the funding and permitting haircut to the sector build. The $27bn 2026 / $40bn 2027 spend figures against a sub-$1bn quarterly revenue run-rate are the specific tension: Nebius is the article's chosen example of spend outrunning revenue. For `/sync`, the test is whether the thesis's capacity and ARR milestones assume the full $40bn 2027 programme is financed on current terms; if so, BI's cut is a direct challenge to that assumption. HIGH/LOW/CLOSE: no touch from this note alone.
- **Non-consensus framing:** the market reads neocloud weakness through Nvidia's stock and the Huang headline. The more durable risk in this source is structural: Nvidia's new pre-conditions (funding plus deployment plus approval before commitments kick in) remove part of the backstop that made aggressive neocloud capex plans financeable. That cuts against any thesis element that leans on Nvidia as lender or buyer of last resort.
- **[[Theses/CRWV - CoreWeave]] / [[Theses/IREN - IREN Limited]]:** same mechanism; both are named in BI's universe. Not held. The Microsoft "debating new neocloud deals" line is a customer-concentration risk for both.
- **[[Theses/ANT - Anthropic]] (held, Full):** the article lists Anthropic as a neocloud customer that is "beginning to tighten their belts". For ANT that reads as cost discipline on compute sourcing, not a demand warning; a tighter neocloud market may improve Anthropic's negotiating position. Low-weight, single-source framing.
- **[[Theses/NVDA - Nvidia]] / [[Theses/000660 - SK Hynix]]:** a ~$515bn cut to a four-year neocloud capex forecast is a GPU and HBM demand question at the margin, but neoclouds are one channel among hyperscalers and labs, and the article gives no hyperscaler revision. Flag for `/sync` as a watch item on 000660 HBM demand assumptions; no thesis element is broken.
- **Honest read:** largely confirms risks the vault already logged (midterm and permitting backlash, Microsoft neocloud reassessment, Nvidia's tightened terms). What is new is BI's quantified 40% haircut and the $754.8bn figure, plus the Gartner 80% consolidation forecast.
- Sectors for `/sync`: [[Sectors/Neoclouds & GPU-as-a-Service]], [[Sectors/Data Center Power & Cooling]].

## Source Excerpts

> "Neocloud spending will reach $754.8 billion from 2027 to 2030, down from previous forecasts of $1.27 trillion, new Bloomberg Intelligence analysis has revealed."

> "Nebius, for example, beat its revenue estimates in Q3 2026, increasing by $146.1 million Year-on-Year to $980.8 million, but increased this year's spending to $27 billion and projected $40 billion for 2027."

> "going forward, it will require neoclouds to secure funding, deploy their infrastructure, and get Nvidia's approval before purchase commitments kick in." (Nvidia Q3 call, via DCD)

> "This is making it harder for neoclouds to secure the financing they need to meet the previously forecasted buildout."

> "Gartner predicts that 80 percent of neocloud providers will cease independent operations by 2030."
