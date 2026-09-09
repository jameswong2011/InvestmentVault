---
publish: false
snapshot_of: "[[Macro & Technology/AI Generated Media and Storage]]"
snapshot_date: 2026-09-06
snapshot_trigger: deepen
snapshot_batch: deepen-NAND-HDD-2026-09-06-220903
---

**An explosion of AI-generated video, images and user content could absorb a meaningful part of the NAND industry’s supply growth. My earlier answer underweighted this demand source—and was too quick to associate retained multimedia primarily with cheaper archival storage.**

There are two important corrections.

First, **storing generated media can be inexpensive relative to creating it**, so retaining substantial libraries of outputs is economically plausible. Second, media creates NAND demand beyond the original file: production working sets, edited versions, searchable libraries, distribution copies and delivery caches.

That makes the demand thesis broader than inference caches and enterprise retrieval.

**My revised judgment is: tight supply in 2026; tight-to-balanced conditions in 2027 rather than confidently expecting relief; and a conditional, not inevitable, oversupply risk in 2028–29.** Under your scenario of genuinely mass-market AI media generation with substantial retention, persistent undersupply becomes considerably more plausible.

However, the relevant quantity remains:

> **Additional physical flash capacity required—not simply the volume of content generated.**

The distinction is essential when comparing AI media with NAND bit production.

---

## 1. Why would we retain so much AI-generated content?

The premise that “most generated content is disposable, so it will not need much storage” is too restrictive.

I would separate several motives for retention:

|Retention motive|Why AI could increase the stored corpus|
|---|---|
|**Personal libraries**|Users preserve generated photographs, videos, music, avatars and creative projects, even when those assets are rarely revisited.|
|**Commercial creative assets**|Businesses retain advertisements, product imagery, localized campaigns, training videos and customer-specific material for reuse and editing.|
|**Candidate generations and versions**|Creators may keep alternatives, source references and intermediate edits—not merely the final published file.|
|**Personalized content**|A different advertisement, lesson or entertainment clip for each audience or user creates more unique files than distributing one common asset.|
|**Search and future reuse**|Content that can be searched, remixed or repurposed has option value even before its next use is known.|
|**Reproducibility and records**|Saving an exact output preserves what was actually published or shown; regenerating something similar is not necessarily an adequate substitute.|

These are reasons to retain content, not proof that every platform will retain every generation.

There is already meaningful production activity. Google reported in February 2026 that Flow users had created **more than 1.5 billion images and videos combined** since launch. Separately, YouTube reports more than **20 million daily video uploads** across its platform. Neither figure measures AI-generated video storage directly, but they demonstrate both the emerging creation activity and the existing distribution infrastructure into which it can flow.

### The economics favour keeping useful outputs

Consider an illustrative encoded video bitrate of **10 megabits per second**:

1 minute of video=75 MB1\text{ minute of video}=75\text{ MB}

Cloudflare currently lists R2 Standard storage at **US$0.015 per GB per month**. At that rate, keeping one 75 MB file for a year costs:

0.075×$0.015×12=$0.01350.075\times \$0.015\times12=\$0.0135

That is **1.35 US cents per video minute per year**, excluding operations and other services. This is a logical-object storage price, not a NAND manufacturing cost or evidence about R2’s underlying storage medium.

For comparison, Google currently lists Veo 3.1 Lite generation at **US$0.05 per second for 720p**, equivalent to **US$3 per generated minute**. The assumed 10 Mbps file size is illustrative, not a claim about Veo’s actual encoding.

**A platform can therefore have a much stronger economic reason to retain an existing useful video than to regenerate it repeatedly.**

The correct economic test is still future usefulness versus carrying cost. Spending money to generate something does not, by itself, justify retaining it forever. Nevertheless, the relatively low storage cost means the threshold for retention can be quite low.

### The stronger constraint may initially be generation, not storage

At that same published generation rate, **one billion users generating ten minutes daily would imply US$30 billion of generation charges per day**.

That is not a forecast of actual expenditure, and API prices are not the same as internal marginal compute costs. It demonstrates that mass-market scenarios require major improvements in generation economics, monetization, or both.

