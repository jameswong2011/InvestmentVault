---
snapshot_of: "[[Macro & Technology/AI Generated Media and Storage]]"
snapshot_date: 2026-09-07
snapshot_trigger: deepen
snapshot_batch: deepen-NAND-HDD-SUPPLY-2026-09-07-193302
publish: false
date: 2026-09-06
tags: [macro, research, NAND, HDD, AI, semiconductors, storage]
status: active
sector: NAND Memory & Storage
source: "User-provided starting analysis; expanded with company disclosures, industry research and an explicit analyst scenario model, as of 2026-09-06"
---
# AI Generated Media and Storage

## Summary

AI-generated media can extend the NAND upcycle, but the central case does not require every output to be retained forever or every retained byte to reside on flash: our model produces approximately 92 EB of annual media-related NAND purchases in 2030, of which 42 EB is incremental to an explicitly assumed 50 EB allowance already inside the baseline, against total NAND demand of approximately 2,520 EB; the stronger mass-adoption case adds 319 EB above that allowance and changes a modelled surplus into a shortage. [est.] The investment question is thus whether retained, net-new media grows faster than the combination of bit-density improvements, new wafer capacity and migration of cold content to HDD, rather than whether the number of generated files becomes very large.

| Question | Quantified answer | Status of the number |
|---|---|---|
| How much storage hardware can the industry produce annually? | NAND approximately 1.20 ZB in 2026 → 2.66 ZB in 2030; HDD approximately 2.05 → 4.09 ZB | 2026 anchors from company/industry estimates; subsequent supply is our model [est.] |
| Does NAND take most storage bytes from HDD? | Nominal new-bit share approximately 38% in 2025, 37% in 2026 and 39% in our 2030 supply case; HDD still supplies approximately 61% in 2030 | Cross-source historical comparison and model, not installed-base shares [est.] |
| What AI demand is already forecast? | Sandisk's 2030 AI/DC workload presentation contains 1.2 ZB: staging 480 EB, KV cache 420 EB and fast data lakes 300 EB; generated-media storage is not separately disclosed | Vendor/TechInsights framework [IR]; EB split derived [est.]. [Presentation, p.5](https://investor.sandisk.com/static-files/9ee604b4-b810-4fba-bbd3-c4c605f690f9) |
| How much additional AI media should we underwrite? | Central +42 EB/year of NAND by 2030, approximately +1.7% over baseline; mass adoption +319 EB, approximately +12.6% | Conditional scenarios, not measured demand or a probability-weighted forecast [est.] |
| Does indefinite retention require NAND? | Keeping all central-case media indefinitely gives 143 EB/year with a 20% persistent-flash share, versus 689 EB if every durable byte is on flash | Same generation path, different storage policies [est.] |
| What growth fills today's capacity? | Current active fabs are already approximately fully utilised; keeping today's wafer throughput but improving technology requires approximately 76% more annual NAND demand by 2030, while the expanded-capacity case requires approximately 111% | Relative to normalised 2026 demand, not the amount of free space on installed drives [est.] |

The model supports tight NAND conditions through 2027 and a progressively contestable balance thereafter, rather than either an inevitable 2028 glut or a demonstrated shortage through 2030; central media adoption reduces the modelled 2030 surplus from 5.4% to 3.7%, while mass adoption creates a 6.4% shortage, before price responses, inventory movements or HDD-to-flash substitution. [est.] These are balances at the stated purchasing assumptions, not forecasts that buyers will actually leave unmet orders outstanding or that producers will continue running excess capacity unchanged.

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

Company statements carry `[IR]`, original industry estimates carry a named source tag, and our assumptions and calculations carry `[est.]`; all forward model tables are estimates, with rounded presentation despite unrounded calculations in [[Research/Models/2026-09-06 - NAND HDD 2030/model-results.json]]. The executable model, annual balances and media cohorts are linked in §Related Research; it deliberately exposes the uncertain retention, media allocation and supply assumptions rather than hiding them inside a single storage-growth CAGR.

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

| Annual production-capacity mix, our model | 2026 | 2027 | 2028 | 2029 | 2030 |
|---|---:|---:|---:|---:|---:|
| NAND nominal bit share | 36.9% | 37.3% | 38.0% | 38.9% | 39.4% |
| HDD nominal bit share | 63.1% | 62.7% | 62.0% | 61.1% | 60.6% |
| NAND share after illustrative 1.08× raw/host adjustment | 35.1% | 35.5% | 36.2% | 37.0% | 37.6% |

