---
date: 2026-10-25
tags: [research, Semiconductors, Physical-AI, Robotics, NVDA, 000660, MU, DRAM, AMD, INTC, ISRG, DE, TER, Samsung]
sector: Compute & AI Compute Accelerators
ticker: NVDA
source: 'https://www.damnang.com/p/physical-ai-explained'
source_type: deep-dive
publication: 'Damnang Research'
author: 'Damnang'
published: 2026-10-23
propagated_to: [NVDA, 000660, MU, ISRG, DE, TER, AMD, INTC, UBER]
---

# Physical AI Explained: Damnang's Eight-Layer Stack, Three Revenue Clocks, and When Semiconductor Suppliers Rerate

## Thesis Delta

Consensus treats "Physical AI" as one humanoid-shaped TAM that flows mostly to [[Theses/NVDA - Nvidia]] through data-center training and Jetson/Thor, and it prices the theme on announcements: demos, keynote slides, humanoid unit forecasts. **Damnang's eight-layer decomposition implies the opposite in three ways.** (1) The revenue running today sits almost entirely *outside* humanoids: industrial robots (603,307 installs, $18.6B in 2025), driver-assistance chips (Mobileye 10M chips in one quarter), warehouse automation, defense drones, surgical systems, machine vision. Humanoids are still mostly research and education units. (2) Physical AI revenue runs on **three different clocks**: development compute (L1, paid before any machine ships and not separable from general AI capex), per-unit component content (L3–L7, set by customers' production volume × design-win value), and installed-base usage (L8: software, service, consumables, the [[Theses/ISRG - Intuitive Surgical]] instrument model). A single "robot units × chip content" model mixes the three clocks up. (3) For memory ([[Theses/000660 - SK Hynix]], [[Theses/MU - Micron Technology]], the DRAM sleeve), Physical AI exposure scales with **memory capacity per device**, set by model size and the range of tasks run on-device, not with unit counts. For large-cap semis, robotics revenue is too small to move near-term EPS, so any rerating is about **how long growth lasts, not this year's earnings**. Damnang also states plainly that the first company to win technically may not deliver the best investment return.

**What the market has wrong (per this source):** the priced variable is announcement cadence and humanoid unit TAM; the source variable is *conversion of customer production plans into firm orders and repeat orders*, plus *cost per machine falling faster than ASP*. The author expects "a series of announcements about broader adoption later this year and early next year" to trigger a rebound and rerating in semiconductor and AI stocks. That is a sentiment call, not a modelled one.

**Conviction-trigger touch:** none fired. [[Theses/NVDA - Nvidia]] carries no pre-registered `## Conviction Triggers` block, so no named observable to test. [[Theses/TER - Teradyne]] triggers key on Compute SoC mix and the HBM5 test split; robotics appears only as the CLOSE-case residual ("cyclical SoC + industrial robotics"), and this source gives no Universal Robots data. [[Theses/000660 - SK Hynix]] HIGH/LOW/CLOSE legs are Rubin/HBM-share based. Untouched. **Named observables for `/sync` review (flag-only):** Tesla Optimus real-environment demo before YE2026 (industry chatter); Amazon home-humanoid internal target (launch ≤3 yrs, full rollout ≤5 yrs; single-engineer hearsay); Apple robotic-arm HomeView device (rumor).

**Mental-model triggers fired:** Semis #1 bottleneck test, *consistent with* the vault's [[Macro & Technology/Humanoid Robotics Supply Chain]] "no bottleneck" finding (Damnang names no scarce layer). Base-rate / size-dilution (new-business revenue vs total-company earnings decides rerating size). Priced variable vs source variable (announcements vs firm orders). Unit-economics crossover (cost-down vs ASP-down decides whether volume adds profit or adds funding need). Technology-winner ≠ return-winner (expectations already in the price).

## Summary

