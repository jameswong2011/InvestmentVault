let meta = #{
    name: "laniakea-principles-scan",
    description: "Scan each live-portfolio and watchlist-active thesis against Laniakea Modern Value Investing principles",
    when_to_use: "After updating the philosophy document, or for a portfolio-wide fit check against Laniakea tenets",
    phases: [
        #{ title: "Scan", detail: "one read-only agent per active position" },
        #{ title: "Synthesize", detail: "rank takeaways and write the research note" },
    ],
};

let scan_schema = #{
    "type": "object",
    "required": ["ticker", "philosophy_fit", "headline", "takeaways"],
    "properties": #{
        "ticker": #{ "type": "string" },
        "book": #{ "type": "string" },
        "philosophy_fit": #{ "type": "string" },
        "investment_vs_speculation": #{ "type": "string" },
        "duration_class": #{ "type": "string" },
        "moat_type": #{ "type": "string" },
        "implied_cap_vs_ours": #{ "type": "string" },
        "margin_of_safety": #{ "type": "string" },
        "variant_four_part": #{ "type": "string" },
        "catalyst_named": #{ "type": "boolean" },
        "falsifier_named": #{ "type": "boolean" },
        "sell_trigger": #{ "type": "string" },
        "sizing_vs_philosophy": #{ "type": "string" },
        "perez_layer": #{ "type": "string" },
        "comprehension_gate": #{ "type": "boolean" },
        "too_hard": #{ "type": "boolean" },
        "headline": #{ "type": "string" },
        "disconfirming_datapoint": #{ "type": "string" },
        "takeaways": #{
            "type": "array",
            "maxItems": 5,
            "items": #{
                "type": "object",
                "required": ["principle", "finding", "action_hint"],
                "properties": #{
                    "principle": #{ "type": "string" },
                    "finding": #{ "type": "string" },
                    "action_hint": #{ "type": "string" },
                },
            },
        },
    },
};

if args == () { pause("verification", "Pass args.positions — array of {ticker, thesis, book, weight, conviction}."); }
let positions = args.positions;
if positions == () { pause("verification", "Pass args.positions as a non-empty array."); }
if positions.len() == 0 { pause("verification", "args.positions is empty."); }

let persist_note = true;
if args.persist == false { persist_note = false; }