Entire table `[est.]`; these are potential supply shares, not guaranteed sales or installed bytes. For an illustrative data-centre-only bridge, assigning half of 2026 NAND shipments to enterprise gives approximately 556 EB of SSD host capacity against 1,900 EB of nearline HDD, a 23% SSD share of new capacity; assigning 65% of baseline 2030 NAND demand to enterprise gives approximately 1,517 EB against 3,987 EB of nearline HDD, or 28%, with both allocation percentages explicitly ours rather than a reported industry time series. [est.]

That migration is not inevitable: the alternative HDD trajectory in §7 implies approximately 4.95 ZB in 2030, reducing NAND's share of nominal new bits to approximately 35% at our unchanged NAND supply, versus 39% in the base case; greater storage demand can therefore coexist with flat or falling flash share if HDD density improves quickly enough, and the recent enterprise-flash mix shift is not evidence that HDD is disappearing. [est.]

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

Annual NAND output is `memory-array wafer throughput × good bits per array wafer`; the latter is driven by usable cell density, logical bits per cell and yield, while wafer starts are constrained by tool time, available cleanroom space, process complexity and capital allocation. In bonded CMOS/array architectures, a separate CMOS wafer is not a second NAND array, and Kioxia/Sandisk joint-venture production must not be counted once for each partner.

Sandisk's market presentation describes approximately 1.83 million industry wafers/month at the 2022 peak and approximately 560,000 retired thereafter, leaving roughly 1.27 million operating wafers/month near full utilisation; it also distinguishes the earlier idle-capacity period from permanently retired capacity. [IR] [Market presentation, p.5](https://investor.sandisk.com/static-files/d358f35b-da68-4517-a2d6-ca220dc96f42) We use that footprint as a rough array-wafer-equivalent calibration, not a fab-by-fab audited count; matched to 1,200 EB annual output it implies approximately 79 TB of good NAND per wafer, an inferred industry average that should not be mistaken for a vendor's physical die specification. [est.]

| NAND supply driver [est.] | 2027 | 2028 | 2029 | 2030 |
|---|---:|---:|---:|---:|
| Effective array-wafer throughput growth | 2% | 4% | 6% | 7% |
| Good cell-density improvement, excluding logical mix | 16% | 15% | 15% | 13% |
| Additional TLC/QLC logical-mix uplift | 1.5% | 2.0% | 1.5% | 1.0% |
| Separate net yield multiplier | 1.00× | 1.00× | 1.00× | 1.00× |
| Combined annual good-bit growth | 20.1% | 22.0% | 23.7% | 22.1% |

The factors multiply rather than add; the density path is a blended industry assumption, not the largest announced product improvement applied to all wafers, while the neutral yield factor assumes that mature-node learning offsets the net drag from transitions. Yield is not known well enough to claim an independent improvement: a 3% adverse yield multiplier reduces that year's supply by 3% before any catch-up and can erase the small surplus in the central balance. [est.]

| Calendar year | Effective array wafers/month, thousands | Implied good TB/array wafer | Annual NAND output, EB |
|---|---:|---:|---:|
| 2026 | 1,270 | 78.7 | 1,200 |
| 2027 | 1,295 | 92.7 | 1,441 |
| 2028 | 1,347 | 108.7 | 1,758 |
| 2029 | 1,428 | 126.9 | 2,175 |
| 2030 | 1,528 | 144.9 | 2,656 |

Entire table `[est.]`. Wafer throughput rises approximately 20% over the period while good bits per wafer rise approximately 84%, producing approximately 121% more annual bits; most supply growth thus comes from technology and mix, not from doubling the number of fabs, although the capital required to sustain that density growth can still be large. [est.]

### Density announcements are inputs to a migration curve

