---
publish: false
date: 2026-06-08
tags: [watchlist, tracker, theses]
status: active
---

# Watchlist — All Theses

**Last refreshed:** 2026-09-09 01:02 — 96/96 tickers (FMP) · 11 live holdings

> [!tip] How this works
> Tracks every thesis ticker (active / monitoring / draft — `closed` excluded) against trailing returns and NTM P/E. Pulls live from FMP using the same `.data/config.json` key as [[Live Portfolio]]. Click **Refresh** to pull the latest data. In the chart below: **green** = currently held in [[Live Portfolio]], **red** = watchlist only (researched, not held). Live-Portfolio membership is re-read from its rendered Holdings table on every refresh — add/remove a row there and Watchlist's green/red flips on next refresh.

```dataviewjs
// =====================================================================
// Watchlist refresh — FMP wholesale tier
// Mirrors Live Portfolio's contract: same .data/config.json key, marker-
// delimited table, function-form replace (avoids $-backref EARNINGS bug),
// active-set = rendered table (so user-deleted rows stay gone).
//
// Extra: reads Live Portfolio.md and parses its rendered Holdings table
// for column-3 tickers — feeds the "Live" Y/N column so green/red in the
// chart below auto-updates whenever the holdings table is edited. The
// literal marker string is NEVER written into JS comments / markdown
// prose anywhere in this file — every reference uses string concatenation
// or rephrasing to keep the regex from matching its own source.
// =====================================================================

const { requestUrl } = require('obsidian');

const TICKERS = [
  // — Held in Live Portfolio (Refresh re-checks Live Portfolio.md for source of truth) —
  { n: 'SK Hynix',                t: '000660.KS',    s: 'active'     },
  { n: 'Sandisk',                 t: 'SNDK',         s: 'active'     },
  { n: 'AMD',                     t: 'AMD',          s: 'active'     },
  { n: 'Nvidia',                  t: 'NVDA',         s: 'active'     },
  { n: 'Palantir',                t: 'PLTR',         s: 'active'     },
  { n: 'Cloudflare',              t: 'NET',          s: 'active'     },
  { n: 'TSMC',                    t: 'TSM',          s: 'active'     },
  { n: 'Broadcom',                t: 'AVGO',         s: 'active'     },
  { n: 'Aixtron',                 t: 'AIXA.DE',      s: 'active'     },
  { n: 'Advantest',               t: '6857.T',       s: 'active'     },
  { n: 'Ajinomoto',               t: '2802.T',       s: 'active'     },
  { n: 'Lumentum',                t: 'LITE',         s: 'active'     },
  { n: 'Shopify',                 t: 'SHOP',         s: 'active'     },
  { n: 'Take-Two Interactive',    t: 'TTWO',         s: 'active'     },
  { n: 'Lam Research',            t: 'LRCX',         s: 'active'     },
  { n: 'Applied Materials',       t: 'AMAT',         s: 'active'     },
  { n: 'KLA Corp',                t: 'KLAC',         s: 'active'     },
  { n: 'ASM International',       t: 'ASM.AS',       s: 'active'     },
  { n: 'Palo Alto Networks',      t: 'PANW',         s: 'active'     },
  { n: 'ServiceNow',              t: 'NOW',          s: 'active'     },
  { n: 'BE Semiconductor',        t: 'BESI.AS',      s: 'active'     },
  { n: 'Murata Manufacturing',    t: '6981.T',       s: 'active'     },
  { n: 'Spotify',                 t: 'SPOT',         s: 'active'     },
  { n: 'Vicor',                   t: 'VICR',         s: 'active'     },
  { n: 'Marvell',                 t: 'MRVL',         s: 'active'     },
  { n: 'Games Workshop',          t: 'GAW.L',        s: 'active'     },
  { n: 'Aehr Test Systems',       t: 'AEHR',         s: 'active'     },
  { n: 'Sivers Semiconductors',   t: 'SIVE.ST',      s: 'active'     },
  { n: 'IQE',                     t: 'IQE.L',        s: 'active'     },
  { n: 'Applied Optoelectronics', t: 'AAOI',         s: 'draft'      },
  { n: 'Cheniere Energy',         t: 'LNG',          s: 'draft'      },
  // — Watchlist only (researched, not held) —
  { n: 'Kioxia',                  t: '285A.T',       s: 'active'     },
  { n: 'Jusung Engineering',      t: '036930.KS',    s: 'draft'      },
  { n: 'TOTO',                    t: '5332.T',       s: 'draft'      },
  { n: 'AppLovin',                t: 'APP',          s: 'active'     },
  { n: 'Cameco',                  t: 'CCJ',          s: 'monitoring' },
  { n: 'Cerebras',                t: 'CBRS',         s: 'active'     },
  { n: 'Circle Internet',         t: 'CRCL',         s: 'active'     },
  { n: 'CrowdStrike',             t: 'CRWD',         s: 'monitoring' },
  { n: 'CoreWeave',               t: 'CRWV',         s: 'active'     },
  { n: 'CoStar Group',            t: 'CSGP',         s: 'monitoring' },
  { n: 'Constellation Software',  t: 'CSU.TO',       s: 'draft'      },
  { n: 'John Deere',              t: 'DE',           s: 'active'     },
  { n: 'Duolingo',                t: 'DUOL',         s: 'active'     },
  { n: 'Edelweiss Financial',     t: 'EDELWEISS.NS', s: 'monitoring' },
  { n: 'E Ink Holdings',          t: '8069.TW',      s: 'monitoring' },
  { n: 'FormFactor',              t: 'FORM',         s: 'monitoring' },
  { n: 'SPDR Gold Shares',        t: 'GLD',          s: 'monitoring' },
  { n: 'Hims & Hers Health',      t: 'HIMS',         s: 'monitoring' },
  { n: 'Intel',                   t: 'INTC',         s: 'monitoring' },
  { n: 'Intuit',                  t: 'INTU',         s: 'monitoring' },
  { n: 'Samsara',                 t: 'IOT',          s: 'monitoring' },
  { n: 'Intuitive Surgical',      t: 'ISRG',         s: 'monitoring' },
  { n: 'Kambi Group',             t: 'KAMBI.ST',     s: 'monitoring' },
  { n: 'LPKF Laser',              t: 'LPK.DE',       s: 'draft'      },
  { n: 'Meta',                    t: 'META',         s: 'monitoring' },
  { n: 'Vail Resorts',            t: 'MTN',          s: 'monitoring' },
  { n: 'Nebius Group',            t: 'NBIS',         s: 'active'     },
  { n: 'Netflix',                 t: 'NFLX',         s: 'monitoring' },
  { n: 'Opendoor',                t: 'OPEN',         s: 'monitoring' },
  { n: 'Procore Technologies',    t: 'PCOR',         s: 'draft'      },
  { n: 'Pinterest',               t: 'PINS',         s: 'monitoring' },
  { n: 'Pure Storage',            t: 'PSTG',         s: 'monitoring' },
  { n: 'Reliance Industries',     t: 'RELIANCE.NS',  s: 'monitoring' },
  { n: 'SK Telecom',              t: 'SKM',          s: 'monitoring' },
  { n: 'Scorpio Tankers',         t: 'STNG',         s: 'monitoring' },
  { n: 'Teradyne',                t: 'TER',          s: 'monitoring' },
  { n: 'Uber',                    t: 'UBER',         s: 'active'     },
  { n: 'Vertiv Holdings',         t: 'VRT',          s: 'active'     },
  { n: 'WiseTech Global',         t: 'WTC.AX',       s: 'active'     },
  // — Added 2026-08-27: missing theses tickers (batch add) —
  { n: 'Arm Holdings',              t: 'ARM',        s: 'draft'  },
  { n: 'Astera Labs',               t: 'ALAB',       s: 'draft'  },
  { n: 'Bloom Energy',              t: 'BE',         s: 'draft'  },
  { n: 'Camtek',                    t: 'CAMT',       s: 'draft'  },
  { n: 'Coherent',                  t: 'COHR',       s: 'draft'  },
  { n: 'Contemporary Amperex Technology', t: '300750.SZ', s: 'draft' },
  { n: 'Credo Technology',          t: 'CRDO',       s: 'draft'  },
  { n: 'DISCO',                     t: '6146.T',     s: 'draft'  },
  { n: 'Elite Material',            t: '2383.TW',    s: 'draft'  },
  { n: 'Grindr',                    t: 'GRND',       s: 'draft'  },
  { n: 'IREN Limited',              t: 'IREN',       s: 'draft'  },
  { n: 'Live Nation Entertainment', t: 'LYV',        s: 'draft'  },
  { n: 'MediaTek',                  t: '2454.TW',    s: 'draft'  },
  { n: 'Micron Technology',         t: 'MU',         s: 'draft'  },
  { n: 'Nitto Boseki',              t: '3110.T',     s: 'draft'  },
  { n: 'On Holding',                t: 'ONON',       s: 'draft'  },
  { n: 'Onto Innovation',           t: 'ONTO',       s: 'draft'  },
  { n: 'Oracle Corporation',        t: 'ORCL',       s: 'draft'  },
  { n: 'Robinhood Markets',         t: 'HOOD',       s: 'draft'  },
  { n: 'Sea Limited',               t: 'SE',         s: 'draft'  },
  { n: 'Soitec',                    t: 'SOI.PA',     s: 'draft'  },
  { n: 'SpaceX',                    t: 'SPCX',       s: 'active' },
  { n: 'Taiyo Yuden',               t: '6976.T',     s: 'draft'  },
  { n: 'Tower Semiconductor',       t: 'TSEM',       s: 'draft'  },
  { n: 'Vishay Intertechnology',    t: 'VSH',        s: 'draft'  },
  { n: 'WinWay Technology',         t: '6515.TW',    s: 'draft'  },
];

// ----- Config load -----
let API_KEY;
try {
  const raw = await app.vault.adapter.read('.data/config.json');
  API_KEY = JSON.parse(raw).fmp_api_key;
  if (!API_KEY) throw new Error('fmp_api_key missing from .data/config.json');
} catch (e) {
  dv.el('div', '⚠️ Config error: ' + e.message, {
    attr: { style: 'color:#c00; padding:12px; border:1px solid #c00; border-radius:4px;' }
  });
  return;
}

// ----- UI -----
const bar = dv.el('div', '', {
  attr: { style: 'display:flex; gap:14px; align-items:center; padding:10px 0; flex-wrap:wrap;' }
});
bar.innerHTML = '';
const btn = bar.createEl('button', { text: '↻ Refresh watchlist data' });
btn.style.cssText = 'padding:10px 18px; font-size:14px; cursor:pointer; background:var(--interactive-accent); color:var(--text-on-accent); border:none; border-radius:6px; font-weight:600;';
const status = bar.createEl('span', { text: '' });
status.style.cssText = 'color:var(--text-muted); font-size:13px;';

// ----- Helpers -----
const BASE = 'https://financialmodelingprep.com/stable';
// Markers built by concatenation so the regex CANNOT match its own source code
// (Live Portfolio learned the hard way — same defense applies here).
const TS_MARK = '<' + '!--TABLE-START-->';
const TE_MARK = '<' + '!--TABLE-END-->';
const TABLE_RE = new RegExp(TS_MARK + '([\\s\\S]*?)' + TE_MARK);
const isNum = v => typeof v === 'number' && isFinite(v);

async function fetchJson(url) {
  const r = await requestUrl({ url, throw: false });
  if (r.status !== 200) throw new Error(`HTTP ${r.status}`);
  return r.json;
}

function fmtRatio(v) {
  if (!isNum(v)) return '—';
  if (Math.abs(v) > 1000) return v.toFixed(0);
  return v.toFixed(1);
}
function fmtPct(v) {
  if (!isNum(v)) return '—';
  return (v >= 0 ? '+' : '') + v.toFixed(1) + '%';
}
function priceNDaysAgo(history, daysAgo) {
  if (!Array.isArray(history) || history.length === 0) return null;
  const target = new Date();
  target.setDate(target.getDate() - daysAgo);
  let best = null, bestDiff = Infinity;
  for (const row of history) {
    const d = new Date(row.date);
    const diff = Math.abs(d - target);
    if (diff < bestDiff) { bestDiff = diff; best = row; }
  }
  return best ? best.price : null;
}
function trailingReturn(curPrice, history, daysAgo) {
  const past = priceNDaysAgo(history, daysAgo);
  if (!isNum(past) || !isNum(curPrice) || past === 0) return null;
  return (curPrice / past - 1) * 100;
}
function findEstimate(estimates, year) {
  if (!Array.isArray(estimates)) return null;
  return estimates.find(e => e.date && e.date.startsWith(String(year))) || null;
}

// Live Portfolio cross-read: pull current holdings tickers from its rendered
// table. Wrap in try/catch so a missing or malformed Live Portfolio.md just
// degrades the Live column to all "N" rather than blocking the refresh.
async function readLiveHoldings() {
  try {
    const lp = await app.vault.adapter.read('Live Portfolio.md');
    const m = lp.match(TABLE_RE);
    if (!m) return new Set();
    const held = new Set();
    for (const line of m[1].split('\n')) {
      if (!line.startsWith('|') || line.includes('---')) continue;
      const cells = line.split('|').map(c => c.trim());
      // Live Portfolio table columns: # | Stock | Ticker | Exchange | ...
      // After splitting on |, cells[0] is empty (leading pipe), so Ticker is cells[3].
      if (cells.length >= 6 && cells[3] && cells[3] !== 'Ticker') {
        held.add(cells[3]);
      }
    }
    return held;
  } catch (e) {
    return new Set();
  }
}

// ----- Refresh handler -----
btn.onclick = async () => {
  btn.disabled = true;
  btn.innerText = 'Refreshing…';
  status.innerText = '';

  const file = app.workspace.getActiveFile();
  if (!file) {
    status.innerText = '⚠️ No active file';
    btn.disabled = false; btn.innerText = '↻ Refresh watchlist data';
    return;
  }
  const content = await app.vault.read(file);

  // Active set = rendered table (same contract as Live Portfolio). Tickers in
  // TICKERS but absent from the rendered table are treated as user-deleted and
  // excluded. Clear the entire table body (header + separator only) to restore.
  const presentTickers = new Set();
  const tblMatch = content.match(TABLE_RE);
  if (tblMatch) {
    for (const line of tblMatch[1].split('\n')) {
      if (!line.startsWith('|') || line.includes('---')) continue;
      const cells = line.split('|').map(c => c.trim());
      // Header row has Ticker in cells[3]; data rows match the same layout.
      if (cells.length >= 6 && cells[3] && cells[3] !== 'Ticker') {
        presentTickers.add(cells[3]);
      }
    }
  }
  const activeTickers = presentTickers.size > 0
    ? TICKERS.filter(h => presentTickers.has(h.t))
    : TICKERS;

  const fromDate = (() => {
    const d = new Date();
    d.setDate(d.getDate() - 380);
    return d.toISOString().slice(0, 10);
  })();
  const thisYear = new Date().getFullYear();

  let done = 0;
  status.innerText = `0 / ${activeTickers.length}`;

  // Per-ticker batch: quote + history + analyst-estimates in parallel.
  // Live-holdings read kicks off in parallel with the first ticker batch.
  const [results, heldSet] = await Promise.all([
    Promise.all(activeTickers.map(async (h) => {
      try {
        const t = encodeURIComponent(h.t);
        const [quote, est, hist] = await Promise.all([
          fetchJson(`${BASE}/quote?symbol=${t}&apikey=${API_KEY}`),
          fetchJson(`${BASE}/analyst-estimates?symbol=${t}&period=annual&apikey=${API_KEY}`),
          fetchJson(`${BASE}/historical-price-eod/light?symbol=${t}&from=${fromDate}&apikey=${API_KEY}`),
        ]);
        done++; status.innerText = `${done} / ${activeTickers.length}`;
        return { h, ok: true, quote, est, hist };
      } catch (e) {
        done++; status.innerText = `${done} / ${activeTickers.length}`;
        return { h, ok: false, reason: e.message };
      }
    })),
    readLiveHoldings(),
  ]);

  const headerCells = ['#', 'Name', 'Ticker', 'Status', 'Live', '1W %', '1M %', '3M %', '1Y %', 'NTM P/E'];

  const rows = results.map((r) => {
    const cells = Array(5).fill('—');
    if (r.ok) {
      const q = (r.quote?.[0]) || {};
      const hist = r.hist || [];
      const price = q.price;
      cells[0] = fmtPct(trailingReturn(price, hist, 7));
      cells[1] = fmtPct(trailingReturn(price, hist, 30));
      cells[2] = fmtPct(trailingReturn(price, hist, 90));
      cells[3] = fmtPct(trailingReturn(price, hist, 365));
      const cfy = findEstimate(r.est, thisYear) || findEstimate(r.est, thisYear + 1);
      if (cfy && isNum(cfy.epsAvg) && cfy.epsAvg !== 0 && isNum(price)) {
        cells[4] = fmtRatio(price / cfy.epsAvg);
      }
    }
    const live = heldSet.has(r.h.t) ? 'Y' : 'N';
    return [r.h.n, r.h.t, r.h.s, live, ...cells];
  });

  // Sort: status tier (active → monitoring → draft) → name alphabetical within tier.
  // Stable visual layout regardless of TICKERS order; chart sorts dynamically by metric.
  const statusRank = (s) => ({ active: 0, monitoring: 1, draft: 2 }[s] ?? 3);
  rows.sort((a, b) => statusRank(a[2]) - statusRank(b[2]) || a[0].localeCompare(b[0]));
  const numberedRows = rows.map((row, i) => [String(i + 1), ...row]);

  // Pad columns for stable markdown alignment (Obsidian Linter friendly).
  const allRows = [headerCells, ...numberedRows];
  const colWidths = headerCells.map((_, i) => Math.max(3, ...allRows.map(r => (r[i] || '').length)));
  const fmtRow = (cells) => '| ' + cells.map((c, i) => (c || '').padEnd(colWidths[i])).join(' | ') + ' |';
  const sepRow = '| ' + colWidths.map(w => '-'.repeat(w)).join(' | ') + ' |';
  const tableBody = [fmtRow(headerCells), sepRow, ...numberedRows.map(fmtRow)].join('\n');
  // Blank lines around start/end markers required for Obsidian to recognise the table.
  const newTable = `${TS_MARK}\n\n${tableBody}\n\n${TE_MARK}`;

  const now = new Date();
  const pad = n => String(n).padStart(2, '0');
  const ts = `${now.getFullYear()}-${pad(now.getMonth()+1)}-${pad(now.getDate())} ${pad(now.getHours())}:${pad(now.getMinutes())}`;
  const okCount = results.filter(r => r.ok).length;
  const refreshLine = `**Last refreshed:** ${ts} — ${okCount}/${results.length} tickers (FMP) · ${heldSet.size} live holdings`;

  // Function-form replace — keeps any literal `$` in cell values from being
  // interpreted as backreferences (the bug that corrupted Live Portfolio's
  // earnings region across refreshes; pre-emptive defense here).
  let newContent = content.replace(TABLE_RE, () => newTable);
  newContent = newContent.replace(/\*\*Last refreshed:\*\* .*/, () => refreshLine);

  await app.vault.modify(file, newContent);

  btn.disabled = false;
  btn.innerText = '↻ Refresh watchlist data';
  status.innerText = `✓ ${okCount}/${results.length} ok · ${heldSet.size} live · ${ts}`;
};
```

