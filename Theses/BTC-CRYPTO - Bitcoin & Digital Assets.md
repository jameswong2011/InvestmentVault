---
publish: true
date: 2026-04-15
tags: [thesis, crypto, bitcoin, ethereum, stablecoins, quantum-risk, macro, digital-assets]
status: active
conviction: medium
sector: Blockchain & Stablecoins
ticker: BTC-CRYPTO
asset_class: commodity/currency
fmp_symbol: BTCUSD
key_metrics_last_refreshed: 2026-12-31
---

# Bitcoin & Digital Assets — Structural Supply Deficit Meets Institutional Adoption Inflection

## Summary

9 December 2026. The manager opened the Full Bitcoin short because reported cryptographic weaknesses could undermine confidence in ownership and induce holders to sell gradually ([[Portfolio Snapshot/05-12-2026]], Trades). That is a confidence thesis, distinct from the earlier long case that scarce issuance and institutional access support durable demand. No entry price is disclosed; $44,315 in the snapshot and $47,748 in the later holdings table are marks, not fills. ETF redemptions and weaker treasury-company financing could accelerate a loss of confidence, but neither was the manager’s stated reason for entry.

## Key Non-consensus Insights

- **The four-year halving cycle is dead, replaced by a structural demand-supply regime with no commodity analogue.** ETFs absorb ~1,200 BTC/day against new issuance of ~450 BTC/day, a sustained 2.7:1 demand-to-supply ratio unprecedented in any commodity market. Over 1.3M BTC (~6% of total supply) are locked in ETFs and corporate treasuries (Strategy alone holds 713,502 BTC). Bitcoin's price dynamics are now driven by macro-correlated institutional flows rather than miner economics, yet the market still prices halving-cycle mean reversion risk when the structural buyer base is qualitatively different from any prior cycle.

- **Stablecoins remain a crypto use case while simultaneously rebuilding global payments infrastructure AND serving as a US geopolitical weapon against BRICS de-dollarisation.** $318.6B market cap, $33T annual transaction volume (2025), $52.9T cumulative settlement rivaling Visa+Mastercard combined. GENIUS Act (signed July 2025) provides the first federal framework; CLARITY Act (advancing April 2026) establishes CFTC jurisdiction over digital commodity spot markets. ~66% of global stablecoin supply is held by individuals in emerging markets; 71% of Latin American respondents use stablecoins for cross-border payments. Visa expanded USDC settlement pilots; Mastercard announced end-to-end stablecoin acceptance in 2026. Ethereum and Solana are becoming settlement layers for a parallel global payments system.

- **The quantum computing threat is a feature rather than a bug: it creates a multi-year upgrade catalyst and a new competitive axis that advantages certain chains over others.** Bernstein concludes Bitcoin has a 3-5 year window to transition to post-quantum cryptography. ECDSA signing is vulnerable (Shor's algorithm) but SHA-256 mining remains safe. BIP 360 and Bitcoin Quantum Core Release 0.2 (NIST-approved ML-DSA) are already underway; Algorand and Solana are testing lattice-based signatures on testnets. Chains implementing post-quantum cryptography first will attract institutional capital requiring security guarantees. ~20% of BTC in vulnerable exposed-key addresses (including Satoshi's estimated 1M+ BTC) may become permanently unspendable, further tightening effective supply.

- **Nation-state adoption has crossed the Rubicon: 27 countries now have Bitcoin exposure, and sovereign demand is a new structural bid that didn't exist in any prior cycle.** US Strategic Bitcoin Reserve, El Salvador's 6,000+ BTC treasury, Abu Dhabi's Mubadala tripling Bitcoin ETF exposure to $436M, 13 countries with proposed reserve legislation. As more sovereigns adopt Bitcoin, game-theoretic pressure on remaining sovereigns intensifies: a demand vector operating on geopolitical timescales (decades) rather than market cycles (quarters).

- **Ethereum's "value capture problem" is temporary and misunderstood: the L2 scaling strategy is building the pipes for a $16T tokenised asset market.** L2 migration collapsed mainnet fee revenue from ~$100M/month to <$15M/month (+0.22% inflation), but tokenised RWA on Ethereum has reached $7.5B (59% market share) with BlackRock's BUIDL alone exceeding $1B AUM. 30.4% of ETH supply staked, 72% either staked or locked in smart contracts; institutional demand-to-supply ratio reached 32:1 in mid-2025. Pectra and Fusaka upgrades (PeerDAS, 8x capacity expansion) set the stage for blob fee revenue to scale with L2 adoption.

## Outstanding Questions

- **Can Bitcoin's governance achieve consensus on post-quantum cryptography within the 3-5 year CRQC window?** Bitcoin's upgrade process is deliberately slow (Taproot took years). Post-quantum signatures (ML-DSA, SPHINCS+) are larger than ECDSA, creating block size and fee implications. ~$300B+ in vulnerable exposed-key addresses creates urgency. Ethereum targets quantum readiness by 2028; Bitcoin's pace is uncertain.

- **Will the CLARITY Act pass before the November 2026 midterms?** Senator Lummis has warned failure would freeze crypto legislation for years. Primary obstacle: disagreement over stablecoin yield restrictions. Passage grants CFTC jurisdiction over digital commodity spot markets; failure risks US losing regulatory leadership to MiCA and Asia.

- **Is the GENIUS Act yield prohibition economically enforceable, or will DeFi wrappers route around it?** Ethena's sUSDe, Ondo's USDY, and Pendle's yield tokenisation already offer USD-denominated yield outside GENIUS Act scope. Regulatory crackdown kills a major use case; non-enforcement validates "regulatory arbitrage as a feature."

- **Does Ethereum's L2 scaling strategy permanently impair L1 value accrual?** L2s process 92% of ecosystem transactions, collapsing mainnet fee revenue from ~$100M/month to <$15M/month. Full danksharding targets 100K+ TPS but may not generate sufficient L1 fees if L2s continue capturing execution revenue. Key metric: blob fee revenue growth relative to validator issuance costs.

- **How does the macro environment affect crypto's correlation to traditional risk assets?** Bitcoin's equity correlation has fluctuated between 0.3-0.7 over two years. A sustained risk-off environment could trigger institutional selling alongside equities despite the "digital gold" narrative. Aggressive Fed cuts would benefit crypto through both liquidity expansion and relative yield attractiveness.

- **Does Strategy's 713,502 BTC position and complex capital stack become a forced liquidation risk in a downturn?** The "42/42 Plan" finances BTC accumulation through layered preferred stock (STRF/STRC/STRK/STRD) with varying seniority and dividend obligations. A 40%+ BTC drawdown could trigger covenant violations, forcing sales that accelerate the decline. This single-entity concentration risk has no precedent in commodity markets.

- **Will Solana's institutional adoption narrow the "legitimacy gap" with Ethereum?** Solana ETFs launched with $1B+ AUM and Morgan Stanley filed for a Solana Trust. But Ethereum's 700,000+ validators versus Solana's ~1,700 represents an order-of-magnitude decentralization gap that institutional risk committees may weigh heavily.

- **Can AI/DePIN tokens sustain their narratives, or are they 2026's equivalent of 2021's metaverse tokens?** TAO, RNDR, and GRASS have rallied on AI narrative, but on-chain revenue remains thin relative to market caps. AI compute demand may be better served by centralized providers (AWS, Azure, NVIDIA) than decentralized networks with coordination overhead.

## Protocol Architecture & Value Accrual

*Adapted from Business Model & Product Description for commodity/currency analysis.*

### Bitcoin (BTC) — Digital Scarcity as a Monetary Primitive

Bitcoin's value proposition is architecturally simple and deliberately constrained. The protocol enforces a fixed supply cap of 21 million coins via a deterministic issuance schedule that halves every ~210,000 blocks (~4 years). Post-April 2024 halving, daily issuance is ~450 BTC (~$41M/day at $91K), with 94% of total supply already mined. Value accrues to BTC holders through supply scarcity rather than cash flow, making it analogous to gold rather than an equity or bond.