Thus, the bullish sequence is:

**Cheaper generation → much more media creation → substantial retained libraries → more storage infrastructure.**

The first step cannot simply be assumed to have already occurred at unlimited scale.

---

## 2. How large could AI media become in NAND terms?

Video changes the order of magnitude relative to text.

The following are **illustrative activity scenarios, not adoption forecasts**. They use decimal units: 1 exabyte, or EB, equals one million terabytes.

|Activity|Assumed file characteristics|New encoded content per year|
|---|---|---|
|100 million users generate one video minute daily|10 Mbps|**2.7 EB**|
|100 million users generate ten video minutes daily|10 Mbps|**27.4 EB**|
|One billion users generate ten video minutes daily|10 Mbps|**273.8 EB**|
|One billion users generate ten video minutes daily|25 Mbps|**684.4 EB**|
|One billion users generate ten images daily|5 MB per image|**18.3 EB**|
|One billion users generate ten audio minutes daily|128 kbps|**3.5 EB**|

These are original encoded outputs before derivatives, redundancy or deletion.

The video scenarios show why **“saved LLM output is small” cannot be generalized to saved AI output**.

### Translating generated bytes into persistent NAND

A useful approximation is:

Persistent flash additions≈generated encoded bytes×retained fraction×derived-file multiplier×protection/headroom factor×fraction residing on flash\begin{aligned} \text{Persistent flash additions}\approx& \text{generated encoded bytes}\\ &\times\text{retained fraction}\\ &\times\text{derived-file multiplier}\\ &\times\text{protection/headroom factor}\\ &\times\text{fraction residing on flash} \end{aligned}

Take the **273.8 EB annual video scenario** and assume:

- A **2× derived-file multiplier** for additional encodings, edits and associated assets.
- A **1.5× physical protection/headroom factor**.
- **20% of the resulting storage footprint resides on flash**.

The consequences are:

|Retention and tiering policy|Implied persistent flash capacity added|
|---|---|
|Retain 20% of generated video; 20% flash share|**32.9 EB annually**|
|Retain all generated video; 20% flash share|**164.3 EB annually**|
|Retain all generated video; entirely flash-based|**821.3 EB annually**|

The last row is an aggressive boundary case, not my default storage architecture.

These estimates assume older retained content is not simultaneously expiring or migrating off flash, and that existing spare capacity does not absorb the additions. Otherwise, net new hardware demand is lower.

### These quantities can move the global market

SanDisk’s 2026 Investor Day materials estimate **approximately 1.2 zettabytes—1,200 EB—of global flash shipments in 2026**. This is a company market estimate, not an audited industry total.

Against that benchmark:

**33 EB is approximately 2.7% of the entire annual market.**

**164 EB is approximately 13.7%.**

That is large enough to matter in a market where relatively modest differences between demand and supply growth determine shortages or excess inventory.

But there is an important accounting restriction: **these amounts are not automatically incremental to existing AI demand forecasts.** Some generated-media demand is already embedded in enterprise SSD projections. The relevant surprise is what exceeds those assumptions, after allowing for AI content that replaces conventional media rather than adding to it.

### Temporary storage must not be mistaken for accumulating storage

Suppose the same 273.8 EB annual video flow passes through an all-flash working tier for seven days, with the same 2× derivatives and 1.5× protection assumptions:

273.8/365×7×2×1.5≈15.8 EB273.8/365\times7\times2\times1.5 \approx15.8\text{ EB}

That requires about **15.8 EB of installed working capacity**.

It does **not** require another 15.8 EB of new NAND every week. Existing drives are overwritten. New shipments depend on growth in the working set, replacement and endurance requirements.

Likewise, a library with a fixed one-year retention policy eventually reaches steady-state capacity if creation rates stop growing. An indefinitely retained library continues accumulating.

**Retention duration and deletion policy are therefore as important as generation volume.**

---

## 3. How much of the media actually lands on NAND?

The answer is not “all of it,” but it is also not “almost none because video goes on hard drives.”

