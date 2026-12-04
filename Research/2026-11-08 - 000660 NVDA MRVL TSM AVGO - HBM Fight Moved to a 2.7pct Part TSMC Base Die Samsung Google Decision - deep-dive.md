---
date: 2026-11-08
tags: [research, semiconductors, HBM, memory, 000660, NVDA, MRVL, TSM, AVGO, MU, AMD, 2454, Samsung]
sector: DRAM & HBM Memory
ticker: 000660
source: 'https://koreainvestinsights.substack.com/p/hbms-fight-moved-to-a-27-part-tsmc'
source_type: deep-dive
propagated_to: [000660, NVDA, MRVL, TSM, AVGO, MU, AMD, 2454]
---

<!-- vault_filename: 2026-11-08 - 000660 NVDA MRVL TSM AVGO - HBM Fight Moved to a 2.7pct Part TSMC Base Die Samsung Google Decision - deep-dive.md -->

# HBMs Fight Moved to a 2.7% Part (TSMC)

*Original headline (Korea Invest Insights, 8 Nov 2026): "HBM's Fight Moved to a 2.7% Part: TSMC and NVIDIA Win on Every Path, and Samsung's Fate Rides on One Google Decision".*

## Thesis Delta

Consensus still reads NVHBM as an engineering footnote (a Feynman-era base die that Nvidia says gives +30% bandwidth and −15% power) and keeps modelling HBM as a stack-share and bit-supply race in which [[Theses/000660 - SK Hynix]] defends a ~52–57% Nvidia share on MR-MUF, 1c yield and its TSMC base-die partnership. Korea Invest Insights (free, 8 Nov 2026) argues the base die is a **pricing lever, not a revenue line**. It is worth only about $7.6B in 2028 (2.7% of an assumed $282B HBM market), but whoever designs it sets the price of the other 97%. On Nvidia volume a 10% price move is $10.5–16.4B, more than TSMC's whole base-die market. Once Nvidia designs the base die and all three makers build the same TSMC 3nm part, **SK hynix is the maker most likely to lose on both price and share**. Making up a 10% price cut through share would need +5.8 points at SK hynix, +3.1 at Samsung and +2.2 at Micron, and those asks add to 111% of the market, so convergence on yield and capacity takes share from the 52% holder. [[Theses/NVDA - Nvidia]] and [[Theses/TSM - Taiwan Semiconductor]] win on every path the author draws. [[Theses/AVGO - Broadcom]] and Samsung rise or fall together on one Google decision. [[Theses/MRVL - Marvell Technology]] and [[Theses/2454 - MediaTek]] are now inside Nvidia's ecosystem rather than forming an independent camp. Conviction-trigger touch for 000660: the source sits on the **LOW leg's price half** ("realized HBM pricing declines >10%"), but it describes a hypothetical 2028 mechanism, not a print, so the touch is evidence-adjacent and **does not fire**. HIGH and CLOSE are no-touch. Mental-model trigger: Industry Semiconductors #2 ("qualification gate standardised away") is restated, with a new quantified share-arithmetic test.

## Summary

The author's argument starts with the physical object. An HBM stack is a tower of DRAM dies on a logic chip, the base die, which handles the link to the GPU. Through HBM4 the memory makers designed that die, so they competed on DRAM cores (capacity, yield, speed). Five competing designs are now moving logic into it. Nvidia's NVHBM (announced 26 Aug) puts the memory controller in the base die, swaps JEDEC's wide parallel bus for a narrow serial die-to-die link, and ships inside NVLink Fusion, with Amazon's Trainium4 as the first partner. JEDEC's own SPHBM4 (13 Jul) goes the same way: it keeps HBM4 DRAM dies, adds a new-interface base die with 4:1 serialization of 512 signals, and allows organic substrates. TSMC/GUC offer a custom N3P base die at about twice the efficiency, Marvell sells custom HBM4E with 2nm–3nm logic, and Samsung builds its own 4nm die. All five narrow the parallel interface, so more logic, and with it the margin and the spec, moves to whoever designs the base die. The author's question is "who holds the pen". If the buyer designs it (Nvidia from 2028), memory makers become easily swapped core-die suppliers. If a design partner designs it, logic value goes to the partner and TSMC. If the memory maker keeps it (standard HBM4/4E, Samsung turnkey), bargaining power stays with the maker. TSMC is paid in all three cases. The only routes around TSMC are Samsung's 4nm/2nm base dies, Intel EMIB-T and SPHBM4 on organic substrates, and all three sit on the non-Nvidia side.

