let meta = #{
    name: "falsifier-scan",
    description: "Search Quartr filings and transcripts for language that would fire each active thesis's Conviction Triggers and Falsifiers. Flag-only; never /status.",
    when_to_use: "After a 10-K season, a cluster of earnings, or when /surface flags unscored prints against named triggers",
    phases: [
        #{ title: "Scan", detail: "one search_documents pass per thesis" },
        #{ title: "Verify", detail: "independent skeptic on each fired claim" },
        #{ title: "Synthesize", detail: "rank fired and near-fired triggers" },
    ],
};

let scan_schema = #{
    "type": "object",
    "required": ["ticker", "fired", "headline", "falsifier"],
    "properties": #{
        "ticker": #{ "type": "string" },
        "fired": #{ "type": "boolean" },
        "falsifier": #{ "type": "string" },
        "headline": #{ "type": "string" },
        "query_used": #{ "type": "string" },
        "hit_url": #{ "type": "string" },
        "hit_quote": #{ "type": "string" },
        "severity": #{ "type": "string" },
        "action_hint": #{ "type": "string" },
    },
};

let verdict_schema = #{
    "type": "object",
    "required": ["ticker", "real", "reason"],
    "properties": #{
        "ticker": #{ "type": "string" },
        "real": #{ "type": "boolean" },
        "reason": #{ "type": "string" },
        "evidence": #{ "type": "string" },
    },
};

if args == () { pause("verification", "Pass args.as_of (YYYY-MM-DD) and args.positions (array of {ticker, thesis, quartr_id})."); }
let as_of = args.as_of;
if as_of == () { pause("verification", "Pass args.as_of as YYYY-MM-DD."); }
let positions = args.positions;
if positions == () { pause("verification", "Pass args.positions as a non-empty array."); }
if positions.len() == 0 { pause("verification", "args.positions is empty."); }

let persist_note = true;
if args.persist == false { persist_note = false; }

let start_date = "";
if args.start_date != () { start_date = args.start_date; } else { start_date = "2026-01-01"; }

let max_n = 20;
if args.limit != () { max_n = args.limit; }
let work = [];
let dropped = [];
let i = 0;
for p in positions {
    if i < max_n { work.push(p); } else { dropped.push(p.ticker); }
    i += 1;
}
if dropped.len() > 0 { log("Capped at " + max_n.to_string() + "; dropped " + dropped.len().to_string()); }

fn scan_prompt(p, as_of, start_date) {
    let s = "";
    s += "You are checking whether a thesis's own Falsifiers and Conviction Triggers have printed in primary sources. Flag-only. Do not run /status. Do not edit the thesis. Do not /sync.\n";
    s += "Run date ";
    s += as_of;
    s += ". Vault: /Users/alexcohen/InvestmentVault.\n\n";
    s += "MANDATORY TOOL USE.\n";
    s += "1. Read /Users/alexcohen/InvestmentVault/.claude/skills/_shared/quartr.md.\n";
    s += "2. Read /Users/alexcohen/InvestmentVault/.claude/skills/conviction-audit/SKILL.md trigger-status check and /Users/alexcohen/InvestmentVault/.claude/skills/assumptions/SKILL.md falsifier recording.\n";
    s += "3. Read the thesis at /Users/alexcohen/InvestmentVault/";
    s += p.thesis;
    s += " covering Key Non-consensus Insights (Falsifier field), Conviction Triggers, Outstanding Questions, Bear Case, last 8 Log entries.\n";
    s += "4. Quartr MCP: search_tool then search_documents. Scope filter companyId:=";
    s += p.quartr_id.to_string();
    s += " . documentTypes [\"transcripts\",\"reports\"]. startDate ";
    s += start_date;
    s += ". Query is the trigger's named observable (max 10 words). One query per load-bearing falsifier, cap 3 queries. Cite hit URLs. Empty hits are valid only after the tool returned zero.\n";
    s += "5. fired=true only with a paragraph URL. Near-miss language is fired=false with severity near. action_hint: audit | research | none. Never recommend a conviction change as executed.\n\n";
    s += "POSITION Ticker: ";
    s += p.ticker;
    s += " quartr_id: ";
    s += p.quartr_id.to_string();
    s += "\n";
    s
}