## Universe

<!--TABLE-START-->

| #   | Name                            | Ticker       | Status     | Live | 1W %   | 1M %   | 3M %   | 1Y %     | NTM P/E |
| --- | ------------------------------- | ------------ | ---------- | ---- | ------ | ------ | ------ | -------- | ------- |
| 1   | Advantest                       | 6857.T       | active     | Y    | +3.9%  | -1.3%  | +34.3% | +165.9%  | 72.9    |
| 2   | Aehr Test Systems               | AEHR         | active     | N    | +15.0% | -13.1% | -10.4% | +244.0%  | -688.8  |
| 3   | Aixtron                         | AIXA.DE      | active     | N    | +5.6%  | -6.8%  | -31.5% | +205.3%  | 50.8    |
| 4   | Ajinomoto                       | 2802.T       | active     | N    | -3.0%  | -3.9%  | -0.3%  | +20.8%   | 38.0    |
| 5   | AMD                             | AMD          | active     | N    | +10.0% | +7.0%  | +2.9%  | +222.6%  | 65.9    |
| 6   | Applied Materials               | AMAT         | active     | N    | +6.7%  | -10.4% | -15.3% | +186.1%  | 36.5    |
| 7   | AppLovin                        | APP          | active     | N    | -2.5%  | -8.3%  | -35.0% | -44.3%   | 19.7    |
| 8   | ASM International               | ASM.AS       | active     | N    | +4.3%  | -3.2%  | -14.5% | +97.1%   | 35.6    |
| 9   | BE Semiconductor                | BESI.AS      | active     | N    | +0.6%  | -11.9% | -37.1% | +73.8%   | 43.9    |
| 10  | Broadcom                        | AVGO         | active     | Y    | +0.9%  | -12.3% | -3.9%  | +10.1%   | 31.9    |
| 11  | Cerebras                        | CBRS         | active     | N    | +9.7%  | -12.0% | -10.7% | -35.0%   | -389.1  |
| 12  | Circle Internet                 | CRCL         | active     | N    | +10.8% | +46.5% | +18.9% | -16.7%   | 93.6    |
| 13  | Cloudflare                      | NET          | active     | Y    | +2.5%  | -10.0% | +22.9% | +27.9%   | 221.7   |
| 14  | CoreWeave                       | CRWV         | active     | N    | +21.7% | +11.7% | +2.9%  | -1.7%    | -24.6   |
| 15  | Duolingo                        | DUOL         | active     | N    | -7.3%  | +6.6%  | +18.1% | -46.5%   | 53.2    |
| 16  | Games Workshop                  | GAW.L        | active     | N    | -0.1%  | -4.6%  | -6.1%  | +19.7%   | 3015    |
| 17  | IQE                             | IQE.L        | active     | N    | +8.5%  | +2.8%  | +8.8%  | +512.2%  | -4491   |
| 18  | John Deere                      | DE           | active     | N    | -2.3%  | +12.0% | +20.0% | +43.5%   | 37.7    |
| 19  | Kioxia                          | 285A.T       | active     | Y    | +12.6% | +19.6% | -23.9% | +1708.2% | 60.2    |
| 20  | KLA Corp                        | KLAC         | active     | N    | +9.6%  | -2.1%  | -21.7% | +105.7%  | 50.9    |
| 21  | Lam Research                    | LRCX         | active     | N    | +10.6% | +4.1%  | -12.0% | +202.1%  | 56.0    |
| 22  | Lumentum                        | LITE         | active     | N    | +11.6% | +19.4% | +9.2%  | +540.4%  | 118.1   |
| 23  | Marvell                         | MRVL         | active     | Y    | +10.9% | +9.8%  | -18.4% | +242.5%  | 80.5    |
| 24  | Murata Manufacturing            | 6981.T       | active     | N    | +1.5%  | -3.8%  | -21.7% | +185.8%  | 58.6    |
| 25  | Nebius Group                    | NBIS         | active     | Y    | +19.0% | +31.9% | +9.2%  | +153.6%  | -126.8  |
| 26  | Nvidia                          | NVDA         | active     | Y    | +1.2%  | +4.4%  | +10.9% | +33.0%   | 48.4    |
| 27  | Palantir                        | PLTR         | active     | Y    | +1.4%  | -1.9%  | +31.1% | +5.9%    | 107.8   |
| 28  | Palo Alto Networks              | PANW         | active     | N    | +1.4%  | -13.5% | +19.1% | +68.6%   | 88.1    |
| 29  | Sandisk                         | SNDK         | active     | Y    | +14.3% | +43.4% | -5.6%  | +2417.9% | 26.6    |
| 30  | ServiceNow                      | NOW          | active     | N    | -1.9%  | +5.3%  | +30.2% | -28.1%   | 32.9    |
| 31  | Shopify                         | SHOP         | active     | N    | -5.1%  | -13.2% | +21.9% | -6.1%    | 69.9    |
| 32  | Sivers Semiconductors           | SIVE.ST      | active     | N    | +33.9% | -32.5% | -63.3% | +655.1%  | -59.2   |
| 33  | SK Hynix                        | 000660.KS    | active     | Y    | +11.2% | +26.3% | -14.7% | +522.6%  | 5.0     |
| 34  | SpaceX                          | SPCX         | active     | Y    | +5.0%  | +6.5%  | -8.2%  | -8.2%    | -985.4  |
| 35  | Spotify                         | SPOT         | active     | N    | -5.2%  | +3.6%  | +9.1%  | -26.3%   | 42.6    |
| 36  | Take-Two Interactive            | TTWO         | active     | N    | -1.4%  | -15.9% | +0.5%  | -14.0%   | 54.6    |
| 37  | TSMC                            | TSM          | active     | N    | +5.3%  | +4.6%  | +4.0%  | +74.4%   | 0.8     |
| 38  | Uber                            | UBER         | active     | N    | -4.0%  | -6.0%  | +5.5%  | -23.1%   | 21.9    |
| 39  | Vertiv Holdings                 | VRT          | active     | N    | +13.1% | +7.5%  | -2.5%  | +131.2%  | 43.2    |
| 40  | Vicor                           | VICR         | active     | N    | +7.0%  | -6.9%  | -34.8% | +288.2%  | 56.6    |
| 41  | WiseTech Global                 | WTC.AX       | active     | N    | -6.4%  | -14.1% | -4.7%  | -62.6%   | 32.1    |
| 42  | Cameco                          | CCJ          | monitoring | N    | +6.9%  | +5.9%  | +4.1%  | +33.1%   | 66.4    |
| 43  | CoStar Group                    | CSGP         | monitoring | N    | -3.3%  | -3.9%  | -7.4%  | -65.7%   | 22.1    |
| 44  | CrowdStrike                     | CRWD         | monitoring | N    | +2.9%  | -7.1%  | +21.0% | +97.6%   | 225.4   |
| 45  | E Ink Holdings                  | 8069.TW      | monitoring | N    | —      | —      | —      | —        | —       |
| 46  | Edelweiss Financial             | EDELWEISS.NS | monitoring | N    | +10.0% | +17.2% | +31.6% | +20.3%   | —       |
| 47  | FormFactor                      | FORM         | monitoring | N    | +14.5% | -1.7%  | -15.1% | +275.8%  | 36.3    |
| 48  | Hims & Hers Health              | HIMS         | monitoring | N    | -1.6%  | -11.1% | -2.2%  | -40.9%   | -48.9   |
| 49  | Intel                           | INTC         | monitoring | N    | +14.7% | +5.9%  | -11.7% | +322.5%  | 68.9    |
| 50  | Intuit                          | INTU         | monitoring | N    | -8.1%  | -5.8%  | +13.8% | -53.0%   | 13.2    |
| 51  | Intuitive Surgical              | ISRG         | monitoring | N    | -5.6%  | -10.8% | -15.0% | -24.9%   | 32.5    |
| 52  | Kambi Group                     | KAMBI.ST     | monitoring | N    | +0.0%  | -4.3%  | +1.9%  | +37.1%   | 257.7   |
| 53  | Meta                            | META         | monitoring | N    | +3.6%  | +3.2%  | +8.1%  | -19.8%   | 19.6    |
| 54  | Netflix                         | NFLX         | monitoring | N    | -7.5%  | +0.3%  | -5.8%  | -39.4%   | 21.3    |
| 55  | Opendoor                        | OPEN         | monitoring | N    | +1.1%  | -10.2% | -30.1% | -48.9%   | -5.0    |
| 56  | Pinterest                       | PINS         | monitoring | N    | -4.8%  | -17.1% | -6.0%  | -44.6%   | 10.0    |
| 57  | Pure Storage                    | PSTG         | monitoring | N    | +15.6% | +15.6% | +24.3% | +8.8%    | 44.3    |
| 58  | Reliance Industries             | RELIANCE.NS  | monitoring | N    | -1.4%  | -2.4%  | +2.5%  | -5.9%    | 21.5    |
| 59  | Samsara                         | IOT          | monitoring | N    | +9.5%  | +1.1%  | +24.9% | +4.4%    | 79.4    |
| 60  | Scorpio Tankers                 | STNG         | monitoring | N    | -0.1%  | +6.4%  | +6.8%  | +42.4%   | 7.1     |
| 61  | SK Telecom                      | SKM          | monitoring | N    | +2.0%  | +13.6% | -0.3%  | +76.2%   | 0.0     |
| 62  | SPDR Gold Shares                | GLD          | monitoring | N    | +0.2%  | +0.3%  | +4.5%  | +20.8%   | —       |
| 63  | Teradyne                        | TER          | monitoring | N    | +9.9%  | +2.8%  | -1.6%  | +226.2%  | 40.8    |
| 64  | Vail Resorts                    | MTN          | monitoring | N    | +0.4%  | -6.4%  | +0.4%  | -7.1%    | 31.7    |
| 65  | Applied Optoelectronics         | AAOI         | draft      | N    | +12.7% | -12.5% | -32.7% | +389.9%  | 157.0   |
| 66  | Arm Holdings                    | ARM          | draft      | N    | +10.2% | -3.3%  | -24.3% | +83.9%   | 147.7   |
| 67  | Astera Labs                     | ALAB         | draft      | N    | +11.1% | -4.0%  | -17.1% | +42.0%   | 76.2    |
| 68  | Bloom Energy                    | BE           | draft      | N    | +26.9% | +30.9% | +10.8% | +401.5%  | 103.3   |
| 69  | Camtek                          | CAMT         | draft      | N    | +12.9% | -5.8%  | -19.1% | +80.1%   | 41.2    |
| 70  | Cheniere Energy                 | LNG          | draft      | N    | -6.3%  | +4.4%  | +15.5% | +18.3%   | 52.8    |
| 71  | Coherent                        | COHR         | draft      | N    | +16.6% | -3.7%  | -13.9% | +215.6%  | 57.2    |
| 72  | Constellation Software          | CSU.TO       | draft      | N    | -4.8%  | -12.2% | -5.2%  | -36.7%   | 26.7    |
| 73  | Contemporary Amperex Technology | 300750.SZ    | draft      | N    | -3.7%  | -14.8% | -12.2% | +4.8%    | 16.0    |
| 74  | Credo Technology                | CRDO         | draft      | N    | +6.5%  | -26.7% | -33.6% | +18.0%   | 53.2    |
| 75  | DISCO                           | 6146.T       | draft      | N    | -2.3%  | -14.4% | -23.0% | +42.6%   | 44.4    |
| 76  | Elite Material                  | 2383.TW      | draft      | N    | -1.9%  | +0.9%  | +4.8%  | +335.9%  | 46.5    |
| 77  | Grindr                          | GRND         | draft      | N    | -1.7%  | -5.7%  | +34.4% | -1.5%    | 26.2    |
| 78  | IREN Limited                    | IREN         | draft      | N    | +21.7% | +24.4% | -15.0% | +59.6%   | -70.1   |
| 79  | Jusung Engineering              | 036930.KS    | draft      | N    | —      | —      | —      | —        | —       |
| 80  | Live Nation Entertainment       | LYV          | draft      | N    | -4.8%  | -7.4%  | -0.8%  | +0.4%    | -501.2  |
| 81  | LPKF Laser                      | LPK.DE       | draft      | N    | +3.1%  | -13.5% | -36.0% | +72.4%   | -43.5   |
| 82  | MediaTek                        | 2454.TW      | draft      | N    | +10.2% | +18.9% | +15.3% | +211.9%  | 68.7    |
| 83  | Micron Technology               | MU           | draft      | N    | +6.2%  | +18.0% | +2.0%  | +651.0%  | 13.8    |
| 84  | Nitto Boseki                    | 3110.T       | draft      | N    | -6.5%  | +4.3%  | -15.3% | +119.0%  | 14.8    |
| 85  | On Holding                      | ONON         | draft      | N    | -1.9%  | -29.7% | -30.4% | -38.6%   | 19.6    |
| 86  | Onto Innovation                 | ONTO         | draft      | N    | +11.0% | -3.0%  | -6.9%  | +171.1%  | 56.9    |
| 87  | Oracle Corporation              | ORCL         | draft      | N    | +12.3% | +8.3%  | -11.1% | -32.2%   | 21.9    |
| 88  | Procore Technologies            | PCOR         | draft      | N    | -6.4%  | -4.3%  | +32.0% | -20.4%   | 33.1    |
| 89  | Robinhood Markets               | HOOD         | draft      | N    | +14.0% | +29.0% | +32.2% | +2.9%    | 57.2    |
| 90  | Sea Limited                     | SE           | draft      | N    | +0.3%  | -1.4%  | +32.1% | -41.3%   | 30.8    |
| 91  | Soitec                          | SOI.PA       | draft      | N    | +27.1% | +18.3% | +10.7% | +348.5%  | -73.4   |
| 92  | Taiyo Yuden                     | 6976.T       | draft      | N    | +2.1%  | -5.3%  | -45.6% | +201.1%  | 79.3    |
| 93  | TOTO                            | 5332.T       | draft      | N    | -1.6%  | -11.4% | -22.1% | +41.2%   | 29.5    |
| 94  | Tower Semiconductor             | TSEM         | draft      | N    | +8.4%  | -11.2% | -13.2% | +247.1%  | 58.0    |
| 95  | Vishay Intertechnology          | VSH          | draft      | N    | +4.0%  | -3.9%  | -45.7% | +108.8%  | 37.7    |
| 96  | WinWay Technology               | 6515.TW      | draft      | N    | +9.2%  | +12.7% | -11.7% | +337.5%  | 79.4    |