Damnang Research (written for investors who want to learn the stack, with a "not a recommendation" disclaimer) opens from Jensen Huang's June 2024 COMPUTEX keynote framing Physical AI as AI that understands physics and works alongside people in shared spaces. The piece then asks what separates Physical AI from the robots that have existed for decades. Its answer is mechanical. Physical AI is a closed loop: sensors capture the environment, an AI model decides an action, control systems turn the action into movement, and sensors measure the result to adjust the next action. Classical automation replays a fixed sequence. Physical AI changes its behaviour as conditions change. Because the output is a moving physical machine, **response time and safety matter alongside decision accuracy**. That one sentence carries the whole semiconductor argument later in the piece: the on-device compute, memory, power, and safety-silicon requirements all come from real-time, power-limited, heat-limited closed-loop control. The author stresses the category is broad: vehicles, industrial equipment, drones, agriculture, mining, surgical systems, and data-center cooling, not only humanoids.

The second section is a deployment census by machine category. Its point is that commercial revenue already exists and is concentrated where the operating environment can be *bounded*. Industrial robots: 603,307 new units worth $18.6B in 2025 on an installed base above five million. The author notes these figures include conventional automation, and that robots running general-purpose learned models are "still being demonstrated and validated in the field". Automotive: Mobileye shipped 10M driver-assistance chips in 2Q26 on $508M total revenue; Waymo runs at least 500,000 paid rides a week across 15 US cities; Tesla runs paid robotaxi in parts of Texas and Florida. Logistics: warehouses suit repeated deployment because work areas, routes and SKU ranges can be fixed in advance. Amazon has deployed over one million robots since 2012, and Symbotic reported $720.8M for the June-2026 quarter (+22% YoY). Service robots: about 250,000 professional units sold in 2025 (+24%), 47% of them transport robots. Humanoids: CCID counts about 17,000 shipped in 2025 and about 19,100 in 1H26 alone, but those totals include research and education product, and over 70% of Unitree's 5,215 2025 units went to those uses. Drones: AeroVironment FY (Apr-2026) revenue of about $1.98B, with uncrewed systems at 77% of 4Q revenue; Skydio supplies more than 1,200 US police and fire agencies. Agriculture and mining: Deere See & Spray covered more than five million acres in the 2025 season with a company-claimed ~50% average herbicide reduction, and Komatsu put its 1,000th autonomous haul truck into service in April 2026. Surgery: 12,094 da Vinci systems installed at end-September 2026 and Intuitive 2025 revenue of about $10.06B. The author separates that surgeon-controlled market from autonomous-surgery research, which is still on tissue outside the body. Stationary equipment: Cognex 2025 revenue of $994M for machine vision, and Google AI cooling control since 2018. The pattern running through the census: **deployment leads where the task, the space, or the operator is constrained**. General-purpose open-environment autonomy is the frontier, not the revenue base.

The third and fourth sections build the eight-layer architecture (see Framework below) and map revenue onto it. Training data comes from teleoperation records, video of real work, and simulation. It is processed in training data centers (L1: GPUs + HBM) to produce a model (L2), which runs either on the machine or on a networked server. In deployment, sensors (L6) report box position and arm state. On-device AI chips and memory (L3) compute the next move within a time budget and inside power and heat limits. Here Damnang makes the memory point explicitly: capacity is the room for model plus working data, bandwidth is bytes per second, and "even with high computing performance, execution speed is limited if data cannot be supplied in time". Drive circuits (L5) compare joint position to target, and power semiconductors adjust motor current to set torque and speed. Actuators (L7: motors, gear reducers) deliver force. Safety control (L4) runs **separately from AI**. It limits speed or stops motion on overheating or lost sensor signals "without waiting for AI's next decision", and it has to stop safely, for example keeping hold of a heavy box rather than cutting power and dropping it. Finished-machine and operations companies (L8) configure all of this for a site and keep servicing it afterwards. Revenue follows a time sequence. L1 compute is bought (or rented in the cloud) *before* any machine sells, and depends on research scale, not robot units. Damnang warns that "total data center revenue cannot be treated as Physical AI revenue". Once designs freeze, spending moves to per-device components: L3 compute (NVIDIA, AMD, Intel, Qualcomm, plus automotive/embedded suppliers), L4–L6 power, control and sensors (Infineon, TI), L7 joints, and memory (Micron, Samsung, SK hynix). After installation, L8 earns through machine sales, software fees, maintenance, or consumables. Two caveats protect the reader from naive bottom-up maths. The supplier of development equipment is "not always" the supplier of production-machine chips. And integrated parts can replace discrete ones, so joint or sensor counts "cannot be directly translated into a particular supplier's unit sales".

