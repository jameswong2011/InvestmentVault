---
date: 2026-10-26
tags: [research, daily-intel-triage, news, Custom Silicon & Networking Semiconductors, Neoclouds & GPU-as-a-Service, AVGO, NVDA, MRVL, NBIS, SPCX, Anthropic, AI-credit, SPV, vendor-financing]
sector: Custom Silicon & Networking Semiconductors
ticker: AVGO
source: 'https://www.prnewswire.com/news-releases/bank-of-america-blackstone-citi-and-morgan-stanley-announce-landmark-63-billion-financing-structure-to-enable-ai-compute-capacity-in-partnership-with-broadcom-302919849.html'
source_type: news
propagated_to: [AVGO, NVDA, MRVL, NBIS, SPCX]
---

<!-- vault_filename: 2026-10-26 - AVGO NVDA MRVL NBIS SPCX - BofA Blackstone Citi Morgan Stanley 63B Broadcom XPU SPV for Anthropic Residual Value Support - news.md -->
<!-- secondary sources used: https://investors.broadcom.com/static-files/f4bda79d-cc66-4748-919b-40d08c658f2d (Broadcom investor transaction summary, linked from the release's "Additional information" line) ; https://www.channelnewsasia.com/business/wall-street-banks-blackstone-line-up-63-billion-finance-broadcom-ai-chips-anthropic-6494381 (Reuters via CNA, free full text) -->

# Bank of America, Blackstone, Citi and Morgan Stanley Announce Landmark $63 Billion Financing Structure to Enable AI Compute Capacity in Partnership with Broadcom

## Thesis Delta
Consensus reads the 26 October announcement the way Hock Tan framed it: proof that "there is capital available" for AI compute, and a reassuring counterpoint to the week's frozen neocloud credit. The documents point somewhere narrower. The banks committed about $43.5B of first-lien debt because Broadcom writes residual value support for an amount equal to that first lien. Broadcom's own deck sets the support at the gap between 72.5% of the outstanding lease balance and the resale value of the racks, peaking at about $43B. So the capital is available against an investment-grade chip vendor's promise about future rack value, not against Anthropic's credit or the hardware on its own. For [[Theses/NVDA - Nvidia]] that makes custom silicon a contest of financing capacity as well as $/token: Broadcom is now the residual-value writer on roughly $63B of non-Nvidia accelerators and networking for one lab from 2027. For [[Theses/NBIS - Nebius Group]] and [[Theses/SPCX - SpaceX]] it sets a benchmark neither can match. Senior GPU-collateral debt is cheap and plentiful when someone else carries the depreciation risk, and neither has disclosed a vendor floor of that kind. Conviction-trigger touches: NBIS → CLOSE leg ("GPU-collateralized debt"), read-across only; [[Theses/MRVL - Marvell Technology]] variant ("alternate seat by elimination"), challenged on a new axis. Flag-only for `$sync`. Conviction and status unchanged everywhere.

## Summary
The release (PR Newswire, datelined New York, Charlotte and Palo Alto, 26 October 2026) says Bank of America, Blackstone, Citi and Morgan Stanley, called the "Lead Financial Partners," have agreed a $63 billion transaction to deploy AI compute capacity built on Broadcom technology for Anthropic. It sits inside the strategic compute capacity agreement Broadcom announced earlier, and deliveries are expected to start in calendar 2027. A newly formed special purpose vehicle will use committed financing from the four partners to buy Broadcom XPU AI accelerators and networking gear and lease them to Anthropic. Bank of America, Citi and Morgan Stanley arrange the first lien. Blackstone is the sole provider of the committed portion of the second lien. Broadcom gives the SPV residual value support "for the amount equivalent to the first lien portion of the financing." The quotes are boilerplate apart from Tan's line that the deal "validates that there is capital available to finance such growth and that Broadcom is uniquely positioned to enable it." Advisers: Kirkland & Ellis for Blackstone, Latham & Watkins for the three banks, Sullivan & Cromwell for Broadcom, with Evercore as Broadcom's financial adviser. The release gives no tranche sizes, coupons, tenor, gigawatts or chip generation. It does not say whether the XPUs are Google TPUs.