**The analogy that captures Bitcoin's positioning is digital gold with programmable settlement.** Like gold, Bitcoin has no issuer, no counterparty risk, and a supply that cannot be inflated by policy. Unlike gold, Bitcoin is perfectly divisible, instantly transferable globally, verifiably scarce (any node can audit total supply), and programmable (Lightning Network, atomic swaps). The stock-to-flow ratio post-halving (~120) exceeds gold's (~60), making Bitcoin mathematically scarcer.

**Revenue/value model**: Bitcoin generates no protocol-level revenue in the traditional sense. Miners earn block rewards (currently 3.125 BTC/block) plus transaction fees. Long-term sustainability depends on transaction fee revenue replacing diminishing block rewards, a transition that is still decades away but represents the core economic experiment of the protocol.

**Network security budget**: At ~$91K BTC price, the annualised security budget (block rewards + fees) is approximately $15-16B, making Bitcoin the most expensive network to attack by orders of magnitude. Hash rate has reached all-time highs, with mining increasingly powered by stranded energy and renewables.

### Ethereum (ETH) — The Global Settlement Layer

| Aspect | Description |
|---|---|
| **Function** | Yield-bearing infrastructure asset (not store of value); proof-of-stake consensus pays holders 3.6-4.8% annual staking yield for securing the network |
| **Analogy** | Cloud computing platform of decentralised finance: ETH is both fuel (gas) and collateral (staking). Unlike AWS, compute is globally distributed, censorship-resistant, and programmable by anyone |
| **Value accrual mechanism** | EIP-1559 fee burn destroys base fees during high network activity. Net Supply Change = Validator Issuance – Fee Burn |
| **Net issuance regime** | Slightly inflationary (+0.22% annualised) in current L2-dominated environment; deflationary ("ultrasound money") when L1 activity is high |

**Revenue segmentation (novel heuristic)**:
| Revenue Stream | Current Scale | Growth Trajectory |
|---|---|---|
| **L1 Transaction Fees** | ~$15M/month (down from $100M+) | Declining as L2s absorb activity |
| **Blob Data Fees** (L2 settlement) | Nascent (~$2-5M/month) | Scaling with L2 adoption; 8x capacity via Fusaka |
| **Staking Yield** (validator rewards) | ~$5.5B annualised at 3.6% on 36.8M staked ETH | Stable; grows with ETH price and stake rate |
| **MEV (Maximal Extractable Value)** | ~$500M-1B annually | Growing with DeFi complexity |

> [!tip] 2026-04-25 → Addressed 2026-04-25
> **Prompt:** *Make the above into a table.*
>
> **Response:** Converted the function/analogy/value-accrual/net-issuance prose paragraphs into a Key Characteristics table above the existing Revenue Segmentation table. Editorial-only change — no thesis content modified. See §Protocol Architecture & Value Accrual → Ethereum (ETH) — The Global Settlement Layer.

**Layer 2 ecosystem**: Ethereum's modular scaling strategy delegates execution to L2s (Arbitrum, Optimism, Base, zkSync, Starknet) while retaining settlement and data availability on L1. This creates a "hub-and-spoke" architecture where Ethereum L1 functions as the supreme court (final settlement) and L2s function as local courts (fast execution). L2s process 92% of ecosystem transactions (11.35M daily vs L1's 1.15M).

### Stablecoin Infrastructure

Stablecoins represent the most commercially successful blockchain application, with a $318.6B market cap and $33T in 2025 transaction volume. The value chain:

| Layer | Key Players | Economics |
|---|---|---|
| **Issuance** | Tether ($187B USDT), Circle ($75B USDC), PayPal (PYUSD), Ethena (USDe) | Reserve yield on backing assets (~4-5% on T-bills); GENIUS Act mandates 1:1 backing |
| **Settlement** | Ethereum (60% of stablecoin supply), Tron (USDT-dominant), Solana (USDC-dominant on L2) | Network fees; validator/staker revenue |
| **Distribution** | Coinbase (Base L2), Stripe, Shopify, Visa | Transaction processing fees; merchant rebates |
| **Yield Wrappers** | Ondo (USDY), Ethena (sUSDe), Pendle (yield tokenisation), MakerDAO (sUSDS) | Spread between stablecoin backing yields and user payouts |

## Supply & Demand Dynamics

### Bitcoin Supply Architecture

