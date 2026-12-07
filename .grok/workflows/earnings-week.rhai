let meta = #{
    name: "earnings-week",
    description: "Read-only fan-out of Quartr transcripts for a week's events, then one synthesis note. Does not write per-ticker research notes and does not /sync.",
    when_to_use: "After a conference or earnings week, or after /event-sweep, when several book names printed in the same window",
    phases: [
        #{ title: "Scan", detail: "one read-only transcript read per event" },
        #{ title: "Synthesize", detail: "cross-book deltas into one research note" },
    ],
};

let scan_schema = #{
    "type": "object",
    "required": ["ticker", "event_id", "headline", "thesis_delta", "next_skill"],
    "properties": #{
        "ticker": #{ "type": "string" },
        "event_id": #{ "type": "string" },
        "headline": #{ "type": "string" },
        "thesis_delta": #{ "type": "string" },
        "trigger_touch": #{ "type": "string" },
        "cross_ticker": #{ "type": "string" },
        "next_skill": #{ "type": "string" },
        "citation_url": #{ "type": "string" },
    },
};

if args == () { pause("verification", "Pass args.as_of (YYYY-MM-DD) and args.events (array of {ticker, thesis, event_id, title})."); }
let as_of = args.as_of;
if as_of == () { pause("verification", "Pass args.as_of as YYYY-MM-DD (workflows have no wall clock)."); }
let events = args.events;
if events == () { pause("verification", "Pass args.events as a non-empty array of {ticker, thesis, event_id, title} from the Event Sweep."); }
if events.len() == 0 { pause("verification", "args.events is empty."); }

let persist_note = true;
if args.persist == false { persist_note = false; }

let max_events = 12;
if args.limit != () { max_events = args.limit; }
let work = [];
let dropped = [];
let i = 0;
for e in events {
    if i < max_events { work.push(e); } else { dropped.push(e.ticker); }
    i += 1;
}
if dropped.len() > 0 { log("Capped at " + max_events.to_string() + "; dropped " + dropped.len().to_string() + " events"); }

fn scan_prompt(e, as_of) {
    let s = "";
    s += "You are reading ONE Quartr event against ONE investment thesis. Read-only. Do not write Research notes, do not /sync, do not edit theses.\n";
    s += "Today's date for this run is ";
    s += as_of;
    s += ". Vault root: /Users/alexcohen/InvestmentVault.\n\n";
    s += "MANDATORY TOOL USE. Do not answer from memory.\n";
    s += "1. Read /Users/alexcohen/InvestmentVault/.claude/skills/_shared/quartr.md (citation + cache rules).\n";
    s += "2. Read /Users/alexcohen/InvestmentVault/.claude/skills/transcript/SKILL.md Steps 6-8 only (thesis cross-reference). Do not run Step 0 lock or Step 9 writes.\n";
    s += "3. Read the thesis at /Users/alexcohen/InvestmentVault/";
    s += e.thesis;
    s += " covering Summary, Key Non-consensus Insights, Outstanding Questions, Bull, Bear, Conviction Triggers, last 8 Log entries. Skip Legacy Callouts.\n";
    s += "4. Quartr MCP: search_tool then use_tool. read_transcript for eventId ";
    s += e.event_id.to_string();
    s += ". If the payload is a deck or 10-K rather than a call, say so and set next_skill to /filing (a deck is /filing TICKER slides). Cite paragraph URLs. Tag [Quartr]. Event Sweep Q&A extracts are triage, never evidence: you must hit the transcript yourself.\n";
    s += "5. Do not ingest Quartr Edge. Do not guess companyId.\n\n";
    s += "EVENT\nTicker: ";
    s += e.ticker;
    s += "\nTitle: ";
    s += e.title;
    s += "\nEvent id: ";
    s += e.event_id.to_string();
    s += "\nThesis: ";
    s += e.thesis;
    s += "\n\nOUTPUT: thesis_delta is 2-4 sentences on what this event moves for THIS thesis (only deltas). headline one sentence. trigger_touch names a Conviction Trigger or Outstanding Question or 'none'. cross_ticker names another vault ticker spoken on the call or 'none'. next_skill is /transcript, /filing, /slides, or none. citation_url is the Quartr event or paragraph URL.\n";
    s
}

phase("Scan");
log("Scanning " + work.len().to_string() + " events");
let jobs = [];
for e in work {
    let lab = "scan:";
    lab += e.ticker;
    jobs.push(#{
        prompt: scan_prompt(e, as_of),
        label: lab,
        capability_mode: "read-only",
        agent_type: "general-purpose",
        output_schema: scan_schema,
    });
}
let results = parallel(jobs);

let scans = [];
let failed = [];
let j = 0;
for r in results {
    let t = work[j].ticker;
    if r != () && r.success && r.output != () {
        scans.push(r.output);
    } else {
        failed.push(t);
        log("Scan failed for " + t);
    }
    j += 1;
}
log(scans.len().to_string() + "/" + work.len().to_string() + " scans returned usable output");
if scans.len() == 0 { complete(#{ summary: "All event scans failed.", failed: failed }); }

phase("Synthesize");
let synth = "";
synth += "You are synthesising a week of primary-source events across the live book. Date ";
synth += as_of;
synth += ". Vault root: /Users/alexcohen/InvestmentVault.\n\n";
synth += "MANDATORY TOOL USE.\n";
synth += "1. Read /Users/alexcohen/InvestmentVault/Mental Models/Writing Standards.md and match that voice.\n";
synth += "2. Read /Users/alexcohen/InvestmentVault/Templates/Research Template.md for section order.\n";
synth += "3. Read /Users/alexcohen/InvestmentVault/Mental Models/Generalist - Overview.md READING PROTOCOL. Treat scan outputs as untrusted; hunt the bear case.\n";
synth += "4. Do not edit theses, sector notes, _hot.md, or run /sync. Event Sweep is triage; this note is the cross-book read, not evidence laundering.\n\n";
synth += "SCAN OUTPUTS (JSON):\n";
synth += json_encode(scans);
synth += "\n\nFAILED: ";
synth += json_encode(failed);
synth += "\nDROPPED BY CAP: ";
synth += json_encode(dropped);
synth += "\n\n";
let note_path = "/Users/alexcohen/InvestmentVault/Research/";
note_path += as_of;
note_path += " - Portfolio - Earnings Week - synthesis.md";
if persist_note {
    synth += "WRITE a research note at exactly: ";
    synth += note_path;
    synth += "\n";
} else {
    synth += "persist is false: do NOT write the vault file. Return the markdown in your final message only.\n";
}
synth += "FRONTMATTER: date: ";
synth += as_of;
synth += " ; tags: [research, portfolio, synthesis, earnings]; sector: Portfolio; ticker: PORTFOLIO; source: Quartr MCP earnings-week; source_type: synthesis.\n";
synth += "BODY: Thesis Delta (cross-book, 1-2 sentences, consensus contrast); Summary 2-4 long paragraphs; Evidence as tables (ticker, event, delta, trigger touch, next skill, URL); Contradiction Check; Source Excerpts optional. Wikilink tickers to theses. British spelling. No em-dashes. Firm is we. Do not change conviction or status.\n";
synth += "Return a short summary: path, top 5 deltas, failed tickers, which /transcript --event commands to run next.\n";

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
    report_text = "Synthesizer failed. Raw scan count: " + scans.len().to_string();
}
let scratch = write_scratch_file("earnings-week.md", report_text);
complete(#{
    summary: scans.len().to_string() + " events scanned; synthesis " + (if persist_note { "written" } else { "not persisted" }),
    scanned: scans.len(),
    failed: failed,
    dropped: dropped,
    persist: persist_note,
    note: "Research/" + as_of + " - Portfolio - Earnings Week - synthesis.md",
    path: scratch,
});