<!--TABLE-END-->

## Chart

> [!tip] One row per ticker — 3 return bars + NTM P/E dot
> Reads the Universe table above (no extra API calls). Each row shows trailing 1W / 1M / 3M returns as diverging bars (green up, red down, zero-centered), and a dot for NTM P/E on a peer-relative scale (left = cheap, right = expensive). **Green name = held in [[Live Portfolio]]**, **red name = watchlist only**. Pick a sort metric (default 3M return); the direction toggle flips high↔low. Bars scaled to the 90th percentile of |value| per metric so one outlier doesn't crush the rest; off-scale rows still show the true value as a label. (1Y returns remain in the Universe table above for reference — only removed from the chart to keep NTM P/E in view.)

```dataviewjs
// =====================================================================
// Watchlist chart — reads the rendered Universe table above (no API).
// Renders one row per ticker: 4 return bars (1W/1M/3M/1Y) side-by-side
// + a peer-relative NTM P/E ruler with a dot. Re-renders on Refresh.
// Markers built by concatenation so this block's own source can't match.
// =====================================================================

const TS = '<' + '!--TABLE-START-->';
const TE = '<' + '!--TABLE-END-->';
const TABLE_RE = new RegExp(TS + '([\\s\\S]*?)' + TE);

const page = dv.current();
const path = page && page.file ? page.file.path : null;
const file = path ? app.vault.getAbstractFileByPath(path) : app.workspace.getActiveFile();
if (!file) { dv.paragraph('⚠️ Could not resolve the current file.'); return; }
const content = await app.vault.cachedRead(file);
const m = content.match(TABLE_RE);
if (!m) { dv.paragraph('⚠️ Universe table not found — click **Refresh** above first.'); return; }

// ----- Parse rendered table -----
// Column layout (post split on '|', leading/trailing empties dropped):
// 0:#  1:Name  2:Ticker  3:Status  4:Live  5:1W  6:1M  7:3M  8:1Y  9:NTM P/E
const data = [];
for (const line of m[1].split('\n')) {
  if (!line.trim().startsWith('|') || line.includes('---')) continue;
  const c = line.split('|').map(x => x.trim());
  c.shift(); c.pop();
  if (c.length < 10 || c[1] === 'Name') continue;
  data.push(c);
}
if (!data.length) {
  dv.paragraph('⚠️ No data rows in Universe table — click **Refresh** above first.');
  return;
}

const parseNum = (s) => {
  if (s == null) return null;
  const t = s.replace(/,/g, '').replace(/[+%x]/g, '').trim();
  if (t === '' || t === '—' || t === '-') return null;
  const v = parseFloat(t);
  return Number.isFinite(v) ? v : null;
};
const pctile = (arr, p) => {
  if (!arr.length) return 0;
  const s = [...arr].sort((a, b) => a - b);
  return s[Math.min(s.length - 1, Math.round(p * (s.length - 1)))];
};

const METRICS = {
  '1W %':    { idx: 5, unit: '%' },
  '1M %':    { idx: 6, unit: '%' },
  '3M %':    { idx: 7, unit: '%' },
  'NTM P/E': { idx: 9, unit: 'x' },
};

// ----- Controls -----
const wrap = dv.el('div', '', { attr: { style: 'padding:4px 0 2px;' } });
const ctrl = wrap.createEl('div', { attr: { style: 'display:flex; gap:10px; align-items:center; flex-wrap:wrap; margin-bottom:12px;' } });
ctrl.createEl('span', { text: 'Sort by', attr: { style: 'color:var(--text-muted); font-size:13px; font-weight:600;' } });
const sel = ctrl.createEl('select', { attr: { style: 'padding:5px 8px; border-radius:6px; font-size:13px; background:var(--background-primary); color:var(--text-normal); border:1px solid var(--background-modifier-border);' } });
for (const k of Object.keys(METRICS)) { const o = sel.createEl('option', { text: k }); o.value = k; }
sel.value = '3M %';
const sortBtn = ctrl.createEl('button', { text: 'Sort ▼ high→low', attr: { style: 'padding:5px 10px; font-size:12px; cursor:pointer; border-radius:6px; border:1px solid var(--background-modifier-border); background:var(--background-primary); color:var(--text-normal);' } });
let descending = true;

// Status filter dropdown — defaults to "All" so the user sees every thesis,
// but they can narrow to just active / monitoring / draft when needed.
ctrl.createEl('span', { text: 'Status', attr: { style: 'color:var(--text-muted); font-size:13px; font-weight:600; margin-left:8px;' } });
const statusSel = ctrl.createEl('select', { attr: { style: 'padding:5px 8px; border-radius:6px; font-size:13px; background:var(--background-primary); color:var(--text-normal); border:1px solid var(--background-modifier-border);' } });
for (const k of ['All', 'active', 'monitoring', 'draft']) { const o = statusSel.createEl('option', { text: k }); o.value = k; }
statusSel.value = 'All';

const liveCtrl = ctrl.createEl('span', { attr: { style: 'display:inline-flex; gap:6px; align-items:center; margin-left:8px;' } });
const liveCb = liveCtrl.createEl('input', { attr: { type: 'checkbox', id: 'live-only' } });
liveCtrl.createEl('label', { text: 'Live holdings only', attr: { for: 'live-only', style: 'color:var(--text-muted); font-size:13px; cursor:pointer;' } });

const chart = wrap.createEl('div', {});

// ----- Render -----
const GREEN = 'var(--color-green, #3aa675)';
const RED   = 'var(--color-red, #c0504d)';
const ACC   = 'var(--interactive-accent, #5b6bf0)';
const FAINT = 'var(--text-faint, #8a8f98)';

function render() {
  chart.empty();

  // Filter
  let rows = data.slice();
  if (statusSel.value !== 'All') rows = rows.filter(r => r[3] === statusSel.value);
  if (liveCb.checked) rows = rows.filter(r => r[4] === 'Y');

  if (!rows.length) {
    chart.createEl('div', { text: 'No rows match the current filters.', attr: { style: 'color:var(--text-muted); padding:8px 0;' } });
    return;
  }

  // Parse all values once
  const parsed = rows.map(c => ({
    name:  c[1],
    tick:  c[2],
    stat:  c[3],
    live:  c[4] === 'Y',
    v: {
      '1W %':    parseNum(c[5]),
      '1M %':    parseNum(c[6]),
      '3M %':    parseNum(c[7]),
      'NTM P/E': parseNum(c[9]),
    },
  }));

  // Sort by selected metric — nulls sink to the bottom regardless of direction.
  const sortKey = sel.value;
  parsed.sort((a, b) => {
    const av = a.v[sortKey], bv = b.v[sortKey];
    if (av == null && bv == null) return 0;
    if (av == null) return 1;
    if (bv == null) return -1;
    return descending ? bv - av : av - bv;
  });

  // Per-metric cap: 90th percentile of |value| (returns) / 90th percentile (P/E).
  // P/E is unidirectional so we use a [0, cap] scale with the dot positioned by
  // ticker's value clamped at the cap.
  // 1Y intentionally excluded from chart bars (still in Universe table) — keeps
  // NTM P/E inside the visible viewport. To restore: add '1Y %' back here, add
  // '1Y %': { idx: 8, unit: '%' } to METRICS, and bump the grid templates from
  // 5→6 fixed cols (add another 110px column for the extra return bar).
  const RET_KEYS = ['1W %', '1M %', '3M %'];
  const retCaps = {};
  for (const k of RET_KEYS) {
    const vals = parsed.map(p => p.v[k]).filter(v => v != null).map(Math.abs);
    retCaps[k] = Math.max(pctile(vals, 0.90), 1e-9);
  }
  const peVals = parsed.map(p => p.v['NTM P/E']).filter(v => v != null && v > 0);
  const peCap = peVals.length ? Math.max(pctile(peVals, 0.90), 1e-9) : 100;
  const peMin = 0;

  const fmtRet = (v) => v == null ? '—' : (v >= 0 ? '+' : '') + v.toFixed(1) + '%';
  const fmtPe  = (v) => v == null ? '—' : v.toFixed(Math.abs(v) >= 1000 ? 0 : 1) + 'x';

  // Layout: name(170) | 1W(110) | 1M(110) | 3M(110) | 1Y(110) | NTM P/E(140)
  // Each bar slot: 70px bar + 35px value label.
  const grid = chart.createEl('div', {
    attr: { style: 'display:flex; flex-direction:column; gap:3px; font-size:12px; overflow-x:auto;' }
  });

  // Header strip
  const hdr = grid.createEl('div', {
    attr: { style: 'display:grid; grid-template-columns:170px 110px 110px 110px 140px; align-items:center; gap:8px; padding:4px 0 6px; border-bottom:1px solid var(--background-modifier-border); color:var(--text-faint); font-size:11px; font-weight:600;' }
  });
  hdr.createEl('div', { text: 'Ticker', attr: { style: 'text-align:right;' } });
  for (const k of RET_KEYS) hdr.createEl('div', { text: k, attr: { style: 'text-align:center;' } });
  hdr.createEl('div', { text: 'NTM P/E (peer scale)', attr: { style: 'text-align:center;' } });

  for (const p of parsed) {
    const row = grid.createEl('div', {
      attr: { style: 'display:grid; grid-template-columns:170px 110px 110px 110px 140px; align-items:center; gap:8px; padding:1px 0;' }
    });

    // Name — green if held, red if watchlist only. Status badge subscripted.
    const nameCell = row.createEl('div', {
      attr: { style: 'text-align:right; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;' }
    });
    nameCell.createEl('span', {
      text: p.name,
      attr: { style: 'color:' + (p.live ? GREEN : RED) + '; font-weight:600;' }
    });
    nameCell.createEl('span', {
      text: ' · ' + p.stat,
      attr: { style: 'color:var(--text-faint); font-size:10px;' }
    });

    // 4 return bars: diverging from a central zero line, scaled to per-metric cap.
    for (const k of RET_KEYS) {
      const v = p.v[k];
      const cap = retCaps[k];
      const cell = row.createEl('div', {
        attr: { style: 'display:grid; grid-template-columns:65px 40px; align-items:center; gap:3px;' }
      });
      const track = cell.createEl('div', {
        attr: { style: 'position:relative; height:12px; background:var(--background-modifier-border); border-radius:2px; overflow:hidden;' }
      });
      if (v != null) {
        const frac = Math.min(Math.abs(v), cap) / cap;
        const half = frac * 50;
        const color = v >= 0 ? GREEN : RED;
        track.createEl('div', { attr: { style:
          'position:absolute; top:0; height:100%; background:' + color + '; ' +
          (v >= 0 ? 'left:50%; width:' + half + '%; border-radius:0 2px 2px 0;'
                  : 'right:50%; width:' + half + '%; border-radius:2px 0 0 2px;') } });
        track.createEl('div', { attr: { style: 'position:absolute; left:50%; top:0; bottom:0; width:1px; background:var(--text-faint); opacity:0.5;' } });
      } else {
        track.createEl('div', { attr: { style: 'position:absolute; left:50%; top:0; bottom:0; width:1px; background:var(--text-faint); opacity:0.5;' } });
      }
      cell.createEl('div', {
        text: fmtRet(v),
        attr: { style: 'text-align:left; font-variant-numeric:tabular-nums; color:' + (v == null ? 'var(--text-faint)' : 'var(--text-muted)') + '; font-size:11px;' }
      });
    }

    // NTM P/E: peer-relative ruler [0, peCap] with a dot at the ticker's value.
    // Off-scale (above peCap, e.g. GAW 3241x) clamps to the right edge.
    const peV = p.v['NTM P/E'];
    const peCell = row.createEl('div', {
      attr: { style: 'display:grid; grid-template-columns:90px 45px; align-items:center; gap:3px;' }
    });
    const peTrack = peCell.createEl('div', {
      attr: { style: 'position:relative; height:12px; background:var(--background-modifier-border); border-radius:2px;' }
    });
    if (peV != null) {
      // Negative P/E = loss-maker. Render the ruler greyed-out with a small red marker
      // at the left edge so the user can see "loss-maker" at a glance.
      if (peV < 0) {
        const negDot = peTrack.createEl('div', {
          attr: { style: 'position:absolute; left:4px; top:50%; transform:translateY(-50%); width:8px; height:8px; border-radius:50%; background:' + RED + '; border:1.5px solid var(--background-primary); box-shadow:0 0 0 0.5px ' + RED + ';' }
        });
        negDot.title = `${p.name}: NTM P/E ${peV.toFixed(1)}x (negative — loss-maker)`;
      } else {
        const clamped = Math.min(peV, peCap);
        const fracPe = (clamped - peMin) / (peCap - peMin);
        const offScale = peV > peCap;
        const dot = peTrack.createEl('div', {
          attr: { style:
            'position:absolute; left:calc(' + (fracPe * 100) + '% - 5px); top:50%; transform:translateY(-50%); ' +
            'width:10px; height:10px; border-radius:50%; background:' + ACC + '; ' +
            'border:1.5px solid var(--background-primary); box-shadow:0 0 0 0.5px ' + ACC + ';' +
            (offScale ? ' outline:1.5px dashed var(--text-normal); outline-offset:1px;' : '') }
        });
        dot.title = `${p.name}: NTM P/E ${peV.toFixed(1)}x` + (offScale ? ' (off-scale — pinned to edge)' : '');
      }
      // Faint quartile ticks for visual reference
      for (const q of [0.25, 0.5, 0.75]) {
        peTrack.createEl('div', {
          attr: { style: 'position:absolute; left:' + (q * 100) + '%; top:0; bottom:0; width:1px; background:var(--text-faint); opacity:0.3;' }
        });
      }
    }
    peCell.createEl('div', {
      text: fmtPe(peV),
      attr: { style: 'text-align:left; font-variant-numeric:tabular-nums; color:' + (peV == null ? 'var(--text-faint)' : 'var(--text-muted)') + '; font-size:11px;' }
    });
  }

  // Footer caption — counts, scale notes, color key
  const liveCount = parsed.filter(p => p.live).length;
  const note = chart.createEl('div', { attr: { style: 'color:var(--text-faint); font-size:11px; margin-top:10px; line-height:1.6;' } });
  note.innerHTML =
    `<span style="color:${GREEN}; font-weight:600;">●</span> Live holding (${liveCount}) · ` +
    `<span style="color:${RED}; font-weight:600;">●</span> Watchlist only (${parsed.length - liveCount}) · ` +
    `total ${parsed.length} tickers · ` +
    `return bars capped at 90th percentile of |value| per metric · ` +
    `NTM P/E scale [0, ${peCap.toFixed(0)}x] · ` +
    `<span style="color:${ACC};">●</span> ringed dots are off-scale (>${peCap.toFixed(0)}x), pinned to right edge · ` +
    `<span style="color:${RED};">●</span> at left edge = negative NTM P/E (loss-maker)`;
}

sel.onchange = render;
statusSel.onchange = render;
liveCb.onchange = render;
sortBtn.onclick = () => { descending = !descending; sortBtn.setText(descending ? 'Sort ▼ high→low' : 'Sort ▲ low→high'); render(); };
render();
```

