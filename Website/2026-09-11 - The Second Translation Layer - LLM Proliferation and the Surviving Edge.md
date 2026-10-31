---
publish: false
date: 2026-09-11
tags:
  - essay
  - research-process
  - laniakea-partners
  - llm-bias
  - market-structure
  - non-consensus
status: draft
audience: general-investor
source: internal synthesis
---

# The Second Translation Layer: LLM Proliferation and the Surviving Edge

On 10 September 2026 OpenAI launched ChatGPT for Financial Services, a research product designed with Morgan Stanley and Evercore, with LSEG, Daloopa and PitchBook indexed in the model, and a demo that pulled an acquisition target's numbers and wrote the pitchbook. The buyer is the junior analyst and the equity associate: the people who used to do that work by hand. 

The question for us is what biases a frontier model produces when it is asked to think about a business without a written causal context, dated falsifiers, or a harness that forces inversion.

## What an unconditioned model does

A model without that context is a coherence engine pointed at the existing corpus. It interpolates what is already well written. It does not invent a mechanism the filings and the sell side have not already named. The failure modes that follow are specific.

**It returns the modal memo.** Training density is the sell-side initiation, the 10-K MD&A, the financial press, the CFA curriculum. Asked for the investment case, it produces the view that is most often written, not the view that is most likely correct. CUDA is a switching-cost moat, TSMC is a foundry with geopolitical risk, Palantir is expensive software, Hynix is a cyclical. Famous facts leak (ABF at 95 per cent, Hynix share sliding, AIP bootcamps). Causal models do not (CoWoS as a separable annuity, Palantir as a system that writes decisions back into SAP rather than a dashboard that reads them, CUDA as general-purpose against a frozen ASIC). 'What consensus might be missing' is almost always a second-order version of the consensus: mature-node pricing, implementation labour, capex as a share of sales.

**It puts the company in a category and applies the category's multiple.** Peers are a GICS or product box: foundries, food companies, memory vendors, software platforms, CDNs, GPU makers. Ajinomoto is expensive soy sauce with a materials overlay. Palantir's honest comparable is 'a hyper-efficient ServiceNow'. Cloudflare is becoming the third cloud. TSMC's peers are Samsung Foundry and Intel Foundry, which cannot make the chips the customers are actually buying. The multiple is then the box's multiple, so the business is valued as whatever it sits next to on a sector screen: a food multiple on a company whose profit growth is a materials franchise, a software-platform multiple on a company that does not compete with ServiceNow, a foundry-peer multiple on a company that has no peer at the node that matters. The error is the comparable set. The rest of the memo follows from it.

**It describes the moat as a slogan.** Switching costs, network effects, scale, brand: the Morningstar checklist, applied without asking what specifically cannot be copied, by whom, on what clock, and whether a well-funded challenger ends it. CUDA-as-developer-lock-in is in the corpus. CUDA as a software stack that keeps running when the architecture shifts, against a custom chip that has to be redesigned, is not.

**It prices new optionality at zero, or as dilution.** Pre-revenue pipelines, adjacent layers, carve-outs, industrial-software calls: HBF, Solidigm, Omniverse/OpenUSD, COUPE, Cloudflare's enforcement residual versus the rail. The model either ignores them or treats the spend as a tax on the existing business. A desk using it will not pay for a category that does not yet have a revenue line.

**It treats complements as substitutes.** Palantir versus ServiceNow, Palantir versus Snowflake, Cloudflare versus AWS. Same product aisle, therefore competitors, therefore the TAM is split. Snowflake lets you query what happened; Palantir is built to take a decision and push it back into the systems that run the business (SAP, a factory, an army unit). ServiceNow automates a known IT or HR process; Palantir is bought for the messy cross-domain case those tools do not cover. Cloudflare does not replace AWS: it sits in front of it and undercuts the expensive bits (egress, cold-start compute) so the customer stays on AWS and still pays Cloudflare. Those distinctions never appear, because they are not how the corpus groups the names.