### The media storage chain contains several distinct NAND opportunities

|Stage|What must be stored|NAND demand mechanism|
|---|---|---|
|**Generation and editing**|Source assets, candidate outputs, active project files and selected intermediate results|High-throughput working storage; capacity grows with concurrent production and project size.|
|**Persistent asset libraries**|Chosen outputs, reusable masters and versions|Accumulating capacity when content remains on flash rather than being deleted or tiered away.|
|**Encoding and distribution preparation**|Different resolutions, formats, languages, thumbnails and related assets|Additional stored representations and processing working sets.|
|**Content delivery**|Regional and edge copies of actively served media|Flash caches and delivery appliances sized for the active catalogue and traffic.|
|**Search and recommendation**|Embeddings, indexes and metadata associated with the media corpus|Additional searchable storage, potentially growing even when originals reside elsewhere.|
|**Archive and protection**|Older originals, backups and disaster-recovery copies|Mixed opportunity: flash competes with HDD and other lower-cost tiers.|

This is a causal framework, not an assertion that every provider implements every stage as a separate physical copy.

### Actual delivery infrastructure demonstrates the flash opportunity

Netflix’s current Open Connect specifications explicitly describe NAND-based storage appliances, including configurations with **up to 120 TB of SSD capacity**. Their design balances storage density, throughput and power. Therefore, it would be incorrect to assume that large-scale video delivery is inherently an HDD-only workload.

Solidigm likewise markets QLC SSDs for replacing HDD or mixed HDD/TLC configurations in content-delivery systems. Its economic claims are workload-specific, but they identify a real use case for high-density flash in media distribution.

**Read-mostly media libraries and delivery systems are a different opportunity from heavily rewritten inference caches.** The former can favour capacity-oriented QLC; the latter may place greater weight on endurance and latency.

### Personalization can increase storage intensity per viewing hour

Consider two hypothetical systems.

In the first, ten million people watch the same video. One original and a bounded set of distribution copies serve a vast audience.

In the second, ten million people receive different generated videos. There are far more unique assets, and much less opportunity to reuse a single cached file.

For equal viewing time, the second system can create substantially more unique stored content.

However, it can also create content that is watched once and immediately discarded. **Personalization increases potential storage demand; retention determines whether that potential becomes a growing installed base.**

### Fixed human attention does not eliminate the storage thesis

A limit on viewing time constrains consumption, but not necessarily generation or retention. A creator can generate twenty candidates, publish one and keep the project library.

On the other hand, limited attention constrains monetization. Platforms may respond by deleting unpopular assets, retaining only selected versions or generating personalized streams just in time without preserving them.

That produces two very different AI futures:

**Persistent creative libraries:** favourable for accumulating storage demand.

**Ephemeral, just-in-time generated experiences:** potentially enormous compute and data throughput, but a much smaller persistent-storage footprint.

### HDD remains a competitor, but not an unlimited absorber

For capacity-heavy, infrequently accessed content, HDD can prevent NAND from capturing the entire media expansion. But HDD supply availability also matters: S&P’s August 2026 assessment describes Seagate capacity as largely allocated under long-term agreements. That makes “all excess data simply goes to cheap available disks” an unsafe assumption.

My expectation is that the NAND share will depend on **delivered cost, latency, access patterns, power, rack space and availability**, not just the price per nominal terabyte.

---

## 4. Media must be added to—not substituted for—the other AI storage drivers

The broader demand map remains important. Below is how I would model the mechanisms and their limits.