The fifth section is the investor frame. Damnang expects Physical AI stocks to **diverge** as real adoption changes each company's earnings outlook. Early on, announcements and new customers lift expectations; later, revenue and profitability decide them. The first real catalyst is customer production plans becoming concrete orders with delivery schedules and volumes, and especially *existing customers placing repeat orders*. Share prices can move on that before revenue is recognised, and the author weights early-customer expansion above an initial product launch. Rerating size depends on company size. At a large semi, fast robotics growth barely moves total earnings, so investors re-assess growth *duration*. At a smaller company with high exposure, orders move the whole outlook, but customer production delays hit just as hard. "The growth rate of a new market and the earnings growth rate of an individual company therefore need to be calculated separately." ASP pressure should rise with adoption. Companies that cut per-machine manufacturing, installation and support cost faster than price gain profit per machine with scale. Those that can't will need more funding as shipments grow. Sustained orders plus improving profitability, seen together, justify both higher estimates and a higher multiple. Valuation closes the argument. Upside is largest where the existing business, after it recovers, supports the price and estimates include little new demand. Where the price already assumes rapid adoption and high share, results must beat that bar. Hence the technology leader may not be the return leader. The author's closing personal view is that broader-adoption announcements in late 2026 and early 2027 could trigger a rebound and rerating across semiconductor and AI stocks.

## Framework / Mental Model

### Damnang's eight-layer Physical AI stack

The author notes that sensors, compute, number of driven axes and safety architecture vary by machine. Real component configurations will not follow the layers exactly, so treat this as a mapping tool, not a BOM.

| Layer | Role | Semiconductor / component requirement | Named suppliers (source) | Revenue driver |
|---|---|---|---|---|
| **L1 Training infrastructure** | Data centers that train robot models on teleop records, real-work video, simulation data | AI accelerators (GPUs) + **HBM** for data supply | NVIDIA, AMD (GPUs); cloud | Research scale / compute usage, *before* machine sales; not separable from general AI capex |
| **L2 AI model** | Learned mapping from what the robot sees to the movements it should make | Runs on device or on networked server | Model developers / OEMs | Separate licence fee OR bundled to sell own machines |
| **L3 Device compute & memory** | Runs the model inside the machine within time, power, heat limits | AI chips; memory capacity (model + working data) and bandwidth | NVIDIA, AMD, Intel, Qualcomm, automotive/embedded vendors; Micron, Samsung, SK hynix | Customers' production volume × value of selected product; memory = devices × capacity/device × mix × price |
| **L4 Safety control** | Monitors equipment independently of AI; limits/stops on fault | Safety-control chips, fault-detection circuits | (Infineon / TI grouped across L4–L6) | Per-unit content |
| **L5 Drive circuits** | Turns AI movement targets into motor current (torque, speed) | Control chips; power semiconductors | Infineon, TI | Per-unit content |
| **L6 Sensors** | Cameras for scene/object; joint and hand sensors for position and grip force | Image sensors, position/force sensing | Infineon, TI (and others) | Per-unit content; integration can collapse discrete parts |
| **L7 Actuators** | Motors + gear reducers deliver force to joints | Mechanical (reducers trade speed for torque) | Joint-component suppliers | Per-unit content; joint count ≠ supplier units |
| **L8 Finished machine & operations** | Configures stack to site (aisles, box sizes, human co-working), maintains, updates software | System integration | OEMs/operators (e.g. Intuitive) | Machine sales and/or recurring software, service, consumables |

### Two control loops, one architectural separation

- **Fast inner loop (L5 + L7 + L6):** joint control keeps comparing current position with target and adjusting current while the AI is still computing the next target. Joint control does not wait for the AI.
- **Slow outer loop (L6 → L2/L3):** sensors + task instruction → model → new movement targets.
- **Independent safety channel (L4):** runs in parallel with both and can override them. "Safe stop" is design-specific: a robot holding a load may need to hold it while stopping.

The investable point: safety and drive silicon (L4/L5) are **mandatory per axis and per machine whether or not the AI model is good**. Compute and memory content (L3) scales with the model's ambition.

### Three revenue clocks