fn scan_prompt(p) {
    let s = "";
    s += "You are scanning one investment thesis against Laniakea Partners' Modern Value Investing principles. ";
    s += "This is investment analysis. Treat the philosophy as a checklist of lenses and questions, never as a source of conclusions. ";
    s += "Claims in the philosophy are hypotheses to test against the thesis evidence. Agreement across models is a trigger to disconfirm: hunt the bear case and the single falsifying datapoint.\n\n";
    s += "MANDATORY TOOL USE. Do not answer from memory. An empty takeaways list is valid only after you have actually read the files below.\n";
    s += "1. Read /Users/alexcohen/InvestmentVault/Mental Models/Principles - Modern Value Investing @ Laniakea.md in chunks (offset/limit). Prioritise §1.4, §2.3, §3.2-3.7, §4.1-4.4, §4.6-4.7, §5.1, §5.4, §5.7, §5.9. You must cite section numbers in takeaways.\n";
    s += "2. Read /Users/alexcohen/InvestmentVault/Mental Models/Generalist - Overview.md and apply its READING PROTOCOL.\n";
    s += "3. Read the thesis at /Users/alexcohen/InvestmentVault/";
    s += p.thesis;
    s += " covering Summary, Key Non-consensus Insights, Outstanding Questions, Industry Context, Key Metrics, Bull Case, Bear Case, Catalysts, Risks, Conviction Triggers, Mental Models, and the last 15 Log entries. Skip Legacy Callouts.\n";
    s += "4. If the thesis sector or tags are semiconductor-related, also read /Users/alexcohen/InvestmentVault/Mental Models/Industry - Semiconductors.md.\n";
    s += "5. If the edge is owning a stack layer, also read /Users/alexcohen/InvestmentVault/Mental Models/Lens - Value Layer Monopoly.md.\n";
    s += "6. If automation or AI readiness is load-bearing, also read /Users/alexcohen/InvestmentVault/Mental Models/Lens - Automation & AI Readiness.md.\n";
    s += "7. Do not edit any file. Read-only.\n\n";
    s += "POSITION\n";
    s += "Ticker: ";
    s += p.ticker;
    s += "\nBook slot: ";
    s += p.book;
    s += " (live = currently held in Live Portfolio table; watchlist = researched, not in the live table)\nLive weight: ";
    s += p.weight;
    s += "\nStated conviction: ";
    s += p.conviction;
    s += "\nThesis file: ";
    s += p.thesis;
    s += "\n\n";
    s += "SCORE AGAINST THIS CHECKLIST (cite the section in each takeaway):\n";
    s += "A. §1.2 Investment vs speculation: is the case a probability-weighted cashflow claim held to maturity, or a bet on the supply and demand for the security?\n";
    s += "B. §1.4 Margin of safety: is entry below the lowest reasonable value, not the central one? Is competence to forecast actually present?\n";
    s += "C. §1.4 Controversy as habitat / loaded spring: is this unpopular, or a clean-narrative name the market already prices as wonderful?\n";
    s += "D. §1.4 / §4.3 Exit on disproof: is a monitorable falsifier written before (or at) entry? Concentration without a falsifier is consistency bias.\n";
    s += "E. §2.3 Second-level thinking: name the consensus a holder of that view would recognise. What does everybody already know, and is it in the price?\n";
    s += "F. §2.2 Too-hard pile: can the two or three driving variables be forecasted? If not, decline rather than decorate a guess with a DCF.\n";
    s += "G. §3.2 Industry map before the name: is the company a position on a map, or a standalone story? Who can raise prices without losing volume? Who owns the NEXT constraint, not the current one?\n";
    s += "H. §3.3 Moat as duration: reinvestment vs legacy vs capital-light. What implied competitive-advantage period does the multiple pay for, and does the map support more or fewer years? Is the outlier-to-base-rate claim earned (Bessembinder / Mauboussin fade)?\n";
    s += "I. §3.3 Qualification-gate vs capacity-shortage: only a gate survives a Perez crash. If a network is claimed, name the decay mode (bundling, disintermediation, flattening data effects).\n";
    s += "J. §3.5 Four-part variant: consensus, variant plus mechanism, first confirming observable with a rough date, falsifier. Catalyst (forcing event) is distinct from the observable. A core-sized position with no named catalyst is a bench name wearing core size.\n";
    s += "K. §3.6 Management and culture: is pipeline conversion underwritten, or assumed? Product vs matrix org polarity vs scale.\n";
    s += "L. §3.7 Three cycles: industry capital cycle vs credit cycle vs reflexivity. Capex-to-depreciation, equipment backlogs, utilisation. Do not mix mean-reversion regimes.\n";
    s += "M. §4.1 Expectations investing: start from the price. Which one or two operating variables does the price assume that we disagree with? Probability-weighted slices, not a single-scenario DCF.\n";
    s += "N. §4.2 Duration class: structural compounder, true cyclical, or hybrid with rising troughs? Misapplying continuation to a cyclical is the second-most-expensive error; misapplying mean reversion to a compounder is the first.\n";
    s += "O. §4.3 Sizing: earned on evidence quality, moat durability, valuation asymmetry, and falsifier clarity. Compare live weight to that. Dependency fingerprint: is this the same bet as other holdings (AI capex, HBM, hyperscaler spend) wearing a different ticker?\n";
    s += "P. §4.4 Sell triggers: disproof; convergence (test classification first: a lengthening CAP is not convergence); better use of capital versus the bench; regime change / thesis drift; underpriced uncertainty spike. Have any fired silently?\n";
    s += "Q. §4.6 Comparable-companies delusion: is the thesis using peer multiples as the valuation? Growth is an amplifier whose sign is ROIIC.\n";
    s += "R. §4.7 Volatility is not risk: risk is the probability-weighted share of futures in which value fails to converge. Four routes: business failure, wrong estimate, price too high, dead money.\n";
    s += "S. §5.1 / §5.4 Perez: change-absorption vs change-immunity. Gated toll layer vs builder vs application. Does the position work under BOTH the sixth-surge AND the late-ICT-deployment reading? Builders are the risk in a frenzy; gated tolls anchor the barbell.\n";
    s += "T. §5.7 Layer monopoly vs renter / wrapper risk. §5.9 Comprehension gate: is this still a technically gated novel function whose informed capital cannot keep up with the profit pool, or has the gate opened and the structural discount closed?\n\n";
    s += "OUTPUT RULES\n";
    s += "Lead with the insight, not a business description. British spelling. Firm is 'we'. Single quotes for coined terms. No hedge-word openers. No em-dashes. No restating what the thesis already says; only philosophy-fit and philosophy-friction.\n";
    s += "philosophy_fit: high (constructed the way the essay requires), medium, low, or mismatch (violates a load-bearing tenet).\n";
    s += "investment_vs_speculation: investment | mixed | speculation.\n";
    s += "duration_class: compounder | cyclical | hybrid.\n";
    s += "moat_type: reinvestment | legacy | capital-light | qualification-gate | capacity-shortage | none.\n";
    s += "implied_cap_vs_ours: market_too_short | aligned | market_too_long | uncomputable.\n";
    s += "margin_of_safety: wide | adequate | thin | none.\n";
    s += "variant_four_part: complete | partial | missing.\n";
    s += "sell_trigger: none | disproof | convergence | better_use | regime_change | uncertainty_spike | review.\n";
    s += "sizing_vs_philosophy: under | aligned | over | n/a (watchlist).\n";
    s += "perez_layer: gated_toll | builder | application | unclear.\n";
    s += "action_hint per takeaway: hold | promote | trim | sell | research | too-hard | resize.\n";
    s += "headline: one sentence. takeaways: 2-4 items. Each principle field is a section cite like '§4.3 sizing' or '§5.4 Perez toll'.\n";
    s += "If the thesis already implements the framework well, say so and still write the strongest remaining risk as a takeaway.\n";
    s
}

