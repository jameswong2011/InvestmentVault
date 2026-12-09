---
publish: true
date: 2026-12-09
tags: [macro, research, NAND, HDD, AI, semiconductors, storage]
status: active
sector: NAND Memory & Storage
source: "User-provided starting analysis; expanded with company disclosures, industry research and an explicit analyst scenario model, as of 2026-09-06"
---
# AI-Generated Media and Storage: NAND and HDD to 2030

## Summary

Historically informed migration raises the central 2030 supply case to 2.24 ZB of NAND and 3.49 ZB of HDD, approximately 86% and 70% above the 2026 calibration; that accommodates the moderated demand scenario with 8% and 2% headroom, but leaves approximately 11% and 18% gaps against the unchanged strong-demand baseline. [est.] The historical evidence supports rejecting near-frozen production as the default, while the selected annual conversion rates, final cohort densities and net-throughput additions remain explicit assumptions rather than measured industry forecasts.

| Annual capacity or demand, 2030 unless stated [est.] | NAND | HDD | Interpretation |
|---|---:|---:|---|
| 2026 output calibration | 1.20 ZB | 2.05 ZB | Annual production, not installed storage |
| Historically informed central planning case | 2.238 ZB | 3.492 ZB | 25% / 20% annual conversion of remaining old throughput; central cohort intensity |
| Migration-and-density sensitivity envelope | 1.972–2.530 ZB | 3.029–4.010 ZB | Not a statistical confidence interval |
| Retained 5–10% fixed-conversion stress | 1.62–1.80 ZB | 2.38–2.63 ZB | Deliberately slow migration, no longer the central case |
| Moderated demand | 2.07 ZB | 3.42 ZB | Segmented growth of approximately 13.2% / 13.7% CAGR |
| Strong-demand baseline | 2.52 ZB | 4.25 ZB | Unchanged 19% / 20% demand-growth assumptions |
| Central media increment above strong demand | +42 EB | +146 EB | Incremental annual purchases, not the retained stock |

The central conversion shares are 63.1% of starting NAND throughput and 53.9% of nearline HDD throughput averaged through 2030, versus 68.4% and 59.0% at year-end; using December conversion for the full year would overstate output. [est.] New/converted NAND averages 1.8× the starting good bits per wafer and HDD 45 TB per drive, while net +20% NAND wafers and +8.2% nearline units remain unverified full-year-average assumptions.

AI-generated media can create a durable new storage market without requiring every output to be retained indefinitely or every retained byte to reside on NAND; the central adoption scenario produces 92 EB of annual media-related NAND purchases in 2030, of which 42 EB is incremental to the model's embedded allowance, while mass adoption raises the increment to approximately 319 EB. [est.] Video activity, byte-weighted retention and the share of persistent payloads kept on flash determine the size of that opportunity, rather than chatbot user counts alone.

The nearest numerically specified NAND phases support approximately 121–151 EB of additional annual output, equivalent to 10–13% of the 2026 output calibration, while Resonac's announced disk-media expansion supports 150–250 EB, equivalent to 7–12% of HDD output; these are full-run-rate contributions at assumed new-production densities, before offsets, rather than complete industry growth forecasts. [est.] The operating bridge is 80,000 additional wafers/month × twelve months × 126–157 good TB/wafer for NAND, and 50 million additional disks/year × 3–5 TB/disk for HDD, with density improvements on existing production counted separately in §5 and §7.

The upper NAND sensitivity only marginally clears strong baseline demand and does not cover its central-media overlay, while HDD remains short of strong demand throughout the specified envelope; persistent scarcity is therefore conditional on the demand path, density achieved and qualification of sellable output, rather than implied by AI adoption alone. [est.]

The October–November 2026 evidence leans towards the moderated end of this demand range for NAND and the strong end for HDD, with the split running by end market rather than by medium: TrendForce's 19 November revision cut the Q4 2026 NAND contract rise to 8–13% (from 15–20%) and forecasts overall contract prices flat to down 5% in Q1 2027, falling in every category from Q2 2027, because Chinese cloud providers trimmed 2027 enterprise SSD orders by more than US providers added, with 2027 bit supply growing 25–30% [1×: TrendForce via secondary coverage; see [[Research/2026-11-19 - 000660 DRAM SNDK 285A MU - TrendForce HBM Prices to Double in 2027 NAND May Decline From Q2 - news]]]. Nearline HDD stayed sold out, with Seagate allocating the vast majority of nearline exabytes through calendar 2028 and shipping 220 EB in its September quarter (Western Digital 248 EB), so the two-vendor run-rate of approximately 1.9 ZB before Toshiba sits close to the 2.05 ZB 2026 calibration [IR; run-rate est.]. Nothing in the quarter measures AI-media bytes directly, so the 42 EB central increment stands untested; what moved is the supply-side evidence behind the migration prior (§5, §6).