| Clock | Layers | When revenue appears | What it scales with | Attribution trap |
|---|---|---|---|---|
| Development | L1 (and L2 if licensed) | Before machines ship | Research intensity, compute rented/bought | Same GPUs train non-robot AI; can't call DC revenue "Physical AI" |
| Production | L3–L7 | After design freeze, with customer production | Units × design-win value × content/device | Dev-equipment vendor ≠ production-chip vendor; integration replaces discrete parts |
| Installed base | L8 (and L2 if subscription) | After installation, recurring | Utilisation, procedures, software seats | Depends on business model (sell-once vs razor/blade) |

### Rerating sequence (author's method)

1. **Expectation phase:** product announcements and new-customer names lift multiples.
2. **Order conversion:** customer production plans → firm orders with delivery schedules and volumes. Price can move before revenue recognition.
3. **Repeat orders from early customers.** The author treats this as stronger evidence than a first launch.
4. **Size check:** new-business revenue ÷ total-company earnings. Small share means a duration rerating; large share means an earnings rerating, with the same leverage on delays.
5. **Unit-economics check:** if per-machine cost falls faster than ASP, volume adds profit. If not, volume adds funding need.
6. **Price check:** is new demand already in the estimates and multiple? Best setups: existing business supports the price after it recovers, and estimates include little new demand.

## Evidence

Every figure below reaches the vault through one author post and is tagged `[1×: …]` accordingly. Primary-company or IFR/CCID filings were not re-pulled at ingest [1×: web: damnang.com].

### Commercial deployment census (as cited by Damnang)

| Category | Data point | Tag |
|---|---|---|
| Industrial robots | **603,307** new installs in 2025, worth **$18.6B**; installed base **>5M** (includes conventional automation) | [1×: Damnang, IFR-type data] |
| Industrial robots, learned models | General-purpose learned-model robots "still being demonstrated and validated in the field" | [1×: Damnang] |
| ADAS | Mobileye **10M** driver-assistance chips shipped in **2Q26**; total company revenue **$508M** | [1×: Damnang citing Mobileye] |
| Robotaxi | Waymo **≥500,000** paid rides/week in **15** US cities | [1×: Damnang citing Waymo] |
| Robotaxi | Tesla paid robotaxi service in parts of Texas and Florida | [1×: Damnang] |
| Warehouse | Amazon **>1M** robots deployed since 2012 | [1×: Damnang citing Amazon] |
| Warehouse | Symbotic quarter to June 2026 revenue **$720.8M**, **+22%** YoY | [1×: Damnang citing Symbotic] |
| Professional service robots | ~**250,000** sold in 2025, **+24%**; transport **117,500** (**47%**) | [1×: Damnang citing IFR] |
| Humanoids | ~**17,000** shipped 2025; ~**19,100** in **1H26** alone (includes research/education) | [1×: Damnang citing CCID] |
| Humanoids | Unitree sold **5,215** in 2025; **>70%** for research/education | [1×: Damnang citing Unitree] |
| Drones | AeroVironment FY to Apr-2026 revenue ~**$1.98B**; uncrewed systems **77%** of 4Q revenue | [1×: Damnang citing AV] |
| Drones | Skydio supplies **>1,200** US police and fire agencies | [1×: Damnang citing Skydio] |
| Agriculture | Deere See & Spray on **>5M** acres in 2025 season; ~**50%** avg herbicide reduction (company claim) | [1×: Damnang citing Deere] |
| Mining | Komatsu **1,000th** autonomous haul truck in service, **April 2026** | [1×: Damnang citing Komatsu] |
| Surgical | da Vinci installed base **12,094** at end-Sep 2026 | [1×: Damnang citing Intuitive] |
| Surgical | Intuitive 2025 revenue ~**$10.06B** | [1×: Damnang citing Intuitive] |
| Surgical, autonomous | Research only, selected tasks on tissue outside the body | [1×: Damnang] |
| Machine vision | Cognex 2025 revenue **$994M** | [1×: Damnang citing Cognex] |
| DC cooling | Google AI-controlled cooling since **2018** | [1×: Damnang] |

### Industry Insight box (hearsay / rumor, as labelled by author)

