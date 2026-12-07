---
name: exposure
description: Map what one thesis is really exposed to — its value-chain position (suppliers, customers, competitors, who holds the bottleneck and pricing power), its implicit macro bets (AI capex, rates, FX, China, memory cycle, energy, regulation), and the two or three load-bearing dependencies that break it. Use when user says "exposure", "dependency map", "what does [TICKER] depend on", "value chain", "supply chain position", "who are [TICKER]'s suppliers/customers", "macro exposure", or "what macro is [TICKER] betting on". Optional focus `chain` or `macro`.
---

**Codex execution:** Read `.agents/skills/_shared/codex-compat.md` first. Treat `SKILL_ARGS` as the arguments supplied with `$exposure`, or infer them from the user's request when this skill is invoked implicitly.

**Follow AGENTS.md Writing Standards strictly.** Lead with the load-bearing variable and who holds pricing power; tables over prose.

One pass that answers three questions about a thesis which were previously three overlapping skills (`/dependency-map`, `/value-chain`, `/macro-exposure`): where the company sits on its chain, which macro variables the bull case is levered to, and which few external variables the thesis actually rests on. The output is the per-thesis fingerprint the `portfolio-exposure` workflow fans out across the book.

## Arguments

`SKILL_ARGS` = a ticker or thesis name, optionally followed by a focus: `chain` (print only the chain map and bottleneck verdict) or `macro` (print only the macro-bet table). No focus → all three parts. Empty → ask which thesis.

## Read-only

Reports analysis; modifies nothing (no lock, snapshot or manifest). To persist a finding the user asks explicitly.

## Mental Models gate (MANDATORY — AGENTS.md)

Read `[[Mental Models/Generalist - Overview]]` plus the `Industry -` / `Lens -` files the thesis's sector puts in play, under the READING PROTOCOL. Two lenses do most of the work here: **Value Layer Monopoly** (a dependency the company owns, a layer everything above must pay to traverse, is the inverse of one it is exposed to) and the **base-rate / outside view**, run adversarially against any macro bet the thesis treats as settled.

## Method  (single source of truth — the `portfolio-exposure` workflow reads this section)

1. **Read** the thesis in full, its `## Related Research`, the sector note named by `sector:`, and any linked `Macro & Technology/` notes. Read `_graph.md` once for cluster peers (graph-primer Mode A: orientation, never a reason to skip a read).
2. **Chain position**, naming real entities rather than roles:
   - **Upstream** — critical suppliers, inputs, tool or IP providers, capacity (a specific foundry node, a single-source component, HBM allocation).
   - **Own layer** — what the company makes, and whether that layer is a chokepoint (sole or near-sole supplier) or commoditised.
   - **Downstream** — direct customers and the end-demand they serve, with revenue concentration where known.
   - **Competitors / substitutes** — at its layer, and adjacent layers threatening to integrate into it.
   - **Bottleneck and pricing power** — which node on this chain can raise price without losing volume, whether that is this company or a neighbour, and the trajectory (gaining / losing).

   When Quartr MCP is available, `list_related_companies` is a candidate list, not a supply chain: confirm a named supplier or customer in filings or transcripts via `search_documents` ("supplier", "foundry", "long-term agreement", the customer's name) before treating it as a node.
3. **Macro bets** — each macro variable the bull case needs, from a standard palette extended as the thesis warrants: AI / datacentre capex, interest rates, USD / FX, China market access and export controls, the memory / HBM cycle, energy and power availability, fiscal / stimulus, regulatory regime, consumer / enterprise IT spend. For each record **direction** (needs it up / down / stable), **magnitude** (load-bearing / contributory / minor), **horizon** (already priced / 6–18 months / structural), **stated or unstated**, and the **transmission** (how it reaches the P&L).
4. **Technology transition** — the shift the thesis is levered to (accelerated compute, hybrid bonding, GAA, on-device inference) and what would stall it.
5. **Load-bearing synthesis** — from steps 2–4, name the two or three variables that break the thesis if they move against the company regardless of execution, each with direction and stated/unstated. Then: the dependencies the company **owns**; the **single points of failure** (one input, customer or approval whose loss cascades); and the **biggest unstated macro bet**, the variable the thesis is most exposed to and least explicit about.

## Output (solo run)

1. **Chain map** — one line upstream → own layer → downstream with named entities, then the bottleneck / pricing-power verdict (holder, direction).
2. **Macro-bet table** — Macro variable | Direction | Magnitude | Horizon | Stated? | Transmission.
3. **Load-bearing dependencies** — Dependency | Kind (customer / supplier / technology / macro) | Direction | Stated? | Why it breaks the thesis; then owned layers, single points of failure, and the biggest unstated bet in one line each.

A focus argument prints only its part. No filler.

## Workflow reuse

`portfolio-exposure` (`.claude/workflows/portfolio-exposure.js`) runs this `## Method` once per thesis, read-only, and builds three views from the same fingerprints: correlated-bet clusters (names resting on the same variable), the stitched supply-chain map (shared suppliers, customers and cross-thesis single points of failure), and macro concentration (conviction-weighted). Keep `## Method` the single source of truth; the workflow reads it at run time.