## Notes

- **Universe**: every thesis in `/Theses` except those with `status: closed` (currently zero). BTC-CRYPTO excluded — no NTM P/E concept for a non-equity asset.
- **Refresh budget**: ~70 tickers × 3 FMP endpoints (`quote`, `analyst-estimates`, `historical-price-eod/light`) = ~210 parallel calls per refresh. Lighter than [[Live Portfolio]]'s 7-endpoint Holdings cycle.
- **Live column**: Y/N flag re-read from [[Live Portfolio]]'s rendered Holdings table on every refresh — its column-3 Ticker values are the source of truth. Delete a row from Live Portfolio and its name flips from green to red here on next Watchlist refresh. Add a row there and it flips back to green.
- **Currency-neutrality**: returns are %, P/E is unitless — no currency-mixing problem (unlike Live Portfolio's Price column). Cross-row comparison is always valid.
- **Active set = rendered Universe table** (not the `TICKERS` array): same contract as Live Portfolio. Delete a row → stays gone on next refresh. Type a new ticker into column 3 of any non-header row → next refresh fills it via TICKERS metadata lookup. Clear the table body (header + separator only) → next refresh repopulates from full TICKERS.
- **Adding a NEW ticker not yet in TICKERS**: edit the `TICKERS = [...]` array in the dataviewjs block above (format: `{ n: 'Name', t: 'FMP_ticker', s: 'status' }`), then add the row to the table.
- **International tickers — best-effort FMP symbols**: where the thesis frontmatter `ticker:` field omits the exchange suffix (e.g., `IQE` → `IQE.L`, `KLA` → `KLAC`, `GAW` → `GAW.L`, `WTC` → `WTC.AX`, `RELIANCE` → `RELIANCE.NS`, `EDEL` → `EDELWEISS.NS`, `EINK` → `8069.TW`, `KAMBI` → `KAMBI.ST`, `LPKF` → `LPK.DE`, `CSU` → `CSU.TO`, `TOTO` → `5332.T`, `MediaTek` → `2454.TW`, `DISCO` → `6146.T`) the TICKERS array carries the FMP-correct form. `CATL` (Contemporary Amperex Technology) carries `300750.SZ` (Shenzhen A-share primary listing) as a best-effort guess, unverified against FMP's actual coverage — the thesis itself records no `fmp_symbol`. If a ticker returns `—` cells across the board after refresh, the FMP symbol is likely wrong — check the `t:` value in TICKERS.
- **ETFs (GLD)**: returns refresh normally; NTM P/E shows `—` since there are no earnings estimates.
- **Loss-makers** (negative trailing EPS or negative NTM EPS): P/E LTM-style "negative multiple" is mathematically defined but economically meaningless. The chart renders a small red dot at the left edge of the P/E ruler for negative NTM P/E so loss-makers are visually flagged rather than dropped or rendered as misleading high values.
- **Bar scaling**: each return metric (1W / 1M / 3M) is independently scaled to the 90th percentile of |value| across the current filter set — so one outlier doesn't crush every other bar. True values always shown as labels next to the bar. NTM P/E uses [0, 90th percentile] scaling on the same principle. **1Y returns are kept in the Universe table but dropped from the chart** so the NTM P/E ruler fits inside the visible viewport on a standard Obsidian editor width — restore via the inline instructions next to `RET_KEYS` in the chart block.
- **Sort & filter**: chart-only — does not modify the table. Sort metric defaults to 3M return (the user's chosen workhorse timeframe — long enough to filter noise, short enough to surface recent moves). Status filter ("All" / active / monitoring / draft) and "Live holdings only" checkbox compose freely.
- **Auto-rerender**: the Chart block re-runs whenever the file changes (Dataview's default behavior), so clicking Refresh in the fetcher block updates the visualization automatically.

## Mental Model Batch Plan

Segmentation of all 70 watchlist names into 10 sector-coherent batches for sequential mental-models passes (per CLAUDE.md mandatory read + READING PROTOCOL). Run with "run batch N" — each run reads [[Generalist - Overview]] + the batch's listed conditional files, applies triggers/lenses as hypotheses-to-test, and updates each thesis note's `## Mental Models` section + Log. Status: ⬜ pending / ✅ done.

| Batch | Theme | Names | Mental-model load (beyond Generalist) | Status |
| --- | --- | --- | --- | --- |
| 1 | WFE / deposition & packaging equipment | [[Theses/AMAT - Applied Materials\|AMAT]] · [[Theses/LRCX - Lam Research\|LRCX]] · [[Theses/KLA - KLA Corporation\|KLA]] · [[Theses/ASMI - ASM International\|ASMI]] · [[Theses/BESI - BE Semiconductor Industries\|BESI]] · [[Theses/AIXA - Aixtron\|AIXA]] · [[Theses/036930 - Jusung Engineering\|Jusung]] | Industry - Semiconductors, both lenses | ✅ 2026-07-09 (evidence-tested, 8-agent web sweep) |
| 2 | Test / probe / power & niche equipment | [[Theses/6857 - Advantest\|Advantest]] · [[Theses/TER - Teradyne\|TER]] · [[Theses/FORM - FormFactor\|FORM]] · [[Theses/AEHR - Aehr Test Systems\|AEHR]] · [[Theses/LPKF - LPKF Laser & Electronics\|LPKF]] · [[Theses/VICR - Vicor Corporation\|VICR]] · [[Theses/6981 - Murata Manufacturing\|Murata]] | Industry - Semiconductors, both lenses | ✅ 2026-07-09 (evidence-tested, 7-agent web sweep) |
| 3 | Compute / logic | [[Theses/NVDA - Nvidia\|NVDA]] · [[Theses/AMD - Advanced Micro Devices\|AMD]] · [[Theses/AVGO - Broadcom\|AVGO]] · [[Theses/TSM - Taiwan Semiconductor\|TSM]] · [[Theses/MRVL - Marvell Technology\|MRVL]] · [[Theses/INTC - Intel\|INTC]] · [[Theses/CBRS - Cerebras Systems\|CBRS]] | Industry - Semiconductors, both lenses | ✅ 2026-07-09 (evidence-tested, 7-agent web sweep) |
| 4 | Memory / storage & AI datacenter | [[Theses/000660 - SK Hynix\|SK Hynix]] · [[Theses/SNDK - SanDisk\|SNDK]] · [[Theses/285A - Kioxia\|Kioxia]] · [[Theses/PSTG - Pure Storage\|PSTG]] · [[Theses/CRWV - CoreWeave\|CRWV]] · [[Theses/NBIS - Nebius Group\|NBIS]] · [[Theses/VRT - Vertiv Holdings\|VRT]] | Industry - Semiconductors, Value Layer Monopoly | ✅ 2026-07-10 (evidence-tested, 7-agent web sweep) |
| 5 | Photonics / compound semis / connectivity | [[Theses/LITE - Lumentum\|LITE]] · [[Theses/AAOI - Applied Optoelectronics\|AAOI]] · [[Theses/SIVE - Sivers Semiconductors\|SIVE]] · [[Theses/IQE - IQE\|IQE]] · [[Theses/EINK - E Ink Holdings\|EINK]] · [[Theses/SKM - SK Telecom\|SKM]] | Industry - Semiconductors, Value Layer Monopoly | ✅ 2026-07-10 (evidence-tested, 6-agent web sweep) |
| 6 | Enterprise software & security | [[Theses/PLTR - Palantir\|PLTR]] · [[Theses/NOW - ServiceNow\|NOW]] · [[Theses/PANW - Palo Alto Networks\|PANW]] · [[Theses/CRWD - CrowdStrike Holdings\|CRWD]] · [[Theses/NET - Cloudflare\|NET]] · [[Theses/INTU - Intuit\|INTU]] · [[Theses/CSU - Constellation Software\|CSU]] | Automation & AI Readiness, Value Layer Monopoly | ✅ 2026-07-10 (evidence-tested, 7-agent web sweep) |
| 7 | Vertical SaaS & platform toll-takers | [[Theses/SHOP - Shopify\|SHOP]] · [[Theses/PCOR - Procore Technologies\|PCOR]] · [[Theses/IOT - Samsara\|IOT]] · [[Theses/WTC - WiseTech Global\|WTC]] · [[Theses/APP - AppLovin\|APP]] · [[Theses/DUOL - Duolingo\|DUOL]] · [[Theses/KAMBI - Kambi Group\|KAMBI]] | Automation & AI Readiness, Value Layer Monopoly | ✅ 2026-07-10 (evidence-tested, 7-agent web sweep) |
| 8 | Consumer internet / media / IP | [[Theses/META - Meta\|META]] · [[Theses/NFLX - Netflix\|NFLX]] · [[Theses/SPOT - Spotify\|SPOT]] · [[Theses/PINS - Pinterest\|PINS]] · [[Theses/UBER - Uber\|UBER]] · [[Theses/TTWO - Take-Two Interactive\|TTWO]] · [[Theses/GAW - Games Workshop\|GAW]] | Automation & AI Readiness | ✅ 2026-07-10 (evidence-tested, 7-agent web sweep) |
| 9 | Consumer / health / real assets | [[Theses/HIMS - Hims & Hers Health\|HIMS]] · [[Theses/ISRG - Intuitive Surgical\|ISRG]] · [[Theses/MTN - Vail Resorts\|MTN]] · [[Theses/5332 - TOTO Ltd\|TOTO]] · [[Theses/2802 - Ajinomoto\|Ajinomoto]] · [[Theses/OPEN - Opendoor\|OPEN]] · [[Theses/CSGP - CoStar Group\|CSGP]] | Automation & AI Readiness | ✅ 2026-07-10 (evidence-tested, 7-agent web sweep) |
| 10 | Energy / commodities / financial infra | [[Theses/LNG - Cheniere Energy\|LNG]] · [[Theses/CCJ - Cameco\|CCJ]] · [[Theses/GLD - SPDR Gold Shares\|GLD]] · [[Theses/STNG - Scorpio Tankers\|STNG]] · [[Theses/RELIANCE - Reliance Industries\|RELIANCE]] · [[Theses/EDEL - Edelweiss Financial Group\|EDEL]] · [[Theses/CRCL - Circle Internet Group\|CRCL]] · [[Theses/DE - John Deere\|DE]] | Value Layer Monopoly (CRCL, EDEL); Automation (DE) | ✅ 2026-07-10 (evidence-tested, 8-agent web sweep) |

Batch-run contract: (a) read Generalist - Overview + listed conditional files once per batch; (b) per name, read the thesis note, apply fired triggers as hypotheses-to-test (never verdicts), merge into `## Mental Models` per `.claude/skills/_shared/mental-models-section.md` — no churn if nothing fires; (c) append a thesis Log entry per modified note (non-skill-origin prefix, e.g. `Mental models pass:`); (d) flip this table's Status to ✅ with date; (e) do not touch conviction/status frontmatter — flag candidates for `/status` instead.

## Log
- 2026-08-27: Added 26 missing theses tickers to TICKERS + Universe stub rows (all `draft` except SpaceX `active`/held; `—` placeholders pending refresh): Elite Material (2383.TW), MediaTek (2454.TW), Nitto Boseki (3110.T), DISCO (6146.T), WinWay Technology (6515.TW), Taiyo Yuden (6976.T), Astera Labs (ALAB), Arm Holdings (ARM), Bloom Energy (BE), Camtek (CAMT), Contemporary Amperex Technology (300750.SZ, best-effort — unverified against FMP coverage, no fmp_symbol on the thesis), Coherent (COHR), Credo Technology (CRDO), Grindr (GRND), Robinhood Markets (HOOD), IREN Limited (IREN), Live Nation Entertainment (LYV), Micron Technology (MU), On Holding (ONON), Onto Innovation (ONTO), Oracle Corporation (ORCL), Sea Limited (SE), Soitec (SOI.PA), SpaceX (SPCX), Tower Semiconductor (TSEM), Vishay Intertechnology (VSH); universe 70→96 (BTC-CRYPTO stays excluded per existing convention — non-equity asset). Applied 15 Status corrections to existing rows: 13 per explicit user direction — Cheniere (LNG) active→draft, Procore (PCOR) active→draft, Advantest (6857.T), Ajinomoto (2802.T), AppLovin (APP), Circle Internet (CRCL), CoreWeave (CRWV), Duolingo (DUOL), John Deere (DE), Kioxia (285A.T), Vertiv Holdings (VRT), WiseTech Global (WTC.AX) monitoring→active, Cerebras (CBRS) draft→active — plus 2 discovered-drift fixes to bring the tracker back in line with actual thesis frontmatter: Uber (UBER) monitoring→active (thesis was already active) and Nebius Group (NBIS) draft→active (thesis flipped active earlier the same day per the Neoclouds sector Log). All 13 corresponding thesis frontmatter statuses + Log entries updated to match; sector-note Active Theses listings updated where present (LNG, Building & Construction Software, Neoclouds, ABF Substrates, Semiconductor Test Equipment, Compute & AI Compute Accelerators). Mental Model Batch Plan not extended to the 26 new names — flagged for a future batch-planning pass.
- 2026-07-09: Added Cerebras (CBRS, NASDAQ — FMP symbol verified) to TICKERS + Universe stub row as draft/watchlist-only; universe 69→70. Added CBRS to Batch 3 (Compute / logic) in the Mental Model Batch Plan.
- 2026-07-09: Added Mental Model Batch Plan — 69 watchlist names segmented into 10 sector-coherent batches (sizes 6–8) for sequential mental-models passes; batches 1–5 semis-loaded, 6–7 value-layer/automation-loaded, 8–10 generalist+selective lenses. All pending; run via "run batch N".
- 2026-06-08: Dropped the 1Y return bar from the chart so the NTM P/E ruler fits inside a standard Obsidian editor viewport (was being clipped on the right edge). 1Y data is still fetched and stored in the Universe table — restoration is 3 lines: re-add `'1Y %'` to `RET_KEYS`, re-add `'1Y %': { idx: 8, unit: '%' }` to `METRICS`, bump both `grid-template-columns` from 5 fixed cols (170/110/110/110/140) back to 6 (170/110/110/110/110/140). Inline restoration comment placed next to `RET_KEYS`. Sort dropdown auto-drops 1Y because it's populated from `Object.keys(METRICS)`.
- 2026-06-08: Initialised Watchlist tracker — 69 tickers covering every active / monitoring / draft thesis (BTC-CRYPTO excluded). Reuses [[Live Portfolio]]'s FMP fetch pattern, marker-delimited table contract, and read-only chart-parses-table pattern. New cross-file read: parses Live Portfolio's rendered Holdings table on every refresh to derive the Live Y/N flag, so green (held) / red (watchlist-only) coloring in the chart auto-syncs with portfolio edits. Chart layout: one row per ticker, four diverging return bars (1W/1M/3M/1Y, green up / red down, zero-centered, per-metric 90th-pct scale) + a NTM P/E peer-relative ruler with a dot (loss-makers flagged red at the left edge, off-scale names ringed at the right edge). Sort default 3M return desc; metric and direction both toggleable. Status dropdown and Live-only checkbox layer on top of sort. FMP budget ~207 calls per refresh (3 endpoints × 69 tickers in parallel). Note: the literal table-marker string is intentionally never written into JS comments or markdown prose in this file — every reference uses string concatenation or rephrasing so the matching regex can't match its own source (the same defense Live Portfolio uses).