| Claim | Source quality | Tag |
|---|---|---|
| Amazon pursuing **home** humanoid; internal goal launch within **3 years**, rollout complete within **5 years**; more weight on general-purpose model team | Single Amazon AI engineer, in person | [1×: Damnang hearsay] |
| Tesla may have humanoid (Optimus) news before end-2026; key test is real environments without human assistance | "People in the industry" | [1×: Damnang rumor] |
| Apple developing home device adding a robotic arm to HomeView, turning screen toward the user on voice | "There is talk" | [1×: Damnang rumor] |

### Supplier map by layer (as named)

| Layer group | Named companies | Tag |
|---|---|---|
| L1 training GPUs | NVIDIA, AMD | [1×: Damnang] |
| L3 device compute | NVIDIA, AMD, Intel, Qualcomm + automotive/embedded suppliers | [1×: Damnang] |
| Memory (cross-platform) | Micron, Samsung, SK hynix | [1×: Damnang] |
| L4–L6 power, control, sensors | Infineon, TI (examples) | [1×: Damnang] |
| L8 installed-base model example | Intuitive Surgical (instruments) | [1×: Damnang] |

### Cross-check against vault data

| Item | Damnang | Vault | Read |
|---|---|---|---|
| Humanoid 1H26 shipments | ~19,100 (CCID) | ~19.1k (SAG via Bloomberg) in [[Macro & Technology/Humanoid Robotics Supply Chain]] | Consistent figure, different attribution. Treat as one data point, not two sources |
| Komatsu autonomous haul trucks | 1,000th in service Apr 2026 | "700+" in [[Theses/DE - John Deere]] construction-autonomy gap | Vault figure stale; widens the construction gap the DE thesis already flags |
| da Vinci installed base | 12,094 (end-Sep 2026) | ~11,100 base cited in [[Theses/ISRG - Intuitive Surgical]] business model | Vault business-model text is on an older base; check Key Metrics refresh |
| Humanoid chip market | Not sized | TrendForce ~$48M by 2028 (macro note) | Damnang's size-dilution point agrees: immaterial to NVDA earnings |

## Contradiction Check

**[[Theses/NVDA - Nvidia]] Bull Case "Physical AI becomes a multi-trillion-dollar market; Nvidia owns the full stack from training → simulation → edge inference": supports the stack claim, challenges the attribution.** Damnang puts NVIDIA in both L1 and L3, which fits the vault's three-computer framing (DGX / Omniverse / Jetson-Thor). But he explicitly says development-compute revenue "cannot be treated as Physical AI revenue" and that "the company supplying development equipment is not always the company supplying chips for production machines". In ADAS, the only Physical AI category already at volume production, the cited at-scale chip vendor is **Mobileye**, not NVIDIA. That bears directly on Outstanding Question "Can Physical AI demonstrate commercial ROI at enterprise scale within 18 months?" and on Risk #6 (Physical AI timeline). His size-dilution point (large company, small new business → duration rerating, not earnings) matches the vault's Management & Culture read that the "Physical AI slogan [is] already consensus" at ~25x. Net: no change to the core data-center thesis; the Physical AI leg stays **option value**, consistent with the macro note's $48M humanoid-chip sizing. Conviction unchanged.

**[[Theses/000660 - SK Hynix]] / [[Theses/MU - Micron Technology]] / DRAM sleeve: weak support for a second memory-demand vector, explicitly unquantified.** Damnang names all three memory makers as cross-platform L3 suppliers and gives the right driver: devices × capacity per device × mix × price, with capacity per device rising with model size and on-device task range. That is a content-per-device argument, structurally like the AI-PC / edge-inference story, and it does **not** touch any 000660 or MU Conviction Trigger (those are Rubin/HBM-share, LTA and contract-price based). Treat it as long-dated optionality. Nothing here changes the 2026–27 HBM4 share debate covered in [[Research/2026-10-13 - 000660 NVDA DRAM - Damnang What Is Happening in HBM4 - deep-dive]].