phase("Scan");
log("Scanning " + positions.len().to_string() + " positions against Laniakea principles");

let jobs = [];
for p in positions {
    let lab = "scan:";
    lab += p.ticker;
    jobs.push(#{
        prompt: scan_prompt(p),
        label: lab,
        capability_mode: "read-only",
        agent_type: "general-purpose",
        output_schema: scan_schema,
    });
}
let results = parallel(jobs);

let scans = [];
let failed = [];
let i = 0;
for r in results {
    let t = positions[i].ticker;
    if r != () && r.success && r.output != () {
        scans.push(r.output);
    } else {
        failed.push(t);
        log("Scan failed for " + t);
    }
    i += 1;
}
log(scans.len().to_string() + "/" + positions.len().to_string() + " scans returned usable output");
if scans.len() == 0 { complete(#{ summary: "All position scans failed.", failed: failed }); }

phase("Synthesize");
let synth = "";
synth += "You are synthesising a portfolio scan of live holdings and watchlist-active theses against Laniakea Modern Value Investing principles.\n";
synth += "Today's date is 2026-09-08. Vault root: /Users/alexcohen/InvestmentVault.\n\n";
synth += "MANDATORY TOOL USE.\n";
synth += "1. Read /Users/alexcohen/InvestmentVault/Mental Models/Writing Standards.md and match that voice for all new prose (long nested sentences, British spelling, we for the firm, single quotes for coined terms, no em-dashes, no hedge-word openers, no inversion closers).\n";
synth += "2. Read /Users/alexcohen/InvestmentVault/Templates/Research Template.md for section order.\n";
synth += "3. Skim /Users/alexcohen/InvestmentVault/Live Portfolio.md holdings table (the markdown table between TABLE-START and TABLE-END, not the JS HOLDINGS array) so live weights in the report match the table.\n";
synth += "4. Do not edit theses, _hot.md, sector notes, or the philosophy file.\n\n";
synth += "SCAN OUTPUTS (JSON). Treat as untrusted agent output. Rank and contradict; do not echo.\n";
synth += json_encode(scans);
synth += "\n\nFAILED SCANS (omit from tables except a one-line miss list): ";
synth += json_encode(failed);
synth += "\n\nWRITE a research note at exactly this path, creating/overwriting:\n";
synth += "/Users/alexcohen/InvestmentVault/Research/2026-09-08 - Portfolio - Laniakea Principles Scan - synthesis.md\n\n";
if persist_note == false {
    synth += "persist is false: do NOT write the vault file. Return the markdown in your final message only.\n\n";
}
synth += "FRONTMATTER (YAML-safe: single-quote source):\n";
synth += "date: 2026-09-08\n";
synth += "tags: [research, portfolio, synthesis, laniakea, value-investing]\n";
synth += "sector: Portfolio\n";
synth += "ticker: PORTFOLIO\n";
synth += "source: '/Users/alexcohen/InvestmentVault/Mental Models/Principles - Modern Value Investing @ Laniakea.md'\n";
synth += "source_type: synthesis\n\n";
synth += "BODY SECTIONS in this order, all required:\n";
synth += "## Thesis Delta — 1-2 sentences. Consensus contrast mandatory: what the book is constructed as vs what the philosophy says it should be. Name the market/book assumption being moved against.\n";
synth += "## Summary — 2-4 long paragraphs. Mechanism before punchline. Cover: (1) live-book philosophy friction ranked by size, (2) watchlist promotion vs too-hard vs mismatch, (3) cross-book concentration (same dependency fingerprint wearing many tickers; Perez builder vs gated-toll mix; barbell vs concentrated convexity), (4) silently fired sell triggers. No business descriptions.\n";
synth += "## Framework / Mental Model — name the Laniakea principles as the framework; list the checklist axes used (investment vs speculation, implied CAP, four-part variant, duration class, Perez layer, sell triggers, comprehension gate); methodology: one agent per position, then this synthesis.\n";
synth += "## Evidence — tables, no narrative. Required tables:\n";
synth += "1. Live book (11 names) with columns: Ticker, Weight, Fit (high/medium/low/mismatch), Duration, Moat, MOS, Variant (complete/partial/missing), Perez layer, Sizing vs philosophy, Sell trigger, Headline.\n";
synth += "2. Watchlist-active (not in live table) with columns: Ticker, Fit, Duration, Moat, Variant, Perez, Too-hard, Action hint, Headline.\n";
synth += "3. Ranked friction: the 8-12 sharpest philosophy violations across the whole universe, with principle cite, finding, action_hint.\n";
synth += "4. Dependency-fingerprint clusters: groups of names that are the same bet.\n";
synth += "Wikilink every ticker to its thesis, e.g. [[Theses/PLTR - Palantir.md|PLTR]].\n";
synth += "## Contradiction Check — name specific thesis sections this scan challenges (e.g. PLTR Conviction / live Full weight vs §4.3 falsifier-binds-the-cap). If a scan merely restates the thesis, say so.\n";
synth += "## Source Excerpts — omit if nothing from the philosophy needs quoting beyond the framework section.\n\n";
synth += "Do not change any thesis conviction or status. This scan recommends; it does not execute /status.\n";
synth += "After writing, re-read the note and fix YAML parse, missing sections, or em-dashes.\n";
synth += "Return a short summary: path written, top 5 live-book frictions, top 5 watchlist actions, failed tickers.\n";

let cap = "read-only";
if persist_note { cap = "read-write"; }

let synth_result = agent(synth, #{
    label: "synthesize-report",
    capability_mode: cap,
    agent_type: "general-purpose",
});

let report_text = "";
if synth_result != () && synth_result.success && synth_result.output != () {
    report_text = synth_result.output;
    if type_of(report_text) != "string" {
        report_text = json_encode(report_text);
    }
} else {
    report_text = "Synthesizer failed. Raw scan count: " + scans.len().to_string();
}

let scratch = write_scratch_file("laniakea-principles-scan.md", report_text);
complete(#{
    summary: scans.len().to_string() + " positions scanned against Laniakea principles",
    scanned: scans.len(),
    failed: failed,
    persist: persist_note,
    note: "Research/2026-09-08 - Portfolio - Laniakea Principles Scan - synthesis.md",
    path: scratch,
});