| Supply Metric | Value | Significance |
|---|---|---|
| **Total Supply Cap** | 21,000,000 BTC | Hard-coded; 94% already mined |
| **Circulating Supply** | ~19.85M BTC | ~150K new BTC mined annually post-halving |
| **Daily New Issuance** | ~450 BTC (~$41M/day) | Halved from 900 BTC in April 2024 |
| **Annual Inflation Rate** | ~0.85% | Lowest in Bitcoin's history; halves again ~2028 |
| **ETF Holdings** | ~1.3M BTC in ETFs + corporate treasuries | 6.5% of supply locked in institutional vehicles |
| **Lost/Dormant Coins** | Estimated 3-4M BTC (inc. Satoshi's ~1M) | Permanently reduces effective circulating supply |
| **Exchange Balances** | Multi-year lows (~2.3M BTC) | Declining exchange supply = reduced selling pressure |

### Institutional Demand Vectors

| Demand Source | Scale | Pace |
|---|---|---|
| **Spot Bitcoin ETFs** | $150B+ AUM; $56.9B cumulative net inflows since Jan 2024 | ~$230M daily average inflows (Q1 2026) |
| **Strategy (MicroStrategy)** | 713,502 BTC ($33.1B cost basis) | "42/42 Plan": $42B equity + $42B debt for BTC |
| **Corporate Treasuries** | Growing; multiple public companies adding BTC | Tesla, Block, Marathon, others |
| **Sovereign Entities** | 27 countries with exposure; US Strategic Reserve, El Salvador (6,000+ BTC), Abu Dhabi ($436M+ via ETF) | 13 countries with proposed reserve legislation |
| **Spot ETF Demand vs Supply** | ETFs purchase >100% of all new BTC issuance | Bitwise projects 2026 ETF purchases exceed total mining output |

**The critical dynamic**: ETFs alone absorb ~1,200 BTC/day against ~450 BTC/day new supply. This 2.7:1 demand-to-supply ratio is unprecedented in any asset class. In traditional commodity markets (gold, oil), supply responds to price: higher prices incentivise more production. Bitcoin's supply is inelastic by design: higher prices cannot produce more BTC. This inelasticity means that sustained institutional demand creates a structural squeeze with no equilibrium mechanism other than price appreciation.

### Ethereum Supply Dynamics

| Supply Metric | Value |
|---|---|
| **Circulating Supply** | ~121.5M ETH |
| **Staked ETH** | 36.8M ETH (30.4% of supply) |
| **Locked in Smart Contracts** | 72% of supply staked or locked |
| **Net Issuance** | Slightly inflationary (+0.22% QoQ, Q3 2025) |
| **ETF Holdings** | $27.63B AUM (Q3 2025); demand-to-supply ratio 32:1 |
| **Corporate Treasuries** | ~1.0M ETH (0.83% of supply) |

## Market Structure & Competitive Landscape

### Layer 1 Network Comparison

| Factor | Bitcoin | Ethereum (L1+L2) | Solana | Tron |
|---|---|---|---|---|
| **Primary Function** | Store of Value / Settlement | Programmable Settlement / DeFi | High-Speed Execution / Consumer | Stablecoin Transfers |
| **Market Cap** | ~$1.38T | ~$240B (ETH) | ~$47B | ~$20B |
| **Validators/Miners** | ~1M+ (mining nodes) | 700,000+ validators | ~1,700 validators | 27 Super Representatives |
| **Daily Transactions** | ~350K (L1) | 12.5M (L1+L2) | 50M+ | 8M+ |
| **DeFi TVL** | ~$5B (via wrapped BTC) | $115B (L1 only) | ~$9B | ~$8B |
| **Stablecoin Supply Hosted** | N/A | $167B (52% global) | $14B | $78B |
| **Developer Count** | ~11,000 | ~31,800 | ~17,700 | ~1,500 |
| **Consensus** | Proof-of-Work | Proof-of-Stake | Proof-of-Stake/History | Delegated PoS |
| **Post-Quantum Progress** | BIP 360 proposed; Bitcoin Quantum Core 0.2 | Target 2028; "Fort Mode" roadmap | Active testnet testing | Minimal |

### Stablecoin Market Structure

| Stablecoin | Market Cap | Settlement Volume (2025) | Primary Chain | Regulatory Status |
|---|---|---|---|---|
| **USDT (Tether)** | $187B | $13.3T | Ethereum, Tron | Unregulated; MiCA non-compliant |
| **USDC (Circle)** | $75B | $18.3T | Ethereum, Base (L2) | GENIUS Act compliant; SEC-registered reserves |
| **DAI/USDS (MakerDAO/Sky)** | ~$8B | N/A | Ethereum | Decentralised; algorithmic backing |
| **USDe (Ethena)** | ~$5B | N/A | Ethereum | Synthetic; not a "payment stablecoin" under GENIUS |
| **PYUSD (PayPal)** | ~$1B | N/A | Ethereum, Solana | Regulated issuer; GENIUS Act pathway |
| **RLUSD (Ripple)** | ~$500M | N/A | XRP Ledger, Ethereum | Regulated; institutional focus |

### Competitive Dynamics: Key Battlegrounds

1. **Settlement Layer Wars (ETH vs SOL vs L2s)**: Ethereum dominates high-value institutional settlement (71% DeFi TVL, 80% tokenised RWAs) but Solana wins high-frequency consumer applications (50-81% DEX volume). The question is whether these remain complementary niches or converge into direct competition as Solana courts institutions (ETFs, Apollo's ACRED) and Ethereum L2s pursue retail UX.

2. **Stablecoin Supremacy**: USDC has outpaced USDT growth for two consecutive years (73% vs 36% in 2025), driven by regulatory compliance advantages post-GENIUS Act. Circle's structural vulnerability (99% revenue from reserve interest, $908M paid to Coinbase) creates an opening for Stripe (via Bridge acquisition) and Coinbase (via direct issuance) to disintermediate Circle.

3. **Oracle & Infrastructure**: Chainlink (LINK) processes $18B/month in cross-chain volume and is embedded in JPMorgan/UBS settlement pilots. This "middleware" position, essential infrastructure that multiple chains and institutions depend on, creates a toll-road economic model similar to rating agencies or index providers.

## Regulatory Landscape

### GENIUS Act (Signed July 2025)
- **What it does**: First federal framework for "payment stablecoins" in the US. Requires 1:1 backing by USD or low-risk assets. Only permitted issuers may issue stablecoins for US persons. Payment stablecoins explicitly not securities.
- **Implementation status**: Treasury proceeding toward final rules by July 2026. FDIC comment period extended to May 2026. OCC proposed rulemaking published.
- **Key tension**: Section 4(a)(11) prohibits yield on payment stablecoins. This creates a grey area for revenue-sharing (Circle-Coinbase arrangement under scrutiny) and benefits DeFi yield wrappers (Ethena, Ondo, Pendle) that sit outside the Act's scope.

### CLARITY Act (Advancing — Senate, April 2026)
- **What it does**: Grants CFTC "exclusive jurisdiction" over digital commodity spot markets. Maintains SEC jurisdiction over investment contract assets. Creates clear taxonomy for when a digital asset is a commodity vs. security.
- **Status**: Passed House (294-134, July 2025). Senate negotiations ongoing; primary obstacle is stablecoin yield restrictions. White House crypto adviser Witt confirming "other hurdles being cleared" (April 13, 2026).
- **Risk**: If not passed before November 2026 midterms, Senator Lummis warns it could be delayed until 2030.
- **Impact**: Passage would be the most significant crypto regulatory event since the GENIUS Act. It removes the SEC's "regulation by enforcement" approach and provides the clarity institutional allocators need to deploy capital at scale.

### Global Regulatory Landscape
- **EU MiCA**: Fully operational; mandates stablecoin licensing. Benefits compliant issuers (Circle USDC) over non-compliant ones (Tether USDT, which has been delisted from European exchanges).
- **Asia**: Singapore (MAS) leading with Project Guardian pilots. Hong Kong SFC licensing crypto exchanges. Japan allowing stablecoin issuance by registered banks.
- **IMF**: Hosted quantum risk discussions (April 8, 2026) focused on digital currency frameworks.

## Key Metrics

**9 December review.** [BTC-USD price history](https://finance.yahoo.com/quote/BTC-USD/history/): USD 47,411.83 indicative on the 8 December UTC bar (not an entry price or a completed UTC close).

Earlier estimates and scenario inputs below retain their stated periods; they were not all rebased to this quote.


| Metric | Bitcoin (BTC) | Ethereum (ETH) | Solana (SOL) | Notes |
|---|---|---|---|---|
| **Price** | ~$48992.51 | ~$1,800 (est.) |
| **Market Cap** | ~$0.99T | ~$240B |
| **Supply Cap** | 21M (fixed) | Uncapped (net deflationary target) | Uncapped (~570M circulating) | BTC's fixed cap is unique |
| **Annual Inflation** | 0.85% | ~0.22% (net) | ~5-6% | Post-Merge ETH lowest inflation |
| **Staking Yield** | N/A (PoW) | 3.6-4.8% | ~6-7% | ETH yield competitive with declining rates |
| **ETF AUM** | $150B+ | $27.6B | $1B+ | SOL ETFs nascent (late 2025 launch) |
| **DeFi TVL** | ~$5B (wrapped) | $115B | $9B | ETH dominance persistent |
| **Active Developers** | ~11,000 | ~31,800 | ~17,700 | ETH retains developer crown |
| **Hash Rate / Validators** | ATH hash rate | 700K+ validators | 1,700 validators | Decentralisation gradient |
| **Daily Transactions** | ~350K | 12.5M (L1+L2) | 50M+ | Solana throughput dominance |
| **YTD Performance** | Volatile; range $80K-$100K | Underperforming BTC | Down ~40% from highs | Altcoin compression ongoing |

## Management and culture

Hypothesis: Inert on [[Lens - Management and Culture]]: Gate 1 fails: BTC-CRYPTO is a protocol/commodity, not an operating company, so there is no organisation to grade. Gate 2 is moot. [MC-2]–[MC-7] (incentives, hop count, mission, talent gravity, entropy, org form) have no issuer, CEO, headcount, or proxy to attach to; BIP/miner/node governance is a political process, not a firm. [MC-6]/[G-10] corporate entropy and new-venture-destruction base rates do not apply. Grade on other models.

## Altcoin Beneficiaries: Tokens Positioned for Structural Tailwinds

*This section identifies specific tokens beyond BTC/ETH that benefit from the macro themes driving this thesis.*

### Tier 1: Direct Regulatory & Infrastructure Beneficiaries

| Token | Ticker | Market Cap | Thesis |
|---|---|---|---|
| **Solana** | SOL | ~$47B | Highest-throughput L1 with institutional validation (ETFs, Apollo's ACRED, Visa settlement pilots). Firedancer client upgrade targeting massive throughput gains. RWA market growing 218% in 2025. Post-quantum testnet active. Risk: 1,700 validators vs Ethereum's 700K. |
| **Chainlink** | LINK | ~$6.5B | De facto oracle standard processing $18B/month cross-chain. JPMorgan and UBS running active settlement pilots on Chainlink. Grayscale's first LINK ETF attracted $41M day-one inflows. CCIP protocol is essential middleware for tokenised assets. Risk: token value accrual unclear relative to protocol usage. |
| **Ondo Finance** | ONDO | ~$2-3B | Leading tokenised Treasury product (USDY, OUSG) with $248M on Solana alone. Directly benefits from GENIUS Act's stablecoin framework: tokenised yield wrappers sit outside the Act's yield prohibition. Positioned as "Treasury bills on-chain" for institutional DeFi. Risk: regulatory classification uncertainty; TradFi competitors (BlackRock BUIDL). |

### Tier 2: AI, DePIN & Compute Infrastructure

| Token | Ticker | Market Cap | Thesis |
|---|---|---|---|
| **Bittensor** | TAO | ~$3.5B | Decentralised AI network with 128+ active subnets. Pending Grayscale ETF. Strongest institutional momentum in AI crypto sector (+47% YTD). Risk: decentralised AI compute may not compete with hyperscaler economics. |
| **Render Network** | RNDR | ~$1.5B | $38M monthly revenue (Jan 2026), #2 DePIN project globally. Governance approved 60,000 GPU integration. Provides decentralised GPU compute for AI/3D rendering. Risk: NVIDIA dominance in GPU supply chain; centralised alternatives (CoreWeave) scaling faster. |
| **Grass** | GRASS | ~$500M | DePIN data network paying users for unused bandwidth to curate AI training data. Rallied 28% in single session (March 2026). Novel data marketplace model. Risk: regulatory scrutiny on data scraping; early-stage revenue. |

### Tier 3: Layer 2 & DeFi Ecosystem

| Token | Ticker | Market Cap | Thesis |
|---|---|---|---|
| **Arbitrum** | ARB | ~$680M | Largest Ethereum L2 by institutional deployment (Robinhood, Franklin Templeton, WisdomTree tokenised assets). 2.1B+ lifetime transactions. "Everywhere Initiative" targeting default settlement layer for institutional finance. Risk: compressed at $0.11; dilution from token unlocks; competition from Base (no token). |
| **Ethena** | ENA | ~$1-2B | Synthetic dollar protocol (USDe) offering yield outside GENIUS Act scope via delta-neutral hedging. Benefits directly from the stablecoin yield prohibition: captures demand that regulated issuers cannot serve. Risk: complex derivative structure; potential regulatory reclassification. |
| **Pendle** | PENDLE | ~$500M-1B | Yield tokenisation protocol allowing users to trade future yield. Benefits from the bifurcation between non-yielding GENIUS-compliant stablecoins and yield-seeking capital. Risk: DeFi complexity limits addressable market. |

### Tier 4: Emerging / Higher-Risk

| Token | Ticker | Thesis |
|---|---|---|
| **Sui** | SUI (~$0.95) | Move-language L1 with CME futures launching May 2026. High-performance architecture for gaming/consumer apps. Risk: early-stage ecosystem; many Move-based competitors (Aptos). |
| **Celestia** | TIA | Modular data availability layer used by multiple rollups. Benefits from Ethereum's modular scaling roadmap. Risk: Ethereum's own danksharding may reduce demand for external DA. |
| **Avalanche** | AVAX | Enterprise-focused L1 with Deloitte, AWS partnerships. Customisable subnet architecture for institutional use cases. CME futures launching alongside Sui. Risk: struggling for narrative differentiation vs Ethereum L2s and Solana. |

## Quantum Risk Assessment

The [5 December joint statement from Anthropic and OpenAI](https://openai.com/index/joint-statement-recent-advances-cryptography/) says unreleased models independently exposed longstanding mathematical weaknesses in some internet cryptography; both labs say there is no immediate public threat, NIST’s post-quantum standards are unaffected and the findings are unrelated to Anthropic’s lattice papers. The statement does not identify Bitcoin’s transaction-signature system as affected or report a forged signature, compromised wallet or failure of the mining protocol. A deterioration in confidence can precede protocol failure, but neither that technical failure nor the manager’s expected capitulation follows from the statement.

For the short, evidence in favour would be custodians restricting ordinary BTC handling or insurers withdrawing cover because of a documented Bitcoin-specific concern, followed by sustained coin outflows; an industry-wide migration conducted without loss of custody confidence, together with renewed institutional purchases, would weaken the premise. For the original long case, a credible migration path and uptake by wallets and custodians matter more than publication of a proposal. The scenarios below concern future quantum capability and should not be read as a timeline supplied by the two labs.

### Timeline & Threat Vectors

| Threat | Mechanism | Timeline | Severity |
|---|---|---|---|
| **ECDSA Key Extraction** | Shor's algorithm recovers private keys from exposed public keys | 5-15 years (consensus); some estimates 2029-2032 | **Critical**: affects all chains using ECDSA (BTC, ETH, SOL) |
| **SHA-256 Mining Attack** | Grover's algorithm provides quadratic speedup for hash preimages | 20-30+ years; requires "star-level energy" | **Low**: 2^128 operations remains infeasible |
| **Transaction Interception** | Quantum attacker derives key from public key exposed during broadcast | Coincident with ECDSA break | **High**: affects all pending transactions |
| **Dormant Wallet Theft** | ~3-4M BTC in exposed-key addresses (including Satoshi's) | First target when CRQC arrives | **Market-moving**: $300B+ at risk |

### Mitigation Progress by Chain

| Chain | Status | Key Initiatives |
|---|---|---|
| **Bitcoin** | Early-stage | BIP 360 (remove on-chain public keys), Bitcoin Quantum Core 0.2 (ML-DSA signatures), commit/reveal scheme for mempool protection |
| **Ethereum** | Active roadmap | "Fort Mode" in Lean Ethereum roadmap; targets quantum-readiness by 2028; Kohaku SDK for privacy; zkEVM integration |
| **Solana** | Testnet active | Lattice-based signature testing; high-throughput architecture facilitates faster transition |
| **Algorand** | Production-ready | First L1 to add post-quantum protection without performance degradation |

### Investment Implications

The quantum transition creates three investable dynamics:
1. **Quantum-resistant chains gain institutional premium**: Algorand, Solana (if first to deploy), and Ethereum (if it meets 2028 target) attract capital from risk-averse institutions.
2. **Effective supply tightening**: If Satoshi's ~1M BTC and other dormant coins in vulnerable addresses become permanently unspendable, effective BTC supply drops by ~5-15%, a structurally bullish development.
3. **Post-quantum security industry**: Companies like BTQ Technologies and projects like QRL (Quantum Resistant Ledger) may benefit, though these remain speculative.
### Classical AI-Discovered ECC Weaknesses (Updated 2027-01-02)

On 30 December 2026, five US federal agencies (including NSA, CISA, and NIST) confirmed AI-discovered weaknesses in public-key cryptography, urging immediate mitigation for DSA, deprecated DH (IKE groups 22-24), and ECC pairing-based cryptography, and a quick transition off prime-field elliptic curves except P-384 and P-521 ([web: nsa.gov]). This narrows the prior question of affected curves and challenges the assumption that Bitcoin has a multi-year window governed solely by CRQC arrival, though secp256k1 is not explicitly named and agencies state the threat is not yet immediate and widespread ([[Research/2027-01-02 - NET PANW BTC ANT - US Agencies Confirm AI Discovered Public-Key Cryptography Weaknesses - news]]).

## Bull Case

The old $120K–150K bull range is an upside stress for the short: from the $47,748 holdings mark it implies roughly +151% to +214% in Bitcoin, before borrow, financing or path-dependent margin calls. Bitcoin has no issuer cash flow to capitalise; the stronger long case needs persistent net acquisition rather than an increase in the dollar value of coins already held.

- **Bitcoin reaches $120K-$150K by late 2026**: ETF demand continues absorbing >100% of new supply. Fed cuts 100bps, rotating capital from money markets into digital assets. CLARITY Act passes, providing institutional green light. Sovereign adoption accelerates (5+ new countries announce reserves). Strategy completes $42B equity raise and continues buying.
- **Ethereum reprices to $3,500-5,000**: Staking ETF approval unlocks yield-seeking institutional capital. Blob fee revenue inflects as L2 adoption scales. RWA tokenisation market doubles to $100B+ on Ethereum. Pectra/Fusaka upgrades restore deflationary dynamics.
- **Stablecoin market reaches $500B**: GENIUS Act implementation drives bank-issued stablecoins. Cross-border payment adoption in emerging markets accelerates. Visa/Mastercard integration normalises stablecoin rails.
- **Solana establishes as #2 institutional chain**: Firedancer upgrade delivers order-of-magnitude throughput improvement. ETF complex reaches $10B+ AUM. Apollo and other TradFi players deploy tokenised assets.

## Bear Case

A falling fund NAV is insufficient evidence of selling. [BlackRock’s IBIT holdings and shares outstanding](https://www.blackrock.com/us/individual/products/333011/BTC/ishares-bitcoin-trust) separate coin quantity and share creations from price; compare across funds, alongside corporate purchases funded from operating cash versus capital markets. A rebound with sustained net creations while treasury-company financing stays difficult would challenge this short explanation even if the old long target is never reached.

- **Macro downturn triggers 40-60% drawdown**: Iran conflict escalation, tariff war intensification, or credit event triggers risk-off cascade. Bitcoin's correlation to equities increases. Strategy faces covenant violations, forcing BTC sales. ETF outflows accelerate.
- **Regulatory reversal or CLARITY Act failure**: CLARITY Act fails to pass before midterms. New SEC leadership reverts to enforcement-based regulation. Stablecoin yield crackdown kills DeFi innovation in US.
- **Quantum breakthrough arrives sooner than expected**: Google or state-sponsored quantum programme achieves CRQC capability by 2028-2029, before Bitcoin completes post-quantum upgrade. Confidence crisis triggers sell-off despite eventual mitigation.
- **Ethereum value leakage becomes permanent**: L2s capture all economic value. Blob fee revenue never materialises at scale. ETH becomes a "security utility token" without compelling value accrual, trading at a persistent discount to Solana.
- **Stablecoin Tether collapse**: Tether's $187B USDT remains unaudited and GENIUS Act non-compliant. A bank run or regulatory enforcement action could trigger a crypto-wide liquidity crisis, as USDT underpins most trading pairs globally.
- **Q4 2026 stablecoin liquidity contraction & Tether buffer erosion (added 2027-01-02):** Total stablecoin supply fell -$24.2B (-8.0%) in Q4 2026 to $278.6B ([web: defillama.com]; USDT -$14.4B to $169.5B, USDC -$5.6B to $69.0B), showing GENIUS Act milestones did not reverse trading-collateral redemptions, though December contraction slowed sharply to -$1.8B (-0.6%). CoinDesk estimates Tether's reserve buffer narrowed from $7.95B (Q3 attestation) toward ~$2B ([1×: CoinDesk]) after BTC and gold declines ([[Research/2027-01-02 - BTC - Q4 2026 Stablecoin Market Report Supply Down 8 Percent to 278.6B - news]]).
- **Higher-for-longer real yields (added 2027-01-02):** US 10Y Treasury closed 2026 at 5.2% (highest since 1999) with 10Y TIPS real yield near 3% and traders pricing >=2 more 25bp Fed hikes by mid-2027 ([web: arcamax.com]), raising the opportunity cost of non-yielding BTC and tightening capital-markets funding for BTC treasury vehicles ([[Research/2027-01-02 - NBIS BTC ANT NET - US Treasury Benchmark Ends the Year at Highest Level Since 1999 - news]]).

## Catalysts

There is no formal conviction-trigger section in this note. Discriminate the manager’s confidence thesis from forced selling: watch custody and insurance terms, independent Bitcoin-specific validation or rebuttal, actual adoption of protective changes and net creations measured in coins. A falling dollar NAV alone tests none of them. No complete current multi-fund flow series or cost basis was verified; the old late-2026 price target and pre-midterm legislative calendar below are historical scenarios.

| Catalyst | Timeline | Impact |
|---|---|---|
| **CLARITY Act Senate vote** | Before Nov 2026 midterms | High: establishes comprehensive US crypto regulatory framework |
| **GENIUS Act final rules (Treasury)** | July 2026 | High: implementation details determine stablecoin market structure |
| **Fed rate cuts** | Projected 100bps through 2026 | Medium-High: rotates capital from $7T money markets into crypto |
| **Ethereum staking ETF approval** | 2026 (pending SEC) | High: unlocks yield-seeking institutional demand for ETH |
| **Bitcoin 2028 halving countdown** | April 2028 | Medium: further supply reduction; historically a 12-18 month lead catalyst |
| **Post-quantum BIP adoption** | 2026-2027 | Medium: successful upgrade removes existential risk narrative |
| **Solana Firedancer launch** | 2026 | Medium: validates throughput thesis; attracts institutional compute workloads |
| **RWA tokenisation reaching $100B** | 2026-2027 | High: proves digital asset rails are embedding in traditional finance |
| **Tether regulatory action or audit** | Ongoing risk | High negative: USDT underpins global crypto liquidity |
| **Sovereign Bitcoin reserve announcements** | Ongoing | Medium per country; cumulative effect is significant |
| **Fed hiking cycle (added 2026-12-11)** | 9 Dec hike to ~4.1%; median 4.6% end-2027 | High negative for the liquidity leg: replaces the 100bp-cuts assumption; supports the BTC short ([[Research/2026-12-09 - MACRO BTC NBIS - Federal Reserve Lifts Key Rate a Quarter Point - news]]) |
| **GENIUS Act effective date (added 2027-01-02)** | 18 January 2027 | High: OCC/FDIC/Treasury rules finalized Oct-Dec 2026; transitional safe harbor requires substantially complete OCC application by 18 Jan ([web: stablecoininsider.org]); watch whether stablecoin supply resumes growth (short risk) or Tether compliance friction intensifies ([[Research/2027-01-02 - BTC - Q4 2026 Stablecoin Market Report Supply Down 8 Percent to 278.6B - news]]) |
| **US 10Y at 5.2% / >=2 more Fed hikes priced (updated 2027-01-02)** | H1 2027 | High negative for liquidity leg: 10Y TIPS real yield ~3% reinforces BTC short; contradicts older 100bp-cuts assumption ([[Research/2027-01-02 - NBIS BTC ANT NET - US Treasury Benchmark Ends the Year at Highest Level Since 1999 - news]]) |

## Risks

| Risk | Probability | Impact | Mitigation |
|---|---|---|---|
| **Macro risk-off cascade** | Medium | High | Position sizing; BTC vs altcoin allocation (BTC more resilient) |
| **Regulatory reversal (post-midterm)** | Low-Medium | High | Geographic diversification; focus on compliant assets |
| **Quantum computing breakthrough** | Low (near-term) | Extreme | Monitor CRQC timelines; favour chains with active PQ roadmaps |
| **Tether systemic risk** | Low-Medium | Extreme | Favour USDC-denominated positions; avoid USDT exposure |
| **Strategy forced liquidation** | Low | High | Monitor BTC price relative to Strategy's cost basis ($46.4K avg) |
| **L2 value capture (ETH)** | Medium | Medium | Underweight ETH vs BTC; reassess post-Fusaka upgrade |
| **Altcoin narrative collapse** | Medium-High | Medium | Strict position sizing in Tier 3-4 tokens; favour revenue-generating protocols |
| **Smart contract exploit** | Medium (DeFi) | Variable | Favour battle-tested protocols; avoid novel yield structures at scale |
| **Mining centralisation** | Low | Medium | PoW decentralisation metrics trending positive (geographic distribution) |
| **Classical (AI-found) ECC attack, not quantum (added 2026-12-11)** | Low-Medium (unvalidated; curves undisclosed) | High: sets the migration window by nation-state budgets rather than CRQC timing; slow BIP governance | Track Anthropic/NSA curve disclosure and the SHRINCS/P-521 output proposal; secp256k1 not confirmed affected ([[Research/2026-12-10 - BTC ANT - No Quantum Computer Needed Anthropic Puts Price-Tag on AI-Found Encryption Attack - news]]) |
| **NSA/CISA/NIST AI-found ECC advisory (updated 2027-01-02)** | Medium (official 5-agency confirmation; secp256k1 not named) | High: prime-field ECC (except P-384/P-521) flagged for quick transition ([web: nsa.gov]); agencies say threat not immediate/widespread | Watch explicit secp256k1 clarification, custodian/insurer policy shifts, or BIP migration timeline ([[Research/2027-01-02 - NET PANW BTC ANT - US Agencies Confirm AI Discovered Public-Key Cryptography Weaknesses - news]]) |

## Mental Models
<!-- Outputs from applying the /Mental Models context files to this opportunity. Per the READING PROTOCOL in [[Generalist - Overview]], these are lenses and questions, never conclusions — every entry is a hypothesis to test against the evidence in this thesis, not a verdict. Populated incrementally: each research pass appends the models it applied and the specific triggers that fired. -->
- **Models applied**: [[Lens - Management and Culture]] <!-- [[Generalist - Overview]] (always) · the matching Industry note (e.g. [[Industry - Semiconductors]]) · any relevant Lens note (e.g. [[Lens - Automation & AI Readiness]], [[Lens - Value Layer Monopoly]]) -->
- **Triggers that fired**: <!-- For each pertinent trigger/test/lens: name it, the model it came from, and the one-line read it produced for this opportunity — held as a hypothesis to test -->
  - Management & Culture [MC-1] · optionality-feed gate fails: protocol/commodity with no organisation to convert optionalities; lens inert, grade on other models
- **Disconfirming check**: <!-- Where multiple models agree, treat it as a trigger to disconfirm: the bear case, the single falsifying datapoint, and the base-rate / outside view this thesis must beat --> [MC-6]/[G-10] entropy and new-venture-destruction base rates are corporate attractors; they do not attach to a protocol with no firm to decay.

## Related Research

- [[Research/2026-12-15 - BTC-CRYPTO - Stress Test]]
- [[Research/2025-11-24 - BTC - Quantum Computing Threat to Bitcoin Security]]: Shor's algorithm ECDSA timeline, Grover's SHA-256 analysis, mitigation strategies (Grok)
- [[Research/2025-12-26 - ETH - Gemini Stablecoins Ecosystem Canvas]]: Comprehensive Ethereum institutional dynamics, stablecoin ecosystem, L2 scaling, valuation models (Gemini)
- [[Research/2026-03-20 - Crypto - Gemini Trading Infrastructure Canvas]]: CLOB/AMM hybrid architectures, MEV strategies, DeFi infrastructure design (Gemini)
- [[Research/2025-12-26 - Ethereum Stablecoin Adoption]]: ETH value capture paradox, L2 economics, competitive analysis vs Solana (Claude)
- [[Research/2025-11-18 - Ethereum vs Layer 1 Chains]]: Ethereum vs Solana/BSC/Tron: security, decentralisation, ecosystem depth comparison (ChatGPT)
- [[Research/2025-07-21 - Ethereum Solana Tokenization]]: Asset tokenisation: BlackRock BUIDL, Ondo, Apollo ACRED, RealT, Homebase (ChatGPT)
- [[Research/2025-07-15 - Visa Mastercard Stablecoin Competition]]: V/MA stablecoin competitive dynamics, disintermediation scenarios (ChatGPT)
- [[Research/2025-12-01 - CRCL - Circle Internet Group and USDC Dynamics]]: Circle/Coinbase revenue sharing, Shopify/Stripe integration, structural vulnerabilities (Gemini)
- [[Research/2025-07-10 - CRCL - Circle USDC vs BRICS mBridge Geopolitical Analysis]]: USDC as US strategic asset vs BRICS mBridge; Circle valuation, de-dollarisation dynamics, 10-year revenue model (Grok)
- [[Research/2025-08-06 - Crypto - AI Regulation Impact on Crypto Development]]: 2025 US AI regulation impact on ETH/SOL/ADA/DOT/AVAX; TRAIGA sandbox, Right to Compute, VC flows, AI-blockchain convergence (ChatGPT)
- [[Research/2026-04-01 - MSTR - Strategy Preferred Stock Capital Stack]]: STRF/STRC/STRK/STRD/MSTR seniority hierarchy, dividend terms, decision framework (ChatGPT)
- [[Research/2025-12-26 - ETH - Ethereum Investment Dynamics Deep Dive]]: Stablecoin settlement $52.9T, enterprise use cases (Shenzhen Futian, Bhutan NDI, Coca-Cola Baseline), fundamentals-price divergence (ChatGPT)
- [[Stablecoin Regulation as Geopolitical Infrastructure]]: Stablecoin regulatory framework (GENIUS Act, MiCA); USDC as US strategic asset vs BRICS mBridge
- [[Sectors/Blockchain & Stablecoins]]: Primary sector: stablecoin regulatory infrastructure, USDC/Tether competitive dynamics, blockchain rails
- [[Sectors/Precious Metals]]: Precious metals macro context; digital gold comparison; commodity market structure parallels
- [[Research/2026-08-31 - Macro - Shanaka Unfinished Conversion Settlement Finality - deep-dive]]
- [[Research/2026-11-30 - NET NBIS CRWD PANW - SemiAnalysis Cybersecurity Monday The COVID Moment Is Here - deep-dive]] — SemiAnalysis 30 Nov: CVE volume 4x in ten months, RSA re-signing risk; neoclouds the 'densest concentration of booty' with security now the top ClusterMAX line item; Fireworks breach churn (Cursor, Notion); lab cyber-defence $50B+ 2027 estimate
- [[Research/2026-12-03 - MRVL NET NVDA LSCC LAES - Damnang How Post-Quantum Cryptography Changes Semiconductors - deep-dive]] — Damnang 3 Dec: PQC money sits in silicon (secure elements, TPM, RoT, HSM) not already-hybrid software; Cloudflare >65% hybrid ML-KEM already shipped; Marvell in OCP server-HSM working group; NSA AI-cryptanalysis premise undisclosed
- [[Research/2026-12-05 - Macro Quantum - Damnang What on Earth Are P=NP and P=BQP and Why All the Fuss - deep-dive]] — Damnang 5 Dec: P=NP / P=BQP explainer — no machine can run Shor yet, P=BQP believed false; RSA/ECC deprecation dates 2030/2035 (secondhand); quantum risk on an engineering timeline
- [[Research/2026-12-09 - MACRO BTC NBIS - Federal Reserve Lifts Key Rate a Quarter Point - news]] — AP via Transport Topics 9 Dec: Fed (Warsh) hikes 25bp to ~4.1%, unanimous; median dot 4.6% for end-2027 (≥2 more hikes; 8 of 19 see ≥3); core PCE at a three-year high of 3.3%
- [[Research/2026-12-10 - BTC ANT - No Quantum Computer Needed Anthropic Puts Price-Tag on AI-Found Encryption Attack - news]] — ZeroHedge/Cointelegraph via NYT 10 Dec: Anthropic told government and internet firms an AI-devised classical attack on ECC could cost hundreds of millions to billions — no quantum computer needed; curves undisclosed; Claude barred from new cryptanalysis; 10 Bitcoin developers propose a SHRINCS/P-521 output
- [[Research/2026-12-29 - NET - Cloudflare Accelerates Post-Quantum Transition Targets Full Adoption in 2027 - news]] — Follow-up restating Cloudflare's 2027 post-quantum roadmap.
- [[Research/2026-12-30 - NBIS - The Compute Deflation Wave Hits Spot Markets - deep-dive]] — Ornn spot and short-term GPU rental rates fall in late December.
- [[Research/2026-12-30 - NBIS - LTN Compute and Zettabyte Launch B300 and Self-Service GPU Clouds - news]] — LTN Compute and Zettabyte launch regional and self-service GPU clouds.
- [[Research/2026-12-30 - 000660 - TrendForce Q1 2027 DRAM Contract Prices Rise as NAND Turns to Oversupply - news]] — TrendForce expects Q1 2027 DRAM contract prices to rise and NAND contract prices to fall.
- [[Research/2026-12-30 - 000660 - IDC Forecasts Global Chip Revenue to Hit Record 2.9T in 2027 - news]] — IDC forecasts record 2027 semiconductor revenue driven mainly by memory.
- [[Research/2026-12-30 - NBIS - Cantor Cuts Nebius to Neutral as Delivery Risks Threaten 2027 Funding - news]] — Cantor downgrade details and tighter credit for neoclouds.
- [[Research/2026-12-30 - ANT - Anthropics neocloud Fluidstack loses data-centre partners as deals unravel - news]] — Fluidstack data-centre partners withdraw as landlords contract directly with Anthropic.
- [[Research/2026-12-31 - NBIS - AWS Raises Nvidia B200 Rental Rates by 10 Percent - news]] — AWS raises reserved B200 rates while spot and other rental categories diverge.
- [[Research/2027-01-01 - 000660 MU - Apple Set to Pay Samsung 30 Percent More for DRAM - news]] — Apple accepts about 30% higher Samsung mobile DRAM prices while general-purpose NAND weakens.
- [[Research/2027-01-02 - NET PANW BTC ANT - US Agencies Confirm AI Discovered Public-Key Cryptography Weaknesses - news]] — NSA/CISA/NIST confirm AI-discovered weaknesses in prime-field ECC (except P-384/P-521); official cover for ECC concern without naming secp256k1.
- [[Research/2027-01-02 - NBIS BTC ANT NET - US Treasury Benchmark Ends the Year at Highest Level Since 1999 - news]] — US 10Y Treasury closed 2026 at 5.2% with ~3% real yields and >=2 more Fed hikes priced, supporting the macro leg of the BTC short.
- [[Research/2027-01-02 - BTC - Q4 2026 Stablecoin Market Report Supply Down 8 Percent to 278.6B - news]] — Q4 2026 stablecoin supply fell 8.0% (-$24.2B) to $278.6B (Dec slowed to -0.6%); Tether buffer est. ~$2B; GENIUS Act effective 18 Jan 2027.

## Log
### 2026-12-24
- Numbers refresh: 2 metrics updated (FMP), 0 material. **Price** ~$43263.65→~$46836.05 (+8.3%); **Market Cap** ~$0.87T→~$0.94T (+8.3%). Snapshot: [[_Archive/Snapshots/BTC-CRYPTO - Bitcoin & Digital Assets (pre-numbers 20261224-012515).md]]

### 2026-12-17
- Numbers refresh: 2 metrics updated (FMP), 0 material. Price ~$49706.38→~$43263.65 (-13.0%); Market Cap ~$1.00T→~$0.87T (-12.9%). Snapshot: [[_Archive/Snapshots/BTC-CRYPTO - Bitcoin & Digital Assets (pre-numbers 20261217-013644).md]]

### 2026-12-10
- Numbers refresh: 2 metrics updated (FMP), 0 material. **Price** ~$58139.19→~$49706.38 (-14.5%); **Market Cap** ~$1.17T→~$1.00T (-14.5%). Snapshot: [[_Archive/Snapshots/BTC-CRYPTO - Bitcoin & Digital Assets (pre-numbers 20261210-013809).md]]

### 2026-11-26
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: **Market Cap** ~$1.29T→~$1.17T (Δ-9.3). Snapshot: [[_Archive/Snapshots/BTC-CRYPTO - Bitcoin & Digital Assets (pre-numbers 20261126-013354)]]

### 2026-11-19
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: **Price** ~$73572.94→~$63899.49 (Δ-13.1). Snapshot: [[_Archive/Snapshots/BTC-CRYPTO - Bitcoin & Digital Assets (pre-numbers 20261119-012659)]]

### 2026-11-12
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: **Price** ~$78249.77→~$73572.94 (Δ-6.0). Snapshot: [[_Archive/Snapshots/BTC-CRYPTO - Bitcoin & Digital Assets (pre-numbers 20261112-012306)]]

### 2026-11-05
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: **Market Cap** ~$1.61T→~$1.56T (Δ-2.9). Snapshot: [[_Archive/Snapshots/BTC-CRYPTO - Bitcoin & Digital Assets (pre-numbers 20261105-012801)]]

### 2026-10-29
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: **Market Cap** ~$1.68T→~$1.61T (Δ-4.4). Snapshot: [[_Archive/Snapshots/BTC-CRYPTO - Bitcoin & Digital Assets (pre-numbers 20261029-013328)]]

### 2026-10-22
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: **Price** ~$81978.51→~$83932.56 (Δ2.4). Snapshot: [[_Archive/Snapshots/BTC-CRYPTO - Bitcoin & Digital Assets (pre-numbers 20261022-012552)]]

### 2026-10-15
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: **Market Cap** ~$1.66T→~$1.64T (Δ-1.4). Snapshot: [[_Archive/Snapshots/BTC-CRYPTO - Bitcoin & Digital Assets (pre-numbers 20261015-012702)]]

### 2026-10-08
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: **Market Cap** ~$1.67T→~$1.66T (Δ-0.7). Snapshot: [[_Archive/Snapshots/BTC-CRYPTO - Bitcoin & Digital Assets (pre-numbers 20261008-014025)]]



### 2026-09-30
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: **Market Cap** ~$1.51T→~$1.67T (Δ10.3). Snapshot: [[_Archive/Snapshots/BTC-CRYPTO - Bitcoin & Digital Assets (pre-numbers 20260930-003639)]]

### 2026-09-17
- Numbers refresh: 2 metrics updated, 0 material. Largest Δ: **Price** ~$63,963→~$75,637. Snapshot: [[_Archive/Snapshots/BTC-CRYPTO - Bitcoin & Digital Assets (pre-numbers 20260917-005936).md]]
### 2026-04-15
- [Initial thesis creation]: Synthesised 8 vault research notes + deep web research into commodity/currency-adapted thesis format. BTC ~$91K, ETF demand 2.7x daily supply, stablecoin market $318.6B ATH, GENIUS Act signed, CLARITY Act advancing — conviction set at medium.
- [ZIP archive audit + imports]: 4 new research notes created from previously unimported conversations (Circle/BRICS geopolitics, AI regulation impact, Strategy preferred stock stack, ETH investment dynamics). All wikilinked — conviction unchanged.

### 2026-04-22
- Sector re-scoped: Crypto & Digital Assets → Blockchain & Stablecoins (vault-wide subsector taxonomy reorganization).
- Wikilink cleanup: stale `[[Sectors/Energy & Commodities]]` cross-sector link consolidated into existing `[[Sectors/Precious Metals]]` reference (commodity market structure parallels framing preserved). Triggered by Precious Metals sector fill.

### 2026-04-23
- Wikilink cleanup: Related Research: replaced stale `[[Sectors/Consumer & Digital]]` with `[[Sectors/Blockchain & Stablecoins]]` (primary sector post-reorg) and added `[[Macro/Stablecoin Regulation as Geopolitical Infrastructure]]` macro link — symmetric with macro's forward reference. Conviction unchanged.

### 2026-04-25
- Addressed user callouts: ETH section prose (function/analogy/value-accrual/net-issuance) converted into Key Characteristics table per [!tip] — editorial-only formatting change. Conviction unchanged.
- [[Sectors/Blockchain & Stablecoins]]: sector framework deepened (mBridge sovereign multi-CBDC platform with technical architecture + 4-phase adoption, per-chain quantum-resistance migration table with trade-off enumeration, GENIUS+CLARITY 8 adoption-curbing risks) — conviction unchanged, reinforces existing Insight #2 + Quantum Risk Assessment without new signal; sector now authoritative source for mBridge detail.

### 2026-05-22 (manual)
- Status change: portfolio-wide realignment — not in current Live Portfolio holdings; status active→monitoring.

### 2026-07-12
- Numbers refresh: 2 metrics updated, 1 material. BTC price -30% (~$91,000→~$63,846); market cap -8% (~$1.38T→~$1.28T, not material). Snapshot: [[_Archive/Snapshots/BTC-CRYPTO - Bitcoin & Digital Assets (pre-numbers 20260712-180000)]]

### 2026-07-12 (/numbers)
- Numbers refresh: 1 metric updated, 0 material. BTC price ~$63,846→~$63,963 (+0.2%, non-material — second same-day pass ~1hr after prior refresh). Market cap ~$1.28T unchanged (rounds identical). Snapshot: [[_Archive/Snapshots/BTC-CRYPTO - Bitcoin & Digital Assets (pre-numbers 20260712-183935)]]

### 2026-08-20
- Lens backfill: ## Management and culture from [[Lens - Management and Culture]] — hypothesis inert; protocol/commodity, no organisation to grade. Conviction unchanged.
- Voice pass: de-LLM-speak on body prose (em-dashes, inversion closers, labelled insight, decorative colour). No analytical delta — conviction unchanged

### 2026-09-02
- [[Research/2026-08-31 - Macro - Shanaka Unfinished Conversion Settlement Finality - deep-dive]]: UK settlement-finality unfinished conversion (reg 20 system business day vs collateral reg 13 unqualified day) under near-24x7 CHAPS — diligence/catalyst map for settlement-layer temporal buffers, not directional crypto; adjacency only — conviction unchanged.

### 2026-12-06
- Status change: status monitoring→active, set by rule (1 callout in the note) — conviction unchanged (status only)

### 2026-12-08
- [[Research/2026-11-30 - NET NBIS CRWD PANW - SemiAnalysis Cybersecurity Monday The COVID Moment Is Here - deep-dive]]: Post concerns RSA/lattice, not ECC, but expects migration RSA→ECC first; any later ECC result bears directly on the quantum-threat note — watch item, no claim today — conviction unchanged (medium).
- [[Research/2026-12-03 - MRVL NET NVDA LSCC LAES - Damnang How Post-Quantum Cryptography Changes Semiconductors - deep-dive]]: Bitcoin wallets use ECC and NSA has not said which cryptography the AI-reported discovery affects — new mechanism (AI cryptanalysis, not qubit scale) for the tail risk; unquantified, single source — conviction unchanged (medium).
- [[Research/2026-12-05 - Macro Quantum - Damnang What on Earth Are P=NP and P=BQP and Why All the Fuss - deep-dive]]: ECC named among quantum-vulnerable schemes, but no machine can run Shor and P=BQP is believed false — keeps the risk on an engineering timeline; flag only — conviction unchanged (medium).

### 2026-12-09
- Holdings reconciliation: retained the long adoption thesis but identified the actual Full short and quantified its squeeze exposure — conviction unchanged; no entry price or complete flow series.
- Manager rationale reconciled to 5 December Trades: cryptographic confidence is the short thesis; ETF liquidity is a transmission channel — conviction unchanged; no Bitcoin signature failure or entry price was disclosed.

### 2026-12-11
- [[Research/2026-12-09 - MACRO BTC NBIS - Federal Reserve Lifts Key Rate a Quarter Point - news]]: Fed hiked to ~4.1% with a 4.6% end-2027 median — falsifies the Catalysts 'Fed rate cuts, 100bps through 2026' row and the matching Bull Case driver for the horizon (flagged for rewrite); supports the book's BTC short on the liquidity leg; ETF-absorption risk to the short untouched — no Conviction Triggers section — new Catalysts row — conviction unchanged.
- [[Research/2026-12-10 - BTC ANT - No Quantum Computer Needed Anthropic Puts Price-Tag on AI-Found Encryption Attack - news]]: Anthropic's AI-found classical ECC attack (hundreds of millions to billions; curves undisclosed) moves the signature clock from quantum hardware to nation-state budgets; 10 developers propose a SHRINCS/P-521 output — challenges the 3–5 year CRQC timing premise and supports the short's confidence channel; secp256k1 not confirmed affected — new Risks row — conviction unchanged.
- Stress test [[Research/2026-12-15 - BTC-CRYPTO - Stress Test]]: confirmed sev 4 (first test) — Full short has no short thesis or cover rule; price below realized $51.8k; PQ signature proposals due end-Jan 2027. Portfolio: [[Research/2026-12-15 - Portfolio - Monthly Stress Test]]. Conviction/status untouched.

### 2026-12-29
- [[Research/2026-12-29 - NET - Cloudflare Accelerates Post-Quantum Transition Targets Full Adoption in 2027 - news]]: Log-only; shared background only; follow-up restates Cloudflare's free post-quantum migration by end-2027; no new information beyond the 8 December note and not independent confirmation — conviction unchanged (medium); Bitcoin not discussed.

### 2026-12-30
- [[Research/2026-12-30 - NBIS - The Compute Deflation Wave Hits Spot Markets - deep-dive]]: Log-only; indirect context only on falling GPU rental rates — conviction unchanged (medium).
- [[Research/2026-12-30 - NBIS - LTN Compute and Zettabyte Launch B300 and Self-Service GPU Clouds - news]]: Log-only; indirect context only on new regional and self-service GPU clouds — conviction unchanged (medium).
- [[Research/2026-12-30 - 000660 - TrendForce Q1 2027 DRAM Contract Prices Rise as NAND Turns to Oversupply - news]]: Log-only; indirect memory-pricing context only — conviction unchanged (medium).
- [[Research/2026-12-30 - 000660 - IDC Forecasts Global Chip Revenue to Hit Record 2.9T in 2027 - news]]: Log-only; indirect context on IDC's 2027 semiconductor forecast — conviction unchanged (medium).
- [[Research/2026-12-30 - NBIS - Cantor Cuts Nebius to Neutral as Delivery Risks Threaten 2027 Funding - news]]: Log-only; indirect; reported losses at Bitcoin miners give limited support to the short through miner pressure — conviction unchanged (medium).
- [[Research/2026-12-30 - ANT - Anthropics neocloud Fluidstack loses data-centre partners as deals unravel - news]]: Log-only; indirect context on Fluidstack partners' withdrawals — conviction unchanged (medium).

### 2026-12-31
- Numbers refresh: 2 metrics updated (2 FMP), 0 material. Largest Δ: **Market Cap** ~$0.94T→~$0.99T (+4.9%). Snapshot: [[_Archive/Snapshots/BTC-CRYPTO - Bitcoin & Digital Assets (pre-numbers 20261231-013433)]]
- [[Research/2026-12-31 - NBIS - AWS Raises Nvidia B200 Rental Rates by 10 Percent - news]]: Log-only; indirect context only: no meaningful read-through to the Bitcoin short. — conviction unchanged (medium).

### 2027-01-01
- [[Research/2027-01-01 - 000660 MU - Apple Set to Pay Samsung 30 Percent More for DRAM - news]]: Log-only; no material direct effect reported: Apple accepts about 30% higher Samsung mobile DRAM prices while general-purpose NAND weakens — conviction unchanged (medium).

### 2027-01-02
- [[Research/2027-01-02 - NET PANW BTC ANT - US Agencies Confirm AI Discovered Public-Key Cryptography Weaknesses - news]]: §Quantum Risk Assessment, §Risks: 30 Dec 5-agency advisory flags prime-field ECC (except P-384/P-521) for quick transition; secp256k1 unnamed — conviction unchanged (medium).
- [[Research/2027-01-02 - NBIS BTC ANT NET - US Treasury Benchmark Ends the Year at Highest Level Since 1999 - news]]: §Bear Case, §Catalysts: 5.2% year-end 10Y and ~3% real yields with >=2 more hikes priced reinforce macro leg of BTC short — conviction unchanged (medium).
- [[Research/2027-01-02 - BTC - Q4 2026 Stablecoin Market Report Supply Down 8 Percent to 278.6B - news]]: §Bear Case, §Catalysts: Q4 stablecoin supply -8.0% to $278.6B (Dec slowed to -0.6%) and Tether buffer est. ~$2B support short; watch GENIUS Act 18 Jan 2027 — conviction unchanged (medium).
