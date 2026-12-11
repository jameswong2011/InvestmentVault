---
date: 2026-12-11
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---

# Insight Surface Scan, 2026-12-11 (section-targeted, unscoped, active-book focus, incremental vs 9 Dec)

## Thesis Delta

The book did not change: the Holdings table still carries seven rows (000660, NBIS, ANT and the BTC short at Full; NET, PANW and MRVL at Medium), but its marks are the 8 Dec 09:06 FMP refresh, so every price in this note that is not quoted from the 11 Dec Trade Report is three days stale. Ten news notes were filed by the 11 Dec 17:00 sync (Fed hike, Delaware recap ruling, RBC on SK hynix NAND, Bank of Korea ₩363T, classical ECC attack, Marvell 'like $33B', Nscale Monarch pause, Meta take-or-pay backstop, Nebius 'no Nvidia guarantees', CVE-2026-0342), each logged at conviction unchanged. What the sync did not file matters more: Broadcom's Q4 (10 Dec AEDT) sits only in [[Daily Intel/2026-12-11 - News Brief]], and its CFO disclosure that guarantees covering lease-end hardware value shortfalls rise from $1.5B (1 Nov) to about $50B by fiscal year-end 2027, roughly 1.1× FY26 free cash flow, lands directly on the ~$161.2B of Broadcom TPU finance leases inside [[Theses/ANT - Anthropic]]'s non-cancellable base load, a week in which the vault also recorded that Nscale's Nvidia guarantee never closed and that Nebius has no Nvidia backstop at all. That is the new top opportunity, and the first time [G-4] (Perez) has fired in four scans.

Catalyst outcomes since 9 Dec:

| Event (AEDT) | Landed in vault? | Where | Read for the book |
|---|---|---|---|
| FOMC + SEP, Thu 10 Dec 06:00 | Yes | [[Research/2026-12-09 - MACRO BTC NBIS - Federal Reserve Lifts Key Rate a Quarter Point - news]]; BTC-CRYPTO and NBIS Logs | Hike to ~4.1%, 4.6% end-2027 median: supports the BTC short's liquidity leg; raises the cost of every non-prepayment dollar in NBIS's 2027 stack; scored by no trigger because BTC-CRYPTO has none |
| AVGO Q4 call, Thu 10 Dec 09:00 | Daily Intel only, no Research note | News Brief 11 Dec items (AI semis $22.3B +245%, FQ1 AI guide $26.0B, FY27 AI outlook $125B from $115B, 2028 AI DC outlook trimmed, guarantees $1.5B → ~$50B, Anthropic and OpenAI the two largest 2027 customers) | Opportunity #1 (ANT, NBIS) and #4 (MRVL Google leg) |
| NET Barclays, Thu 10 Dec 04:20 | Quartr Brief 10 Dec only | event 821546 | Q4 GAAP profitability first time; SASE 'one of its highest-margin products'; no Triggers yet |
| MRVL Barclays, 10 Dec | Quartr Brief 10 Dec only | event 826605 | FY28 $22B+, custom ×2 in 2027 and ×3 in 2028, scale-up optics $0 → $1B run-rate in CY27, shipping to Nvidia |
| PANW AGM, Wed 9 Dec 06:00 | Quartr Brief 9 Dec only (unverified summary) | event 790069 | Equity-plan reserve increase approved; still no Research note |
| PANW Barclays, Fri 11 Dec 07:15 | Quartr Brief 11 Dec only | event 807348 | Chronosphere >$1B ARR by quarter-end; firewall growth >10%; SASE traffic 9× with paid overages enforced; 'encryption breaks on regular compute within 6–9 months' |
| ANT index announcements, after US close Fri 11 Dec | Not yet (lands ~Sat 12 Dec morning AEDT) | News Brief 11 Dec tags T-4 lock-up, T-10 reconstitution | Opportunity #1 |

No conviction or status field was changed by this scan.