Broadcom's investor transaction summary, linked from the release, fills in the mechanism. In the diagram the SPV is borrower, technology owner and lessor; the four financiers supply capital; Anthropic is the lessee; Broadcom and partners deliver the technology to the SPV, and Broadcom provides the RVS. The key definition is that Broadcom's potential liability is "any difference between 72.5% of the outstanding amounts owed on the lease and the value of the AI racks received." Peak exposure is expected to be $43 billion, falling to zero. Broadcom stresses that the RVS "is not a direct cash outlay," and an illustrative chart shows it amortising to zero on a straight line over five years of lease payments, with a footnote that actual balances and timing may differ. Broadcom lists six layers it says protect it before the RVS is ever touched: Anthropic's scale and market position, contractually obligated payments, re-leasing and redeployment of the technology, the collateral value of the technology, customer credit, and an expectation that the technology will be worth more than the RVS. Its stated aims are to meet demand for its technology, give customers the compute they need, support large AI builds, and deepen relationships with customers as they grow.

Reuters (via CNA, 27 October 04:31 SGT, which is 07:31 Sydney time) supplies the split the release leaves out: first-lien senior debt is about $43.5 billion, or 69% of the total, according to two people familiar with the matter. Reuters calls the RVS "effectively" a significant guarantee and ranks the deal among the largest debt deals of the AI buildout. It notes that Anthropic filed for a potentially record IPO the same Monday, with steep-loss and security disclosures that could test investor appetite. It recalls the earlier Apollo/Blackstone deal to finance a $35 billion expansion of Anthropic's compute under a prior Broadcom agreement, in which Broadcom's filed backstop was up to $29 billion. It also cites Moody's: Broadcom is one of the strongest large technology companies, but the risk rises if several such transactions are done in a short period to meet frontier labs' funding needs. Broadcom did not comment to Reuters.

The scope is narrow, and the honest reading needs it stated. This is a structure announcement. Pricing, maturities, gigawatts, chip generation, the second-lien investor list beyond Blackstone's committed slice, and the lease rate are all undisclosed. The shape matches the FT-reported Project North Star in [[Research/2026-10-16 - NVDA NBIS AVGO - Anthropic Offers Blackstone 10pct Yield in 60B Google TPU Financing - news]]: $60B, about $42B Broadcom-guaranteed senior, an $18B junior with Blackstone anchoring, about 1.5 GW of TPUs. Analysis, not a source claim: this looks like that package closed and upsized by about $3B, with the senior up about $1.5B. Neither the release nor Reuters uses the name, so the 10% junior coupon and 1.5 GW from the FT report should not be carried over as facts about this deal.

## Evidence

**Deal structure (26 Oct 2026)**

| Item | Figure | Provenance |
|---|---|---|
| Total financing | $63B | [3 sources: prnewswire.com, investors.broadcom.com, CNA/Reuters] |
| First lien (senior) | ~$43.5B, ~69% of total | [1×: Reuters via CNA, two people familiar] |
| Second lien (junior), implied | ~$19.5B, ~31% | [est.: $63B − $43.5B] |
| First-lien arrangers | Bank of America, Citi, Morgan Stanley | [3 sources] |
| Second lien | Blackstone sole provider of committed portion | [2 sources: prnewswire.com, CNA/Reuters]; deck says "anchor provider" |
| Assets bought | Broadcom XPU AI accelerators + networking solutions | [2 sources: prnewswire.com, investors.broadcom.com] |
| Lessee | Anthropic | [3 sources] |
| Deliveries | Starting calendar 2027 | [3 sources] |
| Pricing / tenor / GW | Not disclosed | [prnewswire.com; CNA notes breakdown not disclosed] |

**Broadcom residual value support (RVS)**

| Item | Figure | Provenance |
|---|---|---|
| RVS amount basis | Equivalent to first-lien portion | [web: prnewswire.com] |
| Trigger formula | 72.5% of outstanding lease amounts − value of racks received | [web: investors.broadcom.com] |
| Peak exposure | ~$43B, declining to zero | [web: investors.broadcom.com] |
| Amortisation | Straight-line over 5 years of lease payments (illustrative) | [web: investors.broadcom.com] |
| Cash nature | "Not a direct cash outlay" | [web: investors.broadcom.com] |
| Implied peak lease balance | ~$59B | [est.: $43B ÷ 72.5%] |
| First-lien cushion under RVS | ~3.5 pts of lease balance | [est.: 72.5% RVS level vs ~69% first-lien share; assumes lease balance ≈ financing] |

**Comparables in the vault**

