---
snapshot_of: "[[Macro & Technology/AI Generated Media and Storage]]"
snapshot_date: 2026-09-07
snapshot_trigger: deepen
snapshot_batch: deepen-STORAGE-2026-09-07-211527
publish: false
date: 2026-09-07
tags: [macro, research, NAND, HDD, AI, semiconductors, storage]
status: active
sector: NAND Memory & Storage
source: "User-provided starting analysis; expanded with company disclosures, industry research and an explicit analyst scenario model, as of 2026-09-06"
---
# AI Generated Media and Storage

## Summary

With 20% additional NAND wafers on newer processes and only 5–10% of existing throughput converted, annual NAND output reaches 1.62–1.80 ZB in 2030, +35–50% rather than the original +121%; applying the same limited-conversion exercise to HDD gives 2.38–2.63 ZB, +16–28% rather than +99%, so the unchanged demand forecast exceeds both supply ranges before adding further AI-media demand. [est.]

| Annual supply, 2026 → 2030 [est.] | Physical throughput | Storage intensity across all nearline drives / NAND wafers | Resulting bit output |
|---|---|---|---|
| NAND, limited conversion | Array wafers/month +20% | Weighted good bits/wafer +12.5–25%, not +84% | 1.20 → 1.62–1.80 ZB; 7.8–10.7% CAGR |
| Nearline HDD, limited conversion | Units/year +8.2% | Weighted TB/drive approximately +11–23%, not +94% | 1.90 → 2.28–2.53 ZB |
| All HDD, including declining legacy shipments | Nearline path above; legacy bits −10% annually | New/converted nearline cohort at 40–50 TB | 2.05 → 2.38–2.63 ZB; 3.8–6.4% CAGR |

Baseline 2030 demand remains 2.52 ZB for NAND and 4.25 ZB for HDD, leaving 29–36% and 38–44% respectively uncovered by these supply scenarios; central AI-media adoption adds another 42 EB of NAND and 146 EB of HDD above the allowance already embedded in that baseline, widening the uncovered fractions to 30–37% and 40–46%. [est.] These are conditional imbalances in desired purchases, not a forecast that unfilled orders persist unchanged despite higher prices, lower retention or additional investment.

The original density increases were top-down assumptions without an audited production-migration schedule, and we withdraw their status as a validated base case; the cohort formulation is more transparent, but its low conversion shares also require evidence, because replacement production can move into a new building without adding net wafer throughput, while HDD manufacturers can increase capacity per drive without increasing assembly units.

### Accounting and provenance

All capacity units are decimal: 1 EB = 1 million TB = 1 billion GB; 1 ZB = 1,000 EB. NAND output means good memory-array bits, HDD output means marketed drive capacity, and the model uses an illustrative raw-NAND/host-capacity factor of 1.08 when comparing usable SSD capacity with HDD; manufacturer overprovisioning varies, so this adjustment is a sensitivity rather than a universal specification. [est.]

| Quantity | Correct interpretation | Mistake that inflates demand |
|---|---|---|
| Generated data, EB/year | A flow of unique encoded outputs, before retention and substitution adjustments | Counting streamed traffic, tokens processed or repeated training epochs as newly stored files |
| Retained logical data, EB | The accumulated corpus after deletion, including genuine versions and derivatives | Treating the entire accumulated corpus as a fresh purchase every year |
| Physical storage requirement, EB | Logical bytes × protection overhead ÷ target occupancy, allocated across media | Adding triple replication, erasure coding, backups and a general 'copies' multiplier to the same protection requirement |
| Annual hardware purchases, EB/year | New required capacity plus replacement of retired equipment, net of reusable capacity | Buying the same cache again whenever its contents turn over |
| Fab utilisation | Actual wafer processing relative to currently operating manufacturing capacity | Treating retired tools as idle capacity available to restart immediately |
| Drive occupancy | Stored bytes relative to installed usable capacity | Interpreting full fabs as evidence that every deployed drive is full |

Company statements carry `[IR]`, original industry estimates carry a named source tag, and our assumptions and calculations carry `[est.]`; all forward model tables are estimates, with rounded presentation despite unrounded calculations in [[Research/Models/2026-09-06 - NAND HDD 2030/model-results.json]]. That 6 September bundle remains an immutable original benchmark; the current conversion scenarios and recalculated balances are in [[Research/Models/2026-09-07 - NAND HDD Conversion Scenarios/model-results.json]], with the original demand and retention paths held unchanged. The new supply values describe full-year-average 2030 throughput, not December exit rates; public conversion schedules do not justify a new precise annual supply ramp for the intervening years.

## 1. Why would we retain so much AI-generated content?

### Retention creates a durable corpus, but not a universal obligation

Persistent personal libraries, unfinished creative projects, business records and reusable agent context create reasons to retain outputs that would previously never have existed; AI also makes it cheap to create variations that users may preserve without revisiting, so low viewing frequency does not imply immediate deletion, although it does weaken the case for keeping the full payload on expensive, continuously accessible flash.

| Retention motive | Mechanism for additional stored bytes | Limitation on the NAND claim |
|---|---|---|
| Personal media libraries | Users preserve synthetic photographs, avatars, music and family videos alongside captured media | Rarely accessed originals can migrate to HDD; an SSD index or thumbnail does not imply an SSD copy of every original |
| Creative workflows | Edits, source assets, revisions, alternate takes and collaboration create more than one useful object per finished output | Rejected generations and reproducible intermediate states can expire; derivatives must be measured rather than assigned a blanket multiplier |
| Enterprise records | Approved designs, communications, customer interactions and agent actions may need an auditable history | Retention differs by organisation and data class; preserving an action log need not preserve every inference tensor or rejected media draft |
| Persistent agents | User preferences, task history and retrieved evidence improve future actions | Summaries, structured state and pointers can replace full replay; valuable context is not proportional to raw byte volume |
| Personalised entertainment | Many users receive different assets rather than consuming one shared master | Ephemeral streams may never become a durable library, and users' willingness to pay governs how much production is economical |

The literal proposition that all LLM, chatbot and AI-service output must be stored indefinitely is contradicted by current product policies, although default persistence in some products gives the weaker proposition, that useful user libraries will accumulate, a real commercial foundation.