On money, the piece says Nvidia's motive is not base-die revenue. Nvidia wants three suppliers building one part and competing on price. Nvidia buys $105–164B of 2028 HBM (37–58% demand share), so 10% of its price is $10.5–16.4B. Google's 36% share makes 10% of its price worth $10.2B. Nvidia's plan runs in three steps. In 2026–27, standard HBM4/4E is designed by the memory makers and SK hynix holds 54% of Nvidia HBM on its TSMC edge. In 2028, NVHBM arrives: Nvidia designs the controller and link, and the three makers reportedly build the same design on TSMC 3nm. That erases both SK hynix's TSMC edge and Samsung's 4nm edge and leaves core 1c yield, stacking and capacity as the axes of competition. A 10% Nvidia-volume price cut then costs ₩4.9T at Samsung, ₩6.3T at SK hynix and ₩2.8T at Micron in 2028 operating profit. From 2029, logic moves under the memory: TSMC is reported to be studying 3D DRAM (6 Nov, business plan unconfirmed), and SK hynix is hiring in San Jose for 3D DRAM on logic. If Nvidia and TSMC design the logic layer under the cells, the memory maker's share narrows to the cell array. Nvidia also grows tiers outside HBM (SOCAMM LPDDR for inference, KV flash, Groq-style SRAM), which strengthens its hand as a buyer that holds both the design and the alternatives.

The most original structural claim is that **"non-Nvidia" is no longer one camp**. Nvidia took a $2B Marvell stake (31 Mar) and bought $3.5B of MediaTek's $3.9B convertible (31 Aug). MediaTek adopted NVLink Fusion, and Alchip, MediaTek and Marvell were on Fusion's first custom-compute partner list in 2025. JPMorgan reads the Marvell deal as confirming Marvell as AWS's Fusion integration partner. The real fault line is therefore Nvidia's ecosystem against Broadcom's camp. The Broadcom camp is the largest non-Nvidia demand: Alphabet alone is 36% of 2027 HBM (Morgan Stanley), and Broadcom's CoWoS allocation rises from 230k to 350k wafers in 2027 (JPMorgan, reported). That camp still buys memory-maker-designed standard HBM, which is where Samsung's turnkey offer sells best. Samsung reportedly has >60% of Google HBM3E, an OpenAI Titan HBM4 exclusive and a 2nm memory I/O die on MediaTek's next Google TPU (all secondary). Counterpoint calls Broadcom the last big design house Nvidia has not joined and says Broadcom has no base-die answer. AMD (MI455X with 432GB HBM4 on 12 stacks, 12.1% of 2027 demand) is Samsung's first customer and holds the only primary-source supply deal in the story (18 Mar). HBM avoiders (Qualcomm AI200 with 768GB LPDDR per card, Intel Crescent Island with 160GB LPDDR5X) cap the premium but are still small. **Google is the swing.** It splits suppliers (Samsung, SK hynix), design (Broadcom, MediaTek) and packaging (TSMC, plus Intel EMIB-T from 2027 with a reported 2028 booking of >3M TPUs). Because MediaTek, which designs Google's next TPU, is now inside Fusion and Alphabet joined the same bond offer, a path to Nvidia's standard exists, but the author does not treat that as a decision and keeps the odds unchanged.

The scenario work then prices Samsung's exposure. On fixed supplier splits from press reports, Samsung sells 51–76% of its HBM to non-Nvidia buyers (Google alone 23–47%), SK hynix 34–61% and Micron 31–49%, and the order holds in all four assumption sets. The subjective 2028 odds are: two-track holds 55% (Nvidia and Amazon on NVHBM; Google, Meta, OpenAI and AMD on standard or turnkey HBM), design partners and TSMC spread 25%, and Nvidia's standard spreads to Google or Meta 20%. Samsung's 2028 operating-profit hit by path is −₩3.8T to −₩6.4T (0.6–1.0%), −₩8.0T to −₩16.0T (1.3–2.6%), and about −₩23.3T (3.8%), for a probability-weighted −₩10.5T (≈1.7%). A 5–10 point demand shift toward non-Nvidia buyers adds back +₩3.1T to +₩6.2T. The author's own conclusion is that HBM structure is second-order and commodity DRAM price is still the first-order driver of Samsung's profit, but it is one of the biggest items separating Samsung from SK hynix. The author is open about limits. Supplier splits come from anonymous press, and Google's 60% Samsung share is from the HBM3E era. Nvidia's 2027 share is anywhere from 37% to 61%. Many items were confirmed via search summaries only. The scorecard is one model family's subjective judgment and was not cross-reviewed. The post also discloses that Anthropic's Claude was used to collect sources and edit, and that Anthropic is a large TPU and Trainium user.