| Deal | Total | Vendor support | Junior pricing | Provenance |
|---|---|---|---|---|
| Apollo-led Anthropic/Broadcom (Jun 2026, "Big Sky") | $35B | up to $29B backstop | ~8.5% (~$4.4B junior) | [CNA/Reuters for $35B/$29B; FT via vault 2026-10-16 note for 8.5%] |
| FT "Project North Star" report (16 Oct) | $60B | ~$42B Broadcom-guaranteed senior | 10% offered | [FT via vault 2026-10-16 note] |
| This deal (26 Oct) | $63B | RVS peak ~$43B | not disclosed | [3 sources] |
| SpaceX Nvidia-chip SPV (Apollo/Goldman, reported 24 Oct) | ~$40B | none disclosed | ~8.3% junior, ~7.75% secured talk | [vault 2026-10-24 note: Semafor/Bloomberg] |
| Broadcom combined peak RVS/backstop, two Anthropic deals | up to ~$72B | — | — | [est.: $29B + $43B; peaks may not coincide] |
| Vendor-support share of stack | ~83% (Jun) → ~68% (Oct) | — | — | [est.: $29B/$35B; $43B/$63B] |

## Contradiction Check
**[[Theses/NVDA - Nvidia]] — Outstanding Question "How durable is the CUDA moat as hyperscaler ASICs mature for inference?" and Risk #11 (third-party AI infrastructure financing cycle).** The thesis handles custom silicon mainly on workload portability (the CUDA vs TPU/Trainium integration-cost table) and handles financing as Nvidia's own vendor-finance seat. This deal joins the two. A non-hyperscaler lab is getting about $63B of non-Nvidia compute plus networking, and the sweetener is a balance-sheet promise from the ASIC vendor that it will absorb rack-value shortfall below 72.5% of the lease balance. That challenges the implicit view that Nvidia's $500B+ financing platforms and optional backstop are a distinctive weapon, because Broadcom now runs a committed, company-disclosed residual-value book of ~$43B peak on a single lab, against an Nvidia platform backstop (~$125B) that the thesis records as optional. The qualifiers: deliveries start in 2027, so this is not a near-term share print. If it is North Star closing, the demand was already known, and the news is that it got funded. It also says nothing about inference cost per token. Read for `$sync`: Log entry under Risk #11 / custom-silicon competitive dynamics. No conviction change (Medium).

**[[Theses/AVGO - Broadcom]] (not held) — Risks "Vendor-financing contingent liability (Oct 2026)".** The thesis carries the ~$42B North Star guarantee as "reportedly". This deal turns it into a company-disclosed RVS: peak about $43B, a 72.5% trigger and five-year straight-line amortisation. Together with the June $29B backstop, the AVGO contingent book could peak around $72B [est.] on one BB+ customer. That figure meets the Moody's caution word for word: several such transactions in a short window is when the risk rises. The [[Macro & Technology/AI Datacenter Financing Mechanism Design]] T5 point applies: vendor support is weakest exactly when it is drawn, because an Anthropic default and a rack-value collapse would come from the same AI-demand shock that hits Broadcom's own AI revenue. The thesis's Insight #5 (XPU flywheel) is supported on demand and complicated on revenue quality. The AVGO line should now record a disclosed formula rather than a reported guarantee.

**[[Theses/MRVL - Marvell Technology]] — Key Non-consensus Insight variant ("Marvell fills the alternate seat by elimination").** Analysis, not a source claim: at frontier-lab scale the custom-ASIC seat now comes with a requirement to underwrite rack residual value in the tens of billions. Broadcom (about $1.87T cap per the AVGO thesis) can write a $43B RVS. Marvell (about $194B at the August reference in its thesis) cannot do so on similar terms. That adds a capital axis to the "alternate seat" argument the thesis does not model: the second-source seat may stay open for hyperscalers who fund their own fleets (AWS Trainium, Google) and narrow for capital-light labs that need vendor credit. None of the MRVL Conviction Triggers (Google contract, Trainium 3 allocation, Celestial) fire. This is a new Outstanding Question, not a status input.