## Summary

**ACTIONABLE: yes.** Broadcom has just told the market it will stand behind ~$50B of AI hardware residual value within a year, its two largest 2027 customers are Anthropic and OpenAI, and Anthropic's own S-1/A carries ~$161.2B of Broadcom TPU finance leases secured on that equipment, so a Full position whose variant insight rests on the base load being solid now depends on a supplier balance sheet the thesis has never examined, four days before the 303M-share lock-up step (15 Dec) and with index news due Saturday morning. The BTC short remains the one Full position with no written rules after its only catalyst in the window (FOMC) came and went unscored.

| # | Opportunity | Book names | Status vs 9 Dec | Impact | Next skill | Deadline (AEDT) |
|---|---|---|---|---|---|---|
| 1 | Vendor guarantees become the marginal financier of AI compute: Broadcom ~$50B lease-end guarantees under ANT's TPU base load; Nvidia's never came for Nscale; none exists for NBIS | ANT (Full), NBIS (Full) | **NEW** (absorbs 9 Dec #2) | High | `$ingest` AVGO Q4 FY26 primary → `$stress-test ANT` (NBIS leg) | ANT index news Sat 12 Dec AM; lock-up Tue 15 Dec; ORCL Tue 15 Dec 09:00 |
| 2 | BTC short: the FOMC passed unscored; three supportive datapoints in three days is the cue to disconfirm | BTC short (Full) | **CARRY, new evidence** | High | `$deepen BTC-CRYPTO` (Triggers; long/short framing) | Before the next macro print; no dated BTC event in window |
| 3 | NET: recap blocked on a second ground, and the President sold 26% of her holding the next day | NET (Medium) | **NEW** (absorbs 9 Dec #5) | Medium | `$transcript NET --event 821546` → `$deepen NET` (first Triggers) | Delaware Supreme Court ruling (undated) |
| 4 | MRVL says custom triples in 2028 while Broadcom trims 2028; same customers, opposite slopes | MRVL (Medium) | **CARRY, reframed** | Medium | `$ingest` Q3 FY27 → `$transcript MRVL --event 826605` | MU Fri 18 Dec ~08:00 (read-through) |
| 5 | PANW: growth claims at Barclays are acquisition-inclusive again; print and AGM still unfiled | PANW (Medium) | **CARRY, new Barclays facts** | Medium-Low | `$transcript PANW --event 807348` + `$ingest` FQ1 FY27 → `$deepen PANW` | Older-train CVE patches Wed 16 Dec |
| 6 | 000660: +13.9% vs SMH on the week; Bank of Korea turns payout into policy | 000660 (Full) | **CARRY** | Medium | `$stress-test 000660` | MU FQ1 Fri 18 Dec ~08:00 |

## Opportunities

### 1. Vendor guarantees are becoming the marginal financier of AI compute, and the two Full longs sit on opposite sides of it

- **Topic:** Who carries the residual-value risk on Anthropic's custom-silicon base load, and what it means that the only neocloud the book owns has no vendor support at all.
- **Why now:** Broadcom's CFO (Q4, 10 Dec AEDT) expects guarantee exposure on lease-end hardware value shortfalls to rise from $1.5B on 1 Nov to about $50B by fiscal year-end 2027, roughly 1.1× FY26 free cash flow, and calls the expected payout negligible; Hock Tan expects Anthropic and OpenAI to be the two largest customers in 2027 and both to 'outgrow the support Broadcom is providing'. ANT index announcements arrive after the US close today (Sat 12 Dec morning AEDT), the 303M-share lock-up step opens Tue 15 Dec, and ORCL reports Tue 15 Dec 09:00.
- **Vault connection:** (a) [[Theses/ANT - Anthropic]] Key Non-consensus Insight on the compute barbell: base load includes 'Broadcom TPU finance leases of ~$161.2B secured on the equipment with Anthropic PBC's guarantee and cross-defaults', and Broadcom put $1B into the Class N placement; the insight's consequence is that a demand shortfall reaches GPU rental prices before solvency, which assumes the TPU tier is unconditional. (b) [[Daily Intel/2026-12-11 - News Brief]] Broadcom items: guarantees $1.5B → ~$50B; 2028 AI data-centre outlook trimmed (Benzinga headline only). (c) [[Research/2026-12-10 - NBIS ANT - Nscale and Anyscale End Acquisition Talks Construction Paused at Anthropic Monarch Campus - news]]: Nscale's financing stack failed partly because an Nvidia guarantee never closed; ANT can terminate if funding or delivery slips. (d) [[Research/2026-12-10 - NBIS NVDA - Nebius IR Head on Nvidia No Guarantees Backstop Revenue Share - news]]: Nebius has no guarantee, backstop or revenue share. (e) [[Research/2026-12-10 - NBIS META CRWV - Meta Deal Up to 27 Billion Over 5 Years Bigger Than Microsoft - news]]: NBIS's backstop comes from the customer (Meta's $15B take-or-pay on unsold capacity), not the vendor. Put together, the residual value of AI hardware is now held on three kinds of balance sheet (the lab via cross-defaults, the vendor via guarantees, the customer via take-or-pay), and the book is long both the lab that benefits from vendor support and the neocloud that refused it.
- **Model trigger:** [G-4] Perez (vendor financing of customers is a late-installation signature; Lucent and Nortel carried customer credit into 2000–01), run adversarially with [G-10] base rate; [G-3] reflexivity (guarantee capacity scales with Broadcom's own equity value and FCF); Value Layer §2 (whether the custom-silicon layer is a monopoly or is renting its demand with balance sheet). Agreement between [G-4] and [G-3] here is the disconfirm cue: Broadcom earns ~$15.7B a quarter, just authorised a $20B buyback, and $50B against ~$45B of annual FCF is not Lucent's ratio of vendor credit to a shrinking revenue base.
- **Falsifier:** Broadcom's 10-K shows the guarantees cover third-party lessors on programmes other than Anthropic's TPU leases, or carry caps and first-loss layers that keep realistic exposure under one quarter of FCF; either makes this a footnote rather than a load-bearing support under ANT's base load.
- **Priced-in check:** genuinely non-consensus for the vault and partially for the market. AVGO rose 4–5% on the print, so the tape read the guarantee as noise; [[Sectors/Neoclouds & GPU-as-a-Service]] heuristics price neocloud funding stress, but no sector heuristic names vendor residual-value guarantees as a funding channel.
- **Expected impact:** High. Two Full positions, one still `draft`.
- **Suggested approach:** `$ingest` the Broadcom Q4 FY26 release and call (primary; the AVGO thesis is not in the book, so this is a source-filing step) → `$stress-test ANT` with three questions: whether the ~$161.2B TPU leases sit with lessors covered by the Broadcom guarantee; what a 30% TPU residual-value haircut does to the base-load true-ups; and whether ANT's 'demand shortfall hits GPU prices first' sequencing survives if Broadcom tightens support. Fold the NBIS contrast in as the control case (customer backstop vs vendor backstop). The 9 Dec list-vs-contract pricing question carries inside this run.

### 2. The BTC short passed its only catalyst without a rule, and three supportive datapoints in three days is the cue to disconfirm

- **Topic:** Write `## Conviction Triggers` for the short as held, and reconcile the April long framing (`active / medium`) with a Full short.
- **Why now:** The FOMC (Thu 10 Dec 06:00 AEDT) delivered a hike to ~4.1% with a 4.6% end-2027 median, which falsifies the thesis's own 'Fed rate cuts, 100bps through 2026' Catalysts row; Anthropic priced an AI-found classical attack on elliptic-curve cryptography at hundreds of millions to billions of dollars; and PANW told Barclays (11 Dec, unverified Quartr summary) that current encryption could break on regular compute within 6–9 months. All three were logged as 'supports the short', none could be scored.
- **Vault connection:** (a) [[Research/2026-12-09 - MACRO BTC NBIS - Federal Reserve Lifts Key Rate a Quarter Point - news]]. (b) [[Research/2026-12-10 - BTC ANT - No Quantum Computer Needed Anthropic Puts Price-Tag on AI-Found Encryption Attack - news]]: affected curves undisclosed; secp256k1 not confirmed. (c) [[Daily Intel/2026-12-11 - Quartr Brief]] PANW section. (d) Extractor on [[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]]: 'missing sections: Conviction Triggers'. (e) Story logs: Bitcoin scored ≥8 on 4 of 30 days (3 on 9 Dec); `x-btc` still `paused`.
- **Model trigger:** [G-10] base rate (a Full short opened after −47% YoY has to survive counter-rallies of +20–40%); [G-9] loss asymmetry (the old $120–150K bull range is +151% to +214% from the stale $47,748 mark); the agreement of macro, cryptographic and vendor-commentary datapoints is the READING PROTOCOL trigger to hunt the squeeze case, not to add.
- **Falsifier:** sustained coin-denominated net ETF creations through the hiking cycle, or a named curve list from the Anthropic work that excludes secp256k1; either means the confidence channel is not driving price.
- **Priced-in check:** partially priced; [[Sectors/Blockchain & Stablecoins]] heuristics carry ETF outflows and the failed CLARITY cloture. The classical-compute timing claim is non-consensus and unverified.
- **Expected impact:** High.
- **Suggested approach:** `$deepen BTC-CRYPTO`: HIGH/LOW/CLOSE for the short keyed to custody and insurance terms, coin-denominated net creations, a curve disclosure, and a squeeze level; rewrite the falsified Fed-cuts row. Propose re-enabling `x-btc`.

### 3. Cloudflare: the recap is blocked on a second ground, and the President sold 26% of her holding the next day

- **Topic:** Whether founder control at NET is now eroding by selling rather than being preserved by structure, and what that does to the [MC-2] case the thesis leans on.
- **Why now:** On 9 Dec Vice Chancellor Laster granted a permanent injunction on the charter's Two-Thirds Provision, so the Class C / New Preferred recap needs a second appellate reversal or a two-thirds vote that non-founder holders gave only ~16–18% support in June; on 10 Dec Michelle Zatlyn (director, President) sold $35.6M, 26% of her holding ([[Daily Intel/2026-12-11 - Trade Report]]). The 9 Dec R2 +23% price rise and PANW's 11 Dec statement that it is enforcing paid SASE overages at 9× traffic both say the agentic traffic wave is now being monetised by price, which reframes the 9 Dec cost-wedge question rather than answering it.
- **Vault connection:** (a) [[Research/2026-12-09 - NET - Delaware Court Blocks Cloudflare Stock Restructuring Plan - news]]: founders stay on Class B rules, 'under which selling erodes control'; founders at 50.3% of voting power. (b) Trade Report 11 Dec insider row (Zatlyn, 26%). (c) [[Theses/NET - Cloudflare]] Mental Models [MC-2] entry: 'dual-class 50.3% vote preserved via June 2026 Series FF recap; 0 open-market buys', now superseded. (d) [[Daily Intel/2026-12-10 - Quartr Brief]] NET Barclays: Q4 GAAP profitability for the first time; pool-of-funds contracts growing.
- **Model trigger:** Management & Culture [MC-2] (incentive duration and ownership; first fire of this lens across the last three scans); [G-6] pricing power (R2 and SASE overages as a test of whether the edge can price).
- **Falsifier:** the Form 4 shows a 10b5-1 plan adopted before the June vote and the founders' combined voting power stays at or above 50% after the sale; then the sale is liquidity, not a control signal.
- **Priced-in check:** partially priced. The stock was +23.3% over 1M in the stale table; the market has treated the recap as a governance sideshow, and no sector heuristic in [[Sectors/Cybersecurity]] prices founder-vote decay.
- **Expected impact:** Medium.
- **Suggested approach:** `$transcript NET --event 821546` → `$deepen NET` to write the first Triggers section (founder voting power below 50%, net retention, cash margin after R2 pricing), and pull the Zatlyn Form 4 for plan date and post-sale voting power.

### 4. Marvell says custom triples in 2028 while Broadcom trims 2028; the same customers cannot support both slopes

- **Topic:** Reconcile Marvell's 2028 custom-silicon trajectory with Broadcom's trimmed 2028 AI data-centre outlook and the neocloud capex cut.
- **Why now:** At Barclays (10 Dec) Marvell raised its FY28 outlook to $22B+, said custom doubles in 2027 and triples in 2028, and put scale-up optics at a $1B run-rate in CY27 with shipments to Nvidia under way; a day later Broadcom raised FY27 AI revenue to $125B but trimmed 2028, said XPU customers grow from three in production to all five by 2028–29, and Citi said 'Google demand is increasing' (headline only).
- **Vault connection:** (a) [[Daily Intel/2026-12-10 - Quartr Brief]] MRVL section. (b) [[Daily Intel/2026-12-11 - News Brief]] Broadcom items. (c) [[Research/2026-12-10 - MRVL LITE - Marvell CEO Says Combined Company Like 33 Billion for 2027 Up From 26 Billion - news]]: 'like $33B' is consensus arithmetic; Bloomberg Intelligence cut 2027–2030 neocloud capex to $754.8B from $1.27T. (d) [[Theses/MRVL - Marvell Technology]] LOW leg on Google signing Broadcom-exclusive, and the Q3 FY27 figures still sitting in Key Metrics with no earnings note behind them.
- **Model trigger:** Industry #10 (anchor-customer concentration as a binary survival test); [G-13] expectations (the stock was −37.6% over 3M, pricing the 2028 slope, not 2027).
- **Falsifier:** Marvell names a 2028 programme ramp (customer, node, or tape-out date) on the transcript, which would make the tripling customer-specific rather than market-dependent and leave Broadcom's trim irrelevant to it.
- **Priced-in check:** partially priced; [[Sectors/Custom Silicon & Networking Semiconductors]] heuristics already treat Marvell as the second-source seat, so the market discounts the 2028 claim.
- **Expected impact:** Medium.
- **Suggested approach:** `$ingest` Q3 FY27 (release + deck) → `$transcript MRVL --event 826605` in one pass with the Broadcom Q4 note from #1, so the Google leg is scored against both vendors' words.

### 5. PANW: the Barclays growth claims are acquisition-inclusive again, and nothing primary is on file

- **Topic:** Organic growth net of acquisitions, and whether PANW's monetisation of agentic traffic is pricing power or overage billing.
- **Why now:** At Barclays (11 Dec 07:15 AEDT) PANW said Chronosphere will exceed $1B ARR by quarter-end, CyberArk operating margin rose from ~18% to ~27–28% in nine months, firewall market growth now exceeds 10%, and SASE overages are being enforced; CVE-2026-0342 patches for older trains are due Wed 16 Dec.
- **Vault connection:** (a) [[Daily Intel/2026-12-11 - Quartr Brief]] PANW section. (b) [[Research/2026-12-10 - PANW - PAN-OS SAML Flaw CVE-2026-0342 Under Active Exploitation Attempts - news]]. (c) [[Theses/PANW - Palo Alto Networks]]: NGS ARR $9.73bn includes acquisitions; no Triggers section; no earnings note ever filed. (d) [[Daily Intel/2026-12-09 - Quartr Brief]] AGM: equity-plan reserve increase approved.
- **Model trigger:** [G-8] capital allocation (Chronosphere, CyberArk and the pending Applied Compute deal are all bought growth); [G-13] expectations.
- **Falsifier:** organic NGS ARR growth of 20% or more with acquisitions stripped out at the 16 Feb print.
- **Priced-in check:** consensus; +37.6% over 1M in the stale table, and the 'rising threat, rising spend' story is the market's own.
- **Expected impact:** Medium-Low.
- **Suggested approach:** `$transcript PANW --event 807348` + `$transcript PANW --event 790069` + `$ingest` FQ1 FY27 → `$deepen PANW` (Triggers on organic ARR, dilution per share, gross-margin recovery).

### 6. 000660 (carry, not ranked into the top five)

The week's tape moved for the position: 000660 rose 13.9% against SMH (beta-adjusted, Trade Report 11 Dec) alongside Micron +10.4%, the Bank of Korea put Samsung and SK hynix unspent 2026 cash at a record ₩363T and called low payouts structural ([[Research/2026-12-10 - 000660 - Bank of Korea Says Samsung and SK Hynix on Track for Record 363 Trillion Won Unspent Cash - news]]), RBC relayed that China NAND weakness is consumer and spot ([[Research/2026-12-09 - 000660 - RBC Says SK Hynix Chinese NAND Weakness Contained to Consumer and Spot - news]]) against a November NAND contract print of about −8%, and Counterpoint lowered its HBM share estimate (Trade Report, unfiled). Industry #3 and #18 still frame it: the payout floor is a structure argument applied to a cycle stock, and the late-January capex plan against ~₩62.4T is the test. Falsifier unchanged: Q1 2027 DRAM contract increases holding near Q4's ~20%. Next: `$stress-test 000660` after MU (Fri 18 Dec ~08:00 AEDT).

## Unchanged since 9 Dec

- No conviction or status change on any book thesis: 000660 `active / low`, NBIS `active / medium`, BTC-CRYPTO `active / medium`, ANT `draft / medium`, NET, PANW and MRVL `active / medium`.
- NET, PANW and BTC-CRYPTO still lack `## Conviction Triggers` (extractor flags all three).
- Shared cryptanalytic factor across ANT long, BTC short, NET and PANW: this week added two more datapoints on the same factor (Anthropic ECC pricing, PANW's 6–9 month claim) and no hedge analysis.
- PQC hardware-replacement layer (Infineon, NXP, Lattice, Aspeed) still uncovered, and PANW's Barclays comment that older firewalls, routers and switches may need replacing strengthens the case for a note.

## Attention (book only, 9 Dec 19:00 → 11 Dec)

| Name | New Research notes | Story-log days ≥8 (30d) | Read |
|---|---|---|---|
| NBIS | 3 (Monarch, Meta backstop, no Nvidia backstop) + Fed | 27 | Proportionate |
| 000660 | 2 (RBC, BOK) | 29 | High attention, low conviction, Full: mismatch persists |
| ANT | 2 shared (Monarch, ECC) | 27 | Broadcom guarantee unfiled |
| MRVL | 1 (CEO 'like $33B') | 20 | Barclays and Q3 still unfiled |
| NET | 1 (Delaware) | 14 | Insider sale unfiled |
| PANW | 1 (CVE) | 16 | AGM and Barclays unfiled; no print ever filed |
| BTC short | 2 shared (Fed, ECC) | 4 | Better than 9 Dec, still the weakest coverage on a Full position |

## Catalyst skim (light; `_catalyst.md` 2026-12-06 + thesis Catalysts + Quartr Briefs 10–11 Dec; no rebuild)

| Date (AEDT) | Event | Book relevance |
|---|---|---|
| Sat 12 Dec, morning (after US close Fri 11 Dec) | ANT Nasdaq-100 fast entry / Russell 1000 announcements | #1 |
| Tue 15 Dec 09:00 | ORCL Q2 FY27 call | #1 (NBIS, ANT compute read-through) |
| Tue 15 Dec | ANT first lock-up step, 303M shares | #1 |
| Wed 16 Dec | PAN-OS patches for older maintenance trains (CVE-2026-0342) | #5 |
| Fri 18 Dec ~08:00 (17 Dec US after close) | MU FQ1 (company-confirmed; `_catalyst.md` still shows FMP 23 Dec) | #6, #4 |
| Tue 22 Dec ~01:30 (Mon 21 Dec US open) | ANT Nasdaq-100 inclusion effective | #1 |
| Late Jan 2027 | 000660 Q4 and 2027 capex plan | #6 |
| Q1 2027 | Nscale Monarch financing close; SpaceXAI non-cancellable window lapses (Jan/Mar) | #1 |

## Trigger utilisation

| Lens | Fired on | Read |
|---|---|---|
| [G-4] Perez | #1 | **First fire** after three scans as the named blind spot; run against [G-10] rather than alongside it |
| [G-3] reflexivity | #1 | Vendor guarantee capacity tied to vendor equity and FCF |
| [G-10] base rate | #1, #2 | Adversarial on both Full-position ideas |
| [G-9] loss asymmetry | #2 | Short squeeze maths on stale marks |
| [G-6] pricing power | #3 | Agentic traffic monetised by price (R2, SASE overages) |
| [G-8] capital allocation | #5 | Bought growth |
| [G-13] expectations | #4, #5 | Narrower than 9 Dec (fired on three ideas then) |
| Management & Culture [MC-2] | #3 | **First fire** of the lens in recent scans |
| Industry #10 / #3 / #18 | #4, #6 | Anchor customer; cycle vs structure |
| Value Layer §2 | #1 | Custom-silicon layer renting demand with balance sheet |
| Never fired | [G-7], [G-12], [G-14], Automation & AI Readiness | [G-14] (Jevons) is the obvious omission: SASE traffic 9× and agent>human traffic are a Jevons test nobody in the vault is running |

## Registry drift

Story logs 13 Nov–11 Dec (30 files), days with a ≥8 story: SK hynix 29, Broadcom 28, Anthropic 27, Nebius 27, Marvell 20, Palo Alto 16, Cloudflare 14, Bitcoin 4; 'guarantee/backstop' appears in ≥8 stories on 16 of 30 days.

| Proposal | Row | Anchor | Reason |
|---|---|---|---|
| Add | `ai-rvg` · ("residual value guarantee" OR "lease-end" OR "hardware value shortfall" OR "capacity backstop") AND (Broadcom OR Nvidia OR TPU OR GPU) · expires 2027-06-30 | [[Theses/ANT - Anthropic]], [[Theses/NBIS - Nebius Group]] | Subject recurs on 16/30 days with no thesis-anchored row; feeds #1 |
| Re-enable | `x-btc` (paused since 2026-07-26) | [[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]] | Full short, 4/30 days of coverage |
| Carry | 8 Dec proposals (`btc-ecc-pqc`, `ant-supply`, `gpu-contract-price`) | | Not actioned |

Proposals only; `_watchers.md` untouched.

## Coverage gaps

⚠️ Quartr unavailable to this run; the GICS blind-spot census was skipped.

## Hygiene

- Vault-wide lock acquired via `vault_lock.py` at Step 0 and released at the end; no `.rename_incomplete.*` markers.
- Holdings table marks are 8 Dec 09:06 (FMP); not refreshed for three days.
- `_catalyst.md` dated 2026-12-06; MU still on FMP 23 Dec.
- AVGO Q4, NET/MRVL/PANW Barclays and the PANW AGM are in Daily Intel only, with no Research notes.
- `_followups.md` Open is at 124 entries after this run, far above the 50 soft cap.
- `_hot.md` is above the 8,000-word soft cap (see run report).
- No conviction or status changes. No Grok Build queue items.

> **Graph update deferred**: run `$graph last` to register this note.