phase("Scan");
log("Falsifier scan on " + work.len().to_string() + " theses");
let jobs = [];
for p in work {
    jobs.push(#{
        prompt: scan_prompt(p, as_of, start_date),
        label: "scan:" + p.ticker,
        capability_mode: "read-only",
        agent_type: "general-purpose",
        output_schema: scan_schema,
    });
}
let results = parallel(jobs);

let scans = [];
let failed = [];
let k = 0;
for r in results {
    let t = work[k].ticker;
    if r != () && r.success && r.output != () {
        scans.push(r.output);
    } else {
        failed.push(t);
        log("Scan failed for " + t);
    }
    k += 1;
}
if scans.len() == 0 { complete(#{ summary: "All falsifier scans failed.", failed: failed }); }

let to_verify = [];
for s in scans {
    if s.fired == true { to_verify.push(s); }
}
let vcap = 8;
if to_verify.len() > vcap {
    log("Verify cap " + vcap.to_string() + "; extra fired claims stay unverified");
    let trimmed = [];
    let n = 0;
    for s in to_verify {
        if n < vcap { trimmed.push(s); }
        n += 1;
    }
    to_verify = trimmed;
}

phase("Verify");
let confirmed = [];
if to_verify.len() == 0 {
    log("No fired claims to verify");
} else {
    let vjobs = [];
    for s in to_verify {
        let vp = "";
        vp += "Adversarially verify this claimed trigger-fire. Default real=false unless you independently open the cited URL or re-run search_documents and the quote actually matches the thesis falsifier.\n";
        vp += "Ticker: ";
        vp += s.ticker;
        vp += "\nFalsifier: ";
        vp += s.falsifier;
        vp += "\nClaimed quote: ";
        vp += s.hit_quote;
        vp += "\nClaimed URL: ";
        vp += s.hit_url;
        vp += "\nRead the thesis Conviction Triggers if needed. Missing evidence = real=false.\n";
        vjobs.push(#{
            prompt: vp,
            label: "verify:" + s.ticker,
            capability_mode: "read-only",
            agent_type: "general-purpose",
            output_schema: verdict_schema,
        });
    }
    let verdicts = parallel(vjobs);
    let vi = 0;
    for v in verdicts {
        if v != () && v.success && v.output != () && v.output.real == true && v.output.evidence != () && v.output.evidence != "" {
            confirmed.push(to_verify[vi]);
        }
        vi += 1;
    }
    log(confirmed.len().to_string() + "/" + to_verify.len().to_string() + " fired claims survived verification");
}

phase("Synthesize");
let synth = "";
synth += "Synthesise a flag-only falsifier scan. Date ";
synth += as_of;
synth += ". Vault /Users/alexcohen/InvestmentVault.\n";
synth += "Read Mental Models/Writing Standards.md and Generalist - Overview.md READING PROTOCOL.\n";
synth += "Do not edit theses. Do not run /status. Fired triggers go to _followups.md only if persist is true, as Open findings, never as conviction changes.\n\n";
synth += "SCANS: ";
synth += json_encode(scans);
synth += "\nCONFIRMED FIRED: ";
synth += json_encode(confirmed);
synth += "\nFAILED: ";
synth += json_encode(failed);
synth += "\n";
let note_path = "/Users/alexcohen/InvestmentVault/Research/" + as_of + " - Portfolio - Falsifier Scan - synthesis.md";
if persist_note {
    synth += "WRITE the research note at ";
    synth += note_path;
    synth += " . Also append Open findings to _followups.md per .claude/skills/_shared/followups-contract.md for each CONFIRMED fired item only (not unverified scans).\n";
} else {
    synth += "persist is false: do not write vault files. Return markdown only.\n";
}
synth += "Sections: Thesis Delta, Summary, Evidence table (ticker, fired, verified, falsifier, URL, action_hint), Contradiction Check. Wikilink tickers. British spelling. No em-dashes.\n";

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
let scratch = write_scratch_file("falsifier-scan.md", report_text);
complete(#{
    summary: confirmed.len().to_string() + " verified fires across " + scans.len().to_string() + " theses",
    scanned: scans.len(),
    confirmed: confirmed.len(),
    failed: failed,
    persist: persist_note,
    note: "Research/" + as_of + " - Portfolio - Falsifier Scan - synthesis.md",
    path: scratch,
});
