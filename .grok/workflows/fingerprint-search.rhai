let meta = #{
    name: "fingerprint-search",
    description: "Search Quartr documents for named dependency-fingerprint observables across Vault Active, then map hits onto theses.",
    when_to_use: "When a fingerprint phrase (cRPO, hybrid bonding, megawatt, dual source) should have printed at a supplier or customer and the book has not scored it",
    phases: [
        #{ title: "Search", detail: "one search_documents query per phrase" },
        #{ title: "Synthesize", detail: "map hits onto theses and next skills" },
    ],
};

let hit_schema = #{
    "type": "object",
    "required": ["phrase", "hits"],
    "properties": #{
        "phrase": #{ "type": "string" },
        "hits": #{
            "type": "array",
            "maxItems": 12,
            "items": #{
                "type": "object",
                "required": ["company", "url", "quote"],
                "properties": #{
                    "company": #{ "type": "string" },
                    "company_id": #{ "type": "string" },
                    "ticker": #{ "type": "string" },
                    "url": #{ "type": "string" },
                    "quote": #{ "type": "string" },
                    "doc_type": #{ "type": "string" },
                },
            },
        },
    },
};

if args == () { pause("verification", "Pass args.as_of (YYYY-MM-DD). Optional args.queries override the default fingerprint phrases."); }
let as_of = args.as_of;
if as_of == () { pause("verification", "Pass args.as_of as YYYY-MM-DD."); }

let persist_note = true;
if args.persist == false { persist_note = false; }

let start_date = "2026-01-01";
if args.start_date != () { start_date = args.start_date; }

let queries = [];
if args.queries != () {
    queries = args.queries;
} else {
    queries = [
        #{ phrase: "cRPO", scope: "watchlist" },
        #{ phrase: "megawatt", scope: "watchlist" },
        #{ phrase: "energisation", scope: "watchlist" },
        #{ phrase: "dual source", scope: "watchlist" },
        #{ phrase: "Waymo", scope: "watchlist" },
        #{ phrase: "hybrid bonding", scope: "watchlist" },
        #{ phrase: "Anthropic", scope: "watchlist" },
        #{ phrase: "gigawatt", scope: "watchlist" },
        #{ phrase: "prepayment", scope: "watchlist" },
        #{ phrase: "Photonics", scope: "watchlist" },
    ];
}
if queries.len() == 0 { pause("verification", "args.queries is empty."); }

let id_map = "";
if args.id_map != () { id_map = json_encode(args.id_map); } else { id_map = "(read .data/quartr_watchlists.json if present)"; }

fn search_prompt(q, as_of, start_date, id_map) {
    let s = "";
    s += "Search Quartr primary documents for ONE fingerprint phrase. Read-only. Do not ingest Edge. Do not /sync.\n";
    s += "Run date ";
    s += as_of;
    s += ". Vault /Users/alexcohen/InvestmentVault.\n\n";
    s += "MANDATORY TOOL USE.\n";
    s += "1. Read /Users/alexcohen/InvestmentVault/.claude/skills/_shared/quartr.md (citation, watchlist 30182).\n";
    s += "2. Read /Users/alexcohen/InvestmentVault/.claude/skills/exposure/SKILL.md Method (chain position, macro bets, load-bearing dependencies: the fingerprint buckets) so you know what a hit is for.\n";
    s += "3. Quartr MCP search_documents. query is the exact phrase (quoted if multi-word). documentTypes [\"transcripts\",\"reports\",\"slides\"]. startDate ";
    s += start_date;
    s += ". Prefer watchlist 30182 via filter if the tool accepts it; otherwise search then keep only companies on Vault Active. Phrase: ";
    s += q.phrase;
    s += "\n4. Map companyId to vault ticker using ";
    s += id_map;
    s += " . If unmapped, still return company name and company_id.\n";
    s += "5. Max 12 hits. Each hit: company, company_id, ticker if known, url (paragraph), short quote, doc_type. Empty hits array is valid only after the tool returned zero. Cite URLs. Tag [Quartr]. Do not alert on AI or capex as standalone phrases.\n";
    s
}

phase("Search");
log("Fingerprint search on " + queries.len().to_string() + " phrases");
let jobs = [];
for q in queries {
    jobs.push(#{
        prompt: search_prompt(q, as_of, start_date, id_map),
        label: "search:" + q.phrase,
        capability_mode: "read-only",
        agent_type: "general-purpose",
        output_schema: hit_schema,
    });
}
let results = parallel(jobs);

let bundles = [];
let failed = [];
let i = 0;
for r in results {
    let ph = queries[i].phrase;
    if r != () && r.success && r.output != () {
        bundles.push(r.output);
    } else {
        failed.push(ph);
        log("Search failed for " + ph);
    }
    i += 1;
}
if bundles.len() == 0 { complete(#{ summary: "All fingerprint searches failed.", failed: failed }); }

phase("Synthesize");
let synth = "";
synth += "Map fingerprint-search hits onto vault theses. Date ";
synth += as_of;
synth += ". Vault /Users/alexcohen/InvestmentVault.\n";
synth += "Read Mental Models/Writing Standards.md and Generalist - Overview.md READING PROTOCOL.\n";
synth += "Hits are opportunity seeds, not evidence. Point at /transcript or /filing (decks: /filing TICKER slides). Do not /sync. Do not edit theses.\n";
synth += "If .data/quartr_watchlists.json exists, read it to map company ids to filename tickers. Glob Theses/*.md frontmatter only if needed.\n\n";
synth += "BUNDLES: ";
synth += json_encode(bundles);
synth += "\nFAILED PHRASES: ";
synth += json_encode(failed);
synth += "\n";
let note_path = "/Users/alexcohen/InvestmentVault/Research/" + as_of + " - Portfolio - Fingerprint Search - synthesis.md";
if persist_note {
    synth += "WRITE the research note at ";
    synth += note_path;
    synth += "\n";
} else {
    synth += "persist is false: do not write the vault file. Return markdown only.\n";
}
synth += "Sections: Thesis Delta; Summary (which fingerprints printed, which book names are silent); Evidence table (phrase, company, ticker wikilink, quote, URL, suggested skill); Contradiction Check (a hit that the matching thesis Log already scored is not news). British spelling. No em-dashes. Firm is we.\n";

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
    if type_of(report_text) != "string" { report_text = json_encode(report_text); }
} else {
    report_text = "Synthesizer failed.";
}
let scratch = write_scratch_file("fingerprint-search.md", report_text);
complete(#{
    summary: bundles.len().to_string() + " phrases searched",
    searched: bundles.len(),
    failed: failed,
    persist: persist_note,
    note: "Research/" + as_of + " - Portfolio - Fingerprint Search - synthesis.md",
    path: scratch,
});
