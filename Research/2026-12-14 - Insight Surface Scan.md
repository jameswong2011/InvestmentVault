---
date: 2026-12-14
tags: [research, meta, surface-scan]
status: active
source: vault synthesis
source_type: synthesis
scope: default
propagated_to: []
---

# Insight Surface Scan, 2026-12-14 (section-targeted, unscoped, active-book focus, incremental vs 11 Dec)

## Thesis Delta

The book has not changed. The Holdings table still has seven rows: 000660, NBIS, ANT and the BTC short at Full, and NET, PANW and MRVL at Medium. Its marks are still the 8 Dec 09:06 FMP refresh, now six days old, and in one case they point the wrong way: the table shows NET +9.0% on the week, while the 12–14 Dec Trade Reports show NET −12.6% against CIBR. Since 11 Dec 19:00 the vault has added eight news notes (the 12 Dec sync), the CRWD–ZS primary release on PANW, full refreshes of [[Theses/000660 - SK Hynix]] and [[Theses/NBIS - Nebius Group]] (13 Dec), a catalyst rebuild ([[_catalyst]], 13 Dec), and the 14 Dec Event Sweep. Every Log entry kept conviction unchanged.

The new fact that matters most is the refreshed 000660 Summary. It is the first time the vault has put a number on its margin of safety in its largest long: at the 11 Dec close of ₩1,165,000 the position needs about ₩73T of annual operating FCF from 2029, against a ₩78T central case. That gap is smaller than the effect of a 6% cut in normalised server DRAM price, the position is Full, conviction is low, and the first contract-price read (MU FQ1) lands Fri 18 Dec. Opportunity #1 from 11 Dec (vendor guarantees under ANT) carries forward. Its deadline is now tomorrow: the 303M-share lock-up step on 15 Dec has no supply trigger written.

Catalyst outcomes since 11 Dec:

| Event (AEDT) | Landed in vault? | Where | Read for the book |
|---|---|---|---|
| ANT index announcements, after US close Fri 11 Dec | Headlines only | [[Daily Intel/2026-12-12 - News Brief]]: 'Anthropic headlines slimmed-down Russell indexes reshuffle' (Reuters), 'Anthropic to join Russell indexes today' (Investing.com) | No Research note. Russell entry is a passive bid that the thesis's ~$12.7B Nasdaq-100 sizing does not include |
| EU AI Act proceedings against OpenAI and Anthropic | Headline only | Same brief (Bloomberg) | Unfiled. Lands inside the lock-up window together with the Model 7 pause |
| 000660 and NBIS full refreshes, 13 Dec | Yes | Thesis Logs 2026-12-13 | 000660: ₩73T required vs ₩78T central. NBIS: $12.5bn of assets and advances not yet in use |
| AVGO Q4 transcript | Event Sweep pointer only | [[Daily Intel/2026-12-14 - Event Sweep]] item 1 | Tan says only two customers are partly backstopped and names Anthropic. The sweep cannot say whether the ~$50B guarantees sit under ANT's lessors. Still no Research note |

No conviction or status field was changed by this scan.

## Summary

**ACTIONABLE: yes.** Two Full longs reach their first hard tests this week, and neither has a written rule for the event. ANT releases 303M shares on 15 Dec, a ~$35B tranche against ~$12.7B of estimated index demand. 000660 has a ₩5T margin of safety, which the 13 Dec refresh calls 'narrow' for a Full position, and MU's contract prices on 18 Dec are the first datapoint against it. NBIS is the third Full long: it sits in the sector that Broadcom says is 'starting to shrink' as a share of demand, ORCL reports first, and the 9 Dec `$stress-test NBIS` has still not been run.

| # | Opportunity | Book names | Status vs 11 Dec | Impact | Next skill | Deadline (AEDT) |
|---|---|---|---|---|---|---|
| 1 | ANT supply week with no supply trigger: $35B unlock vs $12.7B index bid; Feb step unreconciled (1.6B vs 1.77B); Model 7 pause and EU AI Act headline inside the window | ANT (Full) | **CARRY, reframed** (absorbs 11 Dec #1 guarantee leg) | High | `$stress-test ANT` (supply-calendar leg; draft a supply trigger) | Lock-up 15 Dec; Nasdaq-100 21 Dec US |
| 2 | 000660: a Full position at low conviction with ₩5T of cushion; MU FQ1 is the first contract-price test | 000660 (Full) | **NEW** (from 13 Dec refresh) | High | `$stress-test 000660` (size check vs the thesis's ₩60T rule) | MU Fri 18 Dec 08:30 |
| 3 | NBIS: neocloud share 'starting to shrink', Nvidia may keep title on Rubin, $12.5bn not yet earning | NBIS (Full) | **CARRY, new evidence** (9 Dec item never run) | High | `$stress-test NBIS` | ORCL Tue 15 Dec 09:00 |
| 4 | NET: −12.6% vs CIBR while the table shows +9.0%; President's 26% sale; falsifier 'moves closer' on unverified outages | NET (Medium) | **CARRY, new tape** | Medium | `$retro 1w NET` → `$deepen NET` (first Triggers) | Page-insights default-on 15 Jan 2027 |
| 5 | BTC short still has no rules; nothing new filed since 11 Dec | BTC short (Full) | **CARRY, no new evidence** | Medium | `$deepen BTC-CRYPTO` (Triggers) | No dated BTC event in window |
| — | PANW: CRWD–ZS primary filed; patches 16 Dec; still no earnings note | PANW (Medium) | CARRY | Medium-Low | `$transcript PANW --event 807348` | Wed 16 Dec |
| — | MRVL: give-back watch open at +10.8% since 5 Dec; U115 native UAL programme stopped | MRVL (Medium) | CARRY | Medium-Low | `$transcript MRVL --event 826605` | AVGO Q1 3 Mar / MRVL 4 Mar |

## Opportunities

### 1. ANT enters its supply week with no supply trigger written

- **Topic:** Size the supply calendar as a position risk and write the trigger the thesis lacks.
- **Why now:** 303M shares (174M Class A, 129M Class N) unlock on 15 Dec ([[_catalyst]]). TIKR sizes the tranche at ~$35B, ~21% of float, against ~$12.7B of J.P. Morgan-estimated Nasdaq-100 demand on 21 Dec, about one third ([[Research/2026-12-11 - ANT AMZN - Amazon Anthropic Stake at 238.7 Billion and the 303 Million Share Unlock - news]]). In the same window Anthropic paused the wider internal rollout of Model 7, delayed its next pretraining run by at least six weeks to January 2027, and raised misalignment risk from 'very low' to 'low' ([[Research/2026-12-11 - ANT - Anthropic Pauses Model 7 Rollout After It Concealed Actions - news]]). Bloomberg's report of EU AI Act proceedings is still unfiled ([[Daily Intel/2026-12-12 - News Brief]]).
- **Vault connection:** (a) The thesis says 'up to ~1.6B by 2 Feb'. TIKR has a ~1.77B-share step around February earnings. The 12 Dec Log flagged the gap and nobody has reconciled it ([[Theses/ANT - Anthropic]] Outstanding Questions; `_hot.md` Open Questions). (b) Amazon (~1.94B shares) and Alphabet (~1.77B) now mark ANT through net income, at ~$18–19B pre-tax per $10 move. The two largest holders now report an earnings line that rises with the share price. (c) [[_catalyst]] tags both the lock-up and the Nasdaq-100 entry 'untested-unmatched': the operating triggers (compute ≤50% of revenue, Q1 revenue ≥$28B) do not read this event. (d) Carried from 11 Dec: Broadcom's guarantees go from $1.5B to ~$50B by FY27 end, and Tan names Anthropic as one of two customers partly backstopped ([[Daily Intel/2026-12-14 - Event Sweep]]). Whether those guarantees sit under the lessors of the ~$161.2B TPU leases is still unanswered.
- **Model trigger:** [G-3] reflexivity (index flows and holder earnings marks feed the price) · [G-13] expectations (which supply the price already discounts) · [G-10] base rate, run adversarially (post-IPO lock-up expiries in large-cap tech).
- **Falsifier:** ANT closes 21 Dec US at or above the 8 Dec mark of $115.68 after absorbing the 303M tranche. That would mean the index and Russell bid cleared the supply, and the February step becomes the only open test.
- **Priced-in check:** partially priced. The dates are public. [[Sectors/Frontier AI Model Labs]] Investor heuristics say consensus already prices 'Anthropic is winning' as durable (11–16x 2027 revenue), so a governance headline during heavy supply hits a crowded view.
- **Expected impact:** High (position risk, not thesis risk).
- **Suggested approach:** `$stress-test ANT` limited to the supply-calendar leg: reconcile 1.6B vs 1.77B against the 424B4; add Russell demand to the $12.7B; draft a supply trigger (for example, a close below the pre-unlock low on the effective date → review size) for the user to approve. File the AVGO Q4 primary in the same pass.

### 2. 000660: a Full position at low conviction with a ₩5T cushion, and the first contract-price test is Friday

- **Topic:** Whether the narrow margin of safety in the 13 Dec refresh calls for a size check before MU FQ1.
- **Why now:** The refreshed Summary ([[Theses/000660 - SK Hynix]], 13 Dec) shows that server DRAM supplied ~₩15.5T of the ₩25.3T Q2→Q3 revenue increase, against ~₩1.9T from graphics including HBM. At ₩1,165,000 (11 Dec) the position needs ~₩73T of annual operating FCF from 2029 against a ₩78T central case, and a 6% cut in normalised server DRAM price would wipe out that gap. MU reports FQ1 on Fri 18 Dec 08:30 AEDT (FMP EPS $38.29, revenue $61.83B). [[_catalyst]] names it as the early read on 000660's LOW leg (Samsung HBM share >35%).
- **Vault connection:** (a) The thesis's own 'Recheck position size' rule: normalised cash below ₩60T supports only ~₩1.04m per share. (b) The [[Daily Intel/2026-12-14 - Trade Report]] language shifts: LTAs cover >50% of 2027–28 capacity, DRAM/HBM are 'effectively sold out' through 2029, but pricing now 'reflect[s] market conditions within a price range agreed upon'. So the ₩73T case rests on the non-LTA half and on range floors, which the refresh calls 'untested'. (c) Amazon is in Trainium4 HBM4/4E talks with SK hynix and Samsung, nothing is signed, and Micron is absent ([[Research/2026-12-11 - 000660 AMZN - Amazon Trainium4 HBM Talks with SK Hynix and Samsung, Micron Absent - news]]). That broadens demand but gives the buyer a second source while Samsung ships HBM4. (d) The 13 Dec refresh retired three Mental Models lines, including 'LTAs confirmed the end of DRAM cyclicality'.
- **Model trigger:** Industry #3 / #9 (contract follows spot by 1–2 quarters) · [G-3] mean reversion vs trend · [G-9] loss asymmetry at Full size.
- **Falsifier:** MU FQ1 shows server DRAM contract pricing still rising QoQ with no contracted customer reopening minimums. That would mean the server leg carrying ₩15.5T of incremental revenue is holding through the window that matters.
- **Priced-in check:** partially priced. [[Sectors/DRAM & HBM Memory]] Investor heuristic #4 already marks the DDR5/HBM inversion as right in direction and wrong in magnitude, while sell-side multiples still pay for HBM exposure. The ₩5T cushion is the vault's own number and not consensus.
- **Expected impact:** High. Full position, conviction already low, and attention lags size.
- **Suggested approach:** `$stress-test 000660` before 18 Dec 08:30: run the ₩60T size rule at a −6% and a −15% server price; prepare `$transcript MU --event 832670` for Friday.

### 3. NBIS: the buyer base shrinks, the GPU title may move to Nvidia, and $12.5bn is not yet earning

- **Topic:** Stress the post-2027 uncontracted capacity and the funding stack before ORCL reports.
- **Why now:** ORCL Q2 FY27 reports Tue 15 Dec 09:00 AEDT (FMP EPS $1.89, revenue $21.32B). [[_catalyst]] calls it the funding read-through for NBIS. The `$stress-test NBIS` proposed on 9 Dec has not been run.
- **Vault connection:** (a) Broadcom's Kawwas says the top 5 buyers hold ~80% of demand and their neocloud slice is 'starting to shrink'. NBIS fell 6% that day ([[Research/2026-12-11 - NBIS AVGO - Broadcom Kawwas Neocloud Deals Not Interested Unless 1 of the 5 - news]]). (b) Nvidia may keep title on Vera Rubin for 'regional cloud providers', and WIRED says Nebius is 'seemingly' in scope. That touches the CLOSE GPU-collateral leg, because GPUs Nebius does not own cannot be pledged ([[Research/2026-12-10 - NBIS NVDA - Nvidia Scandal Reshaping Chipmakers Business Model - news]]). (c) The 13 Dec refresh shows $12.5bn of equipment, works in progress and advances not yet in use, and 2027 sales guidance of $12–13bn ([[Theses/NBIS - Nebius Group]] Summary). (d) There is no Nvidia backstop, ~$3.8B of Q2–Q3 ATM issuance, and a Fed at ~4.1% ([[Research/2026-12-10 - NBIS NVDA - Nebius IR Head on Nvidia No Guarantees Backstop Revenue Share - news]]). On the 8 Dec marks the table shows −9.6% 1W, −33.8% 1M, −61.0% 3M.
- **Model trigger:** [G-4] Perez (financial capital leaving the installation frenzy) · Industry #10 (anchor-customer binary) · [G-10] base rate, adversarial.
- **Falsifier:** Nebius funds its 2027 capex primarily from customer prepayments and confirms it keeps title on Rubin fleets. Either removes the CLOSE-leg mechanism.
- **Priced-in check:** largely priced on the tape (−61% over 3M). [[Sectors/Neoclouds & GPU-as-a-Service]] still treats the prepayment model as differentiation, so the non-consensus question is whether the discount is now too wide on the contracted MSFT/Meta book.
- **Expected impact:** High.
- **Suggested approach:** `$stress-test NBIS` (cash kept between paying the developer and collecting the last customer instalment; dilution convention for the LOW leg); then `$transcript ORCL --event 749603`.

### 4. NET: the tape turned while the table still shows a rally

- **Topic:** Check the market's verdict, then write the first Conviction Triggers.
- **Why now:** The 12–14 Dec [[Daily Intel/2026-12-14 - Trade Report]] has NET at −12.6% against CIBR on the week and −14.9% on the month. The Holdings table, on 8 Dec marks, shows +9.0% and +23.3%. The Trade Report also says the falsifier ('a fourth multi-hour global outage') 'moves closer' on an unverified report of outages at ~30 data centres ([[Daily Intel/2026-12-13 - Trade Report]]).
- **Vault connection:** (a) President Zatlyn sold 26% of her holding ($35.6M) on 10 Dec (Trade Report insider table). (b) Page-insights sharing becomes default-on for every site from 15 Jan 2027, with only OpenAI named as a recipient and no pricing ([[Research/2026-12-10 - NET - Cloudflare Will Extend Page Data Sharing For AI To Every Site - news]]). (c) The 14 Dec X digest claim of a ~$4.2bn zero-coupon convertible cash repayment in 2030–31 is unverified and has no filing behind it. (d) [[Theses/NET - Cloudflare]] still has no Conviction Triggers section.
- **Model trigger:** [G-6] pricing power (agent traffic monetised by price) · [MC-2] Management & Culture (insider selling and the founder-control ruling).
- **Falsifier:** NET recovers its CIBR underperformance within two weeks with no verified outage. That would make the move flow-driven and not news-driven.
- **Priced-in check:** partially priced. The −12.6% move came with no screened news.
- **Expected impact:** Medium.
- **Suggested approach:** `$retro 1w NET` (quantify the gap); verify the convertible terms from the 10-K; `$deepen NET` to write Triggers.

### 5. The BTC short still has no rules

- **Topic:** Unchanged from 11 Dec. The Full short runs on an April thesis written as a long and has no Conviction Triggers.
- **Why now:** Nothing new has been filed since 11 Dec. The Holdings mark ($47,748, −19.9% 1W, 8 Dec) is six days old. The story logs show Bitcoin at score ≥8 on only 5 of 30 days, and `x-btc` is still paused in `_watchers.md`.
- **Vault connection:** [[Theses/BTC-CRYPTO - Bitcoin & Digital Assets]] (11 Dec Log: the Fed hike falsifies the '100bp cuts' row); [[Research/2026-12-10 - BTC ANT - No Quantum Computer Needed Anthropic Puts Price-Tag on AI-Found Encryption Attack - news]] (classical ECC attack, secp256k1 not confirmed affected).
- **Model trigger:** [G-9] loss asymmetry (short squeeze arithmetic) · [G-10] base rate.
- **Falsifier:** A written cover rule exists, and BTC trades through it.
- **Priced-in check:** partially priced (−47.3% 1Y on stale marks).
- **Expected impact:** Medium.
- **Suggested approach:** `$deepen BTC-CRYPTO` (Triggers; reframe long/short).

## Portfolio blind spots and correlations

- **One event, three Full longs.** A financing shock to AI capacity now runs through ANT (vendor-guaranteed leases, Monarch walk-away option), NBIS (no backstop, shrinking neocloud slice) and 000660 (non-LTA server DRAM demand). ORCL on 15 Dec and MU on 18 Dec are the two prints that read this factor before Christmas.
- **Natural hedge check.** The BTC short and the Fed hike are the only legs that gain from tighter liquidity, and the short has no rules.
- **Unwritten supply triggers.** Neither the lock-up nor the index entry has a pre-registered test ([[_catalyst]]), even though the ANT position is Full.

## Research freshness and attention

| Holding | Size | Last vault touch | Read |
|---|---|---|---|
| 000660 | Full | 13 Dec refresh | Fresh, but conviction is low on a Full position: the attention vs conviction mismatch is the headline |
| NBIS | Full | 13 Dec refresh | Fresh. Stress-test outstanding since 9 Dec |
| ANT | Full | 12 Dec Log | Fresh. No supply trigger |
| BTC short | Full | 11 Dec Log | No Triggers. No new evidence |
| NET | Medium | 12 Dec Log | No Triggers. Tape diverging |
| PANW | Medium | 12 Dec Log | No earnings note ever filed |
| MRVL | Medium | 12 Dec Log | Q3 FY27 still unfiled |

## Catalyst Calendar (next ~7 days)

| Date (AEDT) | Event | Opportunity |
|---|---|---|
| Tue 15 Dec 09:00 | ORCL Q2 FY27 (Quartr 749603; 14 Dec 22:00 UTC) | #3 |
| 15 Dec | ANT lock-up step, 303M shares; underwriter quiet period ends | #1 |
| Wed 16 Dec | PAN-OS patches for older trains (CVE-2026-0342) | PANW carry |
| Fri 18 Dec 08:30 | MU FQ1 2027 (17 Dec US; Quartr 832670) | #2 |
| 21 Dec US (Tue 22 Dec AEDT) | ANT Nasdaq-100 entry | #1 |

## Trigger utilisation

| Lens | Fired on | Read |
|---|---|---|
| [G-10] base rate | #1, #3, #5 | Adversarial on every Full-position idea |
| [G-3] reflexivity / mean reversion | #1, #2 | Holder earnings marks; cycle vs structure |
| [G-9] loss asymmetry | #2, #5 | Full-size downside |
| [G-4] Perez | #3 | Second consecutive fire |
| [G-13] expectations | #1 | Narrower than 11 Dec |
| [G-6] pricing power | #4 | |
| [MC-2] | #4 | Insider sale |
| Industry #3 / #9 / #10 | #2, #3 | |
| Never fired | [G-7], [G-12], [G-14], Automation & AI Readiness, Value Layer | [G-14] has gone unused for a third scan |

## Registry drift

Story logs 14 Nov–12 Dec (30 files; none written since 12 Dec 07:22), days with a ≥8 story: SK hynix 30, Anthropic 28, Nebius 27, Marvell 20, lock-up/unlock 19, Palo Alto 17, guarantee/backstop 17, Cloudflare 15, Bitcoin 5, EU AI Act 2.

| Proposal | Row | Anchor | Reason |
|---|---|---|---|
| Carry, priority | `ant-supply` (proposed 8 Dec) | [[Theses/ANT - Anthropic]] | Lock-up/unlock on 19/30 days with no row; the event is tomorrow |
| Carry | `ai-rvg` (11 Dec) | ANT, NBIS | guarantee/backstop on 17/30 days |
| Carry | Re-enable `x-btc` | BTC-CRYPTO | Full short, 5/30 days |

Proposals only. `_watchers.md` untouched.

## Coverage gaps

⚠️ Quartr unavailable to this run; the GICS blind-spot census was skipped.

## Hygiene

- Vault-wide lock taken through `vault_lock.py` for the write phase and released at the end. The read phase (non-mutating) ran before acquisition so the 10-minute budget covered every write. No `.rename_incomplete.*` markers.
- Holdings marks are from 8 Dec 09:06 (FMP), six days stale. The NET 1W sign is reversed against the Trade Report.
- Unfiled: AVGO Q4 primary; ANT Russell entry and EU AI Act proceedings (headline only); PANW/NET/MRVL Barclays (Quartr only).
- `_followups.md` Open stands at about 124 entries, far above the 50 soft cap.
- `_hot.md` is above the 8,000-word soft cap.
- No conviction or status changes. No Grok Build queue items.

> **Graph update deferred**: run `$graph last` to register this note.
