---
date: 2026-09-07
tags: [research, synthesis, NAND, HDD, semiconductors, SNDK, 285A, '000660']
status: active
sector: NAND Memory & Storage
source: https://uk.marketscreener.com/news/resonac-expanding-hard-disk-media-production-capacity-in-response-to-growing-storage-demand-towar-ce7f5bd8dd8af220
source_type: synthesis
---
# NAND and HDD: disclosed capacity translated into annual exabytes

## Thesis Delta

The closest numerically reported NAND phases support 121–151 EB/year at the modelled mature density, while Resonac's company-disclosed disk expansion supports 150–250 EB/year at an assumed 3–5 TB/disk; both are material contributions, but neither validates an aggregate production forecast because density on existing production and additional unquantified projects remain separate operating inputs. [est.] For [[Theses/SNDK - SanDisk]], [[Theses/285A - Kioxia]] and [[Theses/000660 - SK Hynix]], the resulting test is whether qualified bit output meets retained-byte demand after those remaining inputs, without a conviction change based on this arithmetic alone.

## Summary

Each additional wafer contributes its full good-bit capacity, while upgrading an existing wafer contributes only its density improvement; similarly, additional physical disks contribute their TB/disk whether they are placed in more completed drives or used to increase the platter count in an existing volume of drive production, thus limited growth in finished-drive units does not make a disclosed media expansion irrelevant to storage supply.

The nearest NAND phases represent only part of the assumed net-wafer expansion, and Resonac's media increment represents only part of the disk requirement behind the assumed drive-unit path; the auditable output is therefore a capacity contribution, its residual and its sensitivity to allocation and productivity, rather than an invented global census derived from fab budgets, cleanroom areas or component suppliers' unrelated percentage growth rates. This record supplies the quantity-to-output bridge in [[Macro & Technology/AI Generated Media and Storage]]; the broader supplier evidence remains in [[Research/2026-09-07 - NAND HDD Fab and Retrofit Reconciliation - synthesis]].

## Evidence

### Units and calibration

| Input or conversion | Value and provenance |
|---|---|
| NAND opening annual good output and array-wafer equivalent | 1,200 EB and 1.27m WPM; inherited scenario calibration, not an audited supplier census [est.] |
| Implied good TB per opening wafer | 78.7, calculated as 1,200 × 1m ÷ 12 ÷ 1.27m [est.] |
| Assumed new-cohort good density | 1.6–2.0× opening average, approximately 126–157 good TB/wafer; not a disclosed whole-industry node gain [est.] |
| Additional 10,000 WPM | 9.45 EB/year at opening density; 15.1–18.9 EB/year at new-cohort density [est.] |
| Additional 10m physical disks/year | 30–50 EB/year at 3–5 marketed TB/disk, counting both surfaces together [est.] |
| HDD opening calibration | 2,050 EB, comprising 90m nearline drives × 21.1 TB plus 150 EB legacy output [est.] |

The source calibration is frozen in [[Research/Models/2026-09-06 - NAND HDD 2030/model-results.json]]; the calculation uses its opening quantities and demand assumptions, without adopting its supply-growth path. All values below are full-year-equivalent output at the stated operating conditions, not cumulative shipments or a claim that a project achieves full output in its first calendar year.

### NAND: distinguish the nearest phases from eventual design capacity

Dalian's equipment programme is reported at 30,000 WPM, and YMTC's third-fab milestone is reported at 50,000 WPM by 2027; the separate Dalian design report gives 50,000 WPM, while YMTC's third fab eventually targets 100,000 and two further planned fabs target another 100,000 each without disclosed operating dates. [1×: each originating report] [Dalian equipment programme](https://zdnet.co.kr/view/?no=20260824150803), [Dalian design report](https://www.tomshardware.com/pc-components/ssds/sk-hynix-to-expand-production-capacity-in-china-as-it-mulls-solidigm-ipo-report-claims-second-phase-of-fab-could-boost-local-production-by-50-percent), [Reuters YMTC reporting](https://www.investing.com/news/stock-market-news/exclusivechinese-chipmaker-ymtc-plans-new-factories-amid-heightened-ussino-trade-tensions-sources-say-4611690).

| Alternative phase counted [est.; reported WPM inputs above] | Additional WPM | Full-run-rate annual NAND contribution | Equivalent to opening global output |
|---|---:|---:|---:|
| Dalian equipment phase + YMTC 2027 milestone | 80,000 | 121–151 EB | 10.1–12.6% |
| Dalian full design + YMTC 50,000 milestone | 100,000 | 151–189 EB | 12.6–15.7% |
| YMTC third-fab full design + Dalian phases | 130,000–150,000 | 197–283 EB | 16.4–23.6% |
| All three planned new YMTC fabs at design + Dalian | 330,000–350,000 | 499–661 EB | 41.6–55.1% |
| Analyst +20% net-wafer target, not a disclosure | 254,000 | 384–480 EB | 32.0–40.0% |

The nearest-phase contribution decomposes into 76 EB from more wafers at opening density and 45–76 EB of density premium on those additional wafers, while converting 5–10% of existing throughput adds another 36–120 EB; with no other changes, that narrowly specified subtotal reaches 1.357–1.471 ZB/year, +13.1–22.6%. [est.] It excludes unquantified projects rather than estimating that their output is zero, and the nearest 80,000 WPM leaves another 174,000 WPM, or 263–329 EB/year, necessary to substantiate the assumed +20% net-wafer endpoint. [est.]