|Demand source|Why AI increases demand|What prevents unlimited NAND growth|
|---|---|---|
|**Conventional cloud applications and databases**|Agents perform searches, transactions, tool calls and software execution.|More activity can initially mean more I/O without proportionately more retained data.|
|**Training data and preprocessing**|More modalities, experiments, dataset versions and synthetic examples increase active datasets.|Re-reading a dataset over many epochs does not create another stored copy each time.|
|**Checkpoints and model artifacts**|Expensive training runs make recovery points valuable; more models and versions require storage.|Rolling retention, shared base models and deletion of obsolete versions limit accumulation.|
|**Inference context and KV caches**|Reusing previous computation can justify a flash tier below faster memory.|Compression, cache admission policies and short retention reduce bytes per workload.|
|**Enterprise retrieval and indexes**|AI makes previously underused business information searchable and operationally valuable.|Not every original document needs to reside on flash; index compression and tiering matter.|
|**Agent memory and records**|Persistent workflows need continuity, selected facts and records of actions.|Summaries and extracted information can replace complete verbatim histories.|
|**Generated media and UGC**|More creation, variants, personalization and persistent libraries.|Generation economics, retention, codecs, displacement of existing content and HDD competition.|

Micron explicitly describes demand extending beyond GPU racks into CPU control/execution infrastructure and storage. NVIDIA’s context-memory architecture adds a shared flash-based tier for reusable inference state. These support the broader architectural demand case, independently of media retention.

### Media makes the demand thesis less dependent on KV-cache assumptions

Google reports at least a **sixfold reduction in KV-memory requirements** in its cited TurboQuant tests. That is a significant counterforce to simple projections based on today’s bytes per context. It is not a sixfold reduction in the size of encoded videos or image libraries.

Media has its own efficiency improvements. Meta has described approximately **30% greater compression efficiency for AV1 relative to VP9/HEVC** in its video engineering work. Better codecs reduce storage and delivery requirements, but they operate on a different part of the system from KV-cache compression.

Thus, generated media **diversifies the sources of NAND demand**. The market no longer needs every optimistic inference-cache forecast to be correct for AI to create substantial storage demand.

---

## 5. Supply can respond—but the response is neither immediate nor trivial

The key supply relationship is:

Saleable bits≈array-wafer throughput×bits per wafer×effective yield\text{Saleable bits} \approx \text{array-wafer throughput} \times \text{bits per wafer} \times \text{effective yield}

New fabs are only one component. Technology migrations can generate substantial bit growth before greenfield capacity arrives.

### Technology improvements are large

Kioxia and SanDisk’s announced 332-layer tenth-generation QLC technology offers **up to 60% higher bit density than their eighth generation**. Samsung’s announced V10 technology exceeds **400 layers** and offers approximately **58% higher density than V9**. These are significant potential productivity improvements, not minor annual tweaks.

But a 60% node-level improvement is not 60% company-wide bit growth.

For example, migrating half the production base to a node with 60% greater density creates a theoretical **30% blended density gain**, before accounting for yield, throughput, installation downtime and the product mix.

Likewise, bonded architectures require care when interpreting wafer statistics. Separately processed array and CMOS wafers should not be treated as two independent sets of NAND capacity. Kioxia’s CBA approach explicitly separates and bonds those structures.

### There is less dormant capacity than a simple historical comparison suggests

SanDisk estimates that industry wafer capacity was structurally reduced by approximately **30% from its 2022 peak**, with the remaining base now approximately fully utilized. It distinguishes retired capacity from the temporarily idle capacity seen during the downturn.

That matters because **retired capacity cannot necessarily be restored merely by raising utilization**.

Nevertheless, technology migration remains powerful: Micron expects approximately **20% global NAND bit-shipment growth in calendar 2026**, and plans to begin volume production of its next NAND generation in the second half of 2027.

### New capacity arrives in stages

|Project|Latest announced milestone|Main implication|
|---|---|---|
|**Kioxia/SanDisk Kitakami Fab2**|Tenth-generation production began in July 2026.|Relevant to near-term bit growth through production ramp and migration.|
|**Micron’s new Singapore NAND fab**|First wafer output scheduled for the second half of 2028.|Not a solution to immediate shortages; substantial impact follows the ramp.|
|**SK hynix M17**|Construction planned from February 2027; first cleanroom targeted for December 2028.|Cleanroom completion is not the same as full saleable output.|
|**Kioxia Kitakami Fab3**|Operations targeted for fiscal 2029, with equipment timing conditional on demand.|A later supply option rather than fully committed near-term production.|