| Service or interface, checked September 2026 | Published retention behaviour | Model implication |
|---|---|---|
| ChatGPT consumer chat history | Ordinary chats remain until deleted; deletion is generally scheduled within 30 days, subject to stated exceptions; Temporary Chats are retained for up to 30 days; Library files have separate management rules | Default persistence is real, but temporary usage, deletion and separate file policies invalidate an all-content assumption. [web: help.openai.com] [Policy](https://help.openai.com/en/articles/8983778-chatgpt-data-controls-faq) |
| OpenAI API | Retention depends on endpoint and controls; Responses normally has a 30-day application-state period, some conversation/file objects persist until deletion, and video outputs have a 48-hour download period followed by abuse-monitoring retention | API generation does not automatically create a permanent provider-hosted user library; a downstream application may separately retain the output. [IR] [Endpoint policies](https://developers.openai.com/api/docs/guides/your-data) |
| Gemini Apps | Activity auto-deletes after 18 months by default; users can choose other periods or disable auto-deletion; with activity off, some conversations are retained for 72 hours | Retention is policy-dependent and finite by default for this product; activity history is not a direct measure of all Google media storage. [web: support.google.com] [Privacy hub](https://support.google.com/gemini/answer/13278892) |
| Anthropic commercial services | API inputs/outputs are generally deleted within 30 days, with exceptions including Files, agreed controls and specified safety/legal needs; saved product conversations follow different rules | Persistent applications and transient API traffic must be modelled separately. [web: privacy.claude.com] [Commercial retention policy](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data) |

These policies establish product behaviour, not the physical storage tier used behind each service, and neither a provider's deletion policy nor its default persistence tells us how many copies the user, employer or third-party application keeps elsewhere; we therefore separate the retained fraction from the proportion of that retained corpus kept on NAND, with no assumption that privacy deletion eliminates all downstream copies or that a saved chat proves an all-flash architecture.

### The economics favour retaining useful outputs, not unlimited free retention

Cloudflare R2 Standard charges $0.015/GB-month for storage, before operation charges, while Google's listed Veo 3.1 Lite generation price starts at $0.05/second for 720p video. [IR] [R2 pricing](https://developers.cloudflare.com/r2/pricing/) · [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing) At an assumed encoded bitrate of 10 Mbps, a minute occupies 75 MB and costs approximately $0.0135 per year to retain at the R2 storage rate, against $3 to generate at that Veo rate; retaining a useful result is inexpensive relative to generating it, but this comparison uses retail service prices, not the operator's NAND cost or proof that R2 stores the payload on SSD. [est.]

| Library example at unchanged prices | Logical storage | Annual storage charge at $0.015/GB-month |
|---|---:|---:|
| One minute of 10 Mbps video | 0.075 GB | $0.0135 |
| Ten minutes/day, one year's accumulated output | 273.75 GB per user | Approximately $49 to carry the completed library for another year |
| Same production for five years, no deletion | 1.37 TB per user | Approximately $246/year at the end of year five |
| One billion users with that five-year library | 1.37 ZB logical | Approximately $246 billion/year |

Entire table `[est.]`; the first year's average bill is lower because the library accumulates during the year, and future service prices may fall. At the same generation tariff, one billion users generating ten minutes every day would spend approximately $10.95 trillion annually, so mass adoption requires radically lower generation cost, restricted output, cross-subsidy or monetisation that does not exist at today's listed price; cheap storage relative to generation strengthens the retention argument only after the generation-economics constraint is addressed. [est.]

### The strongest observed challenge is low reuse and alternative representation

LatentBox, a May 2026 research prototype, studies a generative-image platform with 92.3 million images and 2.07 billion view events; its trace finds that 69% of images receive fewer than ten views, while its latent-representation design reports a 78.7% persistent-storage reduction. [1×: LatentBox preprint] [Paper and methodology](https://arxiv.org/html/2605.19385v1) This is evidence that generated-image libraries can become cold and that exact pixel files are not the only possible stored representation, not a production-wide savings forecast; the design retains compressed latent information and a decoder rather than assuming that a prompt alone can faithfully recreate an output, and its image results cannot be applied wholesale to video, enterprise audit records or every generative model.

## 2. How large could AI media become in NAND terms?

### Today's activity counters are not storage forecasts

| Public activity disclosure | What the company actually counted | Scale check, not a storage measurement |
|---|---|---|
| Google, I/O 2026: over 100 billion SynthID-watermarked images and videos | Cumulative outputs across products, with no disclosed image/video byte mix or retained inventory [IR] | At 5 MB each, 100 billion images are 0.5 EB; at eight seconds and 10 Mbps each, 100 billion videos are 1 EB [est.]. [Google disclosure](https://blog.google/intl/en-africa/products/explore-get-answers/sundar-pichai-io-2026/) |
| Google Flow, February 2026: over 1.5 billion images and videos | Cumulative product activity, potentially overlapping the broader Google count [IR] | Do not add it to SynthID as an independent global volume. [Flow update](https://blog.google/innovation-and-ai/models-and-research/google-labs/flow-updates-february-2026/) |
| Adobe: over 29 billion Firefly images | Cumulative generated images, not daily users or retained bytes [IR] | At 5 MB each, approximately 0.145 EB before protection and retention adjustments [est.]. [Adobe facts](https://www.adobe.com/about-adobe.html) |
| OpenAI, August 2026: over one billion people using ChatGPT | Product reach, not one billion daily video generators [IR] | Neither registered users nor the share of multimedia-related messages supplies a video-minutes/day denominator. [Usage analysis](https://openai.com/index/how-the-world-is-putting-chatgpt-to-work/) |

There is no public global census of retained AI-media bytes, nor a disclosed industry-wide split between HDD and NAND for those bytes; these company counters demonstrate adoption but do not establish that user-generated media already consumes hundreds of EB of new NAND annually, and their mixture of cumulative outputs, users and activity categories prevents an honest conversion into a precise measured 2026 market share.

### Gross-byte sensitivities

For video, annual encoded output in EB equals `daily-equivalent users in billions × minutes per user per day × Mbps × 2.7375`; for images, it equals `daily-equivalent users in billions × images/day × MB/image × 0.365`. A 'daily-equivalent user' is an activity normalisation, not necessarily a distinct human opening an app daily, and machine-generated creative workflows can contribute to the same denominator without permitting us to count one person separately for every service.

| Illustrative activity | Annual unique encoded output |
|---|---:|
| 100 million daily-equivalent users, one video minute/day, 10 Mbps | 2.74 EB |
| 100 million, ten minutes/day, 10 Mbps | 27.38 EB |
| One billion, ten minutes/day, 10 Mbps | 273.75 EB |
| One billion, ten minutes/day, 25 Mbps | 684.38 EB |
| One billion, ten images/day, 5 MB/image | 18.25 EB |
| One billion, ten audio minutes/day, 128 kbps | 3.50 EB |
| One billion, twenty text outputs/day, 2 KB/output | 0.0146 EB |
| Same text activity with 100 KB of stored text/trace per output | 0.73 EB |

Entire table `[est.]`; these are before retention, derivative files, protection or substitution. Video dominates this particular byte model, whereas text conversations can create commercially valuable persistent state without creating a comparably large media-capacity market; KV tensors, embeddings, attachments and tool traces are separate objects, so none of the small text calculations should be misread as an estimate of total inference-memory demand.

### A cohort model, rather than a generated-bytes multiplier

The model starts an incremental AI-media corpus in 2026 and follows its annual additions and deletions through 2030; pre-2026 media stock is excluded, so this is a forward scenario rather than a reconstructed global installed base. The equations preserve the distinction between a growing persistent library and a reusable hot working set:

```text
G[t] = encoded video + images + audio generated during year t
B[t] = B[t-1] × (1 - deletion) + G[t] × retention × derivatives × net_new
P_N[t] = B[t] × flash_share × protection / occupancy × raw_to_host
P_H[t] = B[t] × (1 - flash_share) × protection / occupancy
Q_N[t] = G[t] × derivatives × net_new × (1 - retention × flash_share)
         × protection / occupancy × raw_to_host × hot_days / 365
NAND purchases[t] = max(0, P_N[t] + Q_N[t]
                          - (1 - NAND_replacement) × A_N[t-1])
HDD purchases[t] = max(0, P_H[t] - (1 - HDD_replacement) × A_H[t-1])
A_N[t] = A_N[t-1] × (1 - NAND_replacement) + NAND purchases[t]
A_H[t] = A_H[t-1] × (1 - HDD_replacement) + HDD purchases[t]
```

`B` is logical retained stock; `P` is required provisioned persistent capacity; `Q` is a short-lived processing/staging copy for bytes not already represented by a persistent flash copy; `A` is actual installed capacity in the modelled pool, preserving reusable spare capacity if the corpus contracts. The model does not append another generic CDN, backup or training-copy multiplier, and its `net_new` parameter deducts the portion of AI media that substitutes for conventional media that would already have been stored; without that deduction, generating an AI advertisement instead of filming one would be counted entirely as new storage demand.

| Central-case storage assumption | Value [est.] | What must be measured to replace the assumption |
|---|---:|---|
| Initially retained fraction | 65% | Retained bytes after rejection, temporary-mode usage and initial deletion |
| Versions and derivatives | 1.8× | Actual distinct stored assets, including genuine exports; no additional unspecified copy multiplier |
| Net-new versus substituted conventional content | 75% | Incremental byte volume after displaced captured media, existing advertising and software-generated content |
| Physical protection overhead | 1.5× | Erasure-code/replication policy across the defined system boundary |
| Target capacity occupancy | 80% | Provisioning headroom; separate from redundancy and device overprovisioning |
| Persistent logical bytes on flash | 20% | Payload placement, not whether the service has an SSD index |
| Raw NAND per host-capacity byte | 1.08× | Device-specific spare area, controller needs and product mix |
| Annual deletion from the retained corpus | 5% | Age-dependent deletion would be preferable to this simplified hazard |
| Hot processing/staging residence | Seven days | Byte-weighted working-set duration, not conversation count |
| Annual early replacement hazard | 2% for both media | Early retirement/failure sensitivity; not an assumption that a new fleet is refreshed every five years immediately |

Normal five-year replacement of the first modelled cohort begins after the forecast window, in 2031, whereas the small replacement hazard above permits earlier retirement; using a mature-fleet annual replacement rate on every new cohort would overstate purchases before 2030. A constant-size seven-day cache with no equipment retirement requires its initial capacity purchase and then no additional capacity when files rotate, which is tested explicitly in the accompanying code.

Indefinite retention alone does not create exponential annual hardware demand: at constant annual generation and unchanged storage policy, the retained stock grows linearly and the annual new-capacity requirement stays roughly constant before replacement, while the percentage growth rate of the accumulated library declines. Accelerating purchases require rising generation, larger files, higher retention, more derivatives or a larger flash share; the model's hot capacity uses each year's average generation rate rather than an intra-year peak, so burst provisioning remains an additional operational sensitivity.

The procurement paths assume that providers scale this pool while preserving the stated occupancy target; they do not include a separate drawdown of unused capacity elsewhere in today's fleet, which could absorb some early media growth before new drives are required. That unknown headroom is one reason these outputs are conditional purchase requirements rather than estimates of actual AI-media hardware orders already placed.

### Central adoption path and resulting purchases

| Calendar year | Video daily-equivalent users | Minutes/day | Effective Mbps | Total gross media, EB/year | Retained logical corpus, EB | Annual NAND purchases, EB | Annual HDD purchases, EB |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2026 | 80 million | 1 | 10 | 2.9 | 2.6 | 1.2 | 3.8 |
| 2027 | 200 million | 2 | 10 | 13.0 | 13.9 | 5.1 | 17.0 |
| 2028 | 400 million | 4 | 10 | 48.3 | 55.5 | 18.6 | 63.0 |
| 2029 | 650 million | 6 | 11 | 124.5 | 162.0 | 47.1 | 161.4 |
| 2030 | 900 million | 8 | 12 | 248.3 | 371.8 | 92.0 | 319.5 |

Entire table `[est.]`; images reach one billion daily-equivalent users generating ten 3 MB images/day, and audio reaches 400 million generating six minutes/day at 128 kbps in 2030. The bitrate path is an effective delivered-file assumption after competing codec improvements and higher-resolution output, so an additional automatic annual codec discount would double-count efficiency; these activity levels already require a major change from today's disclosed usage, and 'central' denotes the planning case, not an empirically estimated median outcome.

By 2030 this case needs approximately 151 EB of persistent raw NAND and 11 EB of additional hot NAND, an installed requirement of approximately 162 EB, but only 92 EB of purchases during that year; the distinction prevents the accumulated library from being counted again as a new 162 EB annual order. [est.] Persistent HDD capacity reaches approximately 558 EB, with 320 EB of annual purchases, because most durable payload bytes reside on the cheaper medium in this allocation rather than disappearing when they leave the flash working set. [est.]

### Retention and adoption scenarios

| 2030 scenario | Gross media, EB/year | Retention / persistent flash | Annual NAND purchases, EB | Increment above 50 EB embedded allowance | Annual HDD purchases, EB |
|---|---:|---|---:|---:|---:|
| Ephemeral/lower video adoption | 44.6 | 30% / 10% | 1.9 | −48.1 | 13.8 |
| Central adoption | 248.3 | 65% / 20% | 92.0 | +42.0 | 319.5 |
| Mass adoption | 686.1 | 70% / 25% | 368.6 | +318.6 | 967.5 |
| Central generation, everything retained indefinitely, mixed media | 248.3 | 100%, no deletion / 20% | 143.1 | +93.1 | 510.5 |
| Central generation, everything retained indefinitely on flash | 248.3 | 100%, no deletion / 100% | 689.1 | +639.1 | 0 |

Entire table `[est.]`. The mass case reaches two billion daily-equivalent video users, ten minutes/day and 12 Mbps, with a 1.8× derivative multiplier, 80% net-new content and 3% annual deletion; the ephemeral case uses 400 million video users, three minutes/day and 10 Mbps, a 1.5× derivative multiplier, 50% net-new content, 20% deletion and a three-day working set. The last two rows isolate the user's indefinite-retention hypothesis at identical central generation levels, showing that the NAND consequence depends more on where content is retained than on the word 'indefinitely'.

| One central-case input changed at a time | 2030 annual media NAND purchases, EB [est.] |
|---|---:|
| Persistent flash share 10% / 20% / 40% | 49 / 92 / 178 |
| Initial retention 30% / 65% / 100%, deletion otherwise unchanged | 46 / 92 / 138 |
| Derivatives 1× / 1.8× / 3× | 51 / 92 / 153 |
| Hot residence one / seven / thirty days | 87 / 92 / 111 |
| Occupancy 70% / 80% / 90% | 105 / 92 / 82 |
| Early NAND replacement 0% / 2% / 10% | 91 / 92 / 98 |

The central result is more sensitive to durable flash allocation, the retained fraction and genuinely distinct derivatives than to whether the hot cache lasts one week or one month; this gives us a measurable research agenda, because tracking output counts without tracking byte-weighted retention and media placement leaves the largest investment assumptions unresolved.

## 3. How much of the media actually lands on NAND?

### HDD and flash perform different jobs in the same service

| Storage layer | Likely role for NAND | Likely role for HDD or other media |
|---|---|---|
| Generation and editing | Active assets, scratch space, intermediate tensors and rapid random access | Source archives and completed projects outside the active working set |
| Training and retrieval | Staging, random sampling, embeddings, vector indexes and selected fast data lakes | Full historical datasets, infrequently accessed objects and older checkpoints |
| User-facing library | Metadata, thumbnails, frequently opened assets and editing copies | Cold originals that can tolerate retrieval latency and prefetching |
| Distribution | High-throughput edge caches and popular catalogues | Origin libraries and low-reuse tails, depending on system design |
| Deep archive | Some flash where power, density or access requirements justify it | HDD; tape remains an additional outlet outside this NAND/HDD model |

Netflix's Open Connect appliance specification includes a 2U SSD-based storage appliance with up to 120 TB and approximately 200 Gbps of delivery throughput. [IR] [Appliance specification](https://openconnect.netflix.com/en/appliances/) This establishes that video delivery can justify flash without establishing that every source master or every user's infrequently accessed output should stay on flash; personalised content can reduce cache sharing and increase unique stored bytes per viewing hour, but it can also be streamed once and discarded, so lower reuse is a demand amplifier only when retention remains high.

### Shares: identify the denominator before inferring a transition

| Measure | Earlier observation | Current observation or model | What the comparison permits |
|---|---|---|---|
| eSSD as a share of NAND bit shipments | 26%, Q2 2025 | 48%, Q2 2026 [web: counterpointresearch.com] | NAND is moving from edge/consumer applications towards enterprise; HDD is absent from this denominator. [Counterpoint](https://counterpointresearch.com/en/insights/server-led-essds-hit-48-percent-of-nand-shipments) |
| All NAND versus HDD annual nominal bits | Approximately 997 EB NAND and 1,621 EB HDD in 2025 | Approximately 1,200 EB NAND and 2,050 EB HDD in 2026 | NAND's approximate share falls from 38.1% to 36.9%, even while enterprise becomes a much larger part of NAND. [est.; sources below] |
| Installed cloud capacity | WD cites HDD at approximately 80% [IR] | No independently observed universal 2030 installed-share forecast used here | Installed cloud stock is not annual global NAND shipments. [WD Innovation Day](https://wdc.gcs-web.com/static-files/c4cec531-0128-4c17-b9c2-f25644c658db) |
| Hyperscaler capacity shipped, 2019–23 | Seagate's presentation uses approximately 87% HDD / 13% SSD [IR] | Different time window and scope from WD's installed cloud figure | Subtracting these figures does not establish a seven-percentage-point migration to SSD. [Seagate Analyst Day, p.72](https://s24.q4cdn.com/101481333/files/doc_downloads/2025/05/v3/Analyst-Day-2025.pdf) |

The historical all-media comparison uses Kioxia's market estimate and Coughlin's corrected full-year HDD estimate, rather than NAND revenue share or the number of storage devices sold. [IR; 1×: Coughlin] [Kioxia, p.15](https://www.kioxia-holdings.com/content/dam/kioxia-hd/en-jp/ir/library/event/asset/Kioxia-Investor-Day-2026-en.pdf) · [2025 HDD review](https://www.forbes.com/sites/tomcoughlin/2026/02/02/c4q-2025-and-2025-hard-disk-drive-industry-update/?ss=enterprisetech) Phones and embedded devices contain NAND without an SSD, so replacing 'NAND' with 'enterprise SSD' would change the question being answered.

| Nominal annual supply mix [est.] | NAND share | HDD share | Scope |
|---|---:|---:|---|
| 2026 calibration | 36.9% | 63.1% | 1.20 ZB NAND and 2.05 ZB HDD |
| Original broad-conversion benchmark, 2030 | 39.4% | 60.6% | Original 2.66 / 4.09 ZB supply assumptions; no longer a validated base case |
| Limited-conversion scenarios, 2030 | 38.1–43.1% | 56.9–61.9% | Independent combinations of 1.62–1.80 ZB NAND and 2.38–2.63 ZB HDD |

These are potential production shares, not realised sales, installed storage or the percentage of AI payloads allocated to flash; the range reflects relative supply constraints, so a higher flash share can arise because HDD supply grows more slowly, without any change in customers' preferred storage architecture.

For a data-centre-only scale check, allocating half of 2026 NAND output to enterprise and applying the 1.08× raw/host adjustment gives approximately 556 EB of SSD host capacity versus 1,900 EB of nearline HDD, or a 23% SSD share; that allocation is ours, and the revised supply constraints make it inappropriate to compare unconstrained 2030 enterprise NAND demand with constrained HDD production and call the result a shipment-share forecast. [est.]

Faster HDD conversion can reverse the direction: at the separately sourced approximately 4.95 ZB HDD alternative in §7, limited-conversion NAND would represent only approximately 25–27% of nominal new bits, illustrating why the enterprise mix shift within NAND does not establish that flash takes an ever-growing share of all storage. [est.]

### Bit cost: distinguish fabrication cost, drive price and system economics

| Cost measure | Included | Why it cannot be substituted for another measure |
|---|---|---|
| NAND manufacturing cost per good bit | Process steps, capital depreciation, wafer throughput and yield | Excludes much of the controller, packaging, firmware, spare capacity and supplier margin in an SSD |
| SSD/HDD purchase price per marketed TB | Finished device and its current channel or contract economics | Moves with shortages and bargaining power, even while underlying manufacturing cost falls |
| System cost per usable TB | Protection, spare capacity, racks, power, cooling, networking, software and operations | Workload assumptions can reverse the purchase-price ranking |
| Cost per useful I/O, streamed GB/s or GPU hour saved | Performance and utilisation of the whole application | A flash premium can be rational without price parity per stored bit |

Seagate's 2025 analyst material placed capacity-oriented QLC SSD at roughly six times HDD cost per TB in its 2024/2028 comparison, while WD's February 2026 roadmap discussion described a six-to-ten-times flash premium. [IR] [Seagate comparison, pp.72–73](https://s24.q4cdn.com/101481333/files/doc_downloads/2025/05/v3/Analyst-Day-2025.pdf) · [WD roadmap](https://www.westerndigital.com/company/newsroom/press-releases/2026/2026-02-03-western-digital-accelerates-storage-innovation-for-ai-era) Both companies benefit from defending HDD economics, so these are supplier-framed comparisons rather than independent forecasts of an immutable physical cost gap.

| VDURA's 30 TB enterprise-device quote index | Q3 2025 | Q3 2026 observation, dated 1 August |
|---|---:|---:|
| TLC SSD purchase price | $3,460 | $22,600 |
| QLC SSD purchase price | $2,768 | $18,080 |
| HDD purchase price | $495 | $1,216 |
| Implied TLC / HDD price per TB | 7.0× | 18.6× |
| Implied QLC / HDD price per TB | 5.6× | 14.9× |

Prices `[1×: VDURA index]`; ratios `[est.]`. [Index release and table](https://www.vdura.com/2026/08/11/ssd-prices-settle-into-a-costly-new-normal-at-6-5x-year-ago-levels-reshaping-the-economics-of-ai-factories-vdura-flash-volatility-index-shows/) VDURA sells hybrid-storage software; its quote basket is not a volume-weighted hyperscaler contract average, and the methodology does not establish an independent NAND fabrication-cost series. The defensible conclusion is that this disclosed purchase-price comparison has diverged sharply during the shortage, not that every buyer pays these prices or that a roughly fifteen-times QLC premium is permanent.

There is no public, comparable, audited industry series of NAND and HDD manufacturing cost per bit that permits us to announce an exact parity year; the available evidence supports a continuing acquisition-cost disadvantage for capacity flash, while system-level convergence is workload-specific and can occur much earlier when flash prevents expensive GPU idle time, removes racks or serves a high-throughput catalogue.

### What would have to happen for bit-price parity by 2030?

With a starting SSD/HDD price ratio `R`, annual flash cost reduction `cN` and HDD cost reduction `cH`, a constant-margin illustrative ratio after four years is `R × [(1-cN)/(1-cH)]^4`; this isolates the technology arithmetic and deliberately excludes the cyclical margins that drive today's purchase-price index.

| Normalised starting ratio 6× | NAND annual cost reduction | HDD annual cost reduction | Implied 2030 ratio |
|---|---:|---:|---:|
| Both improve equally | 10% | 10% | 6.0× |
| Moderate flash advantage | 15% | 10% | 4.8× |
| Aggressive sustained flash advantage | 25% | 10% | 2.9× |
| HDD improves faster | 10% | 15% | 7.5× |
| Parity requirement | Approximately 42.5% | 10% | 1.0× |

Entire table `[est.]`; it is not a 2030 contract-price forecast. Kioxia targets annual front-end cost/GB reductions in the 10% range, while Sandisk's technology presentation separates vertical, lateral, logical and architectural scaling because their bit-density gains do not translate equally into cost reductions. [IR] [Kioxia, p.18](https://www.kioxia-holdings.com/content/dam/kioxia-hd/en-jp/ir/library/event/asset/Kioxia-Investor-Day-2026-en.pdf) · [Sandisk technology presentation](https://investor.sandisk.com/static-files/7e962d0c-94fe-4c68-9f0d-80854df4d083) We should not equate a generation's approximately 60% density improvement with a 60% industry-wide annual cost reduction, nor assume that a falling NAND spot price during a future downturn demonstrates permanent fabrication-cost parity.

QLC stores four bits per cell versus TLC's three, a theoretical 33% bit-density gain and 25% cost-per-bit reduction at unchanged cell cost; PLC's five versus QLC's four offers another theoretical 25% density gain and 20% cost reduction, before endurance, yield, latency and controller penalties. [est.: arithmetic] Those transitions help capacity flash, but they are finite steps rather than a recurring elimination of the HDD cost advantage; compressed video also cannot automatically inherit the large deduplication ratios sometimes advertised for virtual machines or repetitive enterprise datasets.

The mechanisms that could narrow the economic gap are higher flash density, cheaper controller and package cost per TB, better flash utilisation and more performance-sensitive workloads; the mechanisms that preserve it are HDD areal-density gains, flash's increasing process complexity, costly write endurance and the coldness of accumulated user libraries, with the resulting mix determined by the price of useful access rather than the label 'AI'.

## 4. How much AI media is already in the forecast?

### Public forecasts already contain an AI storage expansion

| Disclosure and date | Published quantity | What is and is not identifiable |
|---|---|---|
| Sandisk Investor Day, 13 August 2026 | Approximately 1.2 ZB total flash market in 2026; high-teens growth framing [IR] | All applications, not 1.2 ZB of generated media. [Market presentation](https://investor.sandisk.com/static-files/d358f35b-da68-4517-a2d6-ca220dc96f42) |
| Kioxia Investor Day, 2 June 2026 | Total flash 997 EB in 2025 → 1,807 EB in 2028; data centres 295 → 909 EB, with 86% inference CAGR within that DC breakdown [IR] | Already a large inference-driven expansion; the inference growth rate is not the whole NAND industry's growth rate. [Deck, p.15](https://www.kioxia-holdings.com/content/dam/kioxia-hd/en-jp/ir/library/event/asset/Kioxia-Investor-Day-2026-en.pdf) |
| Sandisk AI infrastructure presentation, 13 August 2026 | 2030 AI DC TAM of 1.2 ZB; 40% staging, 35% KV cache, 25% fast data lakes; 66% TLC / 34% QLC [IR] | Implies approximately 480 / 420 / 300 EB by workload and 792 / 408 EB by technology [est.]; there is no dedicated generated-media row. [AI presentation, p.5](https://investor.sandisk.com/static-files/9ee604b4-b810-4fba-bbd3-c4c605f690f9) |
| SK hynix, 7 August 2026, citing Omdia | 19% NAND demand CAGR through 2030 [IR] | The release does not define the demand unit; our use of 19% as a bit-growth assumption is a modelling choice, cross-checked against explicit EB forecasts, not a separately verified Omdia bit series. [Fab announcement](https://news.skhynix.com/en/fab-facility-investment-2026/) |
| Coughlin, May 2026 HDD analysis | Approximately 363 EB of 2026 HDD demand attributed to AI, approximately 18% of forecast shipments; 58% attributed to AI by 2030 [1×: Coughlin] | Attribution is residual growth versus a historical trend, not an independently measured AI-media workload census. [Original analysis](https://www.forbes.com/sites/tomcoughlin/2026/05/30/how-has-ai-changed-hard-disk-drive-storage-demand/) |

Kioxia explicitly includes storage of generated outputs in its AI-server framework, and Sandisk's workflow includes new content generation alongside preparation, training and inference; neither permits us to start from zero AI-media demand and add every simulated media byte on top. [IR] [Kioxia, p.24](https://www.kioxia-holdings.com/content/dam/kioxia-hd/en-jp/ir/library/event/asset/Kioxia-Investor-Day-2026-en.pdf) · [Sandisk AI workflow](https://investor.sandisk.com/static-files/9ee604b4-b810-4fba-bbd3-c4c605f690f9) Both presentations draw on TechInsights, so they are not two independent confirmations of the same underlying forecast, and Sandisk's AI/DC presentation must not be added as a second market above total NAND.

The important unknown is narrower than whether AI was included: public forecasts do not disclose the retained video/image bytes, number of persistent user libraries, age profile, physical media allocation or AI-versus-conventional substitution rate embedded in those forecasts; an exact present-day 'consensus AI-media EB' answer would therefore be invented, even though the broader AI/DC demand framework is quantifiable.

### An explicit embedded allowance, with a sensitivity rather than false precision

We assign 50 EB of 2030 annual media-related NAND purchases to the existing baseline, equal to 4.2% of Sandisk's AI/DC TAM and one-sixth of its fast-data-lake bucket, without claiming that Sandisk allocates its categories this way; the allowance includes our media working set as well as durable storage, so it is a conservative bookkeeping separation across overlapping AI workloads, not a reconstructed vendor line item. [est.]

The allowance is generated by scaling every year's central activity to approximately 54% while keeping identical retention and storage policies, which also creates a coherent HDD allowance rather than treating all cold AI media as additional to an already AI-heavy HDD forecast. [est.]

| Embedded media allowance within the baseline | 2026 | 2027 | 2028 | 2029 | 2030 |
|---|---:|---:|---:|---:|---:|
| Annual NAND purchases, EB | 0.6 | 2.7 | 10.1 | 25.6 | 50.0 |
| Annual HDD purchases, EB | 2.1 | 9.3 | 34.2 | 87.7 | 173.6 |

Entire table `[est.]`, not published consensus. The 2030 allowance corresponds to approximately 135 EB/year of gross generated media in this particular retention architecture, demonstrating that even our baseline already assumes substantial proliferation rather than freezing today's activity; incremental demand is always `scenario media purchases minus embedded media purchases`, with a negative result retained when adoption disappoints.

| Alternative embedded 2030 NAND allowance | Central incremental demand | Mass-adoption incremental demand |
|---|---:|---:|
| 20 EB | +72 EB, +2.9% of baseline NAND demand | +349 EB, +13.8% |
| 50 EB | +42 EB, +1.7% | +319 EB, +12.6% |
| 100 EB | −8 EB, −0.3% | +269 EB, +10.7% |

Entire table `[est.]`. We would underwrite tens of EB of incremental annual NAND demand in the central planning case, rather than several hundred EB as a foregone conclusion; approximately zero to 100 EB is a useful non-statistical sensitivity band around that case, while the mass scenario becomes a separate, testable upside exposure requiring much greater activity and sustained retention, not an inference that follows merely from the existence of billion-user chat services.

### Other AI demand can offset the media upside

Longer contexts, reusable KV state, retrieval indexes, checkpoints and staging can create flash demand outside this media model, but the baseline already includes their growth, and efficiency in those workloads can offset media-related upside; for example, Google's TurboQuant research reports at least sixfold KV-memory compression in its tested settings, which challenges bytes per unit of context without reducing a stored video's encoded payload. [IR] [Google Research](https://research.google/blog/turboquant-redefining-ai-efficiency-with-extreme-compression/)

At Sandisk's illustrated 420 EB KV-cache workload, an unanticipated 20% reduction in required flash would represent approximately 84 EB, twice our central +42 EB media increment. [est.] This is a sensitivity, not a claim that a published laboratory compression ratio maps directly onto all production KV storage; it explains why measuring only media growth can produce a bullish answer while aggregate NAND demand still undershoots, and why compute-efficiency-driven adoption must be tested against the lower bytes required per task.

Meta's published AV1 work describes approximately 30% better compression efficiency relative to VP9/HEVC in its comparison. [IR] [Meta Engineering](https://engineering.fb.com/2023/02/21/video-engineering/av1-codec-facebook-instagram-reels/) That is a technology transition at a defined quality point, not a perpetual annual discount; resolution, frame rate, stereo views and interactive world generation can offset such gains, but there is no defensible reason to assume either that video bytes per minute never improve or that codec improvement automatically overwhelms increased usage.

## 5. Supply can respond, but the response is neither immediate nor trivial

### Model good bits, not fab announcements

`Annual NAND supply (EB) = array wafers/month × 12 × good TB/wafer ÷ 1,000,000`.

Sandisk's market presentation describes approximately 1.83 million industry wafers/month at the 2022 peak and approximately 560,000 retired thereafter, leaving roughly 1.27 million operating wafers/month near full utilisation; this is our approximate array-wafer-equivalent starting point, not an audited fab census, and calibrating it to 1,200 EB/year implies 78.7 good TB/wafer. [IR; derived density est.] [Market presentation, p.5](https://investor.sandisk.com/static-files/d358f35b-da68-4517-a2d6-ca220dc96f42)

We now split production into unchanged existing throughput, converted existing throughput and genuinely additional throughput, applying the new density only to the latter two cohorts; more layers, lateral scaling, TLC/QLC mix and yield belong inside each cohort's good bits per wafer, bonded CMOS wafers are excluded from the array-wafer count, and Kioxia/Sandisk joint-venture output is counted once.

Define `g` as net additional array-wafer throughput versus 2026, `r` as the fraction of the 2026 throughput converted, and `d` as good bits on a new/converted wafer relative to the 2026 industry average:

`2030 supply / 2026 supply = (1 − r) + r × d + g × d = 1 + g × d + r × (d − 1)`.

| Limited-conversion inputs [est.] | Assumption | Boundary |
|---|---|---|
| Additional wafer throughput, `g` | +20%; 1.270m → 1.524m wafers/month | Net of retirements and longer process cycles; normalised to the user's exact 20%, versus +20.3% in the original model |
| Existing throughput converted, `r` | 5–10% over 2026–30 | A scenario choice, not an observed global retrofit programme |
| New/converted good-bit density, `d` | 1.6–2.0× | Relative to the starting industry average, after yield; 2.0× is a technology/mix scenario, not a reported single-node gain |
| Unconverted throughput | Retains 2026 good bits/wafer | Deliberately excludes minor upgrades on the remaining base |

| Existing throughput converted by 2030 [est.] | Total bit growth at 1.6× new density | Total bit growth at 2.0× new density |
|---|---:|---:|
| 0% | +32% | +40% |
| 5% | +35% | +45% |
| 10% | +38% | +50% |
| 20% | +44% | +60% |

The requested 5–10% conversion range therefore produces 1,620–1,800 EB/year, with the additional wafers themselves contributing 384–480 EB and conversion contributing only 36–120 EB; the industry-average good bits per wafer rises 12.5–25%, because most wafers remain at their starting density, rather than receiving the original blanket 84% uplift. [est.]

| Worked case: 10% conversion, 2.0× density [est.] | Annual supply |
|---|---:|
| Unconverted original throughput: 90% × 1,200 | 1,080 EB |
| Converted original throughput: 10% × 1,200 × 2.0 | 240 EB |
| Additional throughput: 20% × 1,200 × 2.0 | 480 EB |
| Total | 1,800 EB, +50% |

The original 84% was the product of assumed geometry growth of approximately 73% and logical-mix growth of approximately 6%, without a supplier-by-node migration curve; it did not explicitly forecast three complete industry-wide generation upgrades, but it did require a much broader transition than the limited-conversion exercise, equivalent to roughly 81% of the original throughput moving to 2.0× density when additional wafers also use that density. [est.] Its 2.66 ZB outcome remains a broad-conversion benchmark, with low confidence in the precise endpoint until supplier-weighted migration, throughput and yield are reconciled.

### Density announcements are inputs to a migration curve

| Supplier development | Disclosed milestone | Model treatment |
|---|---|---|
| Kioxia 332-layer TLC | July samples, approximately 59% density improvement versus BiCS8 [IR] | New-product improvement; only the proportion of production actually migrated receives it. [TLC announcement](https://www.kioxia.com/en-jp/about/news/2026/20260703-1.html) |
| Kioxia 332-layer QLC | August samples, approximately 60% density improvement and over 37 Gb/mm² [IR] | Compare QLC with QLC; do not add another full TLC-to-QLC uplift to a number that already includes it. [QLC announcement](https://apac.kioxia.com/en-apac/about/news/2026/20260804-2.html) |
| Samsung V10 bonded V-NAND | More than 400 word-line layers and approximately 58% density improvement [IR] | A technology milestone, not an industry-wide annual bit-growth forecast. [Samsung technology update](https://news.samsungsemiconductor.com/global/fms-2026-3d-nand-innovation-award-v10-bv-nand-pushing-the-boundaries-of-ai-storage-beyond-400-layers/) |

Sandisk describes BiCS9 as the BiCS8 array paired with BiCS10-based CMOS, while BiCS10 QLC increases bit density by 60% versus BiCS8; thus generation names do not count additional NAND layers, and a product-specific density comparison cannot be applied to the entire industry without a production-weighted starting mix. [IR] [Sandisk Investor Day](https://www.sandisk.com/company/newsroom/press-releases/2026/2026-08-13-sandisk-investor-day-2026) Neither the original model nor this scenario claims an observed global average layer count in 2030; the required next input is good-bit output by production cohort, including migration-related throughput loss.

### New capacity arrives in stages

| Project | Disclosed timing | Earliest relevant interpretation for good-bit supply |
|---|---|---|
| Kioxia Kitakami Fab2, K2 | Production commenced July 2026 [IR] | A current ramp feeding subsequent bit growth, not a fab still waiting until 2029. [Production announcement](https://www.kioxia.com/en-jp/about/news/2026/20260703-2.html) |
| Micron Singapore NAND expansion | Initial wafer output expected in the second half of 2028 [10-Q] | Initial output precedes a mature high-volume contribution; do not place the full project nameplate in 2027. [Micron filing](https://www.sec.gov/Archives/edgar/data/723125/000072312526000015/mu-20260528.htm) |
| SK hynix Cheongju M17 | First cleanroom planned for December 2028; NAND investment approximately ₩19.1 trillion [IR] | Cleanroom availability is not fully yielded bit output; later equipment deployment is demand-dependent. [SK hynix announcement](https://news.skhynix.com/en/fab-facility-investment-2026/) |
| Kioxia Kitakami Fab3 | Operations targeted for FY2029; detailed equipment investment depends on demand and support [IR] | Adds late-period optionality; the joint venture is counted once. [Fab3 announcement](https://www.kioxia.com/en-jp/about/news/2026/20260827-2.html) |
| YMTC third fab and subsequent projects | Reported ramp from late 2026, with additional plans lacking firm later start dates | Scenario supply, with domestic-tool execution and NAND/DRAM allocation uncertainty; detailed below |

A new building can accommodate replacement production rather than net additional wafers: Sandisk's FY2026 filing describes K1, Y7 and K2 primarily as cleanroom space for transitioning existing wafer capacity to newer nodes, so counting their entire output as extra wafers and separately upgrading the displaced capacity would double-count supply. [10-K] [Sandisk filing, Note 10](https://www.sec.gov/Archives/edgar/data/2023554/000162828026057406/sndk-20260703.htm) In our equation, replacement throughput belongs in `r` even when it moves to a new building; only the increase after closures, transfers and bottlenecks belongs in `g`, so a small amount of physical in-place retrofitting does not by itself establish a small `r`.

The project dates support a later-period response but cannot identify the conversion shares or annual ramp; SK hynix's separate Yongin Y2 investment is for DRAM and remains excluded, and the 20% net NAND-wafer addition already encompasses Chinese as well as incumbent supply rather than sitting underneath a second unrestricted list of fab additions. [est.]

## 6. YMTC remains the largest additional supply uncertainty

Counterpoint estimates YMTC at 14% of NAND bit shipments in Q2 2026, while TrendForce expects Chinese suppliers to approach 19% of bits in 2027. [web: counterpointresearch.com; web: trendforce.com] [Counterpoint](https://counterpointresearch.com/en/insights/server-led-essds-hit-48-percent-of-nand-shipments) · [TrendForce outlook](https://www.trendforce.com/presscenter/news/20260721-13148.html) Their bit shares should not be replaced with revenue shares, because consumer-heavy output can deliver substantial physical capacity without the same revenue per bit as qualified enterprise SSDs.

Reuters reported two existing YMTC fabs with approximately 200,000 wafers/month combined, a third reaching approximately 50,000 during 2027, and plans for three new fabs in total, including that third fab, each with eventual 100,000-wafer/month design capacity. [1×: Reuters source reporting] [Original Reuters report, syndicated](https://www.investing.com/news/stock-market-news/exclusivechinese-chipmaker-ymtc-plans-new-factories-amid-heightened-ussino-trade-tensions-sources-say-4611690) The later projects have no firm disclosed start dates and may allocate some capacity to DRAM, so potential eventual nameplate of approximately 500,000 wafers/month is not committed NAND production by 2030; it is a high-supply sensitivity, with actual good bits depending on equipment capability and yields.

| Illustrative global bit-growth bridge, starting YMTC share 14% | Other suppliers | YMTC | Global growth |
|---|---:|---:|---:|
| Uniform industry growth | 15% | 15% | 15.0% |
| Faster YMTC ramp | 15% | 35% | 17.8% |
| Very fast YMTC ramp | 15% | 50% | 19.9% |

Entire table `[est.]`: `86% × other growth + 14% × YMTC growth`; the last row adds 4.9 percentage points, approximately 59 EB on a 1,200 EB base, relative to uniform growth. This is a comparison between alternative supply paths, not an extra 59 EB to add on top of either supply scenario, both of which already contain Chinese production and net wafer growth.

YMTC does not need to win every Western hyperscaler qualification to affect the clearing price: supplying Chinese consumer and enterprise demand can displace incumbent imports, freeing those incumbent bits to compete elsewhere, although differences in controllers, endurance, firmware, customer qualification and procurement restrictions mean the substitution is neither immediate nor one-for-one. The geopolitical segmentation hypothesis therefore cuts both ways, protecting the highest-value qualified sockets while potentially increasing surplus pressure in the lower-value bits that incumbents would otherwise sell.

## 7. Can equipment and HDD suppliers deliver the required ramp?

### NAND equipment spending is rising, but dollars are not bits

SEMI's July 2026 forecast projects NAND manufacturing-equipment sales of $13.9 billion in 2026, approximately $18.2 billion in 2027 and $20.8 billion in 2028, following the disclosed growth rates of 30.7%, 31.1% and 14.5%. [web: semi.org; 2027 value derived] [SEMI mid-year forecast](https://www.semi.org/en/semi-press-release/global-semiconductor-equipment-sales-forecast-to-reach-a-record-229-billion-dollars-in-2028-semi-reports) This establishes that the response is being funded, while its emphasis on layer migration and denser architectures cautions against converting equipment-spending growth directly into wafer or bit growth.

More layers, additional process modules and bonding can consume equipment investment merely to sustain or improve output in an existing footprint; the sequence from purchase order to installation, process qualification, acceptable yield and qualified enterprise shipment creates a lag, and the investment thesis benefits from that lag only while demand outruns the resulting good bits, not indefinitely after the equipment is operational.

### HDD also grows bits faster than units

`Annual nearline HDD supply (EB) = drives shipped (million) × shipment-weighted average TB/drive`.

Coughlin estimates 981.8 EB of total HDD shipments in the first half of 2026, supporting our 2,050 EB full-year calibration without making it a reported result; we retain 1,900 EB from an assumed 90 million nearline drives, implying 21.1 TB each, plus 150 EB of legacy HDD, compared with the author's approximately 81 million nearline units in 2025. [1×: Coughlin; allocation and 2026 estimates est.] [August review](https://www.forbes.com/sites/tomcoughlin/2026/08/09/hdd-industry-revenue-could-top-30b-in-2026/) · [2025 review](https://www.forbes.com/sites/tomcoughlin/2026/02/02/c4q-2025-and-2025-hard-disk-drive-industry-update/?ss=enterprisetech)

The limited-conversion exercise keeps 2% annual nearline unit growth, or 90.0 million → 97.4 million units by 2030, but replaces the original 18% annual uplift across the whole average drive with a cohort receiving 40–50 TB; all 7.4 million additional units and 5–10% of the starting 90 million unit-throughput base enter that cohort, while the remaining throughput holds its 2026 average capacity. [est.] The starting average already contains a technology mix, so the unconverted cohort is not assumed to consist entirely of pre-HAMR drives, and the conversion fraction is neither a share of installed drives nor a share of factories.

`2030 nearline EB = U₀ × (1 − r) × T₀ + U₀ × r × Tnew + (U₁ − U₀) × Tnew`.

`2030 total HDD EB = nearline EB + 150 × 0.9⁴ = nearline EB + 98.4 EB`.

Here `U₀ = 90m`, `U₁ = 97.4m`, `T₀ = 21.1 TB`; `Tnew` is the cohort's average shipped capacity, not the vendor's largest advertised drive, and unit growth is net of head/media, testing, yield and cycle-time constraints. [est.]

| Existing throughput converted by 2030 [est.] | Total HDD output at 40 TB new/converted average | Total HDD output at 50 TB new/converted average |
|---|---:|---:|
| 0% | 2.30 ZB; +12% | 2.37 ZB; +16% |
| 5% | 2.38 ZB; +16% | 2.50 ZB; +22% |
| 10% | 2.47 ZB; +20% | 2.63 ZB; +28% |
| 20% | 2.64 ZB; +29% | 2.89 ZB; +41% |
| 50% | 3.15 ZB; +53% | 3.67 ZB; +79% |

Growth is versus all-HDD 2026 output of 2.05 ZB, not the smaller nearline denominator; the requested 5–10% conversion cases generate 2.28–2.53 ZB of nearline output, +20–33%, and 2.38–2.63 ZB of total HDD, +16–28%, with the legacy category's decline explaining the difference. [est.]

| Worked case: 10% conversion, 50 TB new cohort [est.] | Annual supply |
|---|---:|
| Unconverted throughput: 81m drives × 21.1 TB | 1,710 EB |
| Converted throughput: 9m drives × 50 TB | 450 EB |
| Additional units: approximately 7.4m × 50 TB | 371 EB |
| Nearline subtotal | 2,531 EB |
| Legacy HDD | 98 EB |
| Total HDD | 2,629 EB, +28% |

The weighted nearline average reaches only approximately 23.4–26.0 TB across these scenarios, rather than the original 40.9 TB; reproducing the original 4.09 ZB total output with a 50 TB new cohort and unchanged unit growth requires approximately 66% of starting nearline throughput to convert, showing the migration implicit in the old 94% average-capacity uplift without pretending that the old model actually specified a HAMR/MAMR mix. [est.]

| Evidence bearing on conversion | What it supports | What it does not establish |
|---|---|---|
| Seagate, April 2026 call | Targets HAMR at 70% of its nearline exabytes by the end of FY2027; describes flat total units, increasing average head/media content and longer HAMR cycle time [transcript] | A global HAMR unit share or the exact proportion of 2026 throughput converted by 2030. [Seagate, pp.15–16](https://s24.q4cdn.com/101481333/files/doc_financials/2026/q3/CORRECTED-TRANSCRIPT_-Seagate-Technology-Holdings-Plc-STX-US-Q3-2026-Earnings-Call-28-April-2026-5_00-PM-ET.pdf) |
| WD, February 2026 roadmap | 40 TB UltraSMR ePMR volume production planned for H2 2026; HAMR ramp in 2027; shared ePMR/HAMR architecture [IR] | That every future capacity gain requires HAMR, or a new drive-assembly factory. [WD roadmap](https://www.westerndigital.com/company/newsroom/press-releases/2026/2026-02-03-western-digital-accelerates-storage-innovation-for-ai-era) |
| Seagate Mozaic 4 availability | Up-to-44 TB products shipping to two hyperscale customers [IR] | A 44 TB average across its full nearline shipments. [Product update](https://www.seagate.com/ca/en/stories/articles/seagate-delivers-industrys-highest-capacity-hard-drives-with-next-generation-mozaic-4/) |

The same accounting can accommodate HAMR, MAMR, ePMR, additional platters or shingling, but these technologies have different head/media requirements and usable-performance trade-offs; more heads and longer processing can require investment merely to maintain drive units, while conversion of existing production can still grow exabytes, so the premise that bit growth generally arrives only through new factories is too restrictive.

Consequently, 5–10% conversion with the rest of the mix frozen is a deliberately constrained HDD case whose accuracy is not demonstrated by the unit-growth assumption; the disclosed vendor roadmaps argue for testing substantially more migration, although supplier targets are not realised industry shipments and their exabyte shares cannot be substituted for unit shares.

Coughlin's separately derived higher-supply scenario implies approximately 4.95 ZB of annual shipments from a 2.7× average-capacity increase and 13% unit growth over 2025–30; its earlier base year and all-HDD denominator differ from our nearline cohort model, but it remains a competing supply path that could remove much of the shortage and weaken forced substitution into NAND. [1×: Coughlin; implied output est.] [Capacity and unit projection](https://www.forbes.com/sites/tomcoughlin/2026/05/30/how-has-ai-changed-hard-disk-drive-storage-demand/)

## 8. Revised supply–demand balance

### Keep demand unchanged when testing the revised supply assumptions

The demand assumptions remain those of 6 September: 2026 NAND supply of 1,200 EB divided by a 95.5% sufficiency ratio gives approximately 1,257 EB of desired purchases, which then grows 19% annually, while HDD desired purchases start at 2,050 EB and grow 20%; these are modelling choices calibrated against the sources in §4, not reported shipments or a newly retrieved consensus forecast. [est.] [TrendForce starting-shortage estimate](https://www.trendforce.com/presscenter/news/20260721-13148.html)

Both demand paths already include the media allowance in §4, and the central or mass-adoption increment is added only after subtracting that allowance; the model therefore tests the consequences of lower supply without simultaneously reducing demand to make the balance look comfortable, while recognising that realised orders and prices would respond to the resulting scarcity.

| Calendar year; annual desired purchases, EB [est.] | Baseline NAND | NAND with central media | Baseline HDD | HDD with central media |
|---|---:|---:|---:|---:|
| 2026 | 1,257 | 1,257 | 2,050 | 2,052 |
| 2027 | 1,495 | 1,498 | 2,460 | 2,468 |
| 2028 | 1,779 | 1,788 | 2,952 | 2,981 |
| 2029 | 2,117 | 2,139 | 3,542 | 3,616 |
| 2030 | 2,520 | 2,562 | 4,251 | 4,397 |

The original annual supply schedules remain in the frozen model bundle for comparison; replacing their whole-base density assumptions with endpoint conversion shares does not identify when particular lines qualify, so we no longer present the original annual surpluses or their crossing year as the current supply forecast.

### 2030 balance: shortages arise before further AI-media upside

| Medium and demand case [est.] | Demand, ZB/year | Limited-conversion supply, ZB/year | Uncovered demand, EB/year | Uncovered share of demand | Original broad-conversion balance |
|---|---:|---:|---:|---:|---:|
| NAND, baseline | 2.520 | 1.620–1.800 | 720–900 | 28.6–35.7% | +5.4% surplus |
| NAND, central media | 2.562 | 1.620–1.800 | 762–942 | 29.7–36.8% | +3.7% surplus |
| NAND, mass adoption | 2.838 | 1.620–1.800 | 1,038–1,218 | 36.6–42.9% | −6.4% shortage |
| HDD, baseline | 4.251 | 2.380–2.629 | 1,622–1,871 | 38.1–44.0% | −3.9% shortage |
| HDD, central media | 4.397 | 2.380–2.629 | 1,767–2,017 | 40.2–45.9% | −7.1% shortage |
| HDD, mass adoption | 5.045 | 2.380–2.629 | 2,415–2,665 | 47.9–52.8% | −19.0% shortage |

`Uncovered demand = demand − supply`; `uncovered share = 1 − supply/demand`. The last column retains the old signed convention `supply/demand − 1`, and range endpoints run from the smaller deficit at higher supply to the larger deficit at lower supply; all outputs use unrounded calculations, and the ranges are combinations of assumptions rather than statistical confidence intervals.

The supply revision removes approximately 856–1,036 EB of annual NAND output and 1,456–1,706 EB of HDD versus the original benchmark, dwarfing the central media additions of 42 EB and 146 EB respectively; as such, the larger shortage result comes from restricted technology migration, not a revised forecast for AI content, and it survives even when media adoption undershoots the embedded allowance. [est.]

The earlier conclusion that central media merely trims a NAND surplus is therefore conditional on broad conversion and cannot remain the headline for the limited-conversion case; under the new assumptions no additional AI-media threshold is required to eliminate a surplus, because baseline demand already exceeds supply.

### How much conversion or demand moderation would close the gap?

| Holding the stated net throughput growth fixed [est.] | Existing throughput conversion needed for baseline 2030 demand | Conversion needed with central media |
|---|---:|---:|
| NAND; new/converted wafers yield 2.0× starting good bits | Approximately 70% | Approximately 73% |
| HDD; new/converted nearline throughput averages 50 TB | Approximately 72% | Approximately 78% |

These are reverse-engineered operating requirements, not forecasts that suppliers will meet them: NAND still has only 20% more net wafers and HDD only 8.2% more nearline units, but the share of starting throughput adopting the assumed higher storage intensity is much greater than 5–10%; lower new-cohort density would require still more conversion, additional throughput, or reduced demand. [est.]

| Lower baseline demand growth, excluding further media revisions [est.] | 2030 demand | Uncovered by limited-conversion supply |
|---|---:|---:|
| NAND at 10% CAGR rather than 19% | 1.840 ZB | 2.2–11.9% |
| NAND at 14% CAGR rather than 19% | 2.122 ZB | 15.2–23.7% |
| HDD at 10% CAGR rather than 20% | 3.001 ZB | 12.4–20.7% |
| HDD at 15% CAGR rather than 20% | 3.585 ZB | 26.7–33.6% |

The lower-demand paths remain sensitivities rather than revised recommendations; they show how restrictive the proposed supply assumptions are, especially for HDD, and why the market cannot indefinitely realise a high-teens demand-growth path alongside low-single-digit supply growth without changing retention, storage efficiency, prices, procurement or investment.

TrendForce's July outlook expects NAND sufficiency to return positive in H2 2027 and describes smartphone and notebook demand pressure from memory prices, giving us a competing near-term view rather than independent confirmation of a multi-year shortage. [web: trendforce.com] [July outlook](https://www.trendforce.com/presscenter/news/20260721-13148.html) The model has no fitted price elasticity, inventory-release path or supplier response function; a 30–40% desired-purchase gap cannot be translated into a particular contract price, margin or investment return.

### HDD substitution is more constrained when NAND is already short

The original central case had approximately 95 EB of spare NAND against a 311 EB HDD gap, but the limited-conversion case has no spare NAND at baseline or central demand; reallocating an HDD archive to flash therefore competes with existing NAND customers instead of quietly absorbing an otherwise available surplus. [est.]

For scale, moving 10% of the central HDD gap to flash would require approximately 191–218 EB of additional raw NAND after the 1.08× raw/host adjustment, several times the central media increment and on top of an existing NAND shortfall; it is a counterfactual substitution requirement, not an extra demand line already added to either balance table. [est.] Tape, colder retention policies, reduced replication where appropriate, greater occupancy, deferred purchases and faster HDD migration can absorb part of the pressure without buying an equivalent quantity of NAND.

The cost analysis in §3 is unchanged: tighter relative HDD supply can improve the case for capacity flash, but an SSD purchase-price premium and workload-specific retrieval requirements remain, while scarcity across both media can suppress retained bytes or slow deployment rather than create an unlimited quantity of economically viable storage orders.

### What percentage growth is needed to fill today's capacity?

Current manufacturing output, future output after conversion and vacant space on installed storage have different denominators; today's NAND footprint is already approximately fully utilised under the starting calibration, while filling future production requires demand growth and filling installed drives requires an occupancy estimate that is not available globally.

| Capacity definition [est.] | Annual capacity to absorb | Growth required from the 2026 starting point |
|---|---:|---|
| Today's active NAND throughput, unchanged technology | 1,200 EB | None; normalised desired demand already exceeds output |
| Today's NAND throughput, with only 5–10% converted at 1.6–2.0× density, no additional wafers | 1,236–1,320 EB | Output +3–10%; current desired demand already covers the lower end, and only +5.1% cumulative desired-demand growth fills the upper end |
| Limited-conversion NAND, including 20% additional wafers | 1,620–1,800 EB | Output +35–50%; desired demand must grow +28.9–43.3%, or 6.6–9.4% CAGR |
| Limited-conversion total HDD | 2,380–2,629 EB | Output and desired demand both +16.1–28.3%, or 3.8–6.4% CAGR |
| NAND + HDD nominal output, independent scenario endpoints | 4.00–4.43 ZB versus 3.25 ZB | Output +23.1–36.3%; an arithmetic total, not fungible capacity or a combined market-clearing threshold |

NAND's break-even demand CAGR is below its supply CAGR because the initial calibration already contains unmet demand; the central 42 EB media increment accounts for approximately 7–10% of the 420–600 EB increase in annual NAND supply, versus 53–76% for mass adoption, but baseline demand growth alone already exceeds that supply increment. [est.]

At unchanged physical occupancy, a fixed installed pool fills when stored logical bytes grow by `1/current occupancy - 1`; it does not require the same CAGR as annual factory output, because installed capacity accumulates and older equipment retires.

| Current installed-capacity occupancy, assumed | Extra stored bytes needed to fill that fixed pool |
|---|---:|
| 60% | +66.7% |
| 70% | +42.9% |
| 80% | +25.0% |
| 90% | +11.1% |

Entire table `[est.]`; none of these occupancy figures is asserted to be the measured global value. For a growing installed fleet, the accounting is `capacity[t] = capacity[t-1] × (1-retirement) + new shipments[t]`, so stored-byte growth required to preserve occupancy equals `new shipments / opening capacity - retirement`; an illustrative 12 ZB NAND/HDD host-capacity pool, 3.16 ZB annual host-capacity additions and 8% retirement would require approximately 18.3% stored-byte growth, not 26.3%, because some shipments replace retired equipment. [est.]

The revised scenarios do not specify annual conversion timing, so their 2030 endpoints cannot be summed into a cumulative 2027–30 shipment forecast; a valid installed-fleet projection also requires retirements, device spare area, inventory and the starting stock, which are different inputs from the current manufacturing-output model.

As an outside check on that distinction, the IDC figures reproduced in Huawei's 2025 global digitalisation report project installed storage from 10.2 ZB in 2024 to 19.3 ZB in 2029, approximately 13.6% CAGR, while generated and replicated data rises from 173.4 to 527.5 ZB annually. [web: huawei.com, citing IDC] [Report, Figure 23](https://www-file.huawei.com/admin/asset/v1/pro/view/15f502d6621c4a3bade5c5d8dc188b24.pdf) That installed-stock forecast is an older, broader-scope projection rather than a current NAND/HDD occupancy measurement; its displayed gap between annual generated bytes and installed capacity should not be interpreted as a measured percentage of valuable data that cannot be saved.

### What would change the conclusion?

| Observation to obtain | Supports the constrained-supply case | Disconfirms it or limits value capture |
|---|---|---|
| Supplier-weighted array throughput transferred, upgraded or retired | Only a small share receives the assumed good-bit uplift | Replacement production migrates much faster than physical retrofit counts imply |
| Yielded density and sustained wafer throughput together | More layers consume tool time, limiting net output | Higher good bits/wafer arrive without the assumed throughput penalty |
| Shipment-weighted HDD TB/drive, head/media output and test capacity | Average capacity stays near the limited-conversion path despite leading-edge products | Broad HAMR/ePMR/MAMR adoption lifts the average while assembly units remain flat |
| Retained GB per user and durable flash share | Persistent libraries grow and require more fast storage | Generation rises but deletion, colder placement or efficient representation lowers purchased capacity per user |
| KV bytes per useful inference task | Context usage grows faster than compression saves storage | Efficiency offsets media upside in workloads already inside the baseline |
| Qualified eSSD supply and contract execution | Product qualification preserves scarcity in the portfolio's actual sockets | Aggregate bit relief reaches enterprise products or customers renegotiate purchases |

The strongest challenge to the new shortage case is that keeping most existing production at its starting storage intensity for the entire period understates normal product migration: Sandisk's description of replacement cleanroom capacity and Seagate's near-term HAMR target both oppose inferring low conversion merely from limited net unit additions, while demand destruction can further narrow the gap. We have high confidence in the cohort arithmetic, but low confidence in a precise global conversion share or a single 2030 supply point until those operating data are assembled; the revised understanding supports a conditional scarcity case without proving that the original broader supply outcome is impossible.

## Portfolio implications

| Live holding or related exposure | Consequence of the expanded model | What we should not infer |
|---|---|---|
| [[Theses/SNDK - SanDisk]] and [[Theses/285A - Kioxia]]; both Low-weight positions in [[Live Portfolio]] | Limited conversion leaves a demand/supply gap before further AI-media upside; validate migration and qualified enterprise availability before underwriting longer scarcity | Large generated-byte totals do not independently prove a shortage through 2030 or permanent peak margins |
| [[Theses/000660 - SK Hynix]]; High-weight position | Solidigm/NAND benefits from qualified enterprise demand, while M17 is part of the eventual supply response | NAND media demand is not a direct forecast for HBM pricing, and the portfolio's larger memory exposure carries distinct DRAM/HBM risks |
| [[Theses/NVDA - Nvidia]] | Fast storage can raise GPU utilisation and enable larger inference working sets | A valuable storage layer need not be owned by one NAND supplier, and efficiency can reduce storage per task |
| [[Theses/NET - Cloudflare]] and [[Theses/NBIS - Nebius Group]] | More media can increase storage/service demand, but hardware scarcity is also an input-cost and capacity-planning problem | A rising NAND price is not automatically bullish for the service buyer; pass-through and retention pricing matter |
| [[Theses/PLTR - Palantir]] | Persistent enterprise context can be valuable without video-scale bytes | Economic value of an agent's memory should not be used as a proxy for physical NAND demand |

Portfolio weights above are the live holdings-table classifications, not a recommendation to rebalance; no conviction or status is changed. The sector-level work belongs with [[Sectors/NAND Memory & Storage]], while the HBM/NAND distinction should remain explicit in [[Sectors/DRAM & HBM Memory]] rather than allowing a common 'AI memory' label to erase different supply cycles.

## Mental Models

| Lens consulted | Hypothesis activated or changed | Adversarial test |
|---|---|---|
| [[Mental Models/Generalist - Overview]]: cyclicality versus structural change; outside view; expectations; Jevons | Lower generation cost can increase unique retained media faster than bytes per file fall, but a structural demand source can coexist with a commodity supply cycle | Track retained physical bytes per unit of useful activity, and compare realised bit growth with the explicit supply path rather than with an old low-demand forecast |
| [[Mental Models/Industry - Semiconductors]]: capital cycle, architecture, geopolitical segmentation and supply lag | NAND migration and new fabs create delayed supply, while Chinese output can affect global clearing without full Western qualification | The thesis weakens if good-bit growth and qualified eSSD availability accelerate before retained-byte demand; announced capex alone is insufficient in either direction |
| [[Mental Models/Lens - Automation & AI Readiness]] | Persistent agent and user context creates a new corpus, but structured state and cold payloads can carry the same functional value with different storage intensity | Ask whether retained GB and durable-flash allocation rise with agent adoption, not merely whether the service becomes more useful |
| [[Mental Models/Lens - Value Layer Monopoly]] | Flash can be a necessary performance layer without any individual NAND supplier owning an unbypassable monopoly | Qualification, contractual protection and customer switching costs must survive aggregate bit relief; indispensability of the medium is not proof of permanent supplier rent |

The new trigger is [[Mental Models/Industry - Semiconductors]] #19 (operating throughput rather than equipment spending), applied with [[Mental Models/Generalist - Overview]] [G-10] (outside view): new buildings can replace older production, and flat drive units can coexist with rapid capacity migration, so the low-conversion shortage case must beat those operating observations rather than inherit credibility simply because it is more conservative. The earlier AI-retention and capital-cycle hypotheses remain; no conviction trigger or status is changed.

## Related Research

- [[Research/2026-09-07 - NAND HDD Conversion and Supply Demand - synthesis]]: correction record, limited-conversion cases and evidence against treating them as a validated base case.
- [[Research/Models/2026-09-07 - NAND HDD Conversion Scenarios/conversion-model.py]]: reproducible cohort calculations, frozen-demand verification and accounting tests.
- [[Research/Models/2026-09-07 - NAND HDD Conversion Scenarios/model-results.json]]: current scenario inputs, conversion thresholds and unrounded results.
- [[Research/Models/2026-09-07 - NAND HDD Conversion Scenarios/2030-balance.csv]]: original demand scenarios crossed with the revised supply cases.
- [[Research/Models/2026-09-07 - NAND HDD Conversion Scenarios/supply-cohorts.csv]]: unchanged, converted and additional-throughput supply bridge.
- [[Research/Models/2026-09-07 - NAND HDD Conversion Scenarios/demand-paths.csv]]: unchanged annual demand paths from the original model.
- [[Research/2026-09-06 - NAND HDD and AI Media to 2030 - synthesis]]: immutable assumptions, source limitations, model audit and research deltas.
- [[Research/Models/2026-09-06 - NAND HDD 2030/annual-balance.csv]]: annual supply, demand, media increments and balances for all scenarios.
- [[Research/Models/2026-09-06 - NAND HDD 2030/media-cohorts.csv]]: generated flows, retained stocks, working sets and annual purchases.
- [[Research/Models/2026-09-06 - NAND HDD 2030/model.py]]: standard-library Python model with exposed assumptions and accounting tests.
- [[Research/Models/2026-09-06 - NAND HDD 2030/model-results.json]]: complete machine-readable inputs and unrounded results.
- [[Research/2026-07-12 - SNDK - Industry Context (Cost, HBF, Supply-Demand to 2030) Deep Dive]]: earlier research record; the present model replaces its supply calibration for this macro analysis without rewriting that historical source.

## Bottom line

Under the requested limited-conversion assumptions, annual NAND supply grows 35–50% and all-HDD supply 16–28% by 2030, against unchanged baseline desired-purchase growth of approximately 101% and 107% respectively; the resulting shortage does not require a new AI-media boom, and central media merely widens gaps that already exist. [est.] Whether that scarcity persists depends on the production share actually migrating, including replacement lines in new buildings and HDD capacity upgrades within an existing manufacturing footprint, so the revised cohort framework is stronger than the original aggregate extrapolation without making the lowest conversion assumptions a validated forecast.

We retain the distinction between indefinite retention and permanent NAND placement, preserve the original media-demand and cost assumptions, and withdraw the earlier single-base-case surplus conclusion; the operating question for the portfolio is now how quickly good-bit supply and storage efficiency close the gap implied by restrained conversion, rather than how many additional AI-generated bytes are needed to absorb an assumed doubling of output.

## Log

### 2026-09-06
- Deepened NAND/HDD supply–demand and AI-media retention: central 2030 NAND increment +42 EB, mass adoption +319 EB; added cohort model and Mental Models tests — conviction unchanged; media upside does not remove supply-cycle risk. Snapshot: [[_Archive/Snapshots/AI Generated Media and Storage (pre-deepen 2026-09-06-220903)]].

### 2026-09-07
- Deepened supply decomposition: NAND +20% wafers and +84% good bits/wafer; nearline HDD +8% units and +94% TB/drive through 2030 — conviction unchanged; assumptions unchanged. Snapshot: [[_Archive/Snapshots/AI Generated Media and Storage (pre-deepen 2026-09-07-193302)]].

- Deepened conversion cohorts: NAND +35–50%, HDD +16–28% to 2030; unchanged baseline demand leaves 29–36% / 38–44% gaps; #19/[G-10] migration checks updated — conviction unchanged; conversion shares unverified. Snapshot: [[_Archive/Snapshots/AI Generated Media and Storage (pre-deepen 2026-09-07-200602)]].