The neocloud spending revision in [[Daily Intel/2026-12-08 - Theme Tracker]] concerns how quickly operators can finance and commission servers; it gives no measurement of retained video or of the fraction served from flash. Azure has qualified a Broadcom host adapter with Seagate’s shingled, heat-assisted drives, removing one integration hurdle for dense nearline storage without establishing how many drives Azure will buy; we would raise the HDD supply path on sustained shipments at higher capacity per drive and the NAND demand path on measured growth in retained, frequently accessed media. [Seagate qualification announcement, 26 October](https://www.seagate.com/stories/articles/seagate-simplifies-high-capacity-storage-scaling-for-ai-and-cloud-infrastructure-pr/)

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

Company statements carry `[IR]`, industry estimates carry a named source tag, and our assumptions and calculations carry `[est.]`; all forward model tables are estimates, with rounded presentation and unrounded calculations in the accompanying data files. The media and aggregate-demand model is documented in [[Research/Models/2026-09-06 - NAND HDD 2030/model-results.json]], production-cohort sensitivities in [[Research/Models/2026-09-07 - NAND HDD Conversion Scenarios/model-results.json]], and the supplier ledger and earlier demand/migration matrix in [[Research/Models/2026-09-07 - NAND HDD Fab Reconciliation/model-results.json]]. The historical calibration and revised planning cases are recorded in [[Research/2026-09-08 - NAND HDD Historical Conversion Base Rates - synthesis.md]] and [[Research/Models/2026-09-08 - NAND HDD Historical Conversion/model-results.json]]; older bundles remain immutable sensitivity records.

The aggregate supply scenarios describe full-year-average 2030 throughput; the separately identified project contributions in §5 and §7 are annualised mature run-rates, whose full-rate dates are not all disclosed, and must be adjusted for in-year ramp before inclusion in a dated shipment forecast. The revised model imposes an analyst-selected annual conversion schedule, not an observed supplier ramp, and does not specify interim net-throughput or density paths or fit an endogenous price response, inventory-release path or supplier investment function; a calculated gap between desired purchases and supply is therefore a scenario imbalance, not a prediction that unfilled orders persist without changes in price, retention, efficiency or investment.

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

Entire table `[est.]`. The mass case reaches two billion daily-equivalent video users, ten minutes/day and 12 Mbps, with a 1.8× derivative multiplier, 80% net-new content and 3% annual deletion; the ephemeral case uses 400 million video users, three minutes/day and 10 Mbps, a 1.5× derivative multiplier, 50% net-new content, 20% deletion and a three-day working set. The last two rows isolate indefinite retention at identical central generation levels, showing that the NAND consequence depends more on where content is retained than on the word 'indefinitely'.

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

The historical all-media comparison uses Kioxia's market estimate and Coughlin's full-year HDD estimate, rather than NAND revenue share or the number of storage devices sold. [IR; 1×: Coughlin] [Kioxia, p.15](https://www.kioxia-holdings.com/content/dam/kioxia-hd/en-jp/ir/library/event/asset/Kioxia-Investor-Day-2026-en.pdf) · [2025 HDD review](https://www.forbes.com/sites/tomcoughlin/2026/02/02/c4q-2025-and-2025-hard-disk-drive-industry-update/?ss=enterprisetech) Phones and embedded devices contain NAND without an SSD, so replacing 'NAND' with 'enterprise SSD' would change the question being answered.

| Nominal annual supply mix [est.] | NAND share | HDD share | Scope |
|---|---:|---:|---|
| 2026 calibration | 36.9% | 63.1% | 1.20 ZB NAND and 2.05 ZB HDD |
| Historically informed central case, 2030 | 39.1% | 60.9% | 2.238 ZB NAND / 3.492 ZB HDD; potential nominal output |
| Migration-and-density envelope, 2030 | 33.0–45.5% | 54.5–67.0% | Independent low/high combinations, not probabilities or realised market shares |
| 50% conversion sensitivity, 2030 | 34.6–42.0% | 58.0–65.4% | Independent density combinations of 1.944–2.280 / 3.145–3.669 ZB; not a market-share forecast |
| Constrained-migration scenarios, 2030 | 38.1–43.1% | 56.9–61.9% | Independent combinations of 1.62–1.80 ZB NAND and 2.38–2.63 ZB HDD |

These are potential production shares, not realised sales, installed storage or the percentage of AI payloads allocated to flash; the range reflects relative supply constraints, so a higher flash share can arise because HDD supply grows more slowly, without any change in customers' preferred storage architecture.

For a data-centre-only scale check, allocating half of 2026 NAND output to enterprise and applying the 1.08× raw/host adjustment gives approximately 556 EB of SSD host capacity versus 1,900 EB of nearline HDD, or a 23% SSD share; that allocation is ours, and scenario supply constraints make it inappropriate to compare unconstrained 2030 enterprise NAND demand with constrained HDD production and call the result a shipment-share forecast. [est.]

The retained asymmetric stress illustrates how faster HDD conversion can reverse the direction: at the separately sourced approximately 4.95 ZB HDD alternative in §7, limited-conversion NAND would represent only approximately 25–27% of nominal new bits, illustrating why the enterprise mix shift within NAND does not establish that flash takes an ever-growing share of all storage. [est.]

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

Prices `[1×: VDURA index]`; ratios `[est.]`. [Index release and table](https://www.vdura.com/2026/08/11/ssd-prices-settle-into-a-costly-new-normal-at-6-5x-year-ago-levels-reshaping-the-economics-of-ai-factories-vdura-flash-volatility-index-shows/) VDURA sells hybrid-storage software; its quote basket is not a volume-weighted hyperscaler contract average, and the methodology does not establish an independent NAND fabrication-cost series. The defensible conclusion is that this disclosed purchase-price comparison has diverged sharply during the shortage, not that every buyer pays these prices or that a roughly fifteen-times QLC premium is permanent; the index predates the mid-November spot correction, in which 512Gb wafers fell to approximately $14.3 against a contract price near $27, NAND spot down about 20% since mid-October while server DDR5 kept rising [1×: BofA via Wallstreetcn; DRAMeXchange; see [[Research/2026-11-16 - SNDK 285A DRAM 000660 - BofA DRAM Holds Firm While NAND Spot Falls 20pct and Q1 2027 NAND ASP Seen Lower - news]]]. Spot covers small short-term volume and contract prices had not followed by then, so the August quote basket is retained as a dated reading, not a current one.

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
| Coughlin, May 2026 HDD analysis | Approximately 363 EB of 2026 HDD demand attributed to AI, approximately 18% of forecast shipments; 58% attributed to AI by 2030 [1×: Coughlin] | Attribution is residual growth versus a historical trend, not an independently measured AI-media workload census. [AI-demand attribution methodology](https://www.forbes.com/sites/tomcoughlin/2026/05/30/how-has-ai-changed-hard-disk-drive-storage-demand/) |

Kioxia explicitly includes storage of generated outputs in its AI-server framework, and Sandisk's workflow includes new content generation alongside preparation, training and inference; neither permits us to start from zero AI-media demand and add every simulated media byte on top. [IR] [Kioxia, p.24](https://www.kioxia-holdings.com/content/dam/kioxia-hd/en-jp/ir/library/event/asset/Kioxia-Investor-Day-2026-en.pdf) · [Sandisk AI workflow](https://investor.sandisk.com/static-files/9ee604b4-b810-4fba-bbd3-c4c605f690f9) Both presentations draw on TechInsights, so they are not two independent confirmations of the same underlying forecast, and Sandisk's AI/DC presentation must not be added as a second market above total NAND.

The important unknown is narrower than whether AI was included: public forecasts do not disclose the retained video/image bytes, number of persistent user libraries, age profile, physical media allocation or AI-versus-conventional substitution rate embedded in those forecasts; an exact present-day 'consensus AI-media EB' answer would therefore be invented, even though the broader AI/DC demand framework is quantifiable.

### An explicit media allowance within the strong-demand baseline

The strong-demand baseline incorporates 50 EB of 2030 annual media-related NAND purchases, equal to 4.2% of Sandisk's AI/DC TAM and one-sixth of its fast-data-lake bucket, without claiming that Sandisk allocates its categories this way; the allowance includes our media working set as well as durable storage, so it is a conservative bookkeeping separation across overlapping AI workloads, not a reconstructed vendor line item. [est.]

The allowance is generated by scaling every year's central activity to approximately 54% while keeping identical retention and storage policies, which also creates a coherent HDD allowance rather than treating all cold AI media as additional to an already AI-heavy HDD forecast. [est.]

| Embedded media allowance within the strong-demand baseline | 2026 | 2027 | 2028 | 2029 | 2030 |
|---|---:|---:|---:|---:|---:|
| Annual NAND purchases, EB | 0.6 | 2.7 | 10.1 | 25.6 | 50.0 |
| Annual HDD purchases, EB | 2.1 | 9.3 | 34.2 | 87.7 | 173.6 |

Entire table `[est.]`, not published consensus. The 2030 allowance corresponds to approximately 135 EB/year of gross generated media in this particular retention architecture, demonstrating that the strong-demand baseline assumes substantial proliferation rather than freezing today's activity; incremental demand is always `scenario media purchases minus embedded media purchases`, with a negative result retained when adoption disappoints.

| Alternative embedded 2030 NAND allowance | Central incremental demand | Mass-adoption incremental demand |
|---|---:|---:|
| 20 EB | +72 EB, +2.9% of baseline NAND demand | +349 EB, +13.8% |
| 50 EB | +42 EB, +1.7% | +319 EB, +12.6% |
| 100 EB | −8 EB, −0.3% | +269 EB, +10.7% |

Entire table `[est.]`. We would underwrite tens of EB of incremental annual NAND demand in the central planning case, rather than several hundred EB as a foregone conclusion; approximately zero to 100 EB is a useful non-statistical sensitivity band around that case, while the mass scenario becomes a separate, testable upside exposure requiring much greater activity and sustained retention, not an inference that follows merely from the existence of billion-user chat services.

### Other AI demand can offset the media upside

Longer contexts, reusable KV state, retrieval indexes, checkpoints and staging can create flash demand outside this media model, but the strong-demand baseline includes their growth, and efficiency in those workloads can offset media-related upside; for example, Google's TurboQuant research reports at least sixfold KV-memory compression in its tested settings, which challenges bytes per unit of context without reducing a stored video's encoded payload. [IR] [Google Research](https://research.google/blog/turboquant-redefining-ai-efficiency-with-extreme-compression/)

At Sandisk's illustrated 420 EB KV-cache workload, an unanticipated 20% reduction in required flash would represent approximately 84 EB, twice our central +42 EB media increment. [est.] This is a sensitivity, not a claim that a published laboratory compression ratio maps directly onto all production KV storage; it explains why measuring only media growth can produce a bullish answer while aggregate NAND demand still undershoots, and why compute-efficiency-driven adoption must be tested against the lower bytes required per task.

Meta's published AV1 work describes approximately 30% better compression efficiency relative to VP9/HEVC in its comparison. [IR] [Meta Engineering](https://engineering.fb.com/2023/02/21/video-engineering/av1-codec-facebook-instagram-reels/) That is a technology transition at a defined quality point, not a perpetual annual discount; resolution, frame rate, stereo views and interactive world generation can offset such gains, but there is no defensible reason to assume either that video bytes per minute never improve or that codec improvement automatically overwhelms increased usage.

## 5. NAND supply: wafer throughput, density and technology migration

### Model good bits, not fab announcements

`Annual NAND supply (EB) = array wafers/month × 12 × good TB/wafer ÷ 1,000,000`.

Sandisk's market presentation describes approximately 1.83 million industry wafers/month at the 2022 peak and approximately 560,000 retired thereafter, leaving roughly 1.27 million operating wafers/month near full utilisation; this is our approximate array-wafer-equivalent starting point, not an audited fab census, and calibrating it to 1,200 EB/year implies 78.7 good TB/wafer. [IR; derived density est.] [Market presentation, p.5](https://investor.sandisk.com/static-files/d358f35b-da68-4517-a2d6-ca220dc96f42)

Each additional 10,000 array wafers/month therefore produces 9.45 EB/year at the starting good-bit density, or 15.1–18.9 EB/year at the assumed 1.6–2.0× density of new production; the multiplier applies to those additional wafers alone and does not require an upgrade of the existing production base. [est.] This coefficient also makes undisclosed projects measurable when their net wafer throughput becomes available, without inventing a conversion from construction budgets or cleanroom area.

The model splits production into unconverted existing throughput, converted existing throughput and genuinely additional throughput, and applies the new density only to the latter two cohorts; more layers, lateral scaling, TLC/QLC mix and yield belong inside each cohort's good bits per wafer, bonded CMOS wafers are excluded from the array-wafer count, and Kioxia/Sandisk joint-venture output is counted once.

Define `g` as net additional array-wafer throughput versus 2026, `r` as the fraction of the 2026 throughput converted, and `d` as good bits on a new/converted wafer relative to the 2026 industry average:

`2030 supply / 2026 supply = (1 − r) + r × d + g × d = 1 + g × d + r × (d − 1)`. Here `r` is the full-year-average 2030 converted share; the historically informed path below explicitly distinguishes it from the year-end fraction.

### Historical migration sets the planning case

Micron's 176-layer NAND moved from volume shipments in November 2020 to a majority of bit production by December 2021, approximately thirteen months, while its 96-layer generation was already 62% of bit output within roughly two years of initial shipments; these observations challenge the premise that almost all existing production stays unchanged for four years, but they do not measure the fraction of original wafer lines physically retrofitted. [IR; 1×: Omdia; elapsed time est.]

| Historical transition | Commercial start | Observed milestone | What the denominator permits |
|---|---|---|---|
| Micron 176-layer | November 2020 volume shipments [IR] | Majority of NAND bit production by December 2021, approximately 13 months [IR; est.] | Bit output, not wafer capacity. [Launch](https://investors.micron.com/news/press-release/2020/Micron-Ships-Worlds-First-176-Layer-NAND-Delivering-A-Breakthrough-in-Flash-Memory-Performance-and-Density-11-09-2020/default.aspx) · [Production milestone, p.6](https://micron.gcs-web.com/static-files/1c3a7e13-18c8-416d-ae04-97f4cf43054a) |
| Micron 96-layer | September–November 2018 initial shipments [IR] | 62% of bit output in Q2 2020; majority within approximately 1.5–2 years [1×: Omdia; est.] | The exact 50% crossover may have occurred earlier. [Initial shipments](https://micron.gcs-web.com/static-files/3e1529eb-9b8b-4b95-b77c-2cefcea165b0) · [Omdia, p.35](https://omdia.tech.informa.com/-/media/tech/omdia/legacy-ihs/asset-families/nand-memory-market-tracker-q2-2020.pdf?hash=4B47F3BA7DB7B3FA52F109DDFD2A047C&rev=b4d3fc46654f423f8f1be9a6e3cd9182) |
| Toshiba/Kioxia planar to 3D | BiCS commercialised in 2015 [IR] | Over 50% of production capacity devoted to 3D by late 2018 [1×: TrendForce] | Approximately three years, but new capacity and conversions both enter the denominator. [Commercialisation](https://www.kioxia.com/en-jp/business/topics/bics-cba-202407.html) · [Capacity survey](https://www.trendforce.com/presscenter/news/20181119-10072.html) |

At a yield-adjusted density advantage of 1.5–2.0×, a new node needs only 33–40% of wafer output to deliver half the bits; half the wafer output would instead deliver 60–67% of bits, so we apply a slower physical-throughput calibration than the fastest observed bit crossover and retain a separate process-yield sensitivity. [est.] Neither bit share nor current wafer share identifies how much of the original capacity was retrofitted rather than replaced by additional lines.

The planning range converts 20–30% of the remaining 2026-old throughput each year, with 25% as the central assumption; this is an analyst calibration informed by the history, not a measured global annual conversion rate, and it tracks whether starting throughput has moved into a higher-intensity cohort at least once rather than whether every wafer uses the newest named generation. [est.] Subsequent generations and TLC/QLC changes are represented inside the cohort's final good-bit density, not added as repeated annual density multipliers.

`r_exit[k] = 1 − (1 − a)^k`, for `k = year − 2026`; `r_average[k] = (r_exit[k−1] + r_exit[k]) / 2`.

The annual average assumes approximately linear conversion within each year, with migration beginning after the 2026 calibration; the 2030 supply equation uses that average, while the +20% net wafer endpoint remains an assumed full-year-average throughput level, not December nameplate. [est.] The conversion schedule alone does not specify annual wafer additions, density or good-bit output before 2030.

| NAND planning input [est.] | Lower case | Central | Upper case |
|---|---:|---:|---:|
| Annual conversion of remaining old throughput | 20% | 25% | 30% |
| Starting throughput converted at end-2030 | 59.0% | 68.4% | 76.0% |
| Converted share averaged through 2030 | 53.9% | 63.1% | 70.8% |
| Good bits per new/converted wafer versus 2026 blend | 1.6× | 1.8× | 2.0× |
| Annual NAND supply | 1.972 ZB | 2.238 ZB | 2.530 ZB |

The central result comprises 443 EB from unchanged starting throughput, 1,363 EB from converted throughput and 432 EB from net additional wafers; conversion adds 606 EB relative to leaving that same starting throughput unchanged, while the final industry-average good bits per wafer are 55% above 2026 after allowing for the enlarged wafer base. [est.] Holding the central migration rate but varying only final density gives 2.038–2.437 ZB, separating uncertainty about how much is converted from uncertainty about what each converted wafer produces.

### Retained low-conversion stress

The following fixed-share cases preserve the earlier sensitivity calculations; 5–10% conversion is no longer the planning case and would imply only approximately 1.3–2.6% annual conversion of the remaining starting throughput if interpreted as a four-year exit share. [est.] In the tables below, fixed `r` instead denotes the stated full-year-average 2030 share, so those stress outputs should not be confused with an explicitly timed year-end scenario.

| Constrained-migration inputs [est.] | Assumption | Boundary |
|---|---|---|
| Additional wafer throughput, `g` | +20%; 1.270m → 1.524m wafers/month | Assumed net growth after retirements and throughput effects; supplier-level operating capacity must substantiate this endpoint |
| Existing throughput converted, `r` | 5–10% over 2026–30 | A scenario choice, not an observed global retrofit programme |
| New/converted good-bit density, `d` | 1.6–2.0× | Relative to the starting industry average, after yield; 2.0× is a technology/mix scenario, not a reported single-node gain |
| Unconverted throughput | Retains 2026 good bits/wafer | Deliberately excludes minor upgrades on the remaining base |

| Existing throughput converted by 2030 [est.] | Total bit growth at 1.6× new density | Total bit growth at 2.0× new density |
|---|---:|---:|
| 0% | +32% | +40% |
| 5% | +35% | +45% |
| 10% | +38% | +50% |
| 20% | +44% | +60% |

The 5–10% conversion range produces 1,620–1,800 EB/year, with additional wafers contributing 384–480 EB and conversion contributing 36–120 EB; industry-average good bits per wafer rises 12.5–25%, because most of the production base retains its starting density, so the higher intensity of the new cohort cannot be applied across all wafers. [est.]

| Worked case: 10% conversion, 2.0× density [est.] | Annual supply |
|---|---:|
| Unconverted starting throughput: 90% × 1,200 | 1,080 EB |
| Converted starting throughput: 10% × 1,200 × 2.0 | 240 EB |
| Additional throughput: 20% × 1,200 × 2.0 | 480 EB |
| Total | 1,800 EB, +50% |

The conversion fraction measures annual production throughput receiving the assumed density improvement, not the percentage of fab buildings rebuilt or the share of installed storage replaced; a production line transferred into a new cleanroom can count as converted throughput without being a net wafer addition, and the achievable good-bit uplift must reflect the cohort's starting technology, process yield and product mix.

### Density announcements are inputs to a migration curve

| Supplier development | Disclosed milestone | Model treatment |
|---|---|---|
| Kioxia 332-layer TLC | July samples, approximately 59% density improvement versus BiCS8 [IR] | New-product improvement; only the proportion of production actually migrated receives it. [TLC announcement](https://www.kioxia.com/en-jp/about/news/2026/20260703-1.html) |
| Kioxia 332-layer QLC | August samples, approximately 60% density improvement and over 37 Gb/mm² [IR] | Compare QLC with QLC; do not add another full TLC-to-QLC uplift to a number that already includes it. [QLC announcement](https://apac.kioxia.com/en-apac/about/news/2026/20260804-2.html) |
| Samsung V10 bonded V-NAND | More than 400 word-line layers and approximately 58% density improvement [IR] | A technology milestone, not an industry-wide annual bit-growth forecast. [Samsung technology update](https://news.samsungsemiconductor.com/global/fms-2026-3d-nand-innovation-award-v10-bv-nand-pushing-the-boundaries-of-ai-storage-beyond-400-layers/) |

Sandisk describes BiCS9 as the BiCS8 array paired with BiCS10-based CMOS, while BiCS10 QLC increases bit density by 60% versus BiCS8; thus generation names do not count additional NAND layers, and a product-specific density comparison cannot be applied to the entire industry without a production-weighted starting mix. [IR] [Sandisk Investor Day](https://www.sandisk.com/company/newsroom/press-releases/2026/2026-08-13-sandisk-investor-day-2026) A global average layer count for 2030 cannot be inferred from product announcements; good-bit output must be estimated by production cohort, including its starting node and migration-related throughput loss.

### Fab additions, replacement production and net wafer capacity

K2 opened in September 2025 and began BiCS10 production in July 2026, placing its opening and initial ramp within the starting-period capacity assessment. [IR] [Opening](https://www.kioxia.com/en-jp/about/news/2025/20250930-1.html) · [Node-production milestone](https://www.kioxia.com/en-jp/about/news/2026/20260703-2.html) The supplier ledger distinguishes cleanroom completion, initial wafer output and qualified full-rate production, and its undisclosed capacities remain blank rather than being inferred from investment dollars or square metres.

| Supplier / project | Disclosed timing and scope | Net wafer treatment |
|---|---|---|
| Micron Singapore | $24bn over ten years; initial wafers H2 2028; eventual 700,000 sq ft cleanroom [IR] | No net WPM disclosed; supports transitions as well as capacity. HBM packaging excluded. [Release](https://micron.gcs-web.com/news-releases/news-release-details/micron-breaks-ground-advanced-wafer-fabrication-facility) |
| SK hynix M17 | First cleanroom December 2028, operations H1 2029; ₩19.1tn construction/infrastructure within the ₩80tn M17 masterplan [IR] | No WPM; separate packaging and Yongin DRAM excluded, overlapping budgets not added. [Approval](https://news.skhynix.com/en/fab-facility-investment-2026/) · [Masterplan](https://news.skhynix.com/en/fact-07/) |
| SK hynix/Solidigm Dalian phase 2 | Reported equipment investment for 30,000 WPM against a reported 50,000 WPM design capacity; initial production H1 2027 [1×: each report] | Alternative phase descriptions, not 80,000 additional WPM; ramp and offsets unresolved, and by early November US equipment licences for the upgrade were reportedly still held by Commerce, gating the Solidigm New York plan that Dalian cash flow is meant to fund ([[Research/2026-11-06 - 000660 SNDK - US Holds Dalian Equipment Licences NY Fab Stall - news]]). [August 24 report](https://zdnet.co.kr/view/?no=20260824150803) · [August 11 report](https://www.tomshardware.com/pc-components/ssds/sk-hynix-to-expand-production-capacity-in-china-as-it-mulls-solidigm-ipo-report-claims-second-phase-of-fab-could-boost-local-production-by-50-percent) |
| Kioxia/Sandisk K2, K3 and Yokkaichi | K2 already ramping; K3 operations FY2029; combined Japan investment over $31bn through 2032 [IR] | No net WPM; one physical JV, not two sets of fabs; some replacement and post-2030 investment. [K3](https://www.kioxia.com/en-jp/about/news/2026/20260827-2.html) · [Joint programme](https://www.sandisk.com/company/newsroom/press-releases/2026/2026-08-27-kioxia-and-sandisk-to-invest-over-31-billion-in-japan-extending-leadership-in-memory-industry) |
| Samsung Pyeongtaek / Xi'an / older lines | P5 memory production planned 2028; Xi'an V9 conversion of 40,000–50,000 WPM reported in 2026 [company statement via Reuters; 1×: ZDNet] | P5 NAND allocation unknown; Xi'an is retrofit, partly in the base; older planar retirements need a comparable denominator. [P5](https://finance.yahoo.com/news/samsung-electronics-add-chip-production-085256389.html) · [Xi'an](https://zdnet.co.kr/view/?no=20260824150803) |
| YMTC | Third fab: reported 50,000 WPM in 2027, eventual 100,000; two further 100,000-WPM projects lack firm dates [1×: Reuters] | Alternatives in the bridge below; no assumption that all eventual nameplate is NAND output by 2030; a fourth Wuhan fab for 300+ layer data-centre NAND was reported on 8 November (construction from 2027, no formal orders), adding nothing before 2028. [Reuters](https://www.investing.com/news/stock-market-news/exclusivechinese-chipmaker-ymtc-plans-new-factories-amid-heightened-ussino-trade-tensions-sources-say-4611690) |

Sandisk's FY2026 filing describes K1, Y7 and K2 primarily as cleanroom for transitioning existing wafer capacity, so a replacement line belongs in `r` even when housed in a new building; only throughput remaining after displaced lines, closures, product reallocations and process constraints belongs in `g`. [10-K] [Note 10](https://www.sec.gov/Archives/edgar/data/2023554/000162828026057406/sndk-20260703.htm) Micron's next-node volume target in H2 2027 also precedes its new Singapore fab, directly opposing the assumption that technology upgrades arrive only through greenfield additions. [IR] [Prepared remarks](https://s25.q4cdn.com/621799436/files/doc_financials/2026/q3/Q3-FY26-Prepared-Remarks.pdf)

### What the quantified wafer additions produce

The closest phased-capacity subtotal is 30,000 WPM at Dalian plus YMTC's 50,000-WPM milestone, totalling 80,000 WPM; Dalian's separate 50,000-WPM design figure produces a larger alternative subtotal, rather than another addition to the initial equipment programme. [1×: ZDNet; 1×: Reuters; earlier Dalian design report above] The following calculations assume the quoted wafers are comparable memory-array wafers, entirely allocated to NAND, additional to the starting base and operating at the modelled mature productivity; neither the wafer reports nor the density assumptions establish actual 2027 shipments.

| Reported capacity or model comparator | Additional WPM | Wafer increase vs 1.27m base [est.] | Additional annual NAND at 1.6–2.0× density [est.] | Equivalent share of 1,200 EB opening output [est.] |
|---|---:|---:|---:|---:|
| Dalian initial equipment programme [1×: ZDNet] | 30,000 | 2.4% | 45–57 EB | 3.8–4.7% |
| YMTC third-fab 2027 milestone [1×: Reuters] | 50,000 | 3.9% | 76–94 EB | 6.3–7.9% |
| Nearest quantified phases: the two rows above | 80,000 | 6.3% | 121–151 EB | 10.1–12.6% |
| Alternative: Dalian at 50,000 design + YMTC at 50,000 | 100,000 | 7.9% | 151–189 EB | 12.6–15.7% |
| Alternative: YMTC third fab at 100,000 design + Dalian at 30,000–50,000 | 130,000–150,000 | 10.2–11.8% | 197–283 EB | 16.4–23.6% |
| Undated outer case: all three new YMTC fabs at design + Dalian | 330,000–350,000 | 26.0–27.6% | 499–661 EB | 41.6–55.1% |
| Aggregate +20% net-wafer assumption; not a project disclosure | 254,000 | 20.0% | 384–480 EB | 32.0–40.0% |

For the nearest phases, the 121–151 EB contribution comprises approximately 76 EB from additional wafers at starting density plus 45–76 EB from higher density on those same additional wafers; conversion of 5–10% of existing throughput contributes a separate 36–120 EB. [est.] In the retained constrained-migration project subtotal, if we count only those phases, assume no offsets and hold the remaining production base unchanged, annual NAND output reaches 1.357–1.471 ZB, or +13.1–22.6%; this is a quantified-project subtotal plus a specified conversion scenario, not a global supply forecast that assigns zero capacity to undisclosed fabs. [est.]

At the central migration rate and 1.8× good-bit density, upgrading existing throughput contributes approximately 606 EB beyond its unchanged output, versus 36–120 EB in the retained low-conversion stresses; the model therefore no longer treats the nearest named wafer additions as the dominant supply response, although those gross phases still do not establish net global capacity. [est.]

The 80,000-WPM subtotal covers approximately 32% of the assumed 254,000-WPM net addition, leaving 174,000 WPM, equivalent to another 263–329 EB/year at the same density, to come from Micron Singapore, M17, the Kioxia/Sandisk system, Samsung's actual NAND allocations or other net additions. [est.] Counting Dalian's larger design instead reduces that wafer residual to 154,000; counting all three planned YMTC fabs at full design exceeds the +20% target before those other projects, so that outer case requires deferrals, DRAM allocation or other offsets if aggregate growth is to remain at +20%. [est.]

Reuters reports some DRAM allocation in all three planned YMTC fabs without specifying its size, while late-2026 initial output can overlap the opening calibration; these effects, replacements and ramp execution must be deducted before a gross reported WPM figure becomes a net NAND increment. [1×: Reuters] An illustrative 80% realisation of the nominal nearest-phase NAND contribution reduces 121–151 EB to 97–121 EB; this factor represents allocation/ramp/output shortfall relative to the model's already yield-adjusted productivity, not a second blanket die-yield deduction. [est.] The undated outer case is not committed 2030 capacity, and array-versus-peripheral wafer counting remains an unresolved comparability check.

The full project, retrofit, retirement and exclusion record is [[Research/2026-09-07 - NAND HDD Fab and Retrofit Reconciliation - synthesis]], with [[Research/Models/2026-09-07 - NAND HDD Fab Reconciliation/project-ledger.csv]] retaining the source and counting treatment for each item; §8 compares supply and demand across the conversion sensitivities.

### NAND equipment spending is rising, but dollars are not bits

SEMI's July 2026 forecast projects NAND manufacturing-equipment sales of $13.9 billion in 2026, approximately $18.2 billion in 2027 and $20.8 billion in 2028, following the disclosed growth rates of 30.7%, 31.1% and 14.5%. [web: semi.org; 2027 value derived] [SEMI mid-year forecast](https://www.semi.org/en/semi-press-release/global-semiconductor-equipment-sales-forecast-to-reach-a-record-229-billion-dollars-in-2028-semi-reports) This establishes that the response is being funded, while its emphasis on layer migration and denser architectures cautions against converting equipment-spending growth directly into wafer or bit growth.

More layers, additional process modules and bonding can consume equipment investment merely to sustain or improve output in an existing footprint; the sequence from purchase order to installation, process qualification, acceptable yield and qualified enterprise shipment creates a lag, and the investment thesis benefits from that lag only while demand outruns the resulting good bits, not indefinitely after the equipment is operational.

## 6. YMTC and the global supply response

Counterpoint estimates YMTC at 14% of NAND bit shipments in Q2 2026, while TrendForce expects Chinese suppliers to approach 19% of bits in 2027. [web: counterpointresearch.com; web: trendforce.com] [Counterpoint](https://counterpointresearch.com/en/insights/server-led-essds-hit-48-percent-of-nand-shipments) · [TrendForce outlook](https://www.trendforce.com/presscenter/news/20260721-13148.html) Their bit shares should not be replaced with revenue shares, because consumer-heavy output can deliver substantial physical capacity without the same revenue per bit as qualified enterprise SSDs.

Reuters reported two existing YMTC fabs with approximately 200,000 wafers/month combined, a third reaching approximately 50,000 during 2027, and plans for three new fabs in total, including that third fab, each with eventual 100,000-wafer/month design capacity. [1×: Reuters source reporting] [Reuters report, syndicated](https://www.investing.com/news/stock-market-news/exclusivechinese-chipmaker-ymtc-plans-new-factories-amid-heightened-ussino-trade-tensions-sources-say-4611690) The later projects have no firm disclosed start dates and may allocate some capacity to DRAM, so potential eventual nameplate of approximately 500,000 wafers/month is not committed NAND production by 2030; it is a high-supply sensitivity, with actual good bits depending on equipment capability and yields.

| Illustrative global bit-growth bridge, starting YMTC share 14% | Other suppliers | YMTC | Global growth |
|---|---:|---:|---:|
| Uniform industry growth | 15% | 15% | 15.0% |
| Faster YMTC ramp | 15% | 35% | 17.8% |
| Very fast YMTC ramp | 15% | 50% | 19.9% |

Entire table `[est.]`: `86% × other growth + 14% × YMTC growth`; the last row adds 4.9 percentage points, approximately 59 EB on a 1,200 EB base, relative to uniform growth. This is a comparison between alternative supply paths, not an extra 59 EB to add on top of the global supply scenarios, whose opening base includes Chinese production and whose net wafer-growth assumption must accommodate future Chinese output.

Four developments since September move the YMTC leg from a capacity sensitivity towards a dated timeline: TrendForce now ties its Q2 2027 NAND price-decline call to Fab 3 being completed 'at an unprecedented pace', with YMTC moving from 270 to 294 layers and preparing 300-plus; the planned fourth Wuhan factory targets a domestic-tool share of at least 60% (70% target, up from just over half at Fab 3), which loosens the equipment cap at the leading edge; Nikkei reported on 26 November that Samsung and SK hynix took cross-licences to parts of YMTC's Xtacking bonding patents, which if confirmed makes YMTC an IP counterparty rather than only a bit supplier and narrows the differentiation of the CBA bonded architecture that Kioxia and Sandisk have shipped since BiCS8; and YMTC's Shanghai listing is reported as both paused (8 November) and targeted for early 2027 (11 November), so the funding path for Fabs 3 and 4 is unresolved [1×: Reuters; 1×: Nikkei, unconfirmed; 1×: TrendForce via secondary coverage; see [[Research/2026-11-08 - 000660 SNDK 285A LRCX AMAT KLAC - YMTC Fourth Wuhan Factory Targets 60-70pct Homegrown Tools - news]] and [[Research/2026-11-26 - 000660 SNDK 285A - Samsung SK Hynix Adopt Chinas YMTC Xtacking Memory Technology Nikkei Reports - news]]]. The 14% Q2 2026 bit share and the 19% 2027 TrendForce figure above remain the latest quantified shares we hold.

YMTC does not need to win every Western hyperscaler qualification to affect the clearing price: supplying Chinese consumer and enterprise demand can displace incumbent imports, freeing those incumbent bits to compete elsewhere, although differences in controllers, endurance, firmware, customer qualification and procurement restrictions mean the substitution is neither immediate nor one-for-one. The geopolitical segmentation hypothesis therefore cuts both ways, protecting the highest-value qualified sockets while potentially increasing surplus pressure in the lower-value bits that incumbents would otherwise sell.

The reported Chinese draft on exports of bonded 3D NAND design technology adds a risk to the conversion assumptions: restrictions on future technology transfer could slow Korean producers’ qualification of bonded devices even as YMTC increases Chinese supply. Existing licence terms, grandfathering and the eventual rule are unresolved; we would change qualified enterprise supply on a documented restriction or customer qualification delay, not on publication of the draft. [[Research/2026-12-08 - 000660 - China Draft Export Rule Threatens Samsung SK Hynix Patent Licensing Deals 3D NAND Wafer Bonding - news]]

## 7. HDD supply: drive units, storage intensity and component capacity

### A production-cohort model for HDD

`Annual nearline HDD supply (EB) = drives shipped (million) × shipment-weighted average TB/drive`.

Coughlin estimates 981.8 EB of total HDD shipments in the first half of 2026, supporting our 2,050 EB full-year calibration without making it a reported result; the calibration assigns 1,900 EB to an assumed 90 million nearline drives, implying 21.1 TB each, plus 150 EB of legacy HDD, compared with the author's approximately 81 million nearline units in 2025. [1×: Coughlin; allocation and 2026 estimates est.] [August review](https://www.forbes.com/sites/tomcoughlin/2026/08/09/hdd-industry-revenue-could-top-30b-in-2026/) · [2025 review](https://www.forbes.com/sites/tomcoughlin/2026/02/02/c4q-2025-and-2025-hard-disk-drive-industry-update/?ss=enterprisetech)

The model retains 2% annual nearline unit growth, or 90.0 million → 97.4 million units by 2030, with all 7.4 million additional units and a specified fraction of the starting production base averaging 40–50 TB; the unconverted cohort holds its 2026 average capacity, allowing the effect of migration to be separated from net unit expansion. [est.] The starting average includes a technology mix, so the unconverted cohort is not assumed to consist entirely of pre-HAMR drives, and the conversion fraction is neither a share of installed drives nor a share of factories.

`2030 nearline EB = U₀ × (1 − r) × T₀ + U₀ × r × Tnew + (U₁ − U₀) × Tnew`.

`2030 total HDD EB = nearline EB + 150 × 0.9⁴ = nearline EB + 98.4 EB`.

Here `U₀ = 90m`, `U₁ = 97.4m`, `T₀ = 21.1 TB`; `Tnew` is the cohort's average shipped capacity, not the vendor's largest advertised drive, and unit growth is net of head/media, testing, yield and cycle-time constraints. [est.]

### Historical disk transitions and the revised migration path

Seagate's perpendicular-recording transition reached more than 71% of its drive unit shipments roughly 15–18 months after early-2006 revenue shipments, whereas HGST/WD helium reached more than 70% of capacity-enterprise exabytes within four years of its November 2013 commercial launch; these are different changes and different denominators, so neither establishes a universal HDD retrofit rate or an industry-wide HAMR timetable. [10-K; IR; elapsed time est.]

| Historical transition | Observed adoption | Measurement limit |
|---|---|---|
| Seagate longitudinal to PMR | Over 28m PMR drives of 39.2m total in the June 2007 quarter, over 71% [10-K; IR; est.] | Seagate units, approximately 15–18 months from early-2006 revenue shipments. [Start](https://www.sec.gov/Archives/edgar/data/1137789/000119312506093163/d10q.htm) · [PMR count](https://www.sec.gov/Archives/edgar/data/1137789/000095013407018993/f32884e10vk.htm) · [Total units](https://investors.seagate.com/news/news-details/2007/Seagate-Technology-Reports-Fiscal-Fourth-Quarter-And-Year-End-2007-Results/default.aspx) |
| HGST/WD air to helium | Over 70% of capacity-enterprise exabytes by October 2017 following November 2013 first shipments [IR] | Under four years to an observed majority; not units or a recording-method conversion. [Launch](https://www.ironsystems.com/company/news/hgst-ships-6tb-ultrastar-he6-helium-filled) · [WD milestone](https://www.streetinsider.com/Press%2BReleases/Western%2BDigital%E2%80%99s%2BWorld%E2%80%99s%2BFirst%2B14TB%2BEnterprise%2BHard%2BDisk%2BDrives%2BProvide%2BCloud%2Band%2BHyperscale%2BData%2BCenters%2BBig%2BData%2BCapacity/13352945.html) |

We use 15–25% annual migration of remaining 2026-old nearline throughput, with 20% central, recognising that HAMR requires head/media changes and qualification while ePMR, MAMR and additional platters provide other routes into the higher-capacity cohort; the central timing is slower than the NAND calibration, and these rates remain planning assumptions rather than observed global conversion percentages. [est.] The metric is neither HAMR penetration nor installed-fleet replacement, because the starting blend already contains HAMR and other enhanced recording.

| HDD planning input [est.] | Lower case | Central | Upper case |
|---|---:|---:|---:|
| Annual conversion of remaining old throughput | 15% | 20% | 25% |
| Starting throughput converted at end-2030 | 47.8% | 59.0% | 68.4% |
| Converted share averaged through 2030 | 43.2% | 53.9% | 63.1% |
| New/converted cohort average capacity | 40 TB | 45 TB | 50 TB |
| Annual all-HDD supply, including declining legacy output | 3.029 ZB | 3.492 ZB | 4.010 ZB |

The central path reaches a shipment-weighted nearline average of 34.8 TB, not 45 TB across every drive; it comprises 876 EB from unchanged production, 2,184 EB from converted production, 334 EB from additional drive throughput and 98 EB of legacy HDD. [est.] Migration adds 1,159 EB relative to leaving the converted starting throughput at its old capacity, while holding the central migration rate and varying only cohort capacity gives 3.212–3.771 ZB of total HDD output.

The common averaging convention from §5 gives 53.9% conversion through the 2030 year versus 59.0% at its end, so substituting the latter would overstate central annual HDD supply by 110 EB even before any averaging adjustment to net drive production. [est.] Net 97.4m nearline drives remains a full-year-average assumption; the historical record does not prove the component throughput needed to deliver it.

### Retained fixed-conversion sensitivities

| Existing throughput converted by 2030 [est.] | Total HDD output at 40 TB new/converted average | Total HDD output at 50 TB new/converted average |
|---|---:|---:|
| 0% | 2.30 ZB; +12% | 2.37 ZB; +16% |
| 5% | 2.38 ZB; +16% | 2.50 ZB; +22% |
| 10% | 2.47 ZB; +20% | 2.63 ZB; +28% |
| 20% | 2.64 ZB; +29% | 2.89 ZB; +41% |
| 50% | 3.15 ZB; +53% | 3.67 ZB; +79% |

Growth is versus all-HDD 2026 output of 2.05 ZB, not the smaller nearline denominator; the 5–10% conversion cases generate 2.28–2.53 ZB of nearline output, +20–33%, and 2.38–2.63 ZB of total HDD, +16–28%, with the legacy category's decline explaining the difference. [est.]

Within the 5–10% conversion cases, the weighted nearline average reaches approximately 23.4–26.0 TB despite the new cohort's 40–50 TB capacity, because leading products apply to only part of annual production. [est.]

### Disclosed HDD investment is concentrated in components and migration

Seagate reports approximately 15–20% more head/disk content with flat drive units, while its July call confirms that HAMR reached approximately 40% of nearline exabytes at the FY2026 exit and was on track for its 70% FY2027 goal; longer processing of denser products also consumes tools, so component growth cannot be read as finished-unit growth. [transcript] The 27 October call for the September quarter reported 220 EB shipped (198 EB to the data centre, against 182 EB a year earlier in total), HAMR expected at about half of nearline exabytes by end-2026, and the vast majority of nearline exabyte supply allocated through calendar 2028 with some cloud agreements to 2030; Western Digital's 22 October print showed 248 EB, up 22% year on year, on a mix shift to higher-capacity drives [IR via Zacks and press coverage; headline figures not re-read against the filings]. Exabyte growth of 20%+ alongside a stated mix shift to higher-capacity drives is directionally consistent with the density-led migration our HDD cohort model assumes, though drive units were not checked. [July call, pp.12–13](https://s24.q4cdn.com/101481333/files/doc_financials/2026/q4/STX-US-CORRECTED-TRANSCRIPT-Seagate-Technology-Holdings-PlcSTXUS-Q4-2026-Earnings-Call-28-ET-PM-27-07-2026-2026-07-27-0.pdf)

| Manufacturer or component supplier | Disclosed addition / retrofit | Consequence for the unit forecast |
|---|---|---|
| Seagate | Existing head/media conversions and £115m Springtown development/expansion programme [IR; 10-K] | No quantified new finished-drive unit addition; higher density can come through existing sites. [Springtown](https://www.seagate.com/stories/articles/seagate-and-invest-northern-ireland-strengthen-collaboration-to-spur-data-storage-innovation-and-boost-economy-pr/) · [Facilities](https://www.sec.gov/Archives/edgar/data/1137789/000113778926000159/stx-20260703.htm) |
| Western Digital | THB23.5bn Thailand expansion confirmed in 2024; FY2027 capex rising for heads/media/automation [government; 10-K] | Some production already enters the 2026 base; project and annual capex are not separate streams of drive units. [Thai investment](https://www.mfa.go.th/en/content/western-digital-2024-en) · [Filing](https://www.sec.gov/Archives/edgar/data/106040/000162828026057139/wdc-20260703.htm) |
| Toshiba | Philippines/China expansion targeted a doubling of nearline capacity over FY2020–FY2025 [IR] | The target period ends before the 2026–30 forecast window; no net-unit increment for that window is verified. [Capacity plan](https://www.global.toshiba/content/dam/toshiba/ww/ir/corporate/pr/pdf/tpr20220208_4e.pdf) |
| Resonac disk media | Group capacity 160m → 210m disks/year, new lines from 2027, partly relocated Taiwan equipment and existing Singapore space [IR] | +50m disks/year supports 150–250 EB at 3–5 TB/disk [est.]; conversion below separates storage output from drive count. [Company release](https://uk.marketscreener.com/news/resonac-expanding-hard-disk-media-production-capacity-in-response-to-growing-storage-demand-towar-ce7f5bd8dd8af220) |
| HOYA glass substrates | Laos equipment fill; ¥50bn Vietnam first phase, operations FY2028 [transcript] | New substrate capacity partly serves glass-for-aluminium substitution; global capacity increment undisclosed. [Transcript](https://www.hoya.com/wp-content/uploads/2026/05/FY25-Q4-Transcript_E.pdf) |
| NHK Spring suspensions | ¥15bn inspection building within ¥35bn total programme; site expandable up to 1.6×; completion December 2027 [IR] | More site capacity and better use of existing space, not equivalent global HDD growth. [Release](https://www.nhkspg.co.jp/hubfs/nhkspg.co.jp/pdf/news/management_business/2026/20260716.pdf) |
| TDK, JX, Nitto and motors | Head/suspension and sputtering-target investment; reported Nitto circuit expansion; no verified incremental spindle-unit figure | Full source ledger distinguishes company disclosures from reporting and leaves unknown quantities blank; do not sum serial supply-chain stages. [[Research/2026-09-07 - NAND HDD Fab and Retrofit Reconciliation - synthesis]] |

`Effective units = min(assembly, good heads / heads per drive, good disks / disks per drive, qualified test-hours / test-hours per drive, other component limits)`.

### What the additional disks produce

Resonac's target represents 50 million additional disks per year versus its current company-wide capacity, including the contribution from relocated idle tools; those tools should neither be counted again as another expansion nor automatically subtracted from an increase that the company already expresses relative to its current base. [IR] The expansion begins progressively from 2027, with no full-rate completion date specified in the release, and the storage consequence depends on good disks delivered, the recording density supported by their head/media combination and whether they add to or displace other suppliers' production.

`HDD EB/year = drives (million/year) × platters/drive × marketed TB/platter = disks (million/year) × marketed TB/disk`.

A physical disk is one platter, and TB/disk here includes both recording surfaces; each extra 10 million disks/year therefore supports 30–50 EB at 3–5 TB/disk, without multiplying by two surfaces or by the platter count again. [est.]

| Resonac's additional 50m disks/year [est.; density assumptions, not its guidance] | Annual HDD capacity supported | Share of 2,050 EB opening HDD output |
|---|---:|---:|
| 3 TB/disk | 150 EB | 7.3% |
| 3.33 TB/disk; equivalent to 40 TB across twelve platters | 167 EB | 8.1% |
| 4 TB/disk | 200 EB | 9.8% |
| 5 TB/disk | 250 EB | 12.2% |

Seagate discloses production at more than 4 TB/disk, establishing that such recording density exists rather than that Resonac's entire increment will achieve it; the 3–5 TB range remains our product-mix sensitivity, and an illustrative 80% effective realisation would yield 120–200 EB rather than 150–250 EB. [IR; scenario est.] [Seagate production release](https://investors.seagate.com/news/news-details/2026/Seagate-Delivers-Industrys-Highest-Capacity-Hard-Drives-with-Next-Generation-Mozaic-4/default.aspx)

The disk increase can raise storage output by accommodating more platters in existing drive production, more completed drives, or both; with an illustrative starting 160m disks supporting 16m ten-platter drives, the allocation is:

| Use of the additional 50m disks [est.] | Extra disks consumed by the existing 16m drives | Additional completed drive-equivalents supported |
|---|---:|---:|
| Ten platters throughout | 0 | 5.00m |
| Existing drives retain ten; only additional drives use twelve | 0 | 4.17m |
| All covered drive production moves from ten to twelve | 32m | 1.50m; 18m remaining disks ÷ twelve |

The last row raises drive-equivalents from 16m to 17.5m, or 9.4%, because it assumes a full-base increase in platter content; under the small-conversion premise, most extra disks remain available for additional drives instead, so this 9.4% result cannot stand in for every deployment case. [est.] Increasing platters/drive raises TB/drive even at unchanged recording density, but that benefit is already captured in the disk count; only higher TB per physical disk is an independent density multiplier.

### How much of the assumed drive expansion is covered?

The 90.0m → 97.4m nearline-unit scenario requires approximately 7.4m additional drives/year, and its disk requirement can be tested against Resonac's 50m increment by assuming ten starting platters and separating extra drives from additional platter content in the existing production base. [est.]

| Content assumption for the unit-growth scenario [est.] | Extra disks required annually | Residual beyond Resonac's 50m addition |
|---|---:|---:|
| All drives retain ten platters; density can still improve | 74m | 24m |
| New drives use twelve; 5–10% of existing drives move to twelve | 98–107m | 48–57m |
| New drives use twelve; 50% of existing drives move to twelve | 179m | 129m |

Thus the quantified disk addition covers approximately 67% of the assumed unit expansion's media requirement with unchanged platter count, 47–51% with limited twelve-platter migration, or 28% with broad twelve-platter migration; the remainder requires further captive or merchant media output, and every case still needs compatible heads, suspensions, assembly and testing. [est.] These are physical-quantity comparisons, not a claim that Resonac can supply every manufacturer's proprietary recording system; HOYA substrates, NHK suspensions, TDK heads and Resonac disks are serial production inputs and cannot be added as separate pools of HDD exabytes.

Capacity migration includes ePMR, MAMR, HAMR, additional platters and shingling: WD targets 40 TB UltraSMR ePMR volume in H2 2026 and HAMR ramping in 2027, while Toshiba targets 40 TB with twelve platters and MAMR in 2027, so restricting the analysis to HAMR conversions would omit other routes to higher TB/drive. [IR] [WD roadmap](https://www.westerndigital.com/company/newsroom/press-releases/2026/2026-02-03-western-digital-accelerates-storage-innovation-for-ai-era) · [Toshiba outlook](https://www.toshiba-storage.com/wp/wp-content/uploads/2026/03/TOSHIBA_Article-Storage-Trends-2026.pdf)

If every density-migrating drive also moves from ten to twelve platters, the central 53.9% annual-average migration case requires approximately 186m extra disks: 89m for added drives plus 97m for the converted starting units, leaving approximately 136m beyond the retained 50m Resonac addition. [est.] This is a conditional component stress, not an automatic consequence of migration; higher density per platter can avoid the additional platter content, and component additions must not be counted again as separate drive output.

Seagate's 70% HAMR exabyte target would equal approximately 54–62% of its units if HAMR averaged 40 TB and other drives 20–28 TB; these illustrative unit shares cannot be substituted for a global post-2026 conversion fraction, especially because the starting mix already contains HAMR. [est.] A small converted share holds down the shipment average even when leading products advance rapidly, while a broad industry transition requires adequate component throughput and customer qualification across suppliers.

Coughlin's separate higher-supply scenario implies approximately 4.95 ZB annual HDD shipments from a 2.7× average-capacity increase and 13% unit growth over 2025–30; its 2025 base year and all-HDD denominator differ from the 2026-based nearline cohort model, so it is an outside comparator rather than extra supply to add to the ledger. [1×: Coughlin; implied output est.] [Projection](https://www.forbes.com/sites/tomcoughlin/2026/05/30/how-has-ai-changed-hard-disk-drive-storage-demand/)

## 8. Supply–demand scenarios through 2030

### Disclosed-capacity contributions against the demand requirement

The nearest quantified NAND phases cover approximately 14–17% of the extra annual output needed for the moderated demand case, while Resonac's disk expansion covers approximately 11–18% of the required nearline HDD increase after allowing for declining legacy output; the remaining requirement must be met by density gains on existing production and other net capacity additions, rather than being labelled either a guaranteed shortage or already funded supply. [est.]

| Annual-output bridge to moderated 2030 demand [est.] | NAND | HDD |
|---|---:|---:|
| Opening annual output | 1,200 EB | 2,050 EB |
| Moderated demand to supply | 2,066 EB | 3,422 EB |
| Net increase required | 866 EB | 1,372 EB |
| Declining legacy output to replace | 0 | 52 EB |
| Required increase in the growing production pool | 866 EB | 1,423 EB nearline |
| Quantified additions at assumed density and full realisation | 121–151 EB; 80,000 WPM phases | 150–250 EB; Resonac's 50m disks |
| Remaining output required from existing-production density and other additions | 715–746 EB | 1,173–1,273 EB |

Existing-production density can supply a large part of that residual without another greenfield factory: at the central 63.1% average NAND migration, the 1.6–2.0× density band adds 454–757 EB, leaving a residual ranging from a 42 EB excess contribution to a 291 EB shortfall after the nearest quantified wafer phases; for HDD, every 100m existing disks upgraded from the illustrative opening 2.11 TB/disk to 4 TB/disk adds approximately 189 EB without increasing disk count. [est.] The latter starting density is the model's 21.1 TB/drive divided by an assumed ten platters, not a measured global disk mix or Resonac customer specification.

The project contributions in this bridge are components of the aggregate production scenarios below, never additions on top of them; the broader +20% net-wafer and +8.2% nearline-unit assumptions require the residual capacity identified in §5 and §7, while unquantified Singapore, M17, K3 and captive HDD projects remain unresolved rather than zero. [est.] Calculations, phase alternatives and the platter-allocation bridge are retained in [[Research/2026-09-07 - NAND HDD Disclosed Capacity to Exabytes - synthesis]] and [[Research/Models/2026-09-07 - NAND HDD Capacity to Exabytes/model-results.json]].

### Historically informed planning case

The planning case now uses the annual migration paths in §5 and §7, rather than assigning central status to an arbitrary fixed conversion fraction; NAND converts 20–30% and HDD 15–25% of remaining starting throughput annually, with midpoints of 25% and 20%, while the original fixed-share sensitivities remain available below. [est.] This selects a transparent operating prior informed by historical adoption, without claiming that reported bit crossovers measure worldwide physical retrofit rates.

| 2030 full-year supply [est.] | NAND | HDD |
|---|---:|---:|
| Central migration and central density | 2.238 ZB | 3.492 ZB |
| Central migration, density range only | 2.038–2.437 ZB | 3.212–3.771 ZB |
| Full migration-and-density envelope | 1.972–2.530 ZB | 3.029–4.010 ZB |
| Central growth from 2026 output | +86.5%; 16.9% CAGR | +70.3%; 14.2% CAGR |

| 2030 demand case [est.] | NAND demand | NAND central balance | HDD demand | HDD central balance |
|---|---:|---:|---:|---:|
| Segmented moderation | 2.066 ZB | +8.3% | 3.422 ZB | +2.0% |
| Strong baseline | 2.520 ZB | -11.2% | 4.251 ZB | -17.9% |
| Strong + central media | 2.562 ZB | -12.7% | 4.397 ZB | -20.6% |
| Strong + mass media | 2.838 ZB | -21.2% | 5.045 ZB | -30.8% |

Balances are `supply / desired purchases − 1`, before any price, inventory or substitution response. Under the full sensitivity envelope, the strong-baseline NAND balance ranges from −21.7% to +0.4%, while HDD ranges from −28.7% to −5.7%; the highest NAND corner is therefore approximately balanced without extra media, but central planning remains short of strong demand for both media. [est.] Moderate demand clears at the central assumptions, so an uninterrupted shortage through 2030 is no longer the default interpretation of a supply model that leaves most production unchanged.

### Retained fixed-share migration sensitivities

The supply matrix holds net NAND-wafer growth at 20% and nearline HDD-unit growth at 8.2%, then varies the share of starting production adopting higher storage intensity; these throughput assumptions are not fully verified by supplier disclosures, and the conversion rows are operating sensitivities rather than probabilities inferred from announced capex. [est.] Separate moderated and strong-demand paths test whether ordinary storage growth absorbs the resulting output before any additional AI-media overlay.

| Share of opening throughput converted by 2030 [est.] | NAND supply, ZB/year | NAND growth from 1.20 ZB | Total HDD supply, ZB/year | HDD growth from 2.05 ZB |
|---|---:|---:|---:|---:|
| Constrained migration: 5–10% | 1.620–1.800 | +35–50% | 2.380–2.629 | +16–28% |
| 25% sensitivity | 1.764–1.980 | +47–65% | 2.720–3.019 | +33–47% |
| 50% sensitivity | 1.944–2.280 | +62–90% | 3.145–3.669 | +53–79% |
| 75% sensitivity | 2.124–2.580 | +77–115% | 3.570–4.319 | +74–111% |

All new/converted NAND throughput uses 1.6–2.0× starting good-bit density and HDD 40–50 TB; these are scenario bands, not confidence intervals, and none of these fixed-share rows is the new central planning case; the annual-rate calibration above is also an assumption rather than an empirically established industry forecast. Holding nearline drive units completely flat still gives 2.848–3.298 ZB of all-HDD supply at 50% conversion, +39–61%, so much of the bit response can come from the existing unit-production footprint. [est.]

### Moderated demand and strong-demand scenarios

The strong-demand NAND path starts at 1,200 EB / 95.5% sufficiency, approximately 1,257 EB desired purchases, then grows 19% annually; HDD starts at 2,050 EB and grows 20%, calibrated against §4 but not independently established as a consensus forecast. [est.] [Starting-shortage estimate](https://www.trendforce.com/presscenter/news/20260721-13148.html) The moderated scenario lets half of opening NAND demand grow 20% and half 5%, and nearline HDD grow 15% while legacy declines 10%; these are illustrative segment weights and rates, yielding aggregate CAGRs of 13.2% and 13.7%. [est.]

| Retained comparator: 2030 balance at fixed 50% conversion [est.] | NAND | HDD |
|---|---:|---:|
| Annual supply | 1.944–2.280 ZB | 3.145–3.669 ZB |
| Segmented moderation demand | 2.066 ZB | 3.422 ZB |
| Supply / moderation demand − 1 | −5.9% to +10.3% | −8.1% to +7.2% |
| Strong demand | 2.520 ZB | 4.251 ZB |
| Supply / strong demand − 1 | −22.9% to −9.5% | −26.0% to −13.7% |
| Strong demand plus central media | 2.562 ZB | 4.397 ZB |

The strong-demand framework incorporates the embedded-media allowance in §4, with central adoption adding 42 EB NAND and 146 EB HDD above that allowance, and mass adoption adding 319 EB and 794 EB. [est.] The moderated scenario is evaluated without a separate media overlay because it has no independently specified embedded-media allocation; adding the same increment to both demand paths would imply more knowledge of their workload composition than the assumptions support.

| Required full-year-average 2030 conversion, net throughput fixed [est.] | For segmented moderation demand | For strong demand |
|---|---:|---:|
| NAND, 1.6× new-cohort good bits | 67% | 130%; infeasible without another change |
| NAND, 2.0× new-cohort good bits | 32% | 70% |
| HDD, 40 TB new-cohort average | 66% | 115%; infeasible without another change |
| HDD, 50 TB new-cohort average | 40% | 72% |

These are reverse-engineered annual-average conversion requirements, not year-end percentages or forecasts: lower actual density must be offset by more wafers or drives, stronger conversion, efficiency or weaker desired purchases, while the higher-intensity cases need materially less migration under moderated demand than under the strong-demand path. Central media within the strong-demand framework lifts the higher-intensity conversion requirements to approximately 73% NAND and 78% HDD. [est.]

### Retained stress: strong demand with constrained migration

| Strong-demand case [est.] | Demand, ZB/year | Supply under 5–10% conversion, ZB/year | Uncovered share of desired purchases |
|---|---:|---:|---:|
| NAND, strong baseline | 2.520 | 1.620–1.800 | 28.6–35.7% |
| NAND, strong baseline plus central media | 2.562 | 1.620–1.800 | 29.7–36.8% |
| NAND, strong baseline plus mass adoption | 2.838 | 1.620–1.800 | 36.6–42.9% |
| HDD, strong baseline | 4.251 | 2.380–2.629 | 38.1–44.0% |
| HDD, strong baseline plus central media | 4.397 | 2.380–2.629 | 40.2–45.9% |
| HDD, strong baseline plus mass adoption | 5.045 | 2.380–2.629 | 47.9–52.8% |

`Uncovered share = 1 − supply/demand`; the signed tables above use `supply/demand − 1`, so shortages are negative there. These gaps are counterfactual desired purchases, not forecasts of permanently unfilled orders: the model has no fitted price elasticity, inventory-release path or endogenous supplier response, and combining sustained strong demand with constrained migration creates the shortage by construction.

TrendForce's July outlook expected NAND sufficiency to turn positive in H2 2027 and described memory-price pressure on smartphone/notebook demand, providing an opposing near-term view rather than validation of a multi-year shortage; its 19 November update pulled the turn forward, to contract prices flat to down 5% in Q1 2027 and falling in all categories from Q2 2027, citing YMTC's Wuhan Fab 3 ramp and Chinese cloud order cuts. [web: trendforce.com] [July outlook](https://www.trendforce.com/presscenter/news/20260721-13148.html) · [November update](https://www.trendforce.com/presscenter/news/20261119-13314.html) The decline applies to blended contract prices: Bank of America expects enterprise SSD flat to slightly up in Q1 2027 against client and smartphone NAND down 5–10%, with 20–30% of industry wafer capacity on older lines that cannot make enterprise parts and must keep selling into consumer channels [1×: BofA via Wallstreetcn]. Sandisk's counter is that 1–1.5% of industry capacity moving to SLC removes approximately 4% of effective supply [1×: Citi note relayed by an investor-call summary; management claim, unverified], and the same call's 'China absorbs its own supply' line sits against TrendForce's report that Chinese buyers are the ones cutting. Late-period fabs can still undershoot, but scarcity must be demonstrated through realised good bits and qualified enterprise availability rather than inherited from the restrained-conversion assumption.

### HDD substitution depends on spare flash and workload economics

Under the low-conversion stress, NAND has no surplus available to absorb the HDD gap; shifting an illustrative 10% of the central HDD shortfall to flash would require another 191–218 EB of raw NAND after the 1.08× raw/host adjustment, on top of the NAND deficit, whereas broader migration and moderated demand can leave some flash available. [est.] This is a substitution sensitivity excluded from the demand totals, and tape, colder placement, less replication where appropriate, higher occupancy and purchase deferral can absorb pressure without equivalent NAND purchases.

Relative HDD scarcity can strengthen the case for capacity flash, but component investment and ePMR/MAMR/HAMR migration also increase HDD's supply response; the cost comparisons in §3 show why a manufacturing constraint does not establish bit-cost convergence or make every archive economical to retain on NAND.

### Growth required to absorb output is different from filling installed drives

| Capacity definition [est.] | Annual output to absorb | Desired-demand growth required from the opening calibration |
|---|---:|---|
| Today's NAND throughput, unchanged technology | 1,200 EB | None; normalised desired purchases already exceed output |
| Constrained-migration NAND, including +20% wafers | 1,620–1,800 EB | +28.9–43.3% cumulative; 6.6–9.4% CAGR |
| Historically informed central NAND | 2,238 EB | +78.1% cumulative desired-demand growth; 15.5% CAGR |
| Historically informed NAND envelope | 1,972–2,530 EB | +57.0–101.4%; 11.9–19.1% CAGR |
| 50% conversion NAND sensitivity | 1,944–2,280 EB | +54.7–81.5% cumulative; 11.5–16.1% CAGR |
| Constrained-migration total HDD | 2,380–2,629 EB | +16.1–28.3% cumulative; 3.8–6.4% CAGR |
| Historically informed central total HDD | 3,492 EB | +70.3% cumulative; 14.2% CAGR |
| Historically informed HDD envelope | 3,029–4,010 EB | +47.8–95.6%; 10.3–18.3% CAGR |
| 50% conversion total HDD sensitivity | 3,145–3,669 EB | +53.4–79.0% cumulative; 11.3–15.7% CAGR |

NAND's demand-growth threshold is below its output-growth rate because the opening calibration includes unmet demand, while a fixed installed pool fills when stored bytes grow by `1/current occupancy − 1`; neither relationship identifies today's global installed occupancy, and annual new production cannot be substituted for the accumulated stock of drives already deployed.

| Assumed installed-capacity occupancy [est.] | Additional stored bytes to fill that fixed pool |
|---|---:|
| 60% | +66.7% |
| 70% | +42.9% |
| 80% | +25.0% |
| 90% | +11.1% |

For an expanding fleet, `capacity[t] = capacity[t−1] × (1−retirement) + shipments[t]`, so stored-byte growth needed to preserve occupancy equals `shipments / opening capacity − retirement`; an illustrative 12 ZB pool, 3.16 ZB host-capacity additions and 8% retirement requires 18.3% stored-byte growth, not 26.3%. [est.] Annual conversion timing is now imposed, but annual net-throughput and cohort-density paths are not, so neither the planning endpoint nor the retained sensitivities can be summed into a cumulative shipment or installed-fleet forecast through 2030.

IDC figures reproduced in Huawei's 2025 digitalisation report project installed storage from 10.2 ZB in 2024 to 19.3 ZB in 2029, approximately 13.6% CAGR, while annual generated/replicated data grows from 173.4 to 527.5 ZB; this older, broader-scope stock forecast is an outside comparison, not a measured global vacancy rate or a forecast of annual NAND/HDD purchases. [web: huawei.com, citing IDC] [Figure 23](https://www-file.huawei.com/admin/asset/v1/pro/view/15f502d6621c4a3bade5c5d8dc188b24.pdf)

### What would resolve the supply forecast?

| Missing operating input | Why it changes the balance |
|---|---|
| Net equipped array WPM by supplier after replacement and product reallocation | Tests the +254,000-WPM aggregate target and the 174,000-WPM residual after the nearest gross phases, rather than treating every new building as additional production |
| Good bits per migrated cohort, with yield and sustained throughput | Distinguishes an advertised density improvement from realised bit supply |
| Shipment-weighted TB/drive and qualified head/media/test capacity | Tests broad migration without assuming new assembly plants or substituting exabyte shares for unit shares |
| Retained bytes, device capacity per shipment and storage-demand elasticity | Tests whether the strong-demand comparator is achieved after price, efficiency and retention responses |
| Qualified eSSD availability and customer acceptance | Determines whether aggregate supply relief reaches the portfolio's higher-value products |

Historically informed migration would be falsified as a useful planning prior if qualified output persistently lagged the path despite funded conversions: the central end-2028 checkpoints are 43.8% of the starting NAND throughput and 36.0% of nearline throughput migrated, with equivalent progress assessed through supplier-weighted output and density rather than bit share alone. [est.] The absence of a published wafer-conversion percentage is not itself evidence that conversion has stopped.

The strongest case against a broader supply response is that denser processes consume more equipment time and cleanroom while customer qualification delays sellable output, a risk raised by Micron and Seagate rather than removed by their investment plans; conversely, replacement production and component-intensity growth oppose the premise that most existing throughput stays technologically frozen. We have high confidence in the accounting, medium confidence in disclosed project timing as management targets, and low confidence in a precise global net-capacity or conversion endpoint; the investment case must therefore survive a demand/migration matrix rather than depend on one asserted scarcity forecast.

## Portfolio implications

| Live holding or related exposure | Storage-demand and supply exposure | Investment limitation |
|---|---|---|
| [[Theses/SNDK - SanDisk]] and [[Theses/285A - Kioxia]]; covered comparators, neither held in [[Live Portfolio]] | Central supply now covers moderated demand; sustaining scarcity requires the stronger demand path, slower migration or tighter qualified-enterprise availability | Historical migration weakens the case for permanent peak margins; it does not establish when current shortages or supplier-specific qualification premiums end |
| [[Theses/000660 - SK Hynix]]; Full position | Dalian and M17 are part of the supply response; reported Dalian equipment capacity and eventual design must not be added together | NAND media demand is not a direct forecast for HBM pricing, and the portfolio's larger memory exposure carries distinct DRAM/HBM risks |
| [[Theses/NVDA - Nvidia]] | Fast storage can raise GPU utilisation and enable larger inference working sets | A valuable storage layer need not be owned by one NAND supplier, and efficiency can reduce storage per task |
| [[Theses/NET - Cloudflare]] and [[Theses/NBIS - Nebius Group]] | More media can increase storage/service demand, but hardware scarcity is also an input-cost and capacity-planning problem | A rising NAND price is not automatically bullish for the service buyer; pass-through and retention pricing matter |
| [[Theses/PLTR - Palantir]] | Persistent enterprise context can be valuable without video-scale bytes | Economic value of an agent's memory should not be used as a proxy for physical NAND demand |

The 8 December holdings table shows SK hynix and Nebius at Full weight and Cloudflare at Medium; Nvidia and Palantir are comparators, not holdings. The sector-level work belongs with [[Sectors/NAND Memory & Storage]], while the HBM/NAND distinction should remain explicit in [[Sectors/DRAM & HBM Memory]] rather than allowing a common 'AI memory' label to erase different supply cycles.

The recalibration reduces support for a long-duration aggregate NAND-shortage case for Sandisk and Kioxia without changing any thesis conviction, status or portfolio weight; SK hynix's HBM exposure remains a separate industry balance, while storage buyers such as Nebius and Cloudflare could benefit if qualified hardware availability improves. The next test is supplier-weighted good-bit growth and eSSD qualification, because aggregate supply headroom does not prove that the required enterprise products are available on the required dates.

The October–November prints sharpen that test without changing any conviction, status or weight: Sandisk's fiscal Q1 2027 (revenue $11.0bn, non-GAAP gross margin 85.1%, data centre 43.5% of revenue, guide flat at 84.5–85.5%) and Kioxia's September quarter (80.4% operating margin, flat December guide) both fell 13–16% in the following session on the 'margins have stopped rising' read, with Sandisk's NBM contracts covering about half of FY27 and two-thirds of FY28 bits and Kioxia's 2027 fully allocated with just over half of 2028 under LTAs [IR; 1×: simplywall.st; 1×: The Elec]. The TrendForce and BofA price calls make the blended-price leg of the Sandisk and Kioxia cases a forecast decline from Q1–Q2 2027, leaving enterprise mix as the defence, whereas SK hynix's DRAM contracts were still rising, which reinforces the separation of NAND and HBM/DRAM cycles drawn above ([[Research/2026-10-31 - SNDK 285A DRAM 000660 - SanDisk Q1 FY27 Results 11B Revenue 85pct Margin NBM Half FY27 Bits Shares Sink 13p5pct - earnings]]; [[Research/2026-11-02 - 285A SNDK DRAM 000660 - Kioxia Record Q2 Profit 80p4pct Operating Margin 2027 Allocated Half of 2028 Under LTA - earnings]]). Since neither [[Theses/SNDK - SanDisk]] nor [[Theses/285A - Kioxia]] carries registered Conviction Triggers, the price-decline evidence is flagged here for their owners rather than actioned.

## Mental Models

| Lens consulted | Hypothesis | Adversarial test |
|---|---|---|
| [[Mental Models/Generalist - Overview]]: cyclicality versus structural change; outside view; expectations; Jevons | Lower generation cost can increase unique retained media faster than bytes per file fall, but a structural demand source can coexist with a commodity supply cycle | Track retained physical bytes per unit of useful activity, and compare realised bit growth with demand across the production and retention scenarios |
| [[Mental Models/Industry - Semiconductors]]: capital cycle, architecture, geopolitical segmentation and supply lag | NAND migration and new fabs create delayed supply, while Chinese output can affect global clearing without full Western qualification | The thesis weakens if good-bit growth and qualified eSSD availability accelerate before retained-byte demand; announced capex alone is insufficient in either direction |
| [[Mental Models/Lens - Automation & AI Readiness]] | Persistent agent and user context creates a new corpus, but structured state and cold payloads can carry the same functional value with different storage intensity | Ask whether retained GB and durable-flash allocation rise with agent adoption, not merely whether the service becomes more useful |
| [[Mental Models/Lens - Value Layer Monopoly]] | Flash can be a necessary performance layer without any individual NAND supplier owning an unbypassable monopoly | Qualification, contractual protection and customer switching costs must survive aggregate bit relief; indispensability of the medium is not proof of permanent supplier rent |

[[Mental Models/Industry - Semiconductors]] #19 directs attention to operating throughput: translate additional wafers and disks into annual good storage output, separate density on existing production, and reconcile the residual against the aggregate throughput assumption; component expansion can be absorbed by content per drive, while a new NAND cleanroom can replace existing production. Model #4 now tests the historically informed conversion prior against process and qualification delays, and #3 examines the margin risk from delayed capacity additions. [[Mental Models/Generalist - Overview]] [G-10] challenges both aggressive whole-base density growth and a scarcity conclusion drawn from an incomplete project subtotal; low visibility into unquantified fabs is not evidence of zero output, while mature nameplate is not evidence of timely qualified shipments. The [G-10] outside view now rejects 5–10% four-year migration as the default and replaces it with an explicit annual-rate planning range, while preserving the opposing hypothesis that longer process cycles or delayed qualifications make historical adoption rates too optimistic. [[Mental Models/Industry - Semiconductors]] #7 (units against prices tell the cycle phase) fired on the November data as a hypothesis to test: NAND units are still rising while blended contract prices are forecast to turn flat then down, the 'units up, prices flat' reading of healthy expansion for client NAND against 'shortage' for enterprise, and it is falsified if Q1 2027 enterprise contract talks land at flat-to-up prices on schedule.

## Related Research

- [[Research/2026-09-08 - NAND HDD Historical Conversion Base Rates - synthesis.md]]: historical adoption evidence, denominator limits, annual conversion calibration and revised 2030 balances.
- [[Research/Models/2026-09-08 - NAND HDD Historical Conversion/historical-conversion-model.py]] and [[Research/Models/2026-09-08 - NAND HDD Historical Conversion/model-results.json]]: frozen-input calculations and independent central-case checks; [[Research/Models/2026-09-08 - NAND HDD Historical Conversion/annual-conversion-paths.csv]], [[Research/Models/2026-09-08 - NAND HDD Historical Conversion/supply-scenarios.csv]] and [[Research/Models/2026-09-08 - NAND HDD Historical Conversion/2030-balance.csv]].

- [[Research/2026-09-07 - NAND HDD Disclosed Capacity to Exabytes - synthesis]]: reported wafer phases and disclosed disk additions translated into annual EB, with residual capacity and demand requirements.
- [[Research/Models/2026-09-07 - NAND HDD Capacity to Exabytes/capacity-model.py]] and [[Research/Models/2026-09-07 - NAND HDD Capacity to Exabytes/model-results.json]]: reproducible quantity/density bridge; [[Research/Models/2026-09-07 - NAND HDD Capacity to Exabytes/nand-wafer-additions.csv]], [[Research/Models/2026-09-07 - NAND HDD Capacity to Exabytes/hdd-disk-additions.csv]], [[Research/Models/2026-09-07 - NAND HDD Capacity to Exabytes/hdd-platter-allocation.csv]], [[Research/Models/2026-09-07 - NAND HDD Capacity to Exabytes/hdd-unit-capacity-bridge.csv]], [[Research/Models/2026-09-07 - NAND HDD Capacity to Exabytes/demand-capacity-bridge.csv]] and [[Research/Models/2026-09-07 - NAND HDD Capacity to Exabytes/nand-conversion-subtotals.csv]].
- [[Research/2026-09-07 - NAND HDD Fab and Retrofit Reconciliation - synthesis]]: supplier/project ledger, gross-to-net residual, component-content adjustment and demand/migration comparison.
- [[Research/Models/2026-09-07 - NAND HDD Fab Reconciliation/reconciliation-model.py]]: reproducible source ledger, endpoint sensitivities and input-integrity checks.
- [[Research/Models/2026-09-07 - NAND HDD Fab Reconciliation/project-ledger.csv]]: named additions, retrofits, reported phases and exclusions; unknown net capacities remain blank.
- [[Research/Models/2026-09-07 - NAND HDD Fab Reconciliation/wafer-bridge.csv]]: reported gross additions and residual to the assumed net-wafer endpoint.
- [[Research/Models/2026-09-07 - NAND HDD Fab Reconciliation/model-results.json]]: unrounded project and scenario calculations, with [[Research/Models/2026-09-07 - NAND HDD Fab Reconciliation/supply-sensitivities.csv]], [[Research/Models/2026-09-07 - NAND HDD Fab Reconciliation/2030-balance.csv]] and [[Research/Models/2026-09-07 - NAND HDD Fab Reconciliation/conversion-requirements.csv]].
- [[Research/2026-09-07 - NAND HDD Conversion and Supply Demand - synthesis]]: production-cohort scenarios and evidence on manufacturing migration.
- [[Research/Models/2026-09-07 - NAND HDD Conversion Scenarios/conversion-model.py]]: reproducible cohort calculations, input validation and accounting tests.
- [[Research/Models/2026-09-07 - NAND HDD Conversion Scenarios/model-results.json]]: conversion inputs, thresholds and unrounded results.
- [[Research/Models/2026-09-07 - NAND HDD Conversion Scenarios/2030-balance.csv]]: demand scenarios crossed with production-cohort supply cases.
- [[Research/Models/2026-09-07 - NAND HDD Conversion Scenarios/supply-cohorts.csv]]: unconverted, converted and additional-throughput supply bridge.
- [[Research/Models/2026-09-07 - NAND HDD Conversion Scenarios/demand-paths.csv]]: annual baseline and media-demand paths.
- [[Research/2026-09-06 - NAND HDD and AI Media to 2030 - synthesis]]: media-demand assumptions, source limitations and model methodology.
- [[Research/Models/2026-09-06 - NAND HDD 2030/annual-balance.csv]]: annual supply, demand, media increments and balances for all scenarios.
- [[Research/Models/2026-09-06 - NAND HDD 2030/media-cohorts.csv]]: generated flows, retained stocks, working sets and annual purchases.
- [[Research/Models/2026-09-06 - NAND HDD 2030/model.py]]: standard-library Python model with exposed assumptions and accounting tests.
- [[Research/Models/2026-09-06 - NAND HDD 2030/model-results.json]]: complete machine-readable inputs and unrounded results.
- [[Research/2026-11-19 - 000660 DRAM SNDK 285A MU - TrendForce HBM Prices to Double in 2027 NAND May Decline From Q2 - news]], [[Research/2026-11-16 - SNDK 285A DRAM 000660 - BofA DRAM Holds Firm While NAND Spot Falls 20pct and Q1 2027 NAND ASP Seen Lower - news]] and [[Research/2026-11-08 - 000660 SNDK 285A - Solidigm and YMTC IPOs Stall as Enterprise SSD Booms While November NAND Spot Falls - news]]: NAND price-turn calls and the enterprise/client split.
- [[Research/2026-10-31 - SNDK 285A DRAM 000660 - SanDisk Q1 FY27 Results 11B Revenue 85pct Margin NBM Half FY27 Bits Shares Sink 13p5pct - earnings]] and [[Research/2026-11-02 - 285A SNDK DRAM 000660 - Kioxia Record Q2 Profit 80p4pct Operating Margin 2027 Allocated Half of 2028 Under LTA - earnings]]: supplier prints, contract coverage and capacity sequencing.
- [[Research/2026-11-06 - 000660 SNDK - US Holds Dalian Equipment Licences NY Fab Stall - news]], [[Research/2026-11-08 - 000660 SNDK 285A LRCX AMAT KLAC - YMTC Fourth Wuhan Factory Targets 60-70pct Homegrown Tools - news]] and [[Research/2026-11-26 - 000660 SNDK 285A - Samsung SK Hynix Adopt Chinas YMTC Xtacking Memory Technology Nikkei Reports - news]]: Dalian licence gating, YMTC Fab 4 and Xtacking cross-licence.
- [[Research/2026-07-12 - SNDK - Industry Context (Cost, HBF, Supply-Demand to 2030) Deep Dive]]: industry context, cost structure, HBF and long-term supply–demand research.
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]] — TrendForce Weekly Radar 006: HDD 50W vs 16W, 2028 HDD shortage expected after 2028 LTAs; first 4Q26 eSSD round capped ~30% QoQ; DRAM module silicon (PMIC/RCD/CKD/EPD) caps RDIMM; ASML +30% 2027/28 not enough; Lam 'sold out' [1×: TrendForce]

## Bottom line

AI-generated media can add tens of EB of annual NAND demand in a central adoption case and hundreds under mass adoption, but useful persistent libraries can combine small flash working sets with much larger cold HDD corpora; retention policy, byte intensity, media placement and substitution for conventional content determine the incremental hardware purchases, while a provider's promise to save a conversation does not establish an all-flash storage obligation.

The historically informed central case produces 2.24 ZB NAND and 3.49 ZB HDD in 2030, growth of approximately 86% and 70%, covering moderated demand with 8% and 2% headroom but leaving 11% and 18% shortfalls against strong baseline demand; its central-media overlay widens the gaps to 13% and 21%. [est.] The broader sensitivity envelope reaches 1.97–2.53 ZB NAND and 3.03–4.01 ZB HDD, so the upper NAND case can clear strong baseline demand while HDD remains short, and the earlier 5–10% conversion cases survive only as explicit slow-migration stresses. Supplier disclosures identify material fab and component investments without establishing complete net operating capacity, so the investable question is how quickly good-bit output and qualified enterprise availability grow relative to retained-byte demand; neither perpetual scarcity nor NAND/HDD bit-cost parity follows from AI adoption alone. As of early December 2026 the market has already moved to the first branch of that question for NAND (blended contract prices forecast to turn in Q1–Q2 2027 on Chinese supply and order cuts, enterprise tighter than client), while nearline HDD remains allocated through 2028.

## Log

### 2026-09-06
- Deepened NAND/HDD supply–demand and AI-media retention: central 2030 NAND increment +42 EB, mass adoption +319 EB; added cohort model and Mental Models tests — conviction unchanged; media upside does not remove supply-cycle risk. Snapshot: [[_Archive/Snapshots/AI Generated Media and Storage (pre-deepen 2026-09-06-220903)]].

### 2026-09-07
- Deepened supply decomposition: NAND +20% wafers and +84% good bits/wafer; nearline HDD +8% units and +94% TB/drive through 2030 — conviction unchanged; assumptions unchanged. Snapshot: [[_Archive/Snapshots/AI Generated Media and Storage (pre-deepen 2026-09-07-193302)]].

- Deepened conversion cohorts: NAND +35–50%, HDD +16–28% to 2030; unchanged baseline demand leaves 29–36% / 38–44% gaps; #19/[G-10] migration checks updated — conviction unchanged; conversion shares unverified. Snapshot: [[_Archive/Snapshots/AI Generated Media and Storage (pre-deepen 2026-09-07-200602)]].

- Deepened fab/retrofit ledger: +254k net NAND WPM remains unreconciled; HDD component growth need not add units; #19/[G-10] updated — conviction unchanged; migration and demand remain conditional. Snapshot: [[_Archive/Snapshots/AI Generated Media and Storage (pre-deepen 2026-09-07-211527)]].

- Deepened capacity-to-EB bridge: reported 80k WPM supports +121–151 EB/year; Resonac +50m disks supports +150–250 EB/year [est.]; #19/[G-10] clarified — conviction unchanged; net ramps remain unverified. Snapshot: [[_Archive/Snapshots/AI Generated Media and Storage (pre-deepen 2026-09-07-222022)]].

### 2026-09-08
- Historical conversion base-rate update: central 2030 NAND/HDD supply 2.24/3.49 ZB; moderation clears, strong-demand gaps 11%/18% — conviction unchanged; persistent scarcity requires stronger demand or slower qualified migration. Snapshot: [[_Archive/Snapshots/AI Generated Media and Storage (pre-historical-conversion 2026-09-08-170353).md]].

### 2026-10-21
- [[Research/2026-10-19 - 000660 SNDK 285A LRCX - TrendForce Weekly Radar 006 HDD Shortage 2028 - news]]: HDD shortage expected into 2028 even after 2028 LTAs → supply-forced NAND displacement extends.

### 2026-12-03
- Refreshed: Oct–Nov 2026 evidence added (TrendForce 19 Nov NAND contract prices flat to -5% Q1 2027, falling from Q2; Seagate 220 EB / WD 248 EB; YMTC Fab 4 and Dalian licence hold); model figures unchanged — weakened for NAND pricing duration (blended price turn dated to 1H27), unchanged for HDD (allocated through 2028).

### 2026-12-09
- Azure drive qualification and China draft IP rule: distinguished dense HDD integration from NAND roadmap risk — 2030 model unchanged; neither measures retained media or qualified bit shipments.