The shared Kioxia/SanDisk fabs must not be counted twice. Nor should total memory capex be treated as NAND capacity: DRAM, HBM, packaging, buildings and replacement equipment are different investments.

**AI media has a window in which demand can scale faster than greenfield supply—but it still has to outrun substantial bit growth from existing fabs.**

---

## 6. YMTC remains the most important additional supply risk

Counterpoint estimates that YMTC accounted for **14% of global NAND bit shipments in Q2 2026**, although its mix remained more consumer-oriented than those of the leading enterprise suppliers. It is already too large to dismiss.

Reuters reports approximately **200,000 wafers per month of combined capacity at its two existing fabs**, a third fab targeting **50,000 wafers per month in 2027**, and two further planned fabs. More than half the equipment in the third fab is reportedly domestically sourced. These are capacity plans and sourcing indicators—not verified future good-bit output.

### It does not need to win every Western hyperscaler to affect the market

My inference is that YMTC can influence global pricing through substitution:

**More domestic Chinese supply → fewer imports needed there → incumbent output becomes available for other customers or product categories.**

Enterprise qualifications and product redesigns delay that adjustment, but do not eliminate it.

Using a 14% starting share as an approximate weighting, consider an illustrative scenario:

86%×15%+14%×50%=19.9%86\%\times15\%+14\%\times50\%=19.9\%

If the rest of the industry grows bits by 15% and YMTC grows 50%, global growth approaches **20%**.

The 50% assumption is a sensitivity, not YMTC guidance. It shows that faster Chinese growth can contribute approximately **five percentage points** beyond a uniform 15% growth case.

### AI media could absorb a similarly sized increment

An unexpected additional **36–72 EB** of media-related flash demand would equal approximately **3–6%** of SanDisk’s estimated 2026 global market.

That is comparable in scale to the supply acceleration in the illustrative YMTC example.

This is why I would no longer treat “YMTC expands” as sufficient grounds for a glut forecast. The meaningful comparison is:

> **Incremental Chinese good-bit output versus incremental retained flash demand—including generated media.**

A glut requires supply to exceed that demand after price responses and production adjustments, not merely for additional fabs to exist.

---

## 7. Can equipment suppliers deliver the required ramp?

**Equipment availability can prolong near-term shortages, but the supply chain is actively expanding. It is not a permanent ceiling.**

SEMI forecasts NAND equipment spending of:

|Year|NAND equipment spending|
|---|---|
|2026|**US$13.9 billion**, up 30.7%|
|2027|Approximately **US$18.2 billion**, calculated from forecast growth of 31.1%|
|2028|**US$20.8 billion**, up 14.5%|

This is a substantial investment response.

### The response is already visible

Lam reported that NAND-related revenue doubled sequentially in its June 2026 quarter. That is equipment revenue—not NAND bit output—but it demonstrates an ongoing ramp.

Tokyo Electron plans to complete its Miyagi production centre in summer 2027 and describes an eventual objective of approximately **three times current etch-system production capacity**. This is neither NAND-only capacity nor a promise that the entire increase arrives immediately.

At the component level, VAT reported record second-quarter orders of approximately **CHF500 million** and more than **700 additional employees** during the first half of 2026. Its expansion serves the wider semiconductor equipment industry, not just NAND.

### Equipment spending is not proportional to incremental bits

Some investment enables more demanding processes, replaces older tools or maintains throughput during node transitions. It does not all create additional wafer starts.

The effective chain is:

**Components → completed tools → installation → process qualification → acceptable yield → packaged NAND → qualified SSDs.**

A delay in any essential stage can constrain output.

My assessment is therefore **supply-chain friction in 2026–27, followed by a more capable response in 2028 onward**. The industry can still overbuild if equipment capacity arrives just as demand growth moderates.

AI media makes that outcome less certain; it does not make it impossible.

---

## 8. Revised supply–demand balance

### The market is already much more datacenter-dependent

Counterpoint estimates that enterprise SSDs absorbed **48% of NAND bit shipments in Q2 2026**, compared with **26% a year earlier**. This is a bit-volume mix measure, not just higher enterprise pricing inflating revenue share.