The full nominal calculation assumes comparable array-wafer counting, all stated capacity allocated to NAND and incremental to the opening calibration; Reuters instead reports an unspecified DRAM allocation in the planned YMTC fabs, while initial output overlapping the opening year, replacement capacity and imperfect ramp execution create further deductions. [1×: Reuters] An illustrative 80% effective realisation reduces the nearest-phase NAND contribution to 97–121 EB, applying the reduction relative to already yield-adjusted productivity rather than multiplying in a second ordinary die-yield assumption. [est.]

### HDD: disk output and drive count are different calculations

Resonac discloses a company-wide increase from approximately 160m to 210m disks/year, with lines launching progressively from 2027; relocated idle equipment is included in that +50m increment and is not another addition, while the release does not specify the full-rate year. [IR] [Company release, syndicated unaltered](https://uk.marketscreener.com/news/resonac-expanding-hard-disk-media-production-capacity-in-response-to-growing-storage-demand-towar-ce7f5bd8dd8af220).

| Assumed marketed density on the added disks [est.] | Storage output supported | Equivalent to 2,050 EB opening HDD output |
|---|---:|---:|
| 3 TB/disk | 150 EB/year | 7.3% |
| 40 TB divided by twelve disks | 167 EB/year | 8.1% |
| 4 TB/disk | 200 EB/year | 9.8% |
| 5 TB/disk | 250 EB/year | 12.2% |

Seagate's production announcement establishes a more-than-4-TB/disk technology example, and Toshiba's roadmap provides a 40-TB/twelve-platter example; neither supplies Resonac's future customer mix, qualified yields or demand for its incremental disks. [IR] [Seagate production](https://investors.seagate.com/news/news-details/2026/Seagate-Delivers-Industrys-Highest-Capacity-Hard-Drives-with-Next-Generation-Mozaic-4/default.aspx), [Toshiba roadmap](https://www.toshiba-storage.com/wp/wp-content/uploads/2026/03/TOSHIBA_Article-Storage-Trends-2026.pdf).

Starting with an illustrative 16m ten-platter drive-equivalents supplied by 160m disks, moving that entire existing volume to twelve platters consumes 32m extra disks, leaving 18m of the expansion to support 1.5m additional drives; if only the additional drives use twelve platters, all 50m incremental disks remain available to support 4.17m additional units instead. [est.] Both calculations allocate the same additional media, but the first presumes broad platter-content migration and cannot represent a small-conversion case; increasing platters/drive must not be multiplied again into an exabyte calculation already based on physical disk count.

| Disk requirement behind the assumed 90.0m → 97.4m nearline drive path [est.] | Additional disks/year needed | Additional disks still required beyond Resonac's 50m |
|---|---:|---:|
| Ten platters remain throughout | 74m | 24m |
| New drives use twelve; 5–10% of existing volume moves to twelve | 98–107m | 48–57m |
| New drives use twelve; 50% of existing volume moves to twelve | 179m | 129m |

These comparisons assume sufficient compatibility and complementary components; more substrates, suspensions and recording heads can enable the same disk output but do not form independent additive pools of exabytes, while merchant share gains at the expense of captive production can reduce the industry's net capacity increase below a supplier's announced increase.

### Capacity contributions against moderated demand

| Annual-output requirement [est.] | NAND | HDD |
|---|---:|---:|
| Moderated 2030 demand | 2,066 EB | 3,422 EB |
| Increase over opening total output | 866 EB | 1,372 EB |
| Additional legacy decline to offset | 0 | 52 EB |
| Required increase in the growing production pool | 866 EB | 1,423 EB nearline |
| Quantified project contribution at assumed density | 121–151 EB | 150–250 EB |
| Remaining requirement for existing-production density and other additions | 715–746 EB | 1,173–1,273 EB |

The nearest NAND phases cover 14–17% of the required additional output, and Resonac covers 11–18% of the nearline requirement; converting half the starting NAND throughput adds 360–600 EB, while upgrading each 100m existing disks from the model's illustrative 2.11 TB/disk to 4 TB adds 189 EB without more disk units. [est.] These are mechanisms for filling the residual, not forecasts of the realised conversion fraction, and the project contributions must not be added again on top of an aggregate supply model that already includes the corresponding wafer or disk capacity.

Unrounded calculations and accounting tests are in [[Research/Models/2026-09-07 - NAND HDD Capacity to Exabytes/capacity-model.py]] and [[Research/Models/2026-09-07 - NAND HDD Capacity to Exabytes/model-results.json]], with separate CSVs for wafer phases, disk output, platter allocation, drive-capacity requirements, demand requirements and conversion subtotals in that model directory.

## Contradiction Check

The strongest objection to using these additions as a scarcity signal is that the numerically disclosed subset can be small while unquantified cleanrooms, captive media capacity and replacement production deliver substantial incremental good bits; the strongest objection to using them as assured supply is that gross wafer reports include unspecified product allocation, nominal disk capacity lacks a qualified customer-density mix, and the full-rate operating dates are incomplete. Both objections are live, so confidence is high in the conditional arithmetic and low in a precise global net-capacity endpoint inferred from it, with no grounds to turn either unknown capacity into zero or mature nameplate into current qualified shipments.

[[Mental Models/Industry - Semiconductors]] #19 asks for operating throughput rather than investment headlines, while [[Mental Models/Generalist - Overview]] [G-10] tests a persistent-shortage narrative against the incomplete coverage of the project census; the relevant observation is realised, supplier-weighted good-bit output and customer qualification, not agreement between a conservative supply assumption and a bullish AI-demand narrative.