**It treats fluency as evidence.** A complete memo with a bull case, a bear case and a target multiple feels like analysis. Completeness is a training objective. The single operating variable the price is wrong on, and the datapoint that would falsify it, are not. Both-sides-ism without sizing is the same defect: the bear is listed so the note looks balanced, probabilities are not taken, the too-hard pile does not exist. Asked anything, it answers.

**It agrees with the user.** A bullish prompt gets a bullish note; a bearish prompt gets a bearish one. The existing book is confirmed. Agreement across lenses, which in this process is a trigger to hunt the bear case, is treated as a reason to commit.

**It overweights what recently generated tokens.** Named numbers, official announcements, English-language high-coverage tickers, the last two years of the AI narrative. Culture, capital-allocation quality, qualification cycles, Korean and Japanese trade press, materials specs: no daily headline, so no retrieval. ChatGPT for Financial Services as shipped is LSEG, Daloopa, PitchBook and Crunchbase. The CFA fade corpus and the 2023–26 AI-exuberance corpus then fight at the classification step, so the same model can be too mean-reverting on a memory name and too willing to call every AI-adjacent vendor a compounder.

**It will not occupy controversy.** RLHF penalises strong claims on hated, messy or politically loaded names. The habitat in which the best purchases are made (unpopular, controversial, actively hated) is the habitat the model is trained to hedge.

None of these require the model to be 'wrong about the facts'. They require it to be a next-token interpolator of the modal research process, which is already the process whose deficiencies this book is built to underwrite.

## Six names, no harness

A generalist agent with none of our files, answering as a 2026 initiation note, was scored against our written non-consensus insights.

| Name | What leaked | What did not |
|---|---|---|
| TSMC | Tollbooth; CoWoS as a constraint; geopolitics | CoWoS as a $10B+ annuity; A16 co-dependence; COUPE; GM decline as dilution arithmetic. Peers: other foundries |
| Ajinomoto | ABF at ~95%, >50% materials margins; area × layer intensity | Sum-of-parts; 2026–28 qualification window; Kawasaki; 2–3x cost pass-through. Peers: Nestlé, Kikkoman |
| SK Hynix | Share sliding; cyclical; cheap on peak | Share path as un-re-priced structural regression; MR-MUF as process not architecture; HBF; Solidigm. Options at zero |
| Palantir | AIP is real; expensive; FDE-heavy | Writes decisions back into operational systems rather than querying a warehouse; complementary to ServiceNow; bootcamp as distribution. 'Non-consensus' was the consensus bear |
| Cloudflare | Agentic traffic; expensive | Undercuts AWS egress and compute while the customer stays on AWS; isolate economics. Framed as the third cloud |
| Nvidia | CUDA switching costs; ASICs nibble inference | CUDA as general-purpose versus frozen ASICs; Warp/PhysX; Omniverse as industrial-software call; dependence on TSMC packaging and HBM |

The valuation posture was already modal on all six. The disagreement was never 'the multiple is wrong'. It was that the multiple was applied to the wrong object.

## What proliferates

If fundamental desks use the unconditioned model as judgement rather than as a sensor, the market thickens around corpus-native causal models. Narratable 'AI winners' crowd; remaining edge is mechanism inside the name. Category-screen failures (a Japanese materials monopoly retrieved as a staple) stay cheap. Complements stay priced as substitutes. Optionality stays at zero. Controversy stays a habitat. We already run the cheap model as a sensor and keep judgement on a written thesis. The screen for whether a claim is actually non-consensus is whether a typical model generates it unprompted.

That screen fails if, on a later pass, most of our insights score generated, because then the causal models have leaked; if filings-only prompts produce the Palantir/ServiceNow distinction and the Ajinomoto switching cycle, because then the miss was attention; if the products now sold into sell-side research retrieve Korean and Japanese primary sources at the same rate as LSEG. Until then, embedding models is table stakes, using them as a replacement for judgement is how the modal memo gets into the price, and the surviving edge is a written context the off-the-shelf model does not have.