| Supplier development | Disclosed milestone | Model treatment |
|---|---|---|
| Kioxia 332-layer TLC | July samples, approximately 59% density improvement versus the referenced previous generation [IR] | New-product improvement; only the proportion of production actually migrated receives it. [TLC announcement](https://www.kioxia.com/en-jp/about/news/2026/20260703-1.html) |
| Kioxia 332-layer QLC | August samples, approximately 60% density improvement and over 37 Gb/mm² [IR] | Compare QLC with QLC; do not add another full TLC-to-QLC uplift to a number that already includes it. [QLC announcement](https://apac.kioxia.com/en-apac/about/news/2026/20260804-2.html) |
| Samsung V10 bonded V-NAND | More than 400 word-line layers and approximately 58% density improvement [IR] | A technology milestone, not an industry-wide annual bit-growth forecast. [Samsung technology update](https://news.samsungsemiconductor.com/global/fms-2026-3d-nand-innovation-award-v10-bv-nand-pushing-the-boundaries-of-ai-storage-beyond-400-layers/) |

For illustration, migrating half of an otherwise unchanged wafer base to a node with 60% higher good-bit density produces a 30% portfolio-level uplift before tool-time and yield effects, not 60%; if the migration reduces wafers processed because more deposition or etch time is required, its net bit increase is lower again, which is why the model separates wafer throughput from density rather than treating layers as a direct supply-growth series. [est.]

### New capacity arrives in stages

| Project | Disclosed timing | Earliest relevant interpretation for good-bit supply |
|---|---|---|
| Kioxia Kitakami Fab2, K2 | Production commenced July 2026 [IR] | A current ramp feeding subsequent bit growth, not a fab still waiting until 2029. [Production announcement](https://www.kioxia.com/en-jp/about/news/2026/20260703-2.html) |
| Micron Singapore NAND expansion | Initial wafer output expected in the second half of 2028 [10-Q] | Initial output precedes a mature high-volume contribution; do not place the full project nameplate in 2027. [Micron filing](https://www.sec.gov/Archives/edgar/data/723125/000072312526000015/mu-20260528.htm) |
| SK hynix Cheongju M17 | First cleanroom planned for December 2028; NAND investment approximately ₩19.1 trillion [IR] | Cleanroom availability is not fully yielded bit output; later equipment deployment is demand-dependent. [SK hynix announcement](https://news.skhynix.com/en/fab-facility-investment-2026/) |
| Kioxia Kitakami Fab3 | Operations targeted for FY2029; detailed equipment investment depends on demand and support [IR] | Adds late-period optionality; the joint venture is counted once. [Fab3 announcement](https://www.kioxia.com/en-jp/about/news/2026/20260827-2.html) |
| YMTC third fab and subsequent projects | Reported ramp from late 2026, with additional plans lacking firm later start dates | Scenario supply, with domestic-tool execution and NAND/DRAM allocation uncertainty; detailed below |

The table supports a later-period supply response, but not an exact number of new wafers on a fixed date; our annual throughput increases are a phased aggregate envelope around these projects, not a claim that public announcements reveal every equipment order, process bottleneck or customer qualification. SK hynix's separate Yongin Y2 investment is for DRAM and is excluded from this NAND ramp, preventing a headline memory-capex total from becoming fictitious NAND capacity.

## 6. YMTC remains the largest additional supply uncertainty

Counterpoint estimates YMTC at 14% of NAND bit shipments in Q2 2026, while TrendForce expects Chinese suppliers to approach 19% of bits in 2027. [web: counterpointresearch.com; web: trendforce.com] [Counterpoint](https://counterpointresearch.com/en/insights/server-led-essds-hit-48-percent-of-nand-shipments) · [TrendForce outlook](https://www.trendforce.com/presscenter/news/20260721-13148.html) Their bit shares should not be replaced with revenue shares, because consumer-heavy output can deliver substantial physical capacity without the same revenue per bit as qualified enterprise SSDs.

Reuters reported two existing YMTC fabs with approximately 200,000 wafers/month combined, a third reaching approximately 50,000 during 2027, and plans for three new fabs in total, including that third fab, each with eventual 100,000-wafer/month design capacity. [1×: Reuters source reporting] [Original Reuters report, syndicated](https://www.investing.com/news/stock-market-news/exclusivechinese-chipmaker-ymtc-plans-new-factories-amid-heightened-ussino-trade-tensions-sources-say-4611690) The later projects have no firm disclosed start dates and may allocate some capacity to DRAM, so potential eventual nameplate of approximately 500,000 wafers/month is not committed NAND production by 2030; it is a high-supply sensitivity, with actual good bits depending on equipment capability and yields.

| Illustrative global bit-growth bridge, starting YMTC share 14% | Other suppliers | YMTC | Global growth |
|---|---:|---:|---:|
| Uniform industry growth | 15% | 15% | 15.0% |
| Faster YMTC ramp | 15% | 35% | 17.8% |
| Very fast YMTC ramp | 15% | 50% | 19.9% |

Entire table `[est.]`: `86% × other growth + 14% × YMTC growth`; the last row adds 4.9 percentage points, approximately 59 EB on a 1,200 EB base, relative to uniform growth. This is a comparison between alternative supply paths, not an extra 59 EB to add on top of the base model, which already contains Chinese production and some wafer growth.

YMTC does not need to win every Western hyperscaler qualification to affect the clearing price: supplying Chinese consumer and enterprise demand can displace incumbent imports, freeing those incumbent bits to compete elsewhere, although differences in controllers, endurance, firmware, customer qualification and procurement restrictions mean the substitution is neither immediate nor one-for-one. The geopolitical segmentation hypothesis therefore cuts both ways, protecting the highest-value qualified sockets while potentially increasing surplus pressure in the lower-value bits that incumbents would otherwise sell.

## 7. Can equipment and HDD suppliers deliver the required ramp?

### NAND equipment spending is rising, but dollars are not bits

SEMI's July 2026 forecast projects NAND manufacturing-equipment sales of $13.9 billion in 2026, approximately $18.2 billion in 2027 and $20.8 billion in 2028, following the disclosed growth rates of 30.7%, 31.1% and 14.5%. [web: semi.org; 2027 value derived] [SEMI mid-year forecast](https://www.semi.org/en/semi-press-release/global-semiconductor-equipment-sales-forecast-to-reach-a-record-229-billion-dollars-in-2028-semi-reports) This establishes that the response is being funded, while its emphasis on layer migration and denser architectures cautions against converting equipment-spending growth directly into wafer or bit growth.

More layers, additional process modules and bonding can consume equipment investment merely to sustain or improve output in an existing footprint; the sequence from purchase order to installation, process qualification, acceptable yield and qualified enterprise shipment creates a lag, and the investment thesis benefits from that lag only while demand outruns the resulting good bits, not indefinitely after the equipment is operational.

### HDD also grows bits faster than units

Coughlin estimates HDD shipments of 477.5 EB in Q1 and 504.3 EB in Q2 2026, or 981.8 EB in the first half. [1×: Coughlin] [August industry review](https://www.forbes.com/sites/tomcoughlin/2026/08/09/hdd-industry-revenue-could-top-30b-in-2026/) Our 2,050 EB full-year anchor requires approximately 1,068 EB in the second half, an average quarter roughly 6% above Q2; a 1.95–2.15 ZB range is a more honest starting uncertainty than treating that annualisation as a reported final year. [est.]

| HDD supply assumption | Base value [est.] | Reason for the structure |
|---|---:|---|
| 2026 nearline capacity | 1,900 EB | Dominant capacity-oriented demand; remaining 150 EB assigned to legacy applications |
| 2026 nearline units | 90 million | Calibration, not a disclosed shipment count; Coughlin estimates approximately 81 million nearline units in 2025 |
| Implied average nearline capacity | 21.1 TB | An industry-average calibration, not the highest-capacity product available |
| Annual nearline unit growth | 2% | Some incremental component and assembly capacity, without a large return to legacy drive volumes |
| Annual average TB/nearline drive growth | 18% | Density and product-mix migration carry most of the bit growth |
| Annual legacy bit change | −10% | Continued displacement in capacity-light legacy applications |

The 2025 unit benchmark is from [Coughlin's full-year review](https://www.forbes.com/sites/tomcoughlin/2026/02/02/c4q-2025-and-2025-hard-disk-drive-industry-update/?ss=enterprisetech); the other entries are our assumptions. Nearline output equals `units × average TB/drive`, with the unit and capacity factors multiplying to approximately 20.4% annual nearline bit growth, while declining legacy output reduces total HDD growth to approximately 18.8% CAGR through 2030. [est.]

| Calendar year | Nearline units, million | Average nearline TB | Total annual HDD output, EB |
|---|---:|---:|---:|
| 2026 | 90.0 | 21.1 | 2,050 |
| 2027 | 91.8 | 24.9 | 2,422 |
| 2028 | 93.6 | 29.4 | 2,874 |
| 2029 | 95.5 | 34.7 | 3,422 |
| 2030 | 97.4 | 40.9 | 4,086 |

Entire table `[est.]`. Seagate is shipping up-to-44 TB Mozaic 4 drives to two hyperscale customers, while WD targets a 40 TB UltraSMR volume ramp in the second half of 2026 and a 100 TB HAMR roadmap by 2029. [IR] [Seagate Mozaic 4](https://www.seagate.com/ca/en/stories/articles/seagate-delivers-industrys-highest-capacity-hard-drives-with-next-generation-mozaic-4/) · [WD roadmap](https://www.westerndigital.com/company/newsroom/press-releases/2026/2026-02-03-western-digital-accelerates-storage-innovation-for-ai-era) These maximum-capacity products establish a path for density growth, but using 100 TB as the average drive shipped in 2029 would ignore qualification, mix and older products still entering service.

Our HDD path is not the most optimistic published scenario: Coughlin projects average capacity increasing 2.7× and total units increasing 13% between 2025 and 2030, implying approximately 4.95 ZB of annual shipments when applied to the 2025 capacity base. [1×: Coughlin; implied EB est.] [Capacity and unit projection](https://www.forbes.com/sites/tomcoughlin/2026/05/30/how-has-ai-changed-hard-disk-drive-storage-demand/) That is a useful high-supply comparison, not a second independent forecast to average into certainty; under it, much of the HDD shortage in our slower base ramp disappears and the case for forced substitution into NAND weakens.

The remaining HDD constraints are component yields, head/media supply, technology qualifications and the ability to preserve adequate I/O per TB as capacity rises; WD's proposed bandwidth and actuator improvements challenge the assumption that increasing HDD density must automatically force warm workloads onto SSD, although announced laboratory or validation-stage performance is not yet the performance of the installed fleet.

## 8. Revised supply–demand balance

### Baseline calibration and annual balances

We normalise 2026 NAND output to 1,200 EB and map TrendForce's estimated 4–5% shortfall to a midpoint sufficiency ratio of `supply / demand - 1 = -4.5%`, yielding approximately 1,257 EB of desired demand; this combines different organisations' rounded estimates into an explicit starting calibration, not an observed claim that 1,257 EB actually shipped despite only 1,200 EB being available. [est.] [TrendForce July outlook](https://www.trendforce.com/presscenter/news/20260721-13148.html) Inventory drawdowns, allocation and purchasing deferrals bridge actual shipments and desired demand, but comparable inventory data are unavailable and no undisclosed inventory release is inserted into the model.

Baseline desired NAND demand then grows 19% annually, while HDD desired demand grows 20% from a 2,050 EB starting point, with a zero initial HDD gap assumed rather than inferred from 'sold out' commentary. [est.] Both demand paths already contain the embedded media allowance in §4; the supply paths are independently constructed from wafer/density/mix and HDD unit/capacity assumptions, which is what allows the balance to change rather than forcing supply to equal demand by construction.

Consumer demand is a live offset rather than a fixed residual: TrendForce's July outlook expects 2026 smartphone unit shipments to fall approximately 15–20% and notebook shipments approximately 10%, reflecting the pressure from memory prices. [web: trendforce.com] [Demand-side discussion](https://www.trendforce.com/presscenter/news/20260721-13148.html) Enterprise's rising share of NAND therefore reflects both stronger server demand and a weaker consumer denominator, while bit content per device, product mix and price elasticity determine whether consumer bits fall as quickly as device units.

| Calendar year | NAND supply, EB | Baseline NAND demand, EB | Baseline NAND balance | Central-media NAND demand, EB | Central balance | Mass-adoption balance |
|---|---:|---:|---:|---:|---:|---:|
| 2026 | 1,200 | 1,257 | −4.5% | 1,257 | −4.5% | −4.6% |
| 2027 | 1,441 | 1,495 | −3.6% | 1,498 | −3.8% | −4.1% |
| 2028 | 1,758 | 1,779 | −1.2% | 1,788 | −1.7% | −3.0% |
| 2029 | 2,175 | 2,118 | +2.7% | 2,139 | +1.7% | −2.4% |
| 2030 | 2,656 | 2,520 | +5.4% | 2,562 | +3.7% | −6.4% |

Entire table `[est.]`; balance = `supply / desired demand - 1`, so negative means shortage and positive means surplus. TrendForce expects a return to positive sufficiency in the second half of 2027, earlier than our base annual crossing; our later crossing is a consequence of the stated ramp, not a claim that the analyst consensus also predicts our timing, and faster supply or consumer demand destruction can produce that earlier relief.

| Calendar year | HDD supply, EB | Baseline HDD demand, EB | Central-media HDD demand, EB | Central HDD balance | NAND + HDD nominal annual output, EB |
|---|---:|---:|---:|---:|---:|
| 2026 | 2,050 | 2,050 | 2,052 | −0.1% | 3,250 |
| 2027 | 2,422 | 2,460 | 2,468 | −1.9% | 3,863 |
| 2028 | 2,874 | 2,952 | 2,981 | −3.6% | 4,632 |
| 2029 | 3,422 | 3,542 | 3,616 | −5.4% | 5,597 |
| 2030 | 4,086 | 4,251 | 4,397 | −7.1% | 6,742 |

Entire table `[est.]`. The HDD demand uplift is net of the coherent embedded HDD allowance, so the table does not add an entirely new AI archive above an already AI-driven baseline; it also shows why a NAND-only model can miss an important second-order effect, because the bulk of extra durable media may pressure HDD first and alter the economically chosen flash allocation later.

### HDD shortages can feed NAND, but the feedback is bounded

The central case leaves approximately 311 EB of desired HDD purchases above our 2030 HDD supply and approximately 95 EB of spare NAND output; moving roughly 28% of that HDD gap to flash would absorb the NAND surplus after the 1.08× raw/host adjustment. [est.] This is a substitution threshold, not a forecast that customers will accept the flash price premium: retention cuts, better occupancy, tape, deferred deployments and the faster HDD supply path can all clear the HDD gap without buying the same bytes of NAND.

In the mass-adoption case, desired HDD purchases reach approximately 5.04 ZB against 4.09 ZB of supply while NAND is already short; those fixed-price demand assumptions cannot all be realised simultaneously, so the scenario implies a need for more capacity, higher prices, changed retention or lower usage, rather than an unlimited quantity of profitable orders that both industries can fulfil. [est.]

Without HDD substitution or a non-media forecast change, eliminating the base 2030 NAND surplus requires approximately 187 EB of total annual media NAND purchases, the existing 50 EB allowance plus approximately 137 EB of spare supply; scaling the central cohort path without changing its retention architecture requires approximately 503 EB/year of gross media, roughly twice the central case. [est.] That threshold is equivalent to approximately 1.8 billion daily-equivalent video users at eight minutes/day and 12 Mbps, with the associated image/audio activity scaled proportionately, giving us an adoption hurdle that can be tested instead of assuming that any rapid media growth eliminates oversupply. [est.]

### Supply and non-media demand uncertainty remain larger than the central media increment

| 2030 NAND balance, before changing the embedded media assumption | Slow supply: 16% CAGR, 2,173 EB | Base supply: 2,656 EB | Fast supply: 26% CAGR, 3,025 EB |
|---|---:|---:|---:|
| Demand grows 14% annually: 2,122 EB | +2.4% | +25.2% | +42.5% |
| Demand grows 19% annually: 2,520 EB | −13.8% | +5.4% | +20.0% |
| Demand grows 24% annually: 2,971 EB | −26.9% | −10.6% | +1.8% |

Entire table `[est.]`; slow and fast supply are bounding aggregate paths rather than separate fab-by-fab forecasts. The central media increment cannot overwhelm a large revision in technology migration, Chinese supply or non-media demand, while the mass-adoption increment is large enough to change the cycle under the base supply assumptions; this makes the former useful incremental support for the existing NAND exposure and the latter an option requiring evidence, rather than a sufficient basis by itself for a conviction upgrade.

### What percentage growth is needed to fill today's capacity?

There are three different denominators in this question, and only two can be estimated from the available information: current manufacturing capacity, its future output after technology upgrades, and unused space on already installed storage equipment. The first is approximately full today, the second expands even without new fabs, and the third has no public global occupancy census.

| Interpretation | Capacity to absorb | Required growth |
|---|---|---|
| Today's active NAND fabs, unchanged process and wafer footprint | Approximately 1,200 EB/year | No additional growth is needed to fill the active footprint; normalised desired demand already exceeds it [IR anchor; est. calibration] |
| Today's wafer throughput, but our density/mix improvements through 2030 | Approximately 2,208 EB/year | +84% output versus 2026 production; +76% desired demand versus 2026 demand, or approximately 15.1% CAGR [est.] |
| Our expanded NAND footprint plus technology improvements | Approximately 2,656 EB/year | +121% output; +111% desired demand versus 2026 demand, or approximately 20.6% CAGR [est.] |
| Our HDD capacity path | Approximately 4,086 EB/year | +99% annual output, or approximately 18.8% CAGR [est.] |
| NAND and HDD combined, nominal capacity | Approximately 6,742 EB/year versus 3,250 today | +107% annual output, or approximately 20.0% CAGR [est.] |

The central +42 EB increment covers approximately 3% of the 1,456 EB increase in annual NAND supply between 2026 and 2030, while the mass-adoption +319 EB increment covers approximately 22%; the rest must be absorbed by demand already in the baseline or by further demand revisions, so even the large media scenario does not independently account for all additional industry output. [est.]

At unchanged physical occupancy, a fixed installed pool fills when stored logical bytes grow by `1/current occupancy - 1`; it does not require the same CAGR as annual factory output, because installed capacity accumulates and older equipment retires.

| Current installed-capacity occupancy, assumed | Extra stored bytes needed to fill that fixed pool |
|---|---:|
| 60% | +66.7% |
| 70% | +42.9% |
| 80% | +25.0% |
| 90% | +11.1% |

Entire table `[est.]`; none of these occupancy figures is asserted to be the measured global value. For a growing installed fleet, the accounting is `capacity[t] = capacity[t-1] × (1-retirement) + new shipments[t]`, so stored-byte growth required to preserve occupancy equals `new shipments / opening capacity - retirement`; an illustrative 12 ZB NAND/HDD host-capacity pool, 3.16 ZB annual host-capacity additions and 8% retirement would require approximately 18.3% stored-byte growth, not 26.3%, because some shipments replace retired equipment. [est.]

The model supplies approximately 8.03 ZB of NAND and 12.80 ZB of HDD over 2027–30, but summing those deliveries and calling them net installed growth would ignore retirement, device spare area and any inventory build. [est.] Likewise, comparing a forecast of global annual data creation with a forecast of installed storage stock does not reveal the fraction of data retained; a valid fill-rate calculation requires consistent flow/stock definitions, protection policies and retention windows.

As an outside check on that distinction, the IDC figures reproduced in Huawei's 2025 global digitalisation report project installed storage from 10.2 ZB in 2024 to 19.3 ZB in 2029, approximately 13.6% CAGR, while generated and replicated data rises from 173.4 to 527.5 ZB annually. [web: huawei.com, citing IDC] [Report, Figure 23](https://www-file.huawei.com/admin/asset/v1/pro/view/15f502d6621c4a3bade5c5d8dc188b24.pdf) That installed-stock forecast is an older, broader-scope projection rather than a current NAND/HDD occupancy measurement; its displayed gap between annual generated bytes and installed capacity should not be interpreted as a measured percentage of valuable data that cannot be saved.

### What would change the conclusion?

| Observation to obtain | Bullish interpretation | Disconfirming interpretation |
|---|---|---|
| Byte-weighted retained media per active user, by age | Retained corpus and reusable derivatives grow even as generation becomes cheaper | Output counts rise while retained GB/user stagnate or deletion accelerates |
| Payload placement for large AI libraries | Durable flash share moves towards 40%, rather than merely expanding metadata indexes | Flash share approaches 10% as cold libraries migrate, roughly halving our central NAND requirement [est.] |
| Post-2026 good bits per array wafer and actual wafer throughput | Technology migration or tool/yield constraints hold supply below the base path | Sustained mid-20s bit growth without equivalent demand, including indirect Chinese displacement |
| Qualified eSSD availability versus aggregate NAND availability | Controllers, firmware and qualifications preserve scarcity in the specific products the portfolio sells | Aggregate bit relief converts rapidly into qualified enterprise supply and renegotiated orders |
| HDD average TB shipped and head/media capacity | HDD ramp misses and customers fund flash substitution | HDD output follows the approximately 4.95 ZB alternative, removing the forced-substitution argument [est.] |
| KV bytes per useful inference task | Persistent-context usage expands faster than compression reduces bytes | Efficiency removes approximately 84 EB from the illustrated KV pool under the 20% sensitivity, offsetting central media upside [est.] |
| Price and contract behaviour through the next inventory correction | Committed purchases and disciplined capex maintain returns as supply improves | Customers defer purchases or renegotiate, revealing that contracts smoothed the cycle without removing it |

The strongest case against our central conclusion is that our assumed 50 EB embedded allowance is too high and our 20% durable-flash allocation too low: if the same generation path requires 40% flash, media purchases rise to approximately 178 EB, so even a 20 EB embedded allowance leaves approximately 158 EB incremental and removes the base NAND surplus. [est.] The strongest case against the larger bullish narrative is the opposite combination, colder libraries, efficient representations and faster good-bit growth, under which even explosive generation counts do not sustain scarce NAND; neither the supplier presentations nor the public product counters yet settle that contest.

## Portfolio implications

| Live holding or related exposure | Consequence of the expanded model | What we should not infer |
|---|---|---|
| [[Theses/SNDK - SanDisk]] and [[Theses/285A - Kioxia]]; both Low-weight positions in [[Live Portfolio]] | Retained media adds another demand source and HDD constraints create a conditional flash-substitution route; monitor good-bit supply and product-qualified demand together | Large generated-byte totals do not independently prove a shortage through 2030 or permanent peak margins |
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

Agreement between the AI-readiness and supply-lag lenses is a reason to test the colder-library/faster-HDD case more aggressively, not to convert supplier forecasts into conclusions; the specific new challenge to the earlier note is that both AI-driven HDD demand and existing AI-media assumptions were understated when the analysis treated media proliferation as predominantly additional NAND demand.

## Related Research

- [[Research/2026-09-06 - NAND HDD and AI Media to 2030 - synthesis]]: immutable assumptions, source limitations, model audit and research deltas.
- [[Research/Models/2026-09-06 - NAND HDD 2030/annual-balance.csv]]: annual supply, demand, media increments and balances for all scenarios.
- [[Research/Models/2026-09-06 - NAND HDD 2030/media-cohorts.csv]]: generated flows, retained stocks, working sets and annual purchases.
- [[Research/Models/2026-09-06 - NAND HDD 2030/model.py]]: standard-library Python model with exposed assumptions and accounting tests.
- [[Research/Models/2026-09-06 - NAND HDD 2030/model-results.json]]: complete machine-readable inputs and unrounded results.
- [[Research/2026-07-12 - SNDK - Industry Context (Cost, HBF, Supply-Demand to 2030) Deep Dive]]: earlier research record; the present model replaces its supply calibration for this macro analysis without rewriting that historical source.

## Bottom line

The industry needs roughly a doubling of annual storage-bit demand by 2030 to absorb our combined NAND/HDD output path, but AI media is only one contributor to that growth and already appears inside published AI-storage frameworks; under our central retention architecture it supplies tens of EB of additional annual NAND demand above baseline, while most of the durable payload increment goes to HDD, leaving a much larger NAND upside contingent on mass adoption, higher persistent-flash allocation or an HDD supply shortfall. [est.]

We should retain AI-generated media as a credible extension of the NAND demand case, replace the blanket indefinite-retention claim with observable user-library policies, and treat continued NAND/HDD bit-price separation as a reason to model storage tiers rather than as a reason to dismiss the demand; the evidence supports a larger storage market, while the duration of supplier scarcity still depends on how quickly that market grows relative to good bits, not on the number of prompts being answered.

## Log

### 2026-09-06
- Deepened NAND/HDD supply–demand and AI-media retention: central 2030 NAND increment +42 EB, mass adoption +319 EB; added cohort model and Mental Models tests — conviction unchanged; media upside does not remove supply-cycle risk. Snapshot: [[_Archive/Snapshots/AI Generated Media and Storage (pre-deepen 2026-09-06-220903)]].