## Framework / Mental Model

**Framework name:** "Who holds the pen" on the HBM base die, a three-path, value-capture scenario map.

**Components:**

1. **Design-authority axis (three states).** (a) *Buyer designs* (Nvidia NVHBM from 2028): memory makers supply core dies to a fixed design and are easy to swap, so bargaining power is weakest. (b) *Design partner designs* (TSMC/GUC C-HBM4E N3P, Marvell custom HBM4E): logic value moves to the partner and TSMC, and power is in the middle. (c) *Memory maker designs* (standard HBM4/4E, Samsung turnkey 4nm/2nm): bargaining power stays with the maker.
2. **Lever vs. revenue.** The base die's value share (2.7%, about $7.6B) is small relative to the price exposure it controls (10% of a buyer's HBM volume). The size of the lever, not base-die revenue, measures who wants the design.
3. **Buyer-camp map.** Nvidia (from 2028 the buyer designs, made at TSMC); Broadcom camp (Google TPU, Meta MTIA, OpenAI Titan; memory-maker standard HBM; strong maker power); design houses (AWS Trainium, Microsoft Maia; TSMC N3P / Marvell; middle power); AMD (memory maker, Samsung 4nm; strong maker power); HBM avoiders (Qualcomm, Intel; outside HBM pricing). Since the Marvell/MediaTek deals, design houses collapse into Nvidia's ecosystem, so the binary is Nvidia ecosystem vs. Broadcom camp.
4. **Exposure matrix.** Each maker's exposure = Σ (buyer's 2027 demand share × maker's split inside that buyer), run at two Nvidia demand shares (37%, 58%) and two Google allocation cases. The splits are Nvidia 28/52/20, Google 55/40/5, AMD 60/20/20 and Others 35/45/20 (Samsung/SK hynix/Micron).
5. **Three paths with odds.** Two-track holds (55%), design partners and TSMC spread (25%), Nvidia standard spreads (20%). Each path has a named "signal".
6. **Share-recovery arithmetic.** Share needed to offset a 10% price cut = current share ÷ 0.9. Summed across makers, it exceeds 100%, which proves someone must lose share.

