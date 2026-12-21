---
date: 2026-12-21
tags: [research, ai-infrastructure, ANT, NBIS]
sector: AI Infrastructure
ticker: ANT
source: 'https://amcompute.com/blog/anthropic-as-a-gpu-offtaker'
source_type: deep-dive
propagated_to: [ANT, NBIS]
---

<!-- Proposed Research filename: 2026-12-21 - ANT - Anthropic as a GPU Offtaker - Deep-Dive.md -->

# Anthropic as a GPU Offtaker

*American Compute (AC Research), Brenden Reeves, Partner — published Dec 19, 2026. Drafted for the 2026-12-21 Daily Intel portfolio triage. Relevant live holdings: [[Theses/ANT - Anthropic]] (Full), [[Theses/NBIS - Nebius Group]] (Full).*

## Thesis Delta

Consensus tends to read Anthropic's roughly $900.9 billion of compute and data center commitments as firm, long-dated demand that de-risks its suppliers and validates the AI capex cycle; this source implies the headline overstates Anthropic's standalone obligation, because about $186.2 billion can be terminated or depends on conditions, the three neocloud-style contracts (SpaceXAI, Nscale, Lambda) carry delivery or termination contingencies, and much of the credit support behind the leases comes from Google and Broadcom rather than from Anthropic itself, which KBRA rated BB+ (speculative grade). For [[Theses/ANT - Anthropic]], the delta is that near-term obligations are large relative to revenue (about $70.7 billion due within 12 months of September 30, 2026, more than twice nine-month revenue of $33.2 billion), while the offsetting points are narrowing operating losses, positive operating cash flow, and a large post-IPO liquidity cushion. For [[Theses/NBIS - Nebius Group]], the delta is indirect: the piece does not mention Nebius, but it shows that Anthropic, which accounts for 47% of GPU contract value in American Compute's Offtake Tracker, routes neocloud capacity through contracts with explicit termination or financing conditions, so neocloud backlog quality depends on contract terms, not headline contract value.

## Summary

The article, built primarily on Anthropic's November 2026 IPO prospectus (Form 424(b)(4)) and supplemented by lessor filings from Riot Platforms, TeraWulf and Hut 8 plus lender disclosures, frames Anthropic as one of the largest buyers of GPU and data center capacity and asks how firm, and how well supported, its commitments really are. It opens with the scale mismatch: about $900.9 billion of compute and data center commitments against $33.2 billion of revenue in the first nine months of 2026 and run-rate revenue of about $81 billion on October 31. The largest counterparties are Broadcom, Google, SpaceXAI, Amazon and Microsoft, and the author stresses that much of the credit support comes from others: Google backstops two data center leases, and Broadcom stands behind lenders to Anthropic's chip leases.

The mechanism the piece develops is that Anthropic buys compute in three ways: cloud hosting from Google, Amazon and Microsoft; GPU capacity from neoclouds; and chips it leases and places in data centers leased in its own name. The ten largest named contracts add to $702.2 billion, and $206.4 billion of that sits with SpaceXAI, Nscale and Lambda, where the terms are conditional: SpaceXAI capacity becomes cancellable by either side on 90 days' notice after non-cancellable periods end in January and March 2027; Nscale is paid only as capacity is delivered and must use best efforts to finance the GPUs; and Lambda missed the date to secure a facility lease, making its roughly $34.9 billion August 2026 agreement terminable by either party. Two further commitments carry no fixed dollar amount and sit outside the total: more Google TPU capacity, estimated at $125 billion to $150 billion for 2028 to 2031, and more than $20 billion of AMD Helios systems from 2027.

On the financial side, the author shows a business whose revenue has scaled far faster than its compute expense in 2026: revenue rose from $41 million in 2023 to $33.2 billion in the first nine months of 2026, the operating loss narrowed to $1.3 billion over those nine months, and operating cash flow was positive at $6.6 billion. The $104.0 billion net loss for the period came mostly from $94.3 billion of non-cash fair value changes on convertible notes and similar instruments. Liquidity is substantial after the November 2026 IPO, which sold 980 million shares at $83.00 and raised $78.8 billion for the company, alongside a concurrent $26.0 billion private placement with $10.0 billion each from Google and NVIDIA.

The obligations analysis breaks the $900.9 billion into leases signed but not yet commenced ($451.2 billion), the published obligations table at September 30, 2026 ($320.0 billion, mostly cloud hosting minimums), commitments signed after September 30, 2026 ($105.7 billion), and short-term commitments ($24.0 billion). The credit analysis then shows that Anthropic, rated BB+ by KBRA in June 2026, has relied on partners who guarantee lease obligations at sites built to host that partner's chips: Google at Hut 8's River Bend and TeraWulf's Hawesville, an investment grade backstop still being finalized at Riot's Rockdale, and Broadcom's residual value support on a $63 billion chip SPV. The June 2026 $35 billion chip financing priced the two credits side by side, with the junior tranche lacking Broadcom's backstop paying 8.5%, 2.75 percentage points over the backstopped 5.75% tranche, which the author treats as the market's price for Anthropic credit without partner support. The article closes by pointing to American Compute's Offtaker Credit Score, which grades a buyer on funding, termination rights, backstops and disclosure.