There is a genuine forecasting disagreement. TrendForce estimates a **4–5% NAND supply deficit in 2026**, followed by a positive balance in the second half of 2027. Micron expects tightness to persist beyond 2027. These are forecasts from different sources, not settled outcomes.

The media question makes me less confident in selecting the early-relief forecast.

### Updating the previous model without double-counting AI

For continuity, retain the earlier illustrative assumptions:

2026 demand is indexed to **100**, versus production of **95.5**. Use an approximate starting mix of **48 datacenter / 52 other**. In 2027, assume datacenter demand grows **40%**, other demand is flat, and production grows **23%**.

Then:

D2027=48×1.40+52=119.2D_{2027}=48\times1.40+52=119.2 S2027=95.5×1.23=117.5S_{2027}=95.5\times1.23=117.5

This leaves an approximately **1.5% shortfall**.

Now add only media demand that was **not already included** in the 40% datacenter growth assumption:

|Additional media demand beyond the baseline, in points of 2026 global demand|2027 demand index|Production index|Implied shortfall|
|---|---|---|---|
|None|119.2|117.5|**1.5%**|
|+3 points|122.2|117.5|**3.9%**|
|+6 points|125.2|117.5|**6.2%**|
|+10 points|129.2|117.5|**9.1%**|

These are scenario gaps before price changes, inventory movements and demand rationing reconcile actual purchases with availability.

**A relatively modest unmodeled media contribution can therefore prevent the expected market loosening.** It does not require every generated file to reside permanently on flash.

Conversely, if the headline media boom mostly replaces existing uploads, is deleted quickly, or resides on HDD, the additional NAND contribution could be small and the original easing case remains credible.

### My revised view by period

|Period|Assessment|
|---|---|
|**Remainder of 2026**|**Undersupplied.** Media adds support, but existing enterprise/inference demand already explains substantial tightness.|
|**2027**|**Tight-to-balanced is my preferred range.** I would not confidently call a second-half surplus without evidence on retained media capacity and actual node/YMTC output.|
|**2028–29**|**A contest between expanding supply and accumulating data.** Oversupply risk rises as capacity arrives, but substantial retained AI media could absorb much of the response.|
|**Your mass-media scenario**|**More persistent undersupply becomes plausible**, especially if video quality, retained versions and flash penetration rise together.|

The correction changes my confidence in the timing of relief more than it establishes a precise new demand forecast. Public generation counts do not yet provide a reliable global census of **incremental retained, flash-resident AI media**.

### Aggregate balance and supplier profitability can still diverge

Qualified enterprise drives may remain constrained even when commodity bits become more available.

Contract structures can also delay the effect of softer marginal pricing. SanDisk says its newer customer agreements cover approximately **half of fiscal-2027 bits and two-thirds of fiscal-2028 bits**, with committed volumes, minimum financial guarantees and structured pricing. Those arrangements can protect economics without preventing a broader industry supply response.

## Bottom line

**Your AI-UGC/media argument is a substantive addition, not a marginal footnote.**

At sufficiently large adoption, retained generated video can plausibly require **tens to hundreds of exabytes of additional flash**, even when most storage remains off NAND. That is enough to offset meaningful technology-driven or Chinese supply growth.

The strongest version of the thesis is not “every generated byte must be saved.” It is:

> **Media becomes much cheaper to create, useful outputs are inexpensive to retain, libraries accumulate, and a meaningful share remains on flash for editing, search and delivery.**

That makes the NAND outlook more durable than a thesis resting predominantly on KV-cache expansion.

**I therefore revise away from confidently expecting late-2027 relief and treating 2028–29 oversupply as the natural destination. Persistent tightness is more credible once media is properly included—but it depends on retained flash capacity growing, not merely generation counters rising.**

The decisive indicators are **retained media bytes per active user, retention duration, the physical flash share, actual enterprise bit shipments, and saleable output from node migrations and YMTC**. Those quantities—not the gross number of AI images or videos—will determine whether the supply response is absorbed.