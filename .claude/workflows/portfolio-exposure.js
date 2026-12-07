export const meta = {
  name: 'portfolio-exposure',
  description: "Fingerprint every thesis once (via the exposure skill), then build up to three views of the book from the same data: correlated-bet clusters, the stitched supply-chain map, and macro concentration.",
  whenToUse: 'Hidden cross-name correlation, shared suppliers/customers and single points of failure, or macro concentration dressed up as diversification. args.views picks any of correlation | supply-chain | macro (default all three). Read-only unless persist:true.',
  phases: [
    { title: 'Enumerate', detail: 'list in-scope theses' },
    { title: 'Fingerprint', detail: 'run exposure SKILL.md per thesis, READ-ONLY (parallel)' },
    { title: 'Views', detail: 'one synthesis per requested view, from the shared fingerprints' },
    { title: 'Persist', detail: 'single-writer Research notes + optional canvas (persist:true only)' },
  ],
}

const cfg = args || {}
const STATUS = cfg.status || ['active', 'monitoring']
const MODEL = cfg.model || 'sonnet'
const LIMIT = cfg.limit || null
const ALL_VIEWS = ['correlation', 'supply-chain', 'macro']
const VIEWS = (cfg.views && cfg.views.length ? cfg.views : ALL_VIEWS).filter((v) => ALL_VIEWS.includes(v))
if (!VIEWS.length) return { error: 'no valid view requested', allowed: ALL_VIEWS }

const STR_LIST = { type: 'array', items: { type: 'string' } }
const ENUM_SCHEMA = { type: 'object', properties: { theses: { type: 'array', items: { type: 'object', properties: { ticker: { type: 'string' }, file: { type: 'string' }, company: { type: 'string' }, conviction: { type: 'string' }, sector: { type: 'string' } }, required: ['ticker', 'file'] } } }, required: ['theses'] }

const FINGERPRINT_SCHEMA = {
  type: 'object',
  properties: {
    ticker: { type: 'string' },
    upstream: STR_LIST,
    layer: { type: 'string' },
    downstream: STR_LIST,
    competitors: STR_LIST,
    bottleneck: { type: 'string' },
    spofs: STR_LIST,
    owned: STR_LIST,
    macroBets: { type: 'array', items: { type: 'object', properties: { variable: { type: 'string' }, direction: { type: 'string' }, magnitude: { type: 'string' }, horizon: { type: 'string' }, stated: { type: 'boolean' } }, required: ['variable', 'direction'] } },
    biggestUnstated: { type: 'string' },
    loadBearing: { type: 'array', items: { type: 'object', properties: { variable: { type: 'string' }, kind: { type: 'string' }, direction: { type: 'string' }, stated: { type: 'boolean' } }, required: ['variable'] } },
  },
  required: ['ticker', 'upstream', 'downstream', 'macroBets', 'loadBearing'],
}

phase('Enumerate')
const enumerated = await agent(
  `List theses in /Theses. Glob /Theses/*.md, read frontmatter, return {ticker, file (repo-relative), company, conviction, sector} for every thesis whose status is one of: ${STATUS.join(', ')}. Return all matches, no cap.`,
  { phase: 'Enumerate', schema: ENUM_SCHEMA, effort: 'low' },
)
let theses = enumerated && enumerated.theses ? enumerated.theses : []
if (LIMIT && theses.length > LIMIT) {
  log(`limit=${LIMIT}: fingerprinting ${LIMIT} of ${theses.length} theses — the views below cover a subset of the book`)
  theses = theses.slice(0, LIMIT)
}
log(`Enumerated ${theses.length} theses`)
if (!theses.length) return { error: 'no theses matched', status: STATUS }
const convictionOf = Object.fromEntries(theses.map((t) => [t.ticker, t.conviction || '?']))

phase('Fingerprint')
const fingerprints = (await parallel(theses.map((t) => () =>
  agent(
    `You are ONE of many parallel, READ-ONLY analysts. Fingerprint the exposure of a single thesis: ${t.ticker} (${t.company || ''}), file ${t.file}.
Read the skill spec at .claude/skills/exposure/SKILL.md and follow its "## Method" in full for THIS thesis, honouring its Mental Models gate. You are READ-ONLY: write NOTHING to the vault; RETURN the fingerprint as data.
Return: upstream / downstream / competitors as named entities, the company's own layer, the bottleneck holder, single points of failure (spofs), dependencies the company owns (owned), every macro bet with variable/direction/magnitude/horizon/stated, the biggestUnstated macro bet, and loadBearing (the 2-3 variables that break the thesis) with variable/kind/direction/stated.`,
    { label: `exposure:${t.ticker}`, phase: 'Fingerprint', schema: FINGERPRINT_SCHEMA, model: MODEL },
  ),
))).filter(Boolean)
log(`Fingerprinted ${fingerprints.length} of ${theses.length} theses`)
if (fingerprints.length < theses.length) log(`${theses.length - fingerprints.length} thesis fingerprint(s) failed and are absent from every view`)
if (!fingerprints.length) return { error: 'no fingerprints returned' }

const STYLE = 'Follow CLAUDE.md Writing Standards: tables over prose, lead with the number. State every finding as a hypothesis to test, not a verdict.'
const VIEW_SPECS = {
  correlation: {
    title: 'Dependency Correlation',
    data: () => fingerprints.map((f) => ({ ticker: f.ticker, conviction: convictionOf[f.ticker], vars: (f.loadBearing || []).map((d) => ({ v: d.variable, kind: d.kind, dir: d.direction, stated: d.stated })), owned: f.owned || [] })),
    ask: `Find CORRELATED BETS: groups of theses whose bull cases depend on the SAME underlying variable (same customer, same input, same technology transition, same macro driver), especially where the market treats the names as independent. Normalise variable wording (e.g. "AI datacentre capex" == "hyperscaler accelerator spend").
Produce:
1. Ranked correlated-bet clusters — each: the shared variable, the theses in it (with direction), why the coupling is non-obvious. Rank by cluster size x conviction.
2. Concentration flags — the 3 variables the largest share of the book rides on.
3. Natural hedges — pairs depending on the SAME variable in OPPOSITE directions.`,
  },
  'supply-chain': {
    title: 'Supply Chain Map',
    data: () => fingerprints.map((f) => ({ ticker: f.ticker, conviction: convictionOf[f.ticker], upstream: f.upstream || [], layer: f.layer, downstream: f.downstream || [], competitors: f.competitors || [], bottleneck: f.bottleneck, spofs: f.spofs || [] })),
    ask: `Stitch these into ONE portfolio supply-chain picture. Produce:
1. Shared-node map — suppliers, customers or bottleneck holders that appear across MULTIPLE theses (name the node and the theses touching it). These are hidden couplings.
2. Cross-thesis single points of failure — one entity whose disruption hits 2+ positions. Rank by number of theses and their conviction.
3. Pricing-power ledger — per shared node, who holds pricing power and its trajectory.
Lead with the most-shared node.`,
  },
  macro: {
    title: 'Macro Exposure',
    data: () => fingerprints.map((f) => ({ ticker: f.ticker, conviction: convictionOf[f.ticker], bets: (f.macroBets || []).map((b) => ({ v: b.variable, dir: b.direction, mag: b.magnitude, stated: b.stated })), unstated: f.biggestUnstated })),
    ask: `Aggregate into a macro-CONCENTRATION view. Normalise variable wording. Produce:
1. Ranked concentration table — macro variable | # theses | conviction-weighted exposure (high=3 / medium=2 / low=1) | net direction (all the same way, or offsetting?). Lead with the variable the book is most concentrated in.
2. The single largest UNHEDGED bet — the variable where the most conviction rides the same direction with no offsetting position.
3. Hidden bets — variables that appear mostly as unstated across theses (exposures the book runs without naming them).`,
  },
}

phase('Views')
const built = (await parallel(VIEWS.map((v) => () => {
  const spec = VIEW_SPECS[v]
  const data = spec.data()
  return agent(
    `You are given the exposure fingerprints of ${data.length} theses (JSON), reduced to the fields this view needs:
${JSON.stringify(data, null, 2)}

${spec.ask}
${STYLE}`,
    { label: `view:${v}`, phase: 'Views', model: cfg.model || 'opus', effort: 'high' },
  ).then((report) => (report ? { view: v, title: spec.title, report } : null))
}))).filter(Boolean)
if (built.length < VIEWS.length) log(`${VIEWS.length - built.length} requested view(s) failed to build`)

const persisted = []
if (cfg.persist && built.length) {
  phase('Persist')
  const res = await agent(
    `You are the SOLE writer. Persist the portfolio exposure analysis below. Get today's date via \`date +%F\`.
Write ONE Research note per view, at "Research/<date> - Portfolio - <Title> - synthesis.md" using each view's Title. Frontmatter for each: date, tags [research, portfolio, synthesis], status: draft, sector: Portfolio, ticker: PORTFOLIO, source: portfolio-exposure workflow, source_type: synthesis, propagated_to: []. Body sections in order: ## Thesis Delta, ## Summary, ## Evidence, ## Contradiction Check — put the view's tables under Evidence, and under Contradiction Check state the strongest reason the finding could be an artefact (normalised wording merging distinct variables, a fingerprint that failed, a sample smaller than the book).
${built.some((b) => b.view === 'supply-chain') && cfg.canvas !== false ? 'For the Supply Chain Map view ONLY, if you can produce valid Obsidian Canvas JSON, ALSO write "Canvas/Portfolio Supply Chain <date>.canvas" with nodes for the shared entities and edges to the theses touching them. If unsure of the schema, skip the canvas rather than write malformed JSON.' : ''}
Do not modify any thesis, sector or macro note.
Views (JSON):
${JSON.stringify(built, null, 2)}
Report the exact path(s) written.`,
    { phase: 'Persist', model: cfg.model || 'opus' },
  )
  persisted.push(res)
}

return { fingerprinted: fingerprints.length, of: theses.length, views: built, persistedPaths: persisted }