## Framework / Mental Model

**Offtaker Credit Score (American Compute).** The article references, but does not fully specify, American Compute's Offtaker Credit Score, which grades a compute buyer on four components:

- **Funding** — the buyer's own capital resources and ability to meet scheduled payments (for Anthropic: cash, short-term investments, IPO proceeds, operating cash flow).
- **Termination rights** — whether commitments can be cancelled or depend on conditions such as the counterparty securing financing, facilities or approvals (for Anthropic: about $186.2 billion of the commitments).
- **Backstops** — third-party guarantees or residual value support from partners (Google on two data center leases; Broadcom on chip-lease lenders; Anthropic's own escrow, reimbursements and guaranty).
- **Disclosure** — how much of the obligation is scheduled and named (only the $320.0 billion obligations table has a published schedule).

Methodology: the score is applied to a single offtaker by assembling its named contracts, classifying each by cancellability/conditionality, mapping who provides credit support, and comparing lender pricing on backstopped versus unsupported tranches. The article also uses American Compute's **Offtake Tracker** (data as of December 1, 2026), which logs 14 Anthropic contracts, as the measurement base for Anthropic's share of GPU contract value.

## Evidence

**Headline figures**

| Metric | Value | Tag |
| --- | --- | --- |
| Compute and data center commitments (prospectus, Nov 2026) | ~$900.9B | [web: amcompute.com] |
| Due in 12 months after Sept 30, 2026 | ~$70.7B | [web: amcompute.com] |
| Of the $70.7B due within 12 months, terminable/conditional | $4.2B | [web: amcompute.com] |
| Commitments terminable or condition-dependent | ~$186.2B | [web: amcompute.com] |
| Revenue, first nine months of 2026 | $33.2B | [web: amcompute.com] |
| Run-rate revenue, Oct 31 | ~$81B | [web: amcompute.com] |
| Operating loss, first nine months of 2026 | $1.3B | [web: amcompute.com] |
| Operating cash flow, first nine months of 2026 | $6.6B | [web: amcompute.com] |
| Net loss, first nine months of 2026 | $104.0B | [web: amcompute.com] |
| Of which fair value changes on convertibles (non-cash) | $94.3B | [web: amcompute.com] |

**Largest named compute commitments**

| Contract | Committed spend / value | Terms | Tag |
| --- | --- | --- | --- |
| Broadcom chip leases | $161.2B | Rent over five-year finance leases | [web: amcompute.com] |
| Google Cloud | $121.3B | Minimum, Apr 2026 to Jul 2033 | [web: amcompute.com] |
| SpaceXAI | $120.5B | Cancellable on 90 days after early 2027 | [web: amcompute.com] |
| Amazon Web Services | $110.0B | Minimum, May 2026 to Apr 2036 | [web: amcompute.com] |
| Microsoft Azure | $47.2B | Minimum, Nov 2026 to Jun 2033 | [web: amcompute.com] |
| Nscale | $44.6B | Fees only on delivery; Nscale must find financing | [web: amcompute.com] |
| Lambda | $41.3B | $34.9B of it terminable by either side | [web: amcompute.com] |
| Riot Platforms, Corsicana | $28.0B | 15-year lease, 910 MW | [web: amcompute.com] |
| TeraWulf, Hawesville | $19.0B | 20-year lease, 401 MW; Google backstop | [web: amcompute.com] |
| Riot Platforms, Rockdale | $9.1B | 20-year lease, 191 MW | [web: amcompute.com] |
| Ten contracts combined | $702.2B | — | [web: amcompute.com] |
| Of which SpaceXAI + Nscale + Lambda | $206.4B | — | [web: amcompute.com] |
| SpaceXAI monthly run-rate once fully delivered | ~$3.1B/month | Either side may cancel on 90 days after Jan/Mar 2027 | [web: amcompute.com] |

**Commitments outside the total (no fixed dollar amount)**

| Commitment | Value | Tag |
| --- | --- | --- |
| More Google TPU capacity, 2028–2031 | est. $125B–$150B | [web: amcompute.com] |
| AMD Helios systems from 2027 | >$20B | [web: amcompute.com] |
| Anthropic contracts logged in Offtake Tracker | 14 | [web: amcompute.com] |
| Anthropic GPU capacity contracts in tracker | $210.0B, 47% of all GPU contract value | [web: amcompute.com] |

**Revenue, compute expense and operating loss**

| Period | Revenue | Compute expense | Operating loss | Tag |
| --- | --- | --- | --- | --- |
| 2023 | $0.04B | $0.4B | $0.6B | [web: amcompute.com] |
| 2024 | $0.4B | $2.5B | $3.0B | [web: amcompute.com] |
| 2025 | $4.6B | $7.3B | $8.1B | [web: amcompute.com] |
| Nine months to Sept 2026 | $33.2B | $18.8B | $1.3B | [web: amcompute.com] |

**Funding and liquidity**

| Item | Value | Tag |
| --- | --- | --- |
| Capital raised by Sept 30, 2026 | $141.1B | [web: amcompute.com] |
| Cash, Sept 30, 2026 | $95.6B | [web: amcompute.com] |
| Short-term investments, Sept 30, 2026 | $36.3B | [web: amcompute.com] |
| IPO Nov 2026 | 980M shares at $83.00; $78.8B raised for company | [web: amcompute.com] |
| Concurrent private placement | $26.0B, incl. $10.0B each from Google and NVIDIA | [web: amcompute.com] |
| US businesses paying for Anthropic, Oct 2026 (Ramp AI Index via Apollo) | ~45% vs ~41% for OpenAI | [web: amcompute.com] |

**Breakdown of the $900.9B**

| Component | Value | Tag |
| --- | --- | --- |
| Leases signed, not yet commenced | $451.2B | [web: amcompute.com] |
| Obligations table (Sept 30, 2026) | $320.0B | [web: amcompute.com] |
| Signed after Sept 30, 2026 | $105.7B | [web: amcompute.com] |
| Short-term commitments | $24.0B | [web: amcompute.com] |

**Scheduled payments, obligations in force Sept 30, 2026 (excludes $451.2B uncommenced leases)**

| Period | Payment | Tag |
| --- | --- | --- |
| Q4 2026 | $5.2B | [web: amcompute.com] |
| 2027 | $29.2B | [web: amcompute.com] |
| 2028 | $44.4B | [web: amcompute.com] |
| 2029 | $47.8B | [web: amcompute.com] |
| 2030 | $45.1B | [web: amcompute.com] |
| 2031 onward | $148.4B | [web: amcompute.com] |

Unstarted leases begin between 2026 and 2028 and run about 10 years on a weighted average.

**Who backs the contracts**

| Contract | Backed by | What it covers | Tag |
| --- | --- | --- | --- |
| Hut 8, River Bend | Google | Fluidstack's $7.0B, 15-year lease of 245 MW, serving Anthropic; lease payments for the base term | [web: amcompute.com] |
| TeraWulf, Hawesville | Google | Anthropic's rent on 401 MW; ends once Anthropic holds investment grade ratings for three months | [web: amcompute.com] |
| Riot, Rockdale | Investment grade backstop | Still being finalized in Aug 2026 | [web: amcompute.com] |
| Broadcom chip leases | Anthropic, PBC | Parent guarantee of two lessee subsidiaries, a cash deposit for Broadcom, cross-default | [web: amcompute.com] |
| $63B chip SPV | Broadcom | Up to ~$43B: any shortfall between 72.5% of the lease balance and the racks' sale value | [web: amcompute.com] |

- KBRA rated Anthropic BB+, the top speculative grade, in June 2026, ahead of the $35 billion chip financing; the rating became public in October [web: amcompute.com].
- At Hawesville the Google backstop starts at the final data hall commencement, and Google may pay the rent and take over the lease [web: amcompute.com].
- At Rockdale, Morgan Stanley lent $573 million while the backstop was finalized; Riot disclosed no backstop for Corsicana [web: amcompute.com].
- Broadcom's support appears in its 8-K for October 26, 2026, the day the $63 billion financing was announced [web: amcompute.com].
- Anthropic's own support: a $2.5 billion escrow deposit for a compute lease in April 2026; up to $4.2 billion of cost reimbursements if developers fail to sign a lease or raise construction financing; a $500 million guaranty of a data center provider's power contract through 2038 [web: amcompute.com].

**What lenders priced against Anthropic**

| Date | Financing | Terms | Tag |
| --- | --- | --- | --- |
| June 2026 | $35B chip SPV led by Apollo and Blackstone | ~$6B at one percentage point over Treasuries; $24B at 5.75%, both interest backstopped by Broadcom; $4.5B junior debt at 8.5% with no Broadcom backstop | [web: amcompute.com] |
| October 2026 | $63B chip SPV | ~$43.5B first lien from Bank of America, Citi and Morgan Stanley; Blackstone in the second lien | [web: amcompute.com] |
| April 2026 | Hut 8 River Bend | $3.25B of 6.192% senior secured notes due 2042, rated BBB- by S&P and Fitch | [web: amcompute.com] |
| August 2026 | Riot Rockdale | $573M at SOFR plus 2.75%, maturing December 31, 2026 | [web: amcompute.com] |
| September 2026 | Anthropic's own $15.0B revolver | Undrawn, secured; security released once two of Moody's, S&P and Fitch rate it investment grade | [web: amcompute.com] |

Spread: the unsupported junior tranche paid 8.5%, 2.75 percentage points over the backstopped 5.75% tranche [web: amcompute.com].

## Contradiction Check

- **[[Theses/ANT - Anthropic]] — compute commitment scale and funding risk.** The prospectus figures support the view that Anthropic has locked in enormous compute capacity with the largest hyperscalers and Broadcom, and the operating trajectory (operating loss narrowed to $1.3 billion, positive operating cash flow of $6.6 billion, ~$81 billion run-rate revenue) supports a demand-strength reading. The challenge is to any assumption that the $900.9 billion is a firm obligation Anthropic funds on its own credit: about $186.2 billion is terminable or conditional, $451.2 billion is leases signed but not yet commenced with no published schedule, and partner backstops (Google, Broadcom) carry much of the credit support for a BB+-rated buyer. The near-term cash burden, about $70.7 billion due within 12 months of September 30, 2026 versus $33.2 billion of nine-month revenue, is the key tension, partly offset by $95.6 billion cash, $36.3 billion short-term investments and $78.8 billion of IPO proceeds.
- **[[Theses/ANT - Anthropic]] — supplier concentration / custom silicon.** Broadcom chip leases ($161.2 billion) are the single largest named commitment, and the unquantified Google TPU ($125–150 billion estimated) and AMD Helios (>$20 billion) commitments show multi-vendor compute; relevant to any thesis assumption about Anthropic's dependence on, or bargaining power with, Broadcom and Google, both of which also provide credit support and invested $10.0 billion each in the private placement.
- **[[Theses/NBIS - Nebius Group]] — neocloud demand quality.** The source does not mention Nebius, so this is a read-across only. It supports the premise that Anthropic is a dominant GPU offtaker (47% of GPU contract value in the Offtake Tracker), which is positive for neocloud demand. It challenges any assumption that large neocloud contract values equal firm backlog: the named neocloud-style deals (SpaceXAI cancellable on 90 days after early 2027, Nscale paid only on delivery and needing financing, Lambda's $34.9 billion terminable after a missed facility-lease date) show termination and financing contingencies. Contract-level terms and backstops matter for how much of a neocloud's contracted revenue is bankable.
- **Conviction-trigger touches:** the thesis notes were not available on the drafting box, so no specific pre-registered Conviction Trigger is confirmed as touched; candidates for /sync review are any ANT trigger on compute commitments, funding or credit rating, and any NBIS trigger on contracted backlog or customer concentration.

## Source Excerpts

> "Anthropic reported about $900.9 billion of compute and data center commitments in its November 2026 IPO prospectus, against $33.2 billion of revenue in the first nine months of 2026 and run-rate revenue of about $81 billion on October 31."

> "Much of the credit support comes from others: Google backstops two data center leases, and Broadcom stands behind lenders to its chip leases."

> "Anthropic buys compute three ways: cloud hosting from Google, Amazon and Microsoft; GPU capacity from neoclouds; and chips it leases and places in data centers leased in its own name."

> "SpaceXAI capacity runs about $3.1 billion a month once fully delivered, and either side may cancel on 90 days' notice after the non-cancellable periods end in January and March 2027."

> "Lambda missed the date to secure a facility lease, so its August 2026 agreement, about $34.9 billion, became terminable by either party."

> "About $70.7 billion of all obligations falls due within 12 months of September 30, 2026, more than twice the revenue of the nine months before."

> "The prospectus says Anthropic has relied on financing sources or partners who guarantee lease obligations at sites built to host that partner's chips."

> "The junior tranche, without Broadcom's backstop, paid 8.5%, 2.75 percentage points over the backstopped 5.75% tranche."

> "Our Offtake Tracker logs 14 Anthropic contracts. Anthropic's GPU capacity contracts there come to $210.0 billion, 47% of the value of every GPU contract in the tracker."

**FAQ restatements (source's own):** Largest suppliers by committed spend: Broadcom chip leases ~$161.2B rent, Google Cloud ≥$121.3B, SpaceXAI up to $120.5B, AWS ≥$110.0B, Microsoft ≥$47.2B; Nscale and Lambda add ~$44.6B and ~$41.3B of GPU capacity, paid only as capacity is delivered. Google backstops Fluidstack's 245 MW River Bend lease with Hut 8 for its 15-year base term, and Anthropic's rent on 401 MW at Hawesville until Anthropic holds investment grade ratings for three months; Broadcom gives lenders residual value support of up to ~$43B on the $63B chip lease vehicle announced in October 2026.