**[[Theses/ISRG - Intuitive Surgical]] Key Non-consensus Insight "hardware monopolist → surgical intelligence platform" (83–85% recurring): supports.** Damnang picks Intuitive's instruments as *the* L8 example of installed-base usage driving follow-on purchases. That is the vault's thesis in one sentence, so it confirms the vault's view without adding new information. He also draws the line the vault draws between surgeon-controlled systems (the commercial market) and autonomous surgery (research on tissue outside the body). That supports the view that "AI threat to ISRG" is distant. The 12,094 installed-base figure is newer than the ~11,100 in the thesis business-model text and should be reconciled at the next Key Metrics refresh.

**[[Theses/DE - John Deere]] Key Non-consensus Insight on the narrowing tech lead and the construction autonomy gap: supports, and the gap is wider than the thesis states.** See & Spray at >5M acres with ~50% herbicide reduction supports the precision-ag/platform premium (company-claimed figure). But Komatsu's 1,000th autonomous haul truck (April 2026) beats the thesis's "700+". That **widens** the construction-autonomy gap behind Deere's "Dusty" and strengthens the bear-side point that the market may over-extrapolate the ag premium into construction. No conviction move. Flag for `/sync` as a stale-number update.

**[[Theses/TER - Teradyne]] (Universal Robots cobot leg): low-signal.** Industrial robot installs (603k units, $18.6B) and the "general-purpose learned models still in validation" line fit the macro note: the cobot incumbent's market is real and conventional, and the humanoid story has not yet displaced it. No UR data, no trigger touch.

**[[Theses/AMD - Advanced Micro Devices]] / [[Theses/INTC - Intel]]: neutral.** Both are named in L1 (AMD) and L3 (AMD, Intel). No share, design-win, or revenue data, so nothing touches their triggers (MLPerf gap, hyperscaler GW, 18A yield).

**[[Theses/UBER - Uber]] "Waymo disintermediation has crossed from hypothetical to evidenced": supports.** At least 500k paid rides per week across 15 US cities, plus Tesla paid service in TX/FL, is scale evidence that the autonomy layer is commercial and owned by operators other than Uber. Weak-match only. The source does not discuss Uber.

**[[Macro & Technology/Humanoid Robotics Supply Chain]] "Demand quantity is real; demand quality is not": supports strongly.** Damnang's own numbers (more than 70% of Unitree units for research/education; humanoid totals that include education product) match the macro note's "performative rather than functional" read. The Amazon home-humanoid timeline (launch ≤3 years) is the one new forward observable here, and it is single-source hearsay.

**Honest signal read.** This is mostly an **explainer**, accurate and well organised, but it does not contradict any priced-in view through new data. Its non-consensus value is in the *frame*: three revenue clocks, the dev-vendor ≠ production-vendor warning, memory as content-per-device, size-dilution of rerating, and the cost-down-vs-ASP crossover. Each figure is single-sourced through the author. The closing rerating call is a personal sentiment view with no model behind it. Conviction and status unchanged everywhere.

## Source Excerpts

> "Physical AI systems use sensors to understand their surroundings and AI to decide how a machine should move."

> "Because these systems move physical machines, response time and safety matter alongside the accuracy of their decisions."

> "These figures cover the entire industrial robot market, including conventional automation. Robots that use general purpose learned models to carry out complex tasks are still being demonstrated and validated in the field."

> "More than 70% of the 5,215 humanoids Unitree sold in 2025 were intended for those uses."

> "Even with high computing performance, execution speed is limited if data cannot be supplied in time. In a robot, the next movement must be calculated within the required time while staying within power and heat limits."

> "If a motor overheats or a sensor signal is lost, the system is designed to limit speed or stop movement without waiting for AI's next decision."

> "However, the same equipment is also used to develop other types of AI, so total data center revenue cannot be treated as Physical AI revenue."

> "The company supplying development equipment is not always the company supplying chips for production machines."

> "The number of joints or sensors therefore cannot be directly translated into a particular supplier's unit sales."

> "Even with the same number of machines deployed, memory spending varies with the model used and the range of tasks processed inside each device."

> "I think expansion by early customers provides more evidence of the industry's growth potential than an initial product launch."

> "The growth rate of a new market and the earnings growth rate of an individual company therefore need to be calculated separately."

> "This is why the company that succeeds first technologically may differ from the company that delivers the higher investment return."

> "Personally, I think a series of announcements about broader adoption later this year and early next year could trigger a rebound and rerating in semiconductor and AI stocks."
