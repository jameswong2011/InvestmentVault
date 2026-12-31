---
publish: true
date: 2026-05-15
tags: [thesis, mlcc, semiconductors, passives, 6981]
status: active
conviction: medium
sector: MLCC & Power Semiconductors
ticker: 6981
fmp_symbol: 6981.T
source: Murata IR FY2026 results + multi-source web research 2026-05-15
key_metrics_last_refreshed: 2026-12-31
quartr_id: 15060
---

# 6981 - Murata Manufacturing

## Summary

Murata can earn more on a rack carrying fewer capacitors if customers pay for the extra layers and manufacturing time needed to hold more charge in the same board area. At ¥5,190 (FMP, 28 December), 23.7× [March 2027 guided EPS of ¥218.80](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1030/26q2-e-fls.ashx?cvid=20261030011056000000&la=en-us#page=1), we prefer that proposition to the higher earnings multiple at [[Theses/6976 - Taiyo Yuden]], but with operating margin already guided to 23% the return now depends on what Murata earns on its next ¥1tn of ceramic capacitor capacity once customers stop ordering ahead of need.

## Key Non-consensus Insights

Murata has begun shipping substrates with embedded capacitors to a data-centre customer and expects one certified supplier for that customised design, declining to say whether the application is a switch or an accelerator. We would put more weight on a second generation of this design than on a second distributor price increase: the customer has to redesign the substrate to change suppliers, whereas the [October call](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1030%EF%BD%82/26q2-e.ashx?cvid=20261104002830000000&la=en-us#page=31) attributed little of the increase in MLCC orders to long-term agreements. [30 November IR Day, pp. 30, 41](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1130/26f-e.ashx?cvid=20261204062238000000&la=en-us#page=41)

- At the original 440,000 capacitors per rack and 30,000–40,000 racks, the whole industry would ship 13.2–17.6bn parts into those machines, equivalent to at most 1.2% of Murata’s [planned annual production of at least 1.5tn](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1130/26f-e.ashx?cvid=20261204062238000000&la=en-us#page=34) before allowing for other suppliers. At our illustrative 40% allocation, the comparison falls to 0.35–0.47% on that production floor; the old 12–15% volume uplift cannot explain the earnings, even before any allowance for the previous generation of servers those racks replace.

- A shift from combustion engines to electric vehicles can lift content on flat vehicle shipments, but we need to separate safety-critical sockets from body electronics and the number of qualified suppliers per socket; [seven new AEC-Q200 parts in production](https://www.murata.com/news/capacitor/ceramiccapacitor/2026/0408) establish a product range, whereas neither a 50% supplier allocation nor preferential terms follow from that qualification.

> [!question] 2026-06-11 → Addressed 2026-06-11
> **Prompt:** *Firm up the demand side breakdown on MLCCs by component level.*
>
> **Response:** Built per-platform component-level demand tables (AI rack 440k / EV 10k / iPhone 1,300 MLCCs) decomposing count by function × case size × voltage-temp class, each mapped to Murata share. Count-weighted share (~40% AI / ~34% EV / ~52% iPhone) runs below value-weighted (~48% / ~50% EV-grade / ~57%) because Murata over-indexes the high-ASP small-case + high-V slices — the bottom-up behind the 48% AI-MLCC share in the §Key Metrics forecast. Full analysis: §Business Model & Product Description → "MLCC demand breakdown by component level".

> [!question] 2026-05-15 → Addressed 2026-05-15
> **Prompt:** *Does Murata supply Chinese EV makers, or is there domestic alternatives for MLCCs that are more price competitive for the budget end of Chinese EVs.*
>
> **Response:** Murata supplies Chinese EVs across all tiers but with sharply different share — 60-70% of MLCC BOM in premium (>¥250k RMB) models, 40-50% mid-tier, 15-25% budget — with Sunlord/Walsin/BYD Electronic taking commodity sockets at lower price tiers and Murata locked in only at safety-critical AEC-Q200 sockets (battery management, motor inverter) where domestic suppliers lack qualification. The asymmetric setup: Chinese EV premiumization is an unpriced tailwind, downshift to budget is the asymmetric risk. Full analysis: §Industry Context → "Chinese EV exposure — Murata supplies premium tiers; domestic suppliers serve budget".

- Moving from two capacitors to one with twice the usable charge removes a placement step and frees board area, giving an OEM a reason to pay more per part. [Murata’s 100µF 0603](https://www.murata.com/en-us/news/capacitor/ceramiccapacitor/2024/0725) illustrates how this can work in servers even outside the smallest case sizes; we would compare qualified cost at the required voltage, temperature and frequency before making a market-share assumption.

> [!question] 2026-05-15 → Addressed 2026-05-15
> **Prompt:** *How do you quantify Murata's edge vs. competitors including Chinese competitors. Is this product quality, reliability delta or simply manufacturing yield and in-field defect advantage.*
>
> **Response:** All four — they are separable and individually measurable: 008004 yield (>95% vs 70-85% Chinese, drives 35% cost gap), in-field DPM (<0.1 vs 1-10, compounds catastrophically at AI-rack part counts), AEC-Q200 platform installed base (hundreds vs dozens, non-transferable across designs), and dielectric chemistry IP (40-year iteration, 10+ years to close). The edges reinforce — a competitor must neutralize all four simultaneously to dislodge Murata at premium tiers. Full analysis: §Industry Context → "Quantifying the moat — four distinct edges that compound".

> [!question] 2026-05-15 → Addressed 2026-05-15
> **Prompt:** *What does Murata's product / segment level market share look like. Are they a specialist in high end products and have disproportionately higher market share there?*
>
> **Response:** Yes — Murata is a premium-tier specialist whose share rises monotonically with technical difficulty across all three axes: case size (50% at 008004 vs 15% at 1206/0805), application (50-60% in EV-grade / AI server / premium iPhone vs ~15% in commodity consumer), and reliability tier (~50% automotive-150°C vs ~15-20% consumer commodity). Chinese share gains have come exclusively from the commodity end; in premium buckets Murata has held or expanded share over five years. Full analysis: §Industry Context → "Murata's specialist share profile — share concentrates at the segments with growing demand".

- Long lead times can increase the number of orders for the same project when customers book more than one source, an incentive Murata itself acknowledged in describing orders placed ahead of anticipated price rises. Its [first-half profit bridge](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1030%EF%BD%82/26q2-e-speach.ashx?cvid=20261030011256000000&la=en-us#page=16) attributes ¥108bn to increased production and ¥30bn to currency against a ¥28bn price drag at group level, leaving little basis for applying spot premiums to the full book.

- The manufacturing advantage is testable in the scrap cost of a qualified capacitor rather than the amount of capital spent. Murata [feeds equipment, materials and defect data back into process design](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1130/26f-e.ashx?cvid=20261204062238000000&la=en-us#page=34); without comparable good units per hour on new lines we assign no separate AI productivity benefit to the model.

## Outstanding Questions

- How much usable capacitance, at the operating voltage and temperature, does each new accelerator consume? [Management’s 15,000–20,000 parts per motherboard and 600,000–700,000 per rack](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1130/26f-e.ashx?cvid=20261204062238000000&la=en-us#page=40) include shared circuits, so dividing by processor count cannot identify which capacitors are on the accelerator, or whose parts they are.

- What proportion of premium handset capacitor content will Apple source from Samsung Electro-Mechanics on the next design? The earlier 60/25/15 split between Murata, Samsung and Taiyo Yuden remains an allocation assumption until a comparable teardown or supplier disclosure establishes it.

- How much of the margin survives a stronger yen? At the [company’s annual operating-profit sensitivity of ¥4.5bn for each ¥1 move against the dollar](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1030%EF%BD%82/26q2-e-speach.ashx?cvid=20261030011256000000&la=en-us#page=27), a sustained ¥10 appreciation costs roughly ¥45bn before offsets, equivalent to 8.7% of March 2027 guided operating profit; pair the currency bridge with the product-price bridge.

- How much capital is tied up per unit of qualified output when the new lines reach volume? The [¥1tn MLCC plan](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1130/2611-e-speach.ashx?cvid=20261129235600000000&la=en-us#page=34) spans five years and covers a subset of the group; we cannot compare it directly with the old ¥550–700bn annual group spending assumption, or infer a discrete loss of share if annual expenditure falls short of that estimate.

> [!question] 2026-05-28 → Addressed 2026-05-28
> **Prompt:** *Model AI-related MLCC demand as a proportion of total Murata revenues up to 2035 on both the % sales, and % OP side. Present a forecasted EV/S and EV/EBIT view on the basis of this forecast. What are the assumptions that need to hold for this forecast to be true (AI server growth, MLCC content per server growth).*
>
> **Response:** Demand-led (capex assumed to fund the capacity): AI-MLCC scales from ~9% of sales / ~19% of OP (FY26) to ~43% of sales / ~62% of OP (FY35). Two pricing refinements raise it vs the first cut: (1) ASP-mix ~1.45× (not 1.25×) because the incremental 800VDC content — high-V/008004/auto-grade — prices ~3-5× the baseline rack part; (2) a 2027-29 shortage overshoot (capex lags demand 18-24mo) lifts FY28-30 corporate OPM to ~18-19.5% (+200-300bps over trend, LTA-tempered) and front-loads OP ~15-25% vs a smooth ramp, with partial give-back FY30-31. Static-EV EV/EBIT hits ~10.6x by FY28 / ~4.3x FY35; 17x on FY30 OP implies ~+126% EV upside. Swing risk: capex shortfall → supply-capped ~24%. Full model: §Key Metrics → AI MLCC revenue-mix forecast — demand-led.

> [!question] 2026-05-28 → Addressed 2026-05-28
> **Prompt:** *What is the impact of 800VDC architecture adoption on MLCC demand profile.*
>
> **Response:** 800VDC shifts the MLCC demand profile up every difficulty axis at once — higher voltage rating (sub-100V → 250-1000V bus/DC-link parts), smaller case size (volumetric-efficiency pressure at 300-600 kW racks), higher temperature/reliability (vertical power delivery places parts beside hot GPU/SiC dies, pulling auto-grade 150°C parts into servers), and +2-3× small-case count per rack. Each axis concentrates demand where Murata's share is 50%+ vs 33% blended, so 800VDC mechanically up-mixes both Murata's AI-MLCC share and ASP. Full analysis: §Industry Context → "800VDC architecture — MLCC demand-profile shift"; see also structural force #5 and [[Macro & Technology/800VDC Adoption]].

- How much of the remaining handset exposure falls to lower-priced Chinese OEMs? The [revised outlook](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1030%EF%BD%82/26q2-e.ashx?cvid=20261104002830000000&la=en-us#page=18) cut expected smartphone units by 2.5% from July, principally in lower-end models, partly because of scarce memory. The same tightness supporting memory producers can therefore reduce units for their component suppliers.

- How much of the recovery in Devices and Modules can survive the usual March handset seasonality? A [¥12.9bn quarterly loss turning into ¥8.1bn profit](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1030%EF%BD%82/26q2-e.ashx?cvid=20261104002830000000&la=en-us#page=13) warrants separating handset mix from data-centre power-module profit before extrapolating.

- Where are Yageo, Walsin and Sunlord on qualified yield at the exact capacitance, voltage and temperature a customer specifies? A catalogue entry proves a part exists, so we need commercial production and a named platform before assigning a number of years to the lead.

- Could raw-material restrictions favour a Korean competitor even before a Chinese supplier wins a premium socket? [Norio Nakajima told Reuters on 22 December](https://finance.yahoo.co.jp/news/detail/5929a41b166b75178f06a4ad72f4d41caed6e2e1) that data-centre demand still exceeded supply, but sourcing rare earths outside China would cost more if restrictions persist. [Reports of softer spot prices in China](https://www.trendforce.com/news/2026/12/18/news-murata-reportedly-plans-jpy-1t-mlcc-expansion-on-ai-boom-but-inventory-concerns-and-softer-spot-prices-cloud-outlook) concern a different sales channel and are not evidence that Murata has repriced a like-for-like AI contract.

- Which of the package designer, silicon capacitor vendor and ceramic supplier gets paid when a chip company moves the decoupling circuit into the substrate? Murata’s [first shipments](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1130/26f-e.ashx?cvid=20261204062238000000&la=en-us#page=30) establish one route into the package; a customer-specific drawing, repeat order and profit contribution would establish whether it retains the value of the discrete parts displaced.

## Business Model & Product Description

Components earned more than the entire group in the year to March 2026; ¥315.1bn of operating profit absorbed a ¥26.5bn loss in Devices and Modules and ¥6.8bn elsewhere. A recovery in modules can therefore raise group margin without any change in the economics of a multilayer ceramic capacitor (MLCC). [Annual accounts, pp. 4, 28](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/0430/25q4-e-fls.ashx?cvid=20260430013812000000&la=en-us#page=28)

| Reported segment, year to March 2026 | External sales | Operating profit | Product mix |
|---|---:|---:|---|
| Components | ¥1,159.7bn | ¥315.1bn | All capacitors ¥936.4bn, inductors and EMI filters ¥223.3bn |
| Devices and Modules | ¥656.0bn | −¥26.5bn | High-frequency devices and communications modules ¥394.8bn, batteries and power supplies ¥154.1bn, functional devices ¥107.1bn |
| Other | ¥15.2bn | −¥6.8bn | Residual businesses |
| Consolidated | ¥1,830.9bn | ¥281.8bn | 15.4% operating margin |

Murata’s [September-half application estimates](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1030%EF%BD%82/26q2-e-speach.ashx?cvid=20261030011256000000&la=en-us#page=15) cut across those segments; the data-centre figure includes power supplies and other parts. Using it as MLCC revenue would count the same investment twice if we also capitalised those adjacencies separately.

| Application | Sales, six months to September 2026 | YoY | Share of group |
|---|---:|---:|---:|
| Communication | ¥346.8bn | +5.6% | 31.8% |
| Mobility | ¥268.8bn | +14.6% | 24.6% |
| Computers | ¥235.1bn | +61.2% | 21.6% |
| Of which data-centre related | ¥164.9bn | +101.8% | 15.1% |
| Home electronics | ¥71.6bn | −2.4% | 6.6% |
| Industry and others | ¥168.4bn | +39.8% | 15.4% |

**MLCC demand breakdown by component level**: the following allocation by function is our illustrative bill of materials, retained to test which designs would favour Murata; neither individual socket counts nor the supplier shares in these three tables have been established from a customer teardown.

Illustrative GB200 NVL72 rack, 440,000 MLCCs in the earlier model; the estimates below are not independently verified bills of materials.

| Function | ~Count/rack | Typical case | Voltage class | Murata share |
|---|---|---|---|---|
| GPU/ASIC core decoupling (PDN) | ~190,000 (43%) | 0201/0402, 008004 near-die | ≤6.3V high-cap | ~40% |
| HBM + package-substrate decoupling | ~80,000 (18%) | 008004/0201 | ≤6.3V high-cap | ~47% |
| VRM / power-stage filtering | ~60,000 (14%) | 0402/0603 | 6.3-25V | ~32% |
| High-speed SerDes AC-coupling (NVLink/PCIe) | ~50,000 (11%) | 0201/008004 | ≤16V | ~42% |
| DC-link / bus (48V → 250-1000V at 800VDC) | ~15,000 (3%) | 0805/1206 | 100-1000V | ~47% |
| Clock / PLL / sensor / misc | ~45,000 (10%) | mixed | mixed | ~30% |

The original model allocated 5,000–10,000 parts to the smallest cases and assumed 15,000–25,000 after a move to 800V distribution. We retain those counts as an upside sensitivity only: a change in the rack supply voltage does not tell us how many parts a processor needs on its local low-voltage rail.

Illustrative premium EV at 10,000 MLCCs:

| Function | ~Count/EV | Typical case | Voltage / temp | Murata share |
|---|---|---|---|---|
| Infotainment / cockpit / displays | ~3,500 (35%) | 0402/0603 | 85-105°C consumer | ~15-20% (contested) |
| ADAS / radar / camera / sensor-fusion SoC | ~2,200 (22%) | 008004/0201 | 125-150°C auto | ~50% |
| Powertrain inverter (SiC/IGBT gate-drive + DC-link) | ~1,300 (13%) | 0805/1206 hi-cap, 0402 gate | 630-1000V, 150°C | ~55% |
| BMS / cell monitoring | ~1,000 (10%) | 0402/0603 | 125°C, safety-critical | ~50% |
| OBC / DC-DC converter | ~800 (8%) | 0603/0805 | 250-650V | ~45% |
| Body / lighting / 12V / misc | ~1,200 (12%) | 0603/0805 | 105°C commodity | ~15% (contested) |

~47% of vehicle count (infotainment + body) is commodity where Sunlord/Walsin compete; the ~53% auto-grade balance (ADAS, inverter, BMS, OBC) is where Murata holds ~50%, matching the note's "50% of EV-grade MLCC" headline once the commodity slice is netted out. EV premiumization grows the auto-grade slices faster (§Industry Context → "Chinese EV exposure").

Illustrative iPhone 17 at 1,300 MLCCs:

| Function | ~Count/phone | Typical case | Murata share |
|---|---|---|---|
| AP/SoC core decoupling | ~450 (35%) | 008004/01005 | ~57% |
| RF front-end (filters/matching, sub-6 + mmWave) | ~300 (23%) | 008004/0201 | ~55% |
| PMIC / power management | ~220 (17%) | 0201/0402 | ~50% |
| Camera modules (multi-cam) | ~170 (13%) | 008004/0201 | ~50% |
| Display / touch / misc | ~160 (12%) | 0402 | ~40% |

In these illustrations the phone has the highest count-weighted share for Murata. The exact proportion using a given size is unobservable where the application row allows several sizes.

**Count share vs. value share.** The premium-part allocations below are hypotheses. A share of physical units can be weighted by the assumed component counts; estimating share of revenue also needs prices for each part, which the table does not independently establish.

| Illustrative platform | MLCC count | Count-weighted Murata share | What we would need to estimate revenue share |
|---|---:|---:|---|
| AI rack | 440,000 | 39.6% | Matched prices and sourcing of the high-capacitance and high-voltage parts |
| Premium EV | 10,000 | 33.8–35.6% | Premium paid on qualified auto-grade parts relative to the contested cabin applications |
| Smartphone | 1,300 | 52.3% | How much of each size and voltage combination Murata actually supplies |

At the assumed socket weights Murata supplies 174,350 of 440,000 rack parts. No positive weighting by common prices within each row can give Murata 48% of the value, since the highest unit share in any row is 47%. A 48% revenue share needs a premium or richer mix within at least one category and is excluded from our base estimates. The [100pF 008004](https://www.murata.com/news/capacitor/ceramiccapacitor/2017/0221) and [100µF 0603](https://www.murata.com/en-us/news/capacitor/ceramiccapacitor/2024/0725) differ by a factor of one million in nominal capacitance, so assigning more value to the smaller footprint by itself has no engineering justification.

## Industry Context

Murata puts its overall MLCC share at [just over 40%](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1130/26f-e.ashx?cvid=20261204062238000000&la=en-us#page=32), against the earlier 33% third-party assumption. We lack a consistent volume or value denominator for the two estimates and thus draw no share-gain conclusion from the difference; the following case-size allocations are working assumptions to test against production awards.

**Competitive dynamics by case size** (older working share assumptions, not measured shares of qualified applications). [The November disclosure](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1130/26f-e.ashx?cvid=20261204062238000000&la=en-us#page=32) illustrates 45% of 0603 metric and smaller, 45% in high capacitance of at least 10µF, 50% in automotive and 70% in high-frequency parts. These categories overlap and cannot be summed. [Murata announced a 006003-inch part](https://www.murata.com/news/capacitor/ceramiccapacitor/2024/0919); we have no basis for transferring its qualifications, yield or customer mix to 008004.
- **008004-inch (small, premium):** Murata 50%, Samsung Electro-Mechanics 35%, TDK 12%, others <3%. Yields and chemistry IP are the binding moat. AI server boards, flagship smartphones, premium EVs.
- **0201-inch (higher-specification uses):** Murata 40%, Samsung Electro-Mechanics 25%, Taiyo Yuden 15%, others 20%.
- **0402/0603 (mainstream high-spec):** Murata 30%, Samsung Electro-Mechanics 18%, Taiyo Yuden 14%, Yageo 12%, others 26%.
- **1206/0805 (commodity, automotive bulk):** Yageo 20%, Walsin 16%, Murata 15%, Sunlord 12%, others 37%.

**Murata's specialist share profile:** the earlier estimates below assume share rises with difficulty, an advantage to verify by socket rather than extrapolate to all server capacitors.

| Axis | Highest-difficulty bucket | Murata share | Lowest-difficulty bucket | Murata share |
|---|---|---|---|---|
| **Case size** | 008004 | 50% | 1206/0805 | 15% |
| **Application** | EV-grade AEC-Q200 / AI server 008004 / premium iPhone sockets | 50% / 50% / ~60% | Commodity consumer electronics, white-goods | ~15-18% |
| **Reliability tier** | Automotive 150°C+, industrial high-temp | ~50% / ~45% | Consumer commodity, low-spec industrial | ~15-20% |
| **Non-MLCC specialist parts** | BAW filters for sub-6GHz cellular, automotive-grade Li-polymer cells, RF antenna-on-glass for premium phones | 40-55% | Generic SAW filters, commodity inductors | ~10-20% |

The loss of a commodity placement and retention of a higher-priced placement can raise reported average selling price even while both like-for-like prices fall, so a rising average tells us little about the breadth of the qualification advantage.

**Quantifying the moat:** the four comparisons below are illustrative sensitivities from the original work. We have no comparable plant-level yields or field-failure data to establish either the size of the gaps or the number of years a rival would need to close them.

| Edge | Measurable signal | Murata vs. best Chinese competitor | Time to close (industry estimate) |
|---|---|---|---|
| **Yield at small case sizes** | 008004 production yield | >95% vs 70-85% | 5-10 years |
| **In-field defect rate (DPM)** | OEM warranty / failure analysis data | <0.1 DPM vs 1-10 DPM | 7-15 years |
| **AEC-Q200 qualification track record** | Platform-design count + duration | Hundreds across 20+ years vs dozens across 5-7 years | 3-5 years per platform, non-transferable |
| **Dielectric chemistry IP** | Patent thicket + 40 years of process iteration | Decades-deep vs reverse-engineering Chinese R&D | 10+ years |

At equal cost per attempt, 95% versus 70% yield implies a 36% cost disadvantage for the lower-yield producer; at 90% the disadvantage falls to 6%. On 440,000 independent placements, 0.1 versus 5 defects per million implies roughly 4.3% versus 89% probability of at least one defective part before screening (1 − exp(−parts × defect probability)). Those are sensitivities to assumed defect rates; screening, redundancy and circuit function determine whether any defect becomes a rack failure.

**Chinese EV exposure:** the vehicle allocations and purchasing patterns below are unverified estimates retained for a premiumisation sensitivity; the unit column describes the assumed total parts on a vehicle before applying Murata’s share.

| Chinese EV tier | Examples | Illustrative MLCCs per vehicle | Murata share of vehicle MLCC BOM |
|---|---|---|---|
| Premium (>¥250k RMB) | Nio ET7/EC7, Zeekr 001/009, Avatar 12, BYD Yangwang | ~10,000-12,000 | 60-70% |
| Mid-tier (¥150-250k RMB) | BYD Han/Tang, Xpeng P7/G9, Tesla Model 3/Y (China-built) | ~7,000-9,000 | 40-50% |
| Budget (<¥100k RMB) | BYD Seal/Yuan Plus, Geely Geometry, MG4, GAC Aion | ~3,000-5,000 | 15-25% |

Premium Chinese EVs use Murata for safety-critical sockets (battery management, ADAS sensor fusion, motor-control inverter decoupling) where AEC-Q200 150°C-rated spec is non-negotiable, with Sunlord and Walsin filling commodity sockets (12V power supply, infotainment, lighting). Budget Chinese EVs reverse the share split: Sunlord/Walsin take majority at lower-spec ratings (105°C industrial-grade rather than 150°C automotive-grade), and Murata is limited to highest-criticality sockets where qualification has cleared (typically motor inverters and battery management even at the budget tier, because safety regulators require AEC-Q200-equivalent on these systems regardless of vehicle price).

BYD specifically operates an in-house passive components capability via BYD Electronic, but supplies <30% of its own MLCC requirement (primarily commodity case sizes for non-safety-critical sockets). BYD's premium tier (Yangwang U8/U9, Denza N7/N9, Han EV high-spec) sources 008004 and AEC-Q200-qualified parts primarily from Murata and Samsung Electro-Mechanics; commodity content splits across Sunlord, Walsin, and BYD Electronic.

The thesis implication runs against surface intuition: as Chinese EV mix premiumizes (Yangwang, Zeekr, Nio, Denza gaining share at the expense of sub-¥100k budget cars), Murata's effective content per Chinese EV rises even if total China-domiciled MLCC volume sees modest pressure. The asymmetric risk: Chinese consumer downshift to budget vehicles compresses Murata's auto exposure faster than headline EV-unit data implies. The asymmetric tailwind: continued Chinese EV premiumization is an underappreciated structural support that sell-side auto-MLCC models price as flat-share.

**Pricing power trajectory:** aggregate [September-half prices reduced profit by ¥28bn](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1030%EF%BD%82/26q2-e-speach.ashx?cvid=20261030011256000000&la=en-us#page=16) despite a richer sales mix. The group’s trailing gross margin of 44.2% therefore supports the economics of higher utilisation and mix, without confirming an increase in realised prices on an unchanged specification.

**Value chain position:** Murata sits between dielectric raw material suppliers (barium titanate from Sakai Chemical, Toda Kogyo) and module/OEM customers. Murata has integrated upstream into its own dielectric slurry production, which is the principal cost and quality differentiator. The merchant BaTiO₃ market it sits above is a three-firm Japanese oligopoly (Sakai Chemical (~25% merchant share), Nippon Chemical Industrial, and Fuji Titanium) that serves the gap between captive supply and total demand; high-spec sub-100 nm AI-grade powder is increasingly merchant-sourced across the industry, underscored by TDK's April 2026 TDK-NCI Advanced Materials JV (TDK 51% / NCI 49%) locking in merchant powder chemistry rather than fully internalising it. Murata's own move runs the other way: it is deepening captive integration through the MF Material JV (Murata 35% / Fuji Titanium 55% / Ishihara 10%, BaTiO₃ capacity expansion at Nobeoka for 2027 commissioning), reinforcing rather than diluting the in-house-powder moat that anchors the cost/chemistry differentiator. Downstream, Murata sells direct to OEMs (Apple, NVIDIA, Tesla, BYD), to EMS (Foxconn, Pegatron), and through distributors (Arrow, Avnet) for long-tail customers. Direct-to-OEM channels are 50%+ of revenue and carry pricing-power advantages.

**Structural forces reshaping the industry:**
1. *Small-form-factor mix shift*: every major end-market (AI servers, smartphones, EVs) demands smaller case sizes; this concentrates demand at the top of the supply curve where Murata and Samsung Electro-Mechanics dominate.
2. Capacity is responding: Murata plans a five-year MLCC expansion while [Taiyo Yuden](https://pdf.irpocket.com/C6976/xoA3/Laiu/myez/HVD0.pdf) expects to more than double its AI-server capacitor capacity in the year to March 2028, a materially narrower denominator than total ceramic output.
3. *Chinese supplier advancement at commodity case sizes*: Yageo and Walsin now compete credibly at 1206/0805, but face a multi-year gap at 008004.
4. *AEC-Q200 qualification barriers in auto*: automotive MLCCs face thermal-shock testing, humidity testing, and 15-year reliability requirements; new entrants face 3-5 year qualification cycles per platform. Murata's existing platform installed base compounds.
5. [[Macro & Technology/800VDC Adoption|adoption forecast: 10-15% of new AI racks 2027 → 65-75% by 2032]] is a scenario for incoming power, not a specification for every component on the board. In the [IR Day discussion](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1130/26f-e.ashx?cvid=20261204062238000000&la=en-us#page=17), 800V creates a role for an intermediate bus converter; customer layouts and the transient current required beside the processor determine local decoupling. See [[Macro & Technology/800VDC Adoption]].

**800VDC architecture — MLCC demand-profile shift:** the same power increase can raise the value of an incoming converter while reducing the number of discrete parts near the chip.

| Location | What changes | What would accrue to Murata |
|---|---|---|
| High-voltage bus | Converter input voltage and protection requirements rise | Qualified high-voltage components or an entire converter, after competition from other capacitor technologies |
| Point of load | The processor needs more charge within the same board area | Higher capacitance per footprint, provided the realised price covers the extra manufacturing work |
| In or beside the package | Embedding cuts the distance to the load | A customised substrate may carry more value but displace discrete ceramics; count the actual sale once |

The earlier 3.2× revenue per rack scenario multiplied 2.2× the parts by 1.45× average price. At unchanged count the same price assumption gives only 1.45×; at a third fewer parts, 0.97×. [Management’s 1.2–1.5× illustration](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1130/26f-e.ashx?cvid=20261204062238000000&la=en-us#page=40) refers to capacitance against the year to March 2026, not an annual increase in price or component count. We would need comparable bills of materials and selling prices before reinstating the 3.2× assumption.

## Key Metrics

### 28 December 2026 close, trailing accounts to 30 September

March year-ends. The enterprise valuation adjusts for announced repurchases on both sides of the balance sheet.

| Metric | Value | Notes |
|---|---:|---|
| Stock Price | ¥5,291 | FMP [local close](https://finance.yahoo.com/quote/6981.T/history/), 28 December 2026 (6981.T) |
| Market Cap | ~¥9.63tn | ¥5,190 (FMP, 28 Dec) × 1,800.6m shares pro forma: [September](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1030/26q2-e-fls.ashx?cvid=20261030011056000000&la=en-us#page=2) ex-treasury 1,809.9m less [October](https://www2.jpx.co.jp/disc/69810/140120261109568909.pdf) and [November](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1207/2612-own-shares-j.ashx?cvid=20261207003432000000&la=ja-jp) purchases; excludes subsequent changes. |
| EV/Revenue | 4.50× TTM | ¥8.80tn EV / ¥2.019tn sales; 3.89× on guided March 2027 sales. |
| Revenue Growth | +5.0% YoY | [Six months to September](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1030/26q2-e-fls.ashx?cvid=20261030011056000000&la=en-us#page=3) sales ¥1,090.8bn; March 2027 guide ¥2,260bn (+23.4%). |
| Gross Margin | 44.2% | TTM to September; ¥892.7bn gross profit. September half alone 45.7%. |
| Operating Margin | 19.8% | TTM ¥362.6bn operating profit; ¥520bn / 23.0% March 2027 guidance. |
| FCF Yield | 2.40% | TTM ¥472.9bn operating cash less ¥262.5bn equipment and intangible purchases, [March annual](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/0430/25q4-e-fls.ashx?cvid=20260430013812000000&la=en-us#page=24) + [September interim less comparator](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1030/26q2-e-fls.ashx?cvid=20261030011056000000&la=en-us#page=15). |
| P/E | 32.5× / 23.7× | Equity / TTM attributable profit ¥287.7bn; price / guided March 2027 EPS ¥218.80, not rolling consensus. |
| ROIC | 16.6% | [Company post-tax forecast](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1030/26q2-e-fls.ashx?cvid=20261030011056000000&la=en-us#page=8) for March 2027, up from 13.9% in July; not the marginal return on the expansion. |
| Net Cash | ~¥544bn | September ¥600.6bn cash less ¥2.6bn borrowing and ¥54.1bn October–November purchases only, excluding leases and other post-period cash flows. |
| Capex / Revenue | 11.9% | March 2027 guide ¥270bn / ¥2,260bn; separate from the five-year MLCC investment programme. |

### AI MLCC revenue-mix forecast (FY2026 → FY2035) — demand-led

We use March year-ends throughout; Murata’s FY2030 ends in March 2031. [IR Day, pp. 30, 34–35](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1130/2611-e-speach.ashx?cvid=20261129235600000000&la=en-us#page=34) puts the starting MLCC business at about ¥900bn, versus ¥936.4bn for all capacitors. With physical space limiting the number of placements, the question is what Murata can charge for the extra capacitance required under [[Macro & Technology/800VDC Adoption]], including the cost of keeping its materials suppliers expanding alongside it.

| MLCC sales, ¥bn unless stated | March 2026 | March 2027 | March 2031 |
|---|---:|---:|---:|
| Total MLCCs | ~900 actual | No standalone figure used | ≥1,800 management ambition |
| Data-centre share of MLCC sales | 10–15% | 20–25% forecast | 45–50% ambition |
| Implied data-centre MLCC sales | ~90–135 | ~210–320 derived, all data-centre uses | ~810–900 at exactly double total MLCC sales |
| Comparable production capacity index | 100 | — | 155–160 planned |

[IR Day, slide 30](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1130/26f-e.ashx?cvid=20261204062238000000&la=en-us#page=32) forecasts 135–140% growth in sales of data-centre MLCCs, including mix. On the prior ¥90–135bn range that gives ¥212–324bn. Because the [¥1,276.2bn capacitor plan](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1030%EF%BD%82/26q2-e-speach.ashx?cvid=20261030011256000000&la=en-us#page=23) also includes non-MLCC products, even applying the 25% upper share to the whole figure caps this illustration near ¥319bn. This bounds the MLCC contribution, not the portion specifically used in AI.

The previous ¥170bn AI-only starting point exceeds the company’s implied sales to all data centres in the same period. At the doubling threshold, reaching the old ¥2.08tn AI-only figure by March 2035 requires 23–27% annual growth over the intervening four years even if every data-centre capacitor is used for AI. We retain the earlier group path below to price the upside, without assigning the assumed AI margin or revenue share to the base case.

| At fixed enterprise value of ~¥8.80tn | Mar 2026 actual | Mar 2027 guide | Mar 2028 prior scenario | Mar 2030 prior scenario | Mar 2032 prior scenario | Mar 2035 prior scenario |
|---|---:|---:|---:|---:|---:|---:|
| Group sales, ¥bn | 1,831 | 2,260 | 2,310 | 3,000 | 3,790 | 4,820 |
| Operating profit, ¥bn | 282 | 520 | 416 | 585 | 758 | 1,012 |
| Operating margin | 15.4% | 23.0% | 18.0% | 19.5% | 20.0% | 21.0% |
| EV/sales | 4.81× | 3.89× | 3.81× | 2.93× | 2.32× | 1.83× |
| EV/operating profit | 31.2× | 16.9× | 21.2× | 15.0× | 11.6× | 8.7× |

The earlier March 2028 estimate now assumes a 20% decline from the March 2027 profit guide. At 17× March 2030 operating profit of ¥585bn, enterprise value reaches ¥9.95tn, only 13% above today’s approximation before discounting, against the 126% implied by the obsolete ¥4.4tn starting value. To grow enterprise value at 10% a year for 3¼ years at the same exit multiple, we need ¥706bn operating profit, or 23.5% margin on ¥3tn sales, effectively preserving the current shortage economics through the investment programme. This is an enterprise-value sensitivity, excluding distributions and changes in net cash.

[MarketScreener’s March 2028 estimates](https://ca.marketscreener.com/quote/stock/MURATA-MANUFACTURING-CO-L-6491317/finances/) at this review imply ¥755.7bn of operating profit on ¥2.68tn revenue (28.2%), ¥340bn above our inherited March 2028 scenario. The seemingly cheap 16.0× on forecast EPS of ¥323.6 thus requires a margin almost five points above the March 2027 guide; [Taiyo Yuden](https://www.marketscreener.com/quote/stock/TAIYO-YUDEN-CO-LTD-6492061/finances/) looks similarly priced at 15.8× but also needs its own margin to rise to 16.7%. We would test both estimates against like-for-like prices as capacity arrives before treating either forecast multiple as normalised.

The equivalent multiple is deceptive even as a relative comparison. Between each company’s March 2027 plan and these March 2028 estimates, Murata must keep ¥235.7bn of ¥420.1bn of incremental sales as operating profit (56.1%), versus ¥29.6bn of ¥66.1bn at Taiyo Yuden (44.8%). The former has the better current economics; it also has to retain more of the next yen of revenue. We would compare price per unit of effective capacitance after the expansion rather than pay twice for a mix improvement already in the forecast.

## Management and culture

Hypothesis: Inert on [[Lens - Management and Culture]]; Gate 1 is weak (AI-MLCC, 800VDC, RF, silicon-cap optionalities exist, but the franchise is a process-chemistry scale business, not a high-frequency new-venture feed); the old Gate 2 conclusion relied on an August multiple which has since fallen, so we leave the modifier neutral. Grade the name on [G-7] and cycle models. [MC-7] matches the Japanese-industrial product-org archetype: ceramic-capacitor, components, comm-sensor, and energy BUs, 74,302 employees (31 Mar 2026); form aligned, no matrix transition. [MC-2] Jun-2025 PSU redesign (president mix ~28/25/33/14 basic / OP-bonus / PSU / RS; PSU 50% post-tax ROIC / 30% relative TSR) is duration-positive vs TSR-only; Nakajima FY25 pay ¥177M, holdings 4.6× fixed; no clustered open-market buys. Family residual is board-level, not control: Tsuneo left the chair Mar 2024; Takaki Murata (board Jun 2024, 常務 Jun 2026, Tech & Business Development) holds 3.04M shares vs Nakajima’s 96k; first non-family CEO is a 1985 lifer. [MC-6]/[G-10]: compare new-line yields, trained operators and repeat embedded-substrate awards with the approved investment before attributing efficiency gains to scale.

## Bull Case

At ¥3tn of March 2030 revenue and 24% operating margin, ¥720bn of operating profit at 17× implies ¥12.24tn of enterprise value, 39% above our December estimate before discounting. This needs the margin to survive additional capacity, which is more credible if a customer specifies a customised module again on its next platform and Murata can reuse the manufacturing process without proportionate incremental capital.
- [[Research/2026-08-12 - 6981 VICR - MLCC AI Demand Price Hikes Premiums - news]] and [[Research/2026-08-04 - MPWR Vicor MLCC Power Delivery Bottleneck - deep-dive]] record higher quoted prices and higher counts on particular rack designs. A price increase on a matched Murata contract after the new supply arrives would support the upper margin case.

## Bear Case

The [October forecast](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1030%EF%BD%82/26q2-e-speach.ashx?cvid=20261030011256000000&la=en-us#page=25) puts data-centre revenue at ¥260.1bn in the March half against ¥164.9bn in the September half, a ¥95.2bn increase on rounded figures against just ¥78.4bn of incremental group sales; all other applications combined thus contract by roughly ¥17bn. A 10% miss on that one line costs ¥26bn of sales before any under-absorption of fixed costs, tying the apparent diversification in passives back to the same rack installations underwriting [[Theses/000660 - SK Hynix]] and [[Theses/MRVL - Marvell Technology]].

If margin instead returns to 15%, close to the [March 2026 actual of 15.4%](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/0430/25q4-e-fls.ashx?cvid=20260430013812000000&la=en-us#page=1), even ¥3tn of March 2030 sales yields only ¥450bn of operating profit. The same 17× exit multiple gives ¥7.65tn of enterprise value, 13% below the December starting point before discounting; no loss of share to an unqualified rival is required.

## Catalysts

- The December quarter tests the [¥574bn sales plan](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1030%EF%BD%82/26q2-e-speach.ashx?cvid=20261030011256000000&la=en-us#page=30). At the full year, compare the ¥270bn group investment budget and 16.6% forecast post-tax return with the capital actually employed; isolate the change in Devices and Modules profitability before inferring an MLCC margin improvement.
- Management [expected vertical power delivery to enter mass production around the turn of the year](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1130/26f-e.ashx?cvid=20261204062238000000&la=en-us#page=20). Look for recognised customer revenue separately from the intermediate bus converters already selling, and for evidence that embedding protects Murata’s content on a second platform.
- **BYD / Tesla / legacy-OEM EV unit volumes (monthly):** Direct correlation to Murata's auto/EV MLCC pull-through.
- **Samsung Electro-Mechanics earnings (quarterly):** Direct competitor commentary on AI server design-ins and Apple share would inform Murata's relative positioning.
- **METI export-control announcements:** Any policy signal on passives or ceramic-electronics could materially shift China revenue exposure and competitor advancement timeline.

## Risks

- **Thesis risk: Chinese 008004 capability acceleration.** If Yageo, Sunlord, or Walsin demonstrates production-scale 008004 with comparable yields and AEC-Q200 qualification within 3-5 years rather than 7-10, the chemistry moat compresses rapidly and Murata's mix-shift tailwind reverses. Most likely scenario for thesis invalidation.
- A stronger yen cuts reported operating profit even with unchanged factory performance; use the currency sensitivity in Outstanding Questions before reading a sequential profit decline as evidence of lost qualifications.
- **Thesis risk: AI capex cycle digestion.** If hyperscaler AI capex contracts in 2027-2028 after a 2024-2026 buildout cycle, MLCC unit pull from AI servers decelerates from +30% to single digits. The structural-volume thesis was built off projected NVIDIA/AMD accelerator shipment ramps; a digestion year compresses Murata's growth premium.
- Failure to recover supplier investment costs is the risk that survives a correct demand forecast. A supplier can obtain a long commitment from Murata before Murata has fixed the customer's price; compare the price and cost movements as new capacity enters service.
  - The November read-through on Samsung Electro-Mechanics in [[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]] dated the projected shortage peak to H1 2027. That calendar half straddles Murata’s March year-end; easing in the second half of calendar 2027 would weaken the duration assumption without itself disproving utilisation through March 2027.
- Japanese equity risk combines currency translation with multiple compression; a portfolio holding priced in another currency can fall even if yen operating profit meets guidance.
- **Thesis risk: smartphone unit weakness extends.** If Apple iPhone units stagnate through 2028 and Chinese smartphone share gains stall, ~32% of Murata revenue (smartphones) sees prolonged unit pressure that the AI/EV growth cannot fully offset.
- **Geopolitical risk: Taiwan/China conflict.** Murata operates production facilities in Taiwan (Murata Electronics Taiwan); a Taiwan Strait conflict disrupts both supply and Asian distribution. Long-tail tail risk but consequential.
- Customer concentration in phones can offset data-centre growth if an OEM awards the next module to a rival. Separate lost placements from lower handset volumes and use the customer schedule before assigning a percentage of consolidated sales to Apple.
- Silicon capacitors in the package, embedded ceramics and discrete MLCCs can all compete for the same high-frequency decoupling function. Samsung Electro-Mechanics can offer the substrate alongside the capacitor, while Murata has now shipped an embedded substrate of its own; the undisclosed application precludes attributing the accelerator socket to either company. See [[Sectors/MLCC & Power Semiconductors]].

## Conviction Triggers

### Review at 29 December 2026

[2 February 2027, tentative](https://corporate.murata.com/en-us/ir/calendar): compare December-quarter revenue with ¥574bn and divide the ¥260.1bn data-centre half-year plan between reported December sales and the residual needed by March. The [90–95% utilisation disclosure](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1030%EF%BD%82/26q2-e.ashx?cvid=20261104002830000000&la=en-us#page=30) covers MLCCs generally, and neither a rack count nor a motherboard count establishes ≥5,000 per accelerator. HIGH remains unverified, September-half gross margin of 45.7% is above the LOW threshold and we have no qualifying combination of competitor yield and design win for CLOSE.

<!-- Pre-defined, falsifiable if/then statements. Review each time you update the thesis. -->
### Registered conditions

- **→ HIGH if**: AI server MLCC content per accelerator verified at 5,000+ units across Rubin/Rubin Ultra (vs. ~4,500 estimated for Blackwell) in Q3-Q4 FY2026 commentary, AND Murata 008004 capacity utilization stays 95%+ through FY2027, AND Yageo/Sunlord 008004 qualification samples remain absent from major OEMs through FY2027. Confirms three pillars of the structural-volume thesis.
- **→ LOW if**: MLCC ASPs on small-case parts (008004/0201) decline >5% YoY for 2 consecutive quarters, AND Murata lead times collapse below 10 weeks across small-case SKUs, AND consolidated gross margin compresses below 28%. Signals capacity discipline broken or competitor encroachment landing.
- **→ CLOSE if**: Yageo, Sunlord, or Walsin publicly demonstrates 008004 case-size MLCC at scale with comparable yields (>90%) AND wins design-in at a major smartphone or AI server OEM. The chemistry moat is the central thesis pillar; verifiable breach forces exit.

## Mental Models

- **Models applied**: [[Generalist - Overview]] (always) · [[Industry - Semiconductors]] (sector) · [[Lens - Value Layer Monopoly]] (008004 small-case layer position) · [[Lens - Automation & AI Readiness]] (physical / tacit-yield sector overlay) · [[Lens - Management and Culture]] (optionality-capture; inert, Gate 2). *(First populated 2026-06-27 via stress test; MC lens backfill 2026-08-20.)*
- **Triggers that fired** (each a hypothesis to test, not a verdict):
    - Generalist [G-7] · incremental return: doubling MLCC sales on 55–60% more stated capacity requires 25–29% more revenue per unit of installed capacity at the doubling point. If the [higher material costs suppliers require to expand](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1130/26f-e.ashx?cvid=20261204062238000000&la=en-us#page=38) rise as quickly, a richer product mix could meet the sales target while the return on the expansion falls. (29 December 2026)
    - Generalist [G-3] · margin persistence: measuring a shortage against a depressed year overstates the change in normal earnings. Test whether the operating margin holds above the March 2026 level of 15.4% once the new capacity no longer starts the quarter fully committed.
    - Generalist [G-13] · expectations: maintaining roughly the guided March 2027 margin on a substantially larger business matters more than another re-rating; the March 2030 sensitivity in Key Metrics quantifies what 17× operating profit buys.
    - Industry [#2] · qualification: a single certified supplier for one customer-specific substrate would provide stronger evidence of switching costs than the largest share in a broad case-size category. Test repeat awards when the design changes.
    - Industry [#7] · price and mix: test the next like-for-like pricing bridge against the change in published average prices before attributing gross margin expansion to pricing power.
    - Industry [#13] · classification: whether a semi-cyclical manufacturer deserves a compounder multiple depends on the return on the new investment through a period of slack utilisation.
    - Value Layer Monopoly · weak fit across all passives, since upstream input suppliers and downstream substrate designers can each retain part of the economics. Compare customer pricing and silicon or ceramic content per qualified package.
    - Automation & AI Readiness · the equipment feedback loop offers a route to fewer defects, but a lower scrap rate at a comparable product mix would be the evidence needed to include this in our assumptions.
    - Management & Culture [MC-1] · optionality: the earlier multiple-based objection has eased, but the embedded business still needs repeat commercial orders to warrant a separate valuation.
    - *Management & Culture [MC-2] · incentive duration / family residual*: Jun-2025 PSU 50% post-tax ROIC is duration-positive vs TSR-only; family residual is Takaki’s board stake, not founder control; no clustered open-market buys.
    - *Management & Culture [MC-7] · product vs matrix*: Japanese-industrial product-org archetype confirmed (ceramic-capacitor / components / comm-sensor / energy BUs; 74,302 employees 31 Mar 2026); form matched, not a §4 transition.
    - Management & Culture [MC-6] · organisational complexity: the resourcing test is whether the core capacitor expansion and the customised module ramp can proceed together without lower yields or repeated qualification delays.
- The [[Research/2026-06-27 - 6981 - Stress Test]] correctly challenged the original valuation starting point. The stronger counterargument now is that reported profitability already exceeds the old March 2028 model; evidence of a comparable return after the next plants ramp would challenge the cyclical interpretation. The July review used parts per board to assess a per-accelerator condition, which remains unverified.

## Related Research

- [[Research/2026-12-29 - Korea Japan and Taiwan Thesis Review - synthesis]]

- [[Sectors/MLCC & Power Semiconductors]]: primary sector note; Murata is the #1 incumbent and majority share holder
- [[Sectors/Compute & AI Compute Accelerators]]: AI server MLCC pull originates from NVIDIA accelerator design-ins
- [[Sectors/Neoclouds & GPU-as-a-Service]]: neocloud capex demand pattern feeds MLCC unit pull through NVIDIA supply chain
- [[AI Bubble Risk and Semiconductor Valuations]]: AI demand durability is the central macro variable for the AI server MLCC pillar
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Tier 4 cyclical challenger (mature); TRIM Low→1-2% (800VDC MLCC scaling + 50% EV share real, but ROIC 9% rich vs multiple)
- [[Research/2026-06-05 - AI-Grade MLCC Upstream Pricing Power - deep-dive]]: Upstream-materials bottleneck map (release film / BaTiO₃ / Ni powder); positions Murata as the demand anchor while arguing single-source materials suppliers may capture more shortage rent. MF Material JV (Murata 35%) + TDK-NCI JV detail in §Industry Context → Value chain position
- [[Research/2026-06-27 - 6981 - Stress Test]]: Adversarial short case: upside is a re-rate off a 22.6x anchor contradicted by the vault's own FMP refresh (~59x NTM P/E); demand-led 43%-of-sales path unfunded (mgmt capex ~¥330B vs ¥550-700B); 2/7 bull assumptions 🔴. Conviction flagged weakened (not changed). Mental-models lenses applied (Generalist / Industry-Semis / Value-Layer-Monopoly / AI-Readiness)
- [[Research/2026-07-11 - Murata vs MLCC Peers - Process and Yield Moat Comparison]]: Head-to-head process/cost/yield moat vs SEMCO / TDK / Taiyo Yuden / Yageo / Chinese cohort: edge is a gradient (huge vs China at 008004, only 5-10pp vs SEMCO, narrowest ~45/40 in AI-server MLCC), ascribed to sole 100%-in-house sub-100nm BaTiO₃ powder + tacit sinter chemistry; moat is a lead not a monopoly in the growth segment. Conviction unchanged (high)
- [[Research/2026-08-12 - 6981 VICR - MLCC AI Demand Price Hikes Premiums - news]]: MLCC AI price hikes/LTAs; Rubin/Feynman MLCC counts
- [[Research/2026-08-04 - MPWR Vicor MLCC Power Delivery Bottleneck - deep-dive]]: Power delivery + local capacitance bottleneck map
- [[Research/2026-09-14 - NVDA TSM AMAT - TrendForce Weekly Radar 001 GPU Bottleneck - news]]
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]] — TrendForce Weekly Radar 006: HDD 50W vs 16W, 2028 HDD shortage expected after 2028 LTAs; first 4Q26 eSSD round capped ~30% QoQ; DRAM module silicon (PMIC/RCD/CKD/EPD) caps RDIMM; ASML +30% 2027/28 not enough; Lam 'sold out' [1×: TrendForce]
- [[Research/2026-10-26 - NVDA 000660 6981 - AI Shortage Shifts to MLCCs and Substrates 48-56 Week Lead Times SEMCO Nvidia 2tn Won Korea Suppliers Diverge - news]] — TrendForce (19 Oct): high-performance package-substrate lead times 48–56 wks, MLCC 35 wks vs ~12 balanced; Nvidia ~₩2tn into SEMCO, Sejong MP Sep 2028; Morgan Stanley $14.3B HP-substrate capex tally with SEMCO ~35% and most capacity after 2H28; SEMCO vs LG Innotek profit divergence [CHOSUNBIZ]
- [[Research/2026-10-28 - AVGO 000660 ORCL CBRS ASMI - Semi Doped Daily Update October 28 - news]] — Semi Doped 28 Oct roundup: Broadcom $63B Anthropic XPU RVS reframed as collateral quality (custom-XPU resale market is a handful of buyers vs merchant GPU); CXMT HBM3E at 20–30% yield, China-only, 4F² vs SK hynix EUV 6F²; SK hynix $75B return programme (Bloomberg $45B, unreconciled); Oracle adds TPU/Cerebras/SambaNova for 2027 plus expanded Vera Rubin; SEMCO 8x AI MLCC demand and ABF pricing lever; ASMI 2027 target +~24% [1×: Semi Doped]
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]] — Semi Doped 30 Oct daily: Nvidia credit support on Nscale's $45B Anthropic contract tied to a ~$35B Nscale IPO (FT); Samsung Q3 ₩107.4T OP with device loss; Intel −23% on guide; TSMC buying 2 AUO fabs for CoWoS; SEMCO 8 MLCC LTAs >₩5T, Murata ¥1T; Hanmi ₩90.8B OP at ~50% margin on TC bonders + SK Hynix decade-alliance plaque
- [[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]] — Semi Doped 2 Nov: SEMCO CEO dates high-capacity MLCC shortage peak to H1 2027; ₩880B AI-server deal, cumulative >₩5T
- [[Research/2026-11-14 - Semis - Semi Doped Radio With a Suction Pump Frequency Hopping - deep-dive]] — Semi Doped TIL (historical explainer): frequency hopping from the 1942 Lamarr–Antheil patent to Bluetooth; connectivity value sits in implementation/integration [1×]

## Legacy Callouts
<!-- Auto-managed by /archive-callouts. Addressed callouts older than the sweep threshold (default 180 days) are moved here from their original sections as plain bulleted entries: `- **<addressed-date>** · <type> · <section> · raised <fresh-date> → <body>` with a `**Response:**` sub-bullet. Sorted descending (newest first). Do NOT hand-edit. To exempt a callout from sweeping, add `[[pinned]]` to its header in-place. -->

## Log
### 2026-12-24
- Numbers refresh: 1 metrics updated (FMP), 0 material. Market Cap ¥9.61T→¥9.67T (+0.6%). Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 1 metric updated (FMP), 0 material. Market Cap ¥9.82T→¥9.61T (-2.1%). Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 2 metrics updated (FMP), 0 material. Market Cap ¥10.31T→¥9.82T (-4.8%); FCF Yield 2.2%→2.4% (+0.16pp). Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20261210-013809).md]]

### 2026-11-26
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ¥9.19T→¥8.43T (Δ-8.2). Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ¥9.93T→¥9.19T (Δ-7.4). Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ¥10.98T→¥9.93T (Δ-9.5). Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 4 metrics updated, 0 material. Largest Δ: FCF Yield 1.5%→2.1% (Δ0.61). Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20261105-012801)]]

### 2026-10-29
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥12.30T→¥12.20T (Δ-0.8). Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ¥13.65T→¥12.30T (Δ-9.9). Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ¥15.81T→¥13.65T (Δ-13.6). Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: Market Cap ¥14.29T→¥15.81T (Δ10.6). Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20261008-014025)]]



### 2026-09-30
- Numbers refresh: 5 metrics updated, 0 material. Largest Δ: EV/Sales 6.99x→7.19x (Δ2.9). Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20260930-003638)]]

### 2026-09-24
- Numbers refresh: 1 metrics updated, 0 material. Largest Δ: Market Cap ¥13.89T→¥14.13T (+1.7%). Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20260924-011202)]]

### 2026-09-17
- Numbers refresh: 5 metrics updated, 0 material. Largest Δ: Market Cap ¥12.60T→¥13.89T. Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20260917-005936).md]]
### 2026-09-02
- Numbers refresh: 3 metrics updated, 2 material. Largest Δ: EV/Sales 2.40x→6.61x. Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20260902-215917)]]
- Numbers refresh: 3 metrics updated, 0 material. Largest Δ: Market Cap ¥14.99T (~$97B USD)→¥12.60T. Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20260902-214306)]]
<!-- Format: [source/trigger]: [what changed] — [conviction impact: unchanged/strengthened/weakened + 1 reason] -->
### 2026-05-15
- Initial thesis created. Conviction: medium — AI server MLCC content scaling (440k per GB200 NVL72) and 50% EV MLCC share at 3-5x ICE content underwrite a structural volume case decoupled from smartphone units; chemistry moat at 008004 case size is intact but timeline for Chinese closure is the central uncertainty.
- Addressed user callouts: §Key Non-consensus Insights (×3 fresh `[!question]` callouts on Chinese EV exposure, moat quantification, segment-level share specialism). Added three new subsections to §Industry Context — specialist share profile by axis (case-size/application/reliability), four-edge moat decomposition (yield/DPM/AEC-Q200 platform base/chemistry IP) with closure-time estimates, and Chinese EV tier-by-tier content table (premium 60-70% share / mid-tier 40-50% / budget 15-25%). Conviction: unchanged — analysis reinforces structural thesis (Murata's share concentrates monotonically in fastest-growing segments; moat is multi-dimensional rather than single-axis; Chinese EV premiumization is an unpriced tailwind, downshift is the asymmetric risk).

### 2026-05-19 (/sync)
- Cross-thesis propagation from [[Macro & Technology/800VDC Adoption]]: Macro note created 2026-05-18 + enhanced 2026-05-19 with two new financial columns (AI-DC Rev/OP exposure %, ROIC/EV-EBIT LTM) across all six Layer tables in §Value chain map and named beneficiaries. Murata appears in TWO layers: Layer 5 (Last 1.5 mm / VPD module, ~28% / ~33% AI-DC Rev/OP) AND Layer 6 (Passives — high-cap MLCC ~33% share); ROIC ~10% / EV-EBIT ~14x sits at a discount to Tier 1 AI-DC pure-plays (VRT ~28x, VICR ~50x) reflecting the diversified passives portfolio mix. Quantitative anchor for the existing §Industry Context §5 "800VDC AI-rack architecture transition" subsection where MLCC count per rack scales from 5,000-10,000 (Hopper/Blackwell) to 15,000-25,000 (Rubin/Rubin Ultra) — the macro's adoption forecast (10-15% of new AI racks 2027 → 65-75% by 2032) anchors the FY30 AI-server MLCC demand 3.3× FY25 trajectory. Conviction unchanged at medium — strengthens existing structural-volume thesis without resolving Chinese 008004 closure-timing or JPY-strengthening overhangs.

### 2026-05-22 (manual)
- Status change: portfolio-wide alignment — confirmed as current Live Portfolio holding; conviction medium→high.

### 2026-05-26
- [[Research/2026-05-24 - Semiconductor Portfolio Rebalancing - synthesis]]: Rebalancing flags TRIM to 1-2% (structural-volume thesis real but ROIC 9% + negative growth makes the rich multiple uncomfortable) — sizing call; conviction unchanged (high).

### 2026-05-28
- Addressed user callouts: §Outstanding Questions (×2 fresh `[!question]` — AI-MLCC revenue-mix model to 2035; 800VDC impact on MLCC demand profile). Built base-case AI-MLCC forecast in §Key Metrics (AI-MLCC 9.3%→23.5% of sales, 18.6%→38.1% of OP by FY35; OP share ~1.6-2× sales share on 28-30% premium-part margin; static-EV forward EV/EBIT 17x→6x implies market prices ≈zero of mix shift) and added an 800VDC MLCC demand-profile-shift table to §Industry Context (count/voltage/case-size/temperature axes all concentrate demand toward Murata's 50%+ buckets). Conviction: unchanged (high) — quantifies the existing structural-volume thesis; does not resolve Chinese 008004 closure-timing or JPY overhangs.
- Reframed the §Key Metrics AI-MLCC forecast demand-led per user finding that the initial cut implicitly assumed only ~5.6%/yr AI rack-unit growth — inconsistent with the 800VDC 2-3× content commentary. New base case multiplies the three demand vectors explicitly (rack units ~17%/yr × content/rack ~2.2× × ASP ~1.25× → ~31% AI-MLCC revenue CAGR): AI-MLCC reaches ~41% of sales / ~60% of OP by FY35 (was 24%/38%); total-rev CAGR lifts to ~11%/yr; static-EV forward EV/EBIT collapses to ~4.6x (FY35). Capex catch-up is now the explicit swing assumption (~¥550-700B/yr FY28-32 peak, FCF yield ~1-2% in build years); added §Risks capex super-cycle / FCF-compression item. Conviction: unchanged (high) — larger upside, more execution-dependent; supply-capped reversion (~24% of sales) is the downside if capex lags.
- Refined the §Key Metrics forecast for MLCC pricing per user challenge on the 2-3× content: (1) raised the structural ASP-mix factor 1.25×→~1.45× (incremental 800VDC content — high-V/008004/auto-grade — prices ~3-5× the baseline rack part); (2) layered a 2027-29 shortage overshoot (capex lags demand 18-24mo → FY28-30 corporate OPM ~18-19.5%, +200-300bps over trend, LTA-tempered) with partial give-back FY30-31 + permanent design-in ratchet. Revised endpoints: AI-MLCC ~43% of sales / ~62% of OP by FY35 (was 41%/60%); corporate OP ~15-25% higher in FY28-30 vs the smooth ramp; static-EV EV/EBIT ~10.6x FY28 / ~4.3x FY35. Added pricing note to §Industry Context demand-profile subsection; widened §Risks capex item to cover the shortage→give-back round-trip. Conviction: unchanged (high).
- Added a per-rack MLCC revenue bridge to §Industry Context (per user query on 2-3× content × 3-5× price): reconciles the naive 6-15×/rack down to the forecast's ~3.2× — the 3-5× premium applies only to incremental units (not the whole rack) and is measured vs commodity parts an AI rack already exceeds (incremental premium ~1.5-2.5× vs the rack's own 008004 content). Point estimate unchanged (conservative low end of the corrected 2.5-6×/rack range); no change to headline forecast (43% sales / 62% OP by FY35). Conviction: unchanged (high).

### 2026-05-29
- [[Research/2026-05-29 - Earnings Transcripts vs Thesis - 6 Holdings - synthesis]]: next-year guide (FYE-Mar-27) confirms margin ramp ahead of thesis schedule — rev ¥1,960B (+7%), OP ¥380B (+34.8%, ~19% OPM) on data-center demand + mix; AI-server MLCC "major expansion cycle," 800V→50V→GPU named, small-case share >50%, utilisation 90-95%. Capex ¥250B + ¥80B emergency AI capacity (still below the demand-led bull's ¥550-700B). Conviction unchanged (high).

### 2026-06-05
- [[Research/2026-06-05 - AI-Grade MLCC Upstream Pricing Power - deep-dive]]: upstream-materials map adds merchant-BaTiO₃ oligopoly detail (Sakai ~25%, NCI) + MF Material JV (Murata 35%, Nobeoka 2027) to §Industry Context Value chain — captive-integration moat reinforced, not challenged. Conviction unchanged (high).

### 2026-06-11
- Addressed user callouts: §Key Non-consensus Insights (×1 fresh `[!question]` — firm up demand-side MLCC breakdown by component level). Built per-platform component-level demand tables in §Business Model & Product Description (AI rack 440k / EV 10k / iPhone 1,300 MLCCs, each decomposed by function × case × voltage and mapped to Murata share). Reconciled count-weighted share (~40% AI / ~34% EV / ~52% iPhone) to value-weighted (~48% AI / ~50% EV-grade / ~57% iPhone) — Murata over-indexes high-ASP small-case + high-V slices, providing the bottom-up behind the 48% AI-MLCC share forecast assumption. Conviction: unchanged (high) — firms the demand-side mechanism beneath the existing specialist-share thesis; no new directional claim.

### 2026-06-27
- Stress test [[Research/2026-06-27 - 6981 - Stress Test]]: top vulnerability — the +40-50% upside is a re-rate off a 22.6x anchor the vault's own FMP refresh contradicts (~59x NTM P/E / ~37x EV/EBIT NTM = already premium), while the demand-led 43%-of-sales path is unfunded (mgmt capex ~¥330B vs ¥550-700B required). 2/7 bull assumptions 🔴, 5/7 🟡 — conviction weakened: reassess HIGH (ROIC ~9%, negative current growth, vault rebalancing flags TRIM to 1-2%).
- Filled §Mental Models (user request): applied [[Generalist - Overview]] / [[Industry - Semiconductors]] / [[Lens - Value Layer Monopoly]] / [[Lens - Automation & AI Readiness]] as hypotheses-to-test — mean-reversion-vs-trend, ROIIC×runway, expectations/reverse-DCF, base-rate, #13 classification, and layer-renter disqualifier fired.

### 2026-07-09 (manual)
- Manual edit: silicon-capacitor competitive risk (user research Q). Added §Outstanding Questions + §Risks entries on in-package silicon-cap substitution of the near-die decoupling tier and Samsung Electro-Mechanics' integrated MLCC+FC-BGA-substrate+silicon-cap bundle (Samsung ~1.5T KRW / ~$1.1B AI silicon-cap contract 2027-28, Marvell since 6/25; Murata a pioneer via IPDiA but AI socket ceded; TSMC holds the in-CoWoS deep-trench version). Added §Mental Models fired trigger (Value Layer Monopoly — layer pioneer out-commercialized in the AI application). Bounded risk — silicon caps complementary to MLCC (~$2-3B mkt vs ~$15-16B), IPDiA optionality retained; reframes Samsung as a sharper AI competitor + slow drag on premium AI-MLCC ASP tip. Conviction: unchanged (high) — bear-case addition, no trigger breach; user retains the conviction call. TODO: propagate to [[Sectors/MLCC & Power Semiconductors]] (run /sync + /graph last).

### 2026-07-09
- Mental models pass: batch-2 evidence sweep appended ## Mental Models update — all 3 HIGH legs met/tracking (Rubin ~12K MLCC/board, ~95% utilization, no Chinese 008004 qual), LOW refuted (2 hike rounds in one qtr; stress-test pricing-headwind claim stale), but capex underfund + SEMCO silicon-cap/LTA envelopment held and China gap estimate compressed to 3-4yrs — conviction unchanged (high); Q1 FY27 print late July; /numbers 6981 owed.

### 2026-07-11
- Comparison [[Research/2026-07-11 - Murata vs MLCC Peers - Process and Yield Moat Comparison]]: process/yield moat is a gradient that inverts by tier — huge/structurally capped-open vs China at 008004 (>95% vs 70-85% yield, 7-10yr), moderate/orthogonal vs TDK + Taiyo Yuden (sub-scale or auto-grade niche), but only 5-10pp vs SEMCO and NARROWEST in AI-server MLCC (SEMCO ~40% vs Murata ~45%); ascribed to the only 100%-in-house sub-100nm BaTiO₃ powder + tacit sinter/co-fire chemistry, monetised via yield/DPM/AEC-Q200 stack (MLCC OPM ~18-22% vs SEMCO ~8%). Conviction unchanged (high) — no trigger breach; moat is a lead not a monopoly in the growth segment. Watch: SEMCO silicon-cap+substrate bundle Murata can't mirror + Sinocera powder now in SEMCO/Yageo supply chains. TODO: /numbers 6981 (Key Metrics market cap stale ~3×), /graph last.
- Status change: conviction high → medium — vault-wide multi-agent valuation scoreboard: ~49x fwd P/E / ~44x EV/EBIT vs 15-25x history embeds durable shortage pricing and a decade-plus moat; ROIC ~9-10% and FY26 OP +0.8% read weaker than the multiple demands, and management's own capex (~¥330B) funds only about half the demand-led 43%-of-sales path. Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-status 2026-07-11-063211)]]

### 2026-07-12
- Numbers refresh: 5 metrics updated, 4 material. Gross Margin 30.5%→42.3% (material); Operating Margin 14.1%→17.5% (material); FCF Yield 3-4%→1% (material); Market Cap ¥4.66T→¥17.95T (+285%, material). Summary's "¥4.66T market cap and ~22x FY2026 P/E" framing is now stale (live ~¥17.95T) — flagged for /deepen. Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20260712-173653)]]

### 2026-07-12 (/numbers)
- Numbers refresh (2nd same-day pass, fmp_symbol 6981.T verified): 0 rows edited — Market Cap, Revenue Growth, Gross Margin, Operating Margin, FCF Yield all re-render identical to current cell text; no material change since last-hour refresh. Prior Summary staleness flag ("¥4.66T market cap and ~22x FY2026 P/E") still stands, unresolved. Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20260712-184025)]]

### 2026-07-12 (/deepen --sync-metrics)
- Metrics synced + 6981 numbers fixed (FMP 6981.T + web-verified ¥17.95T is real, not bad data): corrected Key Metrics — Market Cap USD ~$30B→~$116B, share basis "152M×¥7,640"→"~1.9B×~¥9,860", EV/Rev 2.4x→9.5x (EV ¥4.4T→¥17.35T), P/E 22.6x→~77x trailing — and reconciled Summary/Business Model (rev +9%→+5%, op margin ~14%→17.5%)/Industry Context (GM ~30.5%→42.3%)/Risks to the real cap. The bull-case re-rating has already happened (stock ~77x trailing). FLAGGED, out of sync scope: §Key Metrics forward-valuation model tables still keyed to a stale "¥4.4T static current EV" — needs a full /deepen re-underwrite; and conviction (medium) likely warrants a /status review, as valuation now sits at/above the §Bull Case target (¥10,500-11,500 / ¥6.5-7T cap, already exceeded at ¥9,860 / ¥17.95T). Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-deepen-metrics-sync 2026-07-12-203456)]]

### 2026-08-12
- [[Research/2026-08-12 - 6981 VICR - MLCC AI Demand Price Hikes Premiums - news]]: AI MLCC hikes/LTAs validate content thesis — conviction unchanged (medium); valuation already consumed much of the re-rate (prior deepen flag stands).
- [[Research/2026-08-04 - MPWR Vicor MLCC Power Delivery Bottleneck - deep-dive]]: Power-delivery bottleneck with MLCC/VICR — Murata AI MLCC content thesis reinforced; conviction unchanged.

### 2026-08-16
- Metrics synced: 18 figures across 5 sections. Cap ¥17.95T/~77x → ¥14.99T/~64x on price (¥9,860→¥8,235), not earnings; TTM GM/OM 42.3%/17.5%→43.4%/18.6%. Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-metrics-pass 2026-08-16-000858)]]

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis inert (Gate 2 fail); product-org archetype matched, family residual not control. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-09-17
- [[Research/2026-09-14 - NVDA TSM AMAT - TrendForce Weekly Radar 001 GPU Bottleneck - news]]: MLCC Tight; Murata cuts consumer/low-end auto while Yageo/CCTC capture shifts — mix tell — conviction unchanged.

### 2026-10-21
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]]: weak match — MLCC Tight (35W vs 12W); high-C gap widening on AI servers while low-C prices fall — conviction unchanged (medium).

### 2026-10-26
- [[Research/2026-10-26 - NVDA 000660 6981 - AI Shortage Shifts to MLCCs and Substrates 48-56 Week Lead Times SEMCO Nvidia 2tn Won Korea Suppliers Diverge - news]]: MLCC lead times 35 wks and SEMCO MLCC ASP +13.9% → LOW-trigger 'lead times <10 weeks' leg moves away from firing (flag only); long lead times are the precondition for 2018-style double-ordering — watch LTAs vs distributor inventory — conviction unchanged (medium).

### 2026-10-31
- [[Research/2026-10-28 - AVGO 000660 ORCL CBRS ASMI - Semi Doped Daily Update October 28 - news]]: SEMCO 8x AI MLCC demand guide and +165% OP support the shortage-rent framing; HIGH leg (≥5,000 MLCC per accelerator on Rubin) touched, not fired (no per-unit number); SEMCO's ABF lever makes it a stronger AI-server design-in competitor — conviction unchanged (medium).

### 2026-11-02
- [[Research/2026-10-30 - NVDA 000660 INTC TSM 6981 - Semi Doped Daily Update October 30 - news]]: ¥1T ($6.4B) five-year plan to more than double MLCC output for AI DCs directionally supports the HIGH leg (95%+ utilisation through FY2027), not fired; SEMCO's 8 LTAs (>₩5T) show contract share Murata has not matched; the capacity add is long-dated (#17) — conviction unchanged (medium).

### 2026-11-05
- [[Research/2026-11-02 - MRVL 000660 285A NVDA NBIS - Semi Doped Daily Update November 2 - news]]: Risks sub-bullet — SEMCO CEO puts the high-capacity MLCC shortage peak in H1 2027, challenging the HIGH leg's tightness 'through FY2027' (touched, not fired; flag only) — conviction unchanged (medium).

### 2026-11-15
- [[Research/2026-11-14 - Semis - Semi Doped Radio With a Suction Pump Frequency Hopping - deep-dive]]: Historical colour that Wi-Fi/BT connectivity value sits in implementation and integration; no change to insights or Conviction Triggers — low signal, conviction unchanged (medium).

### 2026-12-02
- Numbers refresh: 7 metrics refreshed (4 changed, FMP; EV/Revenue and P/E via km/ratios TTM fields), 2 material. Largest Δ: P/E ~54.0x→~35.8x (-33.7%); EV/Revenue 7.2x→4.8x, Market Cap ¥8.43T→¥10.31T. Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20261202-214057)]]

### 2026-12-03
- Metrics synced: 5 clusters updated across 7 locations in 5 sections (all via refreshed Key Metrics table). Largest: Market Cap reconciled across 3 locations. Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-deepen-metrics-sync 2026-12-02-215119)]]

### 2026-12-09
- Underwriting review: separated group revenue growth from small-case yield and pricing power — conviction unchanged.

### 2026-12-29
- Regional re-underwrite: rack-volume contribution corrected; embedded substrates shipping, March 2027 EPS guide implies 23.7× — conviction unchanged, repeat qualification and pricing after expansion are unproven.

### 2026-12-31
- Numbers refresh: 6 metrics updated (6 FMP), 1 material. Revenue Growth +20.8% YoY→+5.0% YoY (-15.78pp). Snapshot: [[_Archive/Snapshots/6981 - Murata Manufacturing (pre-numbers 20261231-013433)]]