**[[Theses/NBIS - Nebius Group]] — → CLOSE leg ("NBIS funds the capex gap primarily via GPU-collateralized debt").** Read-across only. In the same week [[Research/2026-10-24 - NBIS SPCX NVDA CRWV - CoreWeave Rout Freezes Data Centre Financing Five IPOs Pulled - news]] recorded data-centre financing freezing, three banks committed about $43.5B of first lien to compute collateral. The market is open, but only for paper sitting above a vendor residual floor. NBIS's 364-day Citi secured facility ([[Research/2026-10-22 - NBIS CRWV - Nebius 3.5B Citi 364-Day Secured Facility Short Interest 20pct - news]]) has no such floor disclosed, so its term-out comparable stays the un-backstopped tape: SpaceX's ~7.75–8.3% and CoreWeave's ~15% unsecured. This adds weight to defining "primarily GPU-collateralized" before the 10 Nov print. It also suggests asking whether Nvidia's optional platform backstop is available to NBIS, since that is the only route to Broadcom-style senior pricing. No observable fires.

**[[Theses/SPCX - SpaceX]] — Insight #2 ("Demand is printed; capital recovery is not") and the open SPV-recourse question in [[Research/2026-10-24 - SPCX NVDA NBIS - SpaceX 40B Chip SPV Debt Prices Above 8pct Junior 7.75pct Secured - news]].** That note asked whether SpaceX's SPV carries a corporate guarantee as "the Broadcom/Anthropic analogue" did. Broadcom's deck now answers the analogue's half. The guarantee is a vendor RVS on rack value, set at 72.5% of the lease balance, and it covers the senior layer only. If the SpaceX SPV's final terms (expected this week) show no Nvidia RVS and no SpaceX guarantee, its secured tranche is a straight bet on chip value, and Insight #2's capital-recovery clock bites harder. If they show a SpaceX guarantee, "off-balance-sheet" is presentation, as that note said. Flag-only. The → CLOSE mechanism (D&A lives vs CSA duration) gets no observable here.

**Weak read: [[Theses/000660 - SK Hynix]].** XPUs carry HBM, so $63B of Broadcom accelerators from 2027 is memory demand whichever accelerator wins. The sources give no HBM content or supplier split, so this is colour only.

**What would break this read.** (1) Final terms showing the second lien priced near the senior, which would mean lenders see little residual risk and the RVS is cosmetic. (2) Broadcom's 10-K or 10-Q reporting the RVS fair value as immaterial, so the market keeps ignoring the contingent book. (3) Evidence that the XPUs are Google TPUs on Google Cloud, which would make this partly Google's capacity rather than an Anthropic-owned fleet and weaken the "lab-scale custom silicon outside the hyperscaler" reading.

## What to Watch
- **Broadcom FQ4 FY26 print and 10-K (expected December):** RVS disclosure, fair value of the guarantee, and whether the June $29B and this $43B peak are reported together.
- **Anthropic IPO filing (filed 26 Oct per Reuters; earlier S-1 versions in [[Research/2026-10-20 - NBIS NVDA AVGO - Anthropic Updated S-1 80p7B Half-Year Loss 750B Compute Tab - news]]):** lease schedule for the SPV, whether this is the North Star facility, gigawatts, and the lease rate. That is the transmission from structure to unit economics.
- **Second-lien syndication:** Blackstone holds only the "committed portion". Pricing on the rest will be the first clean read of junior AI-lease credit after the CoreWeave rout.
- **SpaceX SPV final terms (this week):** whether any vendor or parent support appears. That sets SPCX's place between Broadcom-backed and CoreWeave-style paper.
- **Moody's / KBRA on Broadcom:** any outlook change on a growing contingent book is the market signal that vendor-financed custom silicon has a limit.

## Source Excerpts
> "Broadcom is providing residual value support to the SPV for the amount equivalent to the first lien portion of the financing." — PR Newswire release, 26 Oct 2026 [web: prnewswire.com]

> "Potential liability is any difference between 72.5% of the outstanding amounts owed on the lease and the value of the AI racks received. Peak exposure expected to be $43 billion and decline to zero. RVS is not a direct cash outlay." — Broadcom transaction summary [web: investors.broadcom.com]

> "This validates that there is capital available to finance such growth and that Broadcom is uniquely positioned to enable it." — Hock Tan, Broadcom CEO, in the release [web: prnewswire.com]

> "The size of the first lien loans or senior debt is about $43.5 billion, according to two sources familiar with the matter, or 69 per cent of total financing." — Reuters via CNA [1×: Reuters via channelnewsasia.com]

> "Moody's described Broadcom as one of the strongest large technology companies, it warned that the risk would increase if multiple transactions were undertaken over a short period to meet the sizable funding needs of frontier AI labs." — Reuters via CNA [1×: Reuters via channelnewsasia.com]