**Methodology:** Size the lever ($ value of 10% of each buyer's HBM), assign design authority per buyer, compute each maker's exposure from the matrix, cost each path with fixed parameters (10% price cut on affected volume; ₩2.66T OP per share point; base die = 2.7% of stack at 60% contribution margin), probability-weight, and then list dated observables that would move the odds. It can be re-applied to any memory-interface standard fight (for example HBF or SOCAMM) by swapping in the buyer camps and splits.

## Evidence

### Market sizing (2028, author assumptions)

| Item | Value | Basis |
|---|---|---|
| HBM market 2028 | $282B | [1×: JPMorgan via author, assumption] |
| Base-die value share | 2.7% of stack | [est.: author assumption] |
| Base-die market 2028 | ~$7.6B | [est.] |
| Nvidia HBM purchases 2028 | $105–164B (37–58% demand share) | [est.; MS 37%] |
| 10% of Nvidia HBM price | $10.5–16.4B | [est.] |
| Google share of 2027 HBM demand | 36% | [1×: Morgan Stanley via author] |
| 10% of Google HBM price | $10.2B | [est.] |
| AMD share of 2027 demand | 12.1% | [1×: Morgan Stanley via author] |
| Samsung 2028 HBM revenue | $99B (35% share) | [est.] |
| Samsung OP per point of HBM share | ₩2.66T | [est.] |

### Ecosystem deals and design facts

| Item | Value | Date / tag |
|---|---|---|
| NVHBM announced (controller in base die, serial D2D link) | Trainium4 first partner | 2026-08-26 [web: nvidia.com blog; company claims] |
| NVHBM vs HBM4E | +30% bandwidth, −15% power | [1×: Tom's Hardware; Nvidia claim] |
| JEDEC SPHBM4 | 4:1 serialization of 512 signals, organic substrate allowed | 2026-07-13 [web: tomshardware.com] |
| TSMC/GUC C-HBM4E on N3P | ~2× efficiency | [1×: company materials via press] |
| Nvidia stake in Marvell | $2B equity | 2026-03-31 [2 sources: Tom's, DCD] |
| Nvidia in MediaTek convertible | $3.5B of $3.9B issue | 2026-08-31 [1×: Network World] |
| Broadcom CoWoS allocation | 230k → 350k wafers (2027) | [1×: JPMorgan, reported] |
| Samsung share of Google HBM3E | >60% | [1×: TrendForce, HBM3E era] |
| SK hynix share of Nvidia HBM 2026 | 54% | [1×: JPMorgan via author] |
| Samsung HBM share 1Q26 → 2Q26 | 21% → 33% | [1×: Counterpoint] |
| AMD MI455X HBM | 432GB HBM4, 12 stacks | [1×: author] |
| AMD–Samsung agreement | Only primary-source supply deal | 2026-03-18 [web: amd.com] |
| Google–Intel EMIB-T | >3M TPUs booked for 2028 | [1×: Tom's Hardware, reported] |
| Qualcomm AI200 / Intel Crescent Island | 768GB LPDDR per card / 160GB LPDDR5X | [1×: NAND Research; Tom's] |
| Microsoft Maia 300 | 8 stacks, 288GB HBM4 (2027), supplier undisclosed | [1×: author table] |

### Exposure: share of each maker's HBM sold to non-Nvidia buyers (four assumption sets)

| Maker | Non-Nvidia share | Of which Google | Implied total HBM share |
|---|---|---|---|
| Samsung | 51–76% | 23–47% | 33–43% |
| SK hynix | 34–61% | — | 43–50% |
| Micron | 31–49% | — | 15–17% |

Tag: [est.: author model on press-report splits]. Order is identical in all four sets. Adding Amazon (~5%) to Nvidia (37%) gives 42% under NVHBM, and adding Google gives 78%. Samsung HBM under Nvidia's standard is ~25% with Nvidia alone and ~75% if Google adopts it (70–81% across cases) [est.].

### Paths, odds and Samsung 2028 operating-profit impact

| Path | What happens | Odds | Samsung OP impact | % of 2028 OP | Signal |
|---|---|---|---|---|---|
| Two-track holds | Nvidia + Amazon on NVHBM; Google, Meta, OpenAI, AMD on standard/turnkey | 55% | −₩3.8T to −₩6.4T | 0.6–1.0% | Google/Meta silent on NVHBM; Broadcom custom HBM keeps maker design |
| Design partners + TSMC spread | Non-Nvidia buyers adopt C-HBM4E / Marvell-style custom | 25% | −₩8.0T to −₩16.0T | 1.3–2.6% | Broadcom or Google picks TSMC N3P base die; MTIA gets custom HBM |
| Nvidia standard spreads | Google or Meta adopts NVLink Fusion + NVHBM | 20% | ≈−₩23.3T | 3.8% | Dec 2 partner list; Google next-TPU memory spec |
| Probability-weighted | — | — | ≈−₩10.5T | ≈1.7% | — |
| Offset: 5 / 10 pt demand shift to non-Nvidia | — | — | +₩3.1T / +₩6.2T | — | Samsung share +1.2 / +2.3 pts |

Tag: [est.: author subjective odds and model]. Worst-path build: ₩10.0T price loss on 75% of volume, ₩14.4T from Google share 55%→40% (5.4 market points), ₩1.0T Google base die, less ₩2.1T double count. Design-partner path adds ₩1.55T of lost base-die foundry contribution and 1–3 points of share. The base-die foundry leg is ~₩2.6T internal revenue / ₩1.55T contribution, about 40% of the estimated ₩3.92T 2026 foundry+LSI loss [est.].

### 10% price cut on Nvidia volume (2028) and share-recovery arithmetic

| Maker | Revenue hit | OP hit | Nvidia share today | Share needed to hold revenue | Needed gain |
|---|---|---|---|---|---|
| Samsung | $3.0–4.6B | ₩4.9T | 28% | 31.1% | +3.1 pts |
| SK hynix | $5.5–8.5B | ₩6.3T | 52% | 57.8% | +5.8 pts |
| Micron | $2.1–3.3B | ₩2.8T | 20% | 22.2% | +2.2 pts |
| Total | — | — | 100% | 111.1% | impossible |

Tag: [est.: author model]. Revenue only; ignores margins, capacity limits and 2027–28 shortage allocation.

### Who wins on which path (author scorecard: two-track / design partners / Nvidia standard)

| Company | Path 1 | Path 2 | Path 3 |
|---|---|---|---|
| Nvidia | + | 0 | ++ |
| TSMC | + | ++ | + |
| Broadcom | + | − | −− |
| Marvell, MediaTek | 0 | + | + |
| Google | + | + | − |
| Amazon | + | 0 | + |
| Samsung | − | −− | −−− |
| SK hynix | − | 0 | − |
| Micron | 0 | 0 | + |
| AMD | − | − | − |

### Dated watch list (author's "what would move us")

| Date (AEDT approx.) | Read | Default | Move |
|---|---|---|---|
| 2 Dec 2026 (GTC DC) | NVHBM/Fusion partners; Google, Meta, MediaTek customers; Feynman memory | No new large partner | Google or Meta named → Nvidia-standard path ≈+15 pts; AVGO and Samsung marked down together |
| Mid-Dec (est.) | Broadcom FQ4: custom chips by customer, HBM/packaging | HBM structure not mentioned | Samsung base die named → supports non-Nvidia standard camp; TSMC custom base die → reopens design-partner path |
| ~17 Dec (est.) | Micron FQ1: custom HBM4E customers, ASIC share | ASIC customer growth | Google named → allocation assumptions revised |
| ~14 Jan 2027 | TSMC Q4: CoWoS, C-HBM4E adoption, 3D DRAM | Not mentioned | More custom base-die customers → design-partner path ≈+5 pts |
| 27–28 Jan 2027 | SK hynix and Samsung Q4: custom HBM4E wins, 2nm base die | Names withheld | Samsung win with Google/Broadcom → supports two-track |

## Contradiction Check

**[[Theses/000660 - SK Hynix]]: challenges Key Non-consensus Insight #1 on *mechanism*, supports it on *direction*.** Insight #1 frames erosion as Samsung qualification catch-up that moves Nvidia to "dual-source at parity pricing". This source adds a buyer-side mechanism that works even with no Samsung execution win: under NVHBM, Nvidia sets one TSMC 3nm design, and the 111% share arithmetic shows the 52% holder has the most to give back. That supports the thesis's 62%→45% terminal-share path and the Bear Case #2 price-decline leg. It also sharpens Risk 11c (NVHBM base-die standardisation): the author puts the 2028 OP cost of a 10% Nvidia price cut at ₩6.3T for SK hynix, the largest of the three. What it does **not** do is fire LOW. The LOW leg needs Samsung >35% of Rubin allocation *and* realized pricing down >10% in H1 2026. Both are 2026 prints, and this is a 2028 scenario on assumed splits (Nvidia 28/52/20). Bull Case #2 ("HBM supercycle extension through 2028: materials moat reinforced") is the thesis element most directly contradicted: if NVHBM lands in 2028 on a common TSMC base die, the materials/MR-MUF moat matters less than core-die yield and capacity in exactly the window Bull #2 claims. One mild offset for 000660: Samsung, not SK hynix, carries the Google tail risk, and SK hynix is listed as a gainer if Google's HBM4E allocation tilts to it.

**[[Theses/NVDA - Nvidia]]: supports the §Industry Context "unexercised pricing power" lever.** The thesis already argues Nvidia under-prices and can reprice memory (SOCAMM at ~60% margin). This source extends that logic to HBM: owning the base-die spec turns three suppliers into price-takers, which is worth $10.5–16.4B per 10% price move. That is a gross-margin lever consensus does not model as a Nvidia line item. Nvidia has no registered Conviction Triggers to touch. Risk to watch: first-generation serial-link execution and more dependence on TSMC 3nm.

**[[Theses/TSM - Taiwan Semiconductor]]: supports the HBM base-die foundry expansion paragraph** (2-of-3 HBM IDMs on TSMC). This source extends it to "paid on every path": NVHBM 3nm, SK hynix 12nm-class, Micron HBM4E, C-HBM4E N3P and CoWoS. The named bypasses (Google EMIB-T, SPHBM4 organic substrates, Samsung 2nm I/O die) all sit on the non-Nvidia side. No HIGH/LOW trigger is touched (the original HIGH block is exhausted).

**[[Theses/MRVL - Marvell Technology]]: supports Key Non-consensus Insight #3** ("Nvidia's $2B NVLink Fusion investment is a UALink containment move… Marvell is the contained party"). The author's map puts Marvell inside Nvidia's ecosystem and cites JPMorgan reading the stake as confirming Marvell as AWS's Fusion integration partner. There is a nuance the thesis should hold: Marvell's own custom HBM4E competes with NVHBM for the same customers, so containment is partial. The scorecard has Marvell/MediaTek at 0 / + / +, so it does not lose on any path. No HIGH/LOW leg is touched (those legs are Google contract, Trainium 3 allocation and Celestial).

**[[Theses/AVGO - Broadcom]]: challenges complacency.** The author (citing Counterpoint) says Broadcom has **no base-die answer** and is the last big design house outside Nvidia's orbit. AVGO's fate is tied to Google keeping TPU memory outside Fusion (scorecard + / − / −−). MediaTek, Google's second TPU designer, is now inside Fusion. This is a new risk vector for the AVGO thesis's custom-ASIC franchise, though the 55% base case keeps AVGO safe. Watch the mid-December FQ4 call for a named base-die partner.

**[[Theses/MU - Micron Technology]]: mildly supportive.** As the number-three supplier, Micron gains from standard parts that lower qualification barriers and needs only +2.2 points to offset a 10% cut. It has low non-Nvidia exposure (31–49%), however.

**[[Theses/AMD - Advanced Micro Devices]]: challenges.** AMD is behind on all three paths: NVHBM's claimed bandwidth and power gains plus cost widen Nvidia's lead, and AMD remains a weak buyer against strong supplier power.

**[[Theses/2454 - MediaTek]]: double-edged.** It has Nvidia money and Fusion access but must manage trust with Google and Nvidia at once. Watch how its "Icefish" TPU connects (over Fusion or Google's network).

**Honest read on signal:** much of the base-die standardisation story is already in the vault ([[Research/2026-10-18 - 000660 NVDA DRAM TSM MU - Nvidia Custom HBM Samsung TSMC 3nm Base Die - news]], [[Research/2026-10-21 - 000660 DRAM NVDA MU - Damnang NVHBM Will Increase Downward Pressure on HBM Prices - news]], [[Research/2026-08-30 - NVDA MU 000660 - Damnang NVHBM Contest for Power Over HBM - deep-dive]]). What is new here is (1) the ecosystem-vs-Broadcom-camp split after the Marvell and MediaTek deals, (2) the quantified Samsung path costs, (3) the 111% share-recovery proof that SK hynix bears the share loss, and (4) a dated catalyst list. All the quantities rest on the author's assumptions, so read them as order and range, not forecasts. They should not be propagated as data prints.

## Source Excerpts

> "The base die is a lever, and the prize is who sets the price."

> "Our view: TSMC and NVIDIA win on every path we can draw. SK hynix loses part of its NVIDIA premium and AMD falls behind on every path. Broadcom, Google and Samsung rise or fall together on one variable: whether Google keeps its TPU memory outside NVIDIA's NVLink Fusion."

> "NVIDIA's stake in that price is larger than TSMC's whole base-die market."

> "So design houses are no longer an independent camp. The practical split is between NVIDIA's ecosystem and Broadcom's camp."

> "Those needs add to 111.1 points. That cannot happen, because shares add to 100. Someone gives up share, and convergence on yield and capacity points at SK hynix, which holds the largest share (52%) and so has the most to give back."

> "The base case is small because the loss lands where Samsung's share is lowest (28% of NVIDIA's volume) and the growth lands where its share is highest (51% of non-NVIDIA volume)."

> "All three paths are 0% to 4% of 2028 operating profit. The first-order driver of Samsung's profit is still commodity DRAM price, and HBM structure is second-order."

> "Many items were confirmed through search summaries, not by opening the pages... Paths, odds and the signs in the scorecard are our subjective judgment."

Author's comment-section poll: who will Nvidia name as an NVHBM or Fusion partner at GTC DC on 2 December (neither Google nor Meta / Meta only / Google only / both)?
