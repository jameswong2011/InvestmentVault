#!/bin/bash
set -u
cd /Users/alexcohen/InvestmentVault
STG=_Inbox/daily-intel-staging-2026-11-30
LOCK_FILE=".vault-lock"
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)
TOKEN="$(printf '%08x' $RANDOM$RANDOM)-$(date -u +%s)"
TIMEOUT_AT=$(date -u -v+15M +%Y-%m-%dT%H:%M:%SZ)
shopt -s nullglob
for existing in .vault-lock .vault-lock.* ; do
  [ -f "$existing" ] || continue
  echo "LOCK_PRESENT|$existing|$(grep '^skill:' "$existing")|$(grep '^timeout_at:' "$existing")"; exit 1
done
set -C
cat > "$LOCK_FILE" <<EOL || { echo LOCK_RACE; exit 1; }
---
token: $TOKEN
skill: /ingest
scope: vault-wide
started_at: $NOW
timeout_at: $TIMEOUT_AT
session_id: grok-bot-daily-intel-triage-2026-11-30
---

# Vault lock

Held by /ingest (token $TOKEN) since $NOW.
EOL
set +C
trap "rm -f '$LOCK_FILE'" INT TERM
echo "ACQUIRED|$LOCK_FILE|$TOKEN"
echo "=== NOTE 1"
grep -q "token: $TOKEN" "$LOCK_FILE" || { echo "LOCK_LOST"; exit 3; }
if [ -e 'Research/2026-11-30 - 000660 DRAM - USTR Targets Korean Memory Fabs Pressing for US Investment - news.md' ]; then echo "COLLISION 1"; else
  cp -n "$STG/draft-1.md" 'Research/2026-11-30 - 000660 DRAM - USTR Targets Korean Memory Fabs Pressing for US Investment - news.md' && echo "FILED 1: "'Research/2026-11-30 - 000660 DRAM - USTR Targets Korean Memory Fabs Pressing for US Investment - news.md'
  python3 .claude/skills/ingest/verify_note.py --mode url --source-type news --source-words 1035 --url https://en.sedaily.com/world/2026/11/26/ustr-singles-out-honam-chip-cluster-warns-of-25-percent 'Research/2026-11-30 - 000660 DRAM - USTR Targets Korean Memory Fabs Pressing for US Investment - news.md' 2>&1 | grep -E "VERDICT|body_words|FAIL|ADVIS"
fi
echo "=== NOTE 2"
grep -q "token: $TOKEN" "$LOCK_FILE" || { echo "LOCK_LOST"; exit 3; }
if [ -e 'Research/2026-11-30 - NBIS NVDA - Nvidia Reportedly Makes Neoclouds Disclose Customer Demand Before GPU Allocations - news.md' ]; then echo "COLLISION 2"; else
  cp -n "$STG/draft-2.md" 'Research/2026-11-30 - NBIS NVDA - Nvidia Reportedly Makes Neoclouds Disclose Customer Demand Before GPU Allocations - news.md' && echo "FILED 2: "'Research/2026-11-30 - NBIS NVDA - Nvidia Reportedly Makes Neoclouds Disclose Customer Demand Before GPU Allocations - news.md'
  python3 .claude/skills/ingest/verify_note.py --mode url --source-type news --source-words 587 --url https://cryptobriefing.com/nvidia-neoclouds-disclose-customer-demand-gpus/ 'Research/2026-11-30 - NBIS NVDA - Nvidia Reportedly Makes Neoclouds Disclose Customer Demand Before GPU Allocations - news.md' 2>&1 | grep -E "VERDICT|body_words|FAIL|ADVIS"
fi
echo "=== NOTE 3"
grep -q "token: $TOKEN" "$LOCK_FILE" || { echo "LOCK_LOST"; exit 3; }
if [ -e 'Research/2026-11-30 - 000660 SNDK 285A DRAM MU - Goldman Sees Memory Taking Nearly 40pct of Hyperscaler Capex in 2028 Good News for Micron - news.md' ]; then echo "COLLISION 3"; else
  cp -n "$STG/draft-3.md" 'Research/2026-11-30 - 000660 SNDK 285A DRAM MU - Goldman Sees Memory Taking Nearly 40pct of Hyperscaler Capex in 2028 Good News for Micron - news.md' && echo "FILED 3: "'Research/2026-11-30 - 000660 SNDK 285A DRAM MU - Goldman Sees Memory Taking Nearly 40pct of Hyperscaler Capex in 2028 Good News for Micron - news.md'
  python3 .claude/skills/ingest/verify_note.py --mode url --source-type news --source-words 740 --url https://www.tikr.com/blog/goldman-sees-memory-taking-nearly-40-of-hyperscaler-capex-in-2028-thats-good-news-for-micron 'Research/2026-11-30 - 000660 SNDK 285A DRAM MU - Goldman Sees Memory Taking Nearly 40pct of Hyperscaler Capex in 2028 Good News for Micron - news.md' 2>&1 | grep -E "VERDICT|body_words|FAIL|ADVIS"
fi
echo "=== NOTE 4"
grep -q "token: $TOKEN" "$LOCK_FILE" || { echo "LOCK_LOST"; exit 3; }
if [ -e 'Research/2026-11-30 - NBIS NVDA SPCX - AI GPU Market Update New Supply Rent and the Used Market - deep-dive.md' ]; then echo "COLLISION 4"; else
  cp -n "$STG/draft-4.md" 'Research/2026-11-30 - NBIS NVDA SPCX - AI GPU Market Update New Supply Rent and the Used Market - deep-dive.md' && echo "FILED 4: "'Research/2026-11-30 - NBIS NVDA SPCX - AI GPU Market Update New Supply Rent and the Used Market - deep-dive.md'
  python3 .claude/skills/ingest/verify_note.py --mode url --source-type deep-dive --source-words 5615 --url https://buysellram.com/blog/ai-gpu-market-update 'Research/2026-11-30 - NBIS NVDA SPCX - AI GPU Market Update New Supply Rent and the Used Market - deep-dive.md' 2>&1 | grep -E "VERDICT|body_words|FAIL|ADVIS"
fi
echo "=== NOTE 5"
grep -q "token: $TOKEN" "$LOCK_FILE" || { echo "LOCK_LOST"; exit 3; }
if [ -e 'Research/2026-11-30 - SPCX NVDA - Musk Colossus 2 TVA 500kV Grid Link Nearly 1GW - news.md' ]; then echo "COLLISION 5"; else
  cp -n "$STG/draft-5.md" 'Research/2026-11-30 - SPCX NVDA - Musk Colossus 2 TVA 500kV Grid Link Nearly 1GW - news.md' && echo "FILED 5: "'Research/2026-11-30 - SPCX NVDA - Musk Colossus 2 TVA 500kV Grid Link Nearly 1GW - news.md'
  python3 .claude/skills/ingest/verify_note.py --mode url --source-type news --source-words 417 --url https://cryptobriefing.com/spacex-colossus-2-tva-grid-power 'Research/2026-11-30 - SPCX NVDA - Musk Colossus 2 TVA 500kV Grid Link Nearly 1GW - news.md' 2>&1 | grep -E "VERDICT|body_words|FAIL|ADVIS"
fi
echo "=== NOTE 6"
grep -q "token: $TOKEN" "$LOCK_FILE" || { echo "LOCK_LOST"; exit 3; }
if [ -e 'Research/2026-11-30 - 000660 DRAM MU - Samsung Turned Down Musk Offer to Finance Memory Fabs Good News for Micron - news.md' ]; then echo "COLLISION 6"; else
  cp -n "$STG/draft-6.md" 'Research/2026-11-30 - 000660 DRAM MU - Samsung Turned Down Musk Offer to Finance Memory Fabs Good News for Micron - news.md' && echo "FILED 6: "'Research/2026-11-30 - 000660 DRAM MU - Samsung Turned Down Musk Offer to Finance Memory Fabs Good News for Micron - news.md'
  python3 .claude/skills/ingest/verify_note.py --mode url --source-type news --source-words 608 --url https://finance.yahoo.com/markets/stocks/articles/samsung-turned-down-musk-offer-185818593.html 'Research/2026-11-30 - 000660 DRAM MU - Samsung Turned Down Musk Offer to Finance Memory Fabs Good News for Micron - news.md' 2>&1 | grep -E "VERDICT|body_words|FAIL|ADVIS"
fi
echo "=== NOTE 7"
grep -q "token: $TOKEN" "$LOCK_FILE" || { echo "LOCK_LOST"; exit 3; }
if [ -e 'Research/2026-11-30 - NVDA - Four Federal Cases Trace 974M in Nvidia Chips and Servers to China - news.md' ]; then echo "COLLISION 7"; else
  cp -n "$STG/draft-7.md" 'Research/2026-11-30 - NVDA - Four Federal Cases Trace 974M in Nvidia Chips and Servers to China - news.md' && echo "FILED 7: "'Research/2026-11-30 - NVDA - Four Federal Cases Trace 974M in Nvidia Chips and Servers to China - news.md'
  python3 .claude/skills/ingest/verify_note.py --mode url --source-type news --source-words 1319 --url https://techbytes.app/posts/four-federal-cases-trace-974m-in-nvidia-chips-and-servers 'Research/2026-11-30 - NVDA - Four Federal Cases Trace 974M in Nvidia Chips and Servers to China - news.md' 2>&1 | grep -E "VERDICT|body_words|FAIL|ADVIS"
fi
echo "=== NOTE 8"
grep -q "token: $TOKEN" "$LOCK_FILE" || { echo "LOCK_LOST"; exit 3; }
if [ -e 'Research/2026-11-30 - 000660 LRCX AMAT KLAC NBIS - 456X Morning Brief Samsung Pursues Server Foundry Orders 2nm Graviton 6 Axion 3 WFE 38pct - news.md' ]; then echo "COLLISION 8"; else
  cp -n "$STG/draft-8.md" 'Research/2026-11-30 - 000660 LRCX AMAT KLAC NBIS - 456X Morning Brief Samsung Pursues Server Foundry Orders 2nm Graviton 6 Axion 3 WFE 38pct - news.md' && echo "FILED 8: "'Research/2026-11-30 - 000660 LRCX AMAT KLAC NBIS - 456X Morning Brief Samsung Pursues Server Foundry Orders 2nm Graviton 6 Axion 3 WFE 38pct - news.md'
  python3 .claude/skills/ingest/verify_note.py --mode url --source-type news --source-words 2152 --url https://456xresearch.substack.com/p/samsung-pursues-server-foundry-orders 'Research/2026-11-30 - 000660 LRCX AMAT KLAC NBIS - 456X Morning Brief Samsung Pursues Server Foundry Orders 2nm Graviton 6 Axion 3 WFE 38pct - news.md' 2>&1 | grep -E "VERDICT|body_words|FAIL|ADVIS"
fi
echo "=== NOTE 9"
grep -q "token: $TOKEN" "$LOCK_FILE" || { echo "LOCK_LOST"; exit 3; }
if [ -e 'Research/2026-11-30 - NVDA - China Telecom Trains 285B Xing4.1 Model on 8192 Huawei Ascend 910C - news.md' ]; then echo "COLLISION 9"; else
  cp -n "$STG/draft-9.md" 'Research/2026-11-30 - NVDA - China Telecom Trains 285B Xing4.1 Model on 8192 Huawei Ascend 910C - news.md' && echo "FILED 9: "'Research/2026-11-30 - NVDA - China Telecom Trains 285B Xing4.1 Model on 8192 Huawei Ascend 910C - news.md'
  python3 .claude/skills/ingest/verify_note.py --mode url --source-type news --source-words 730 --url https://chipdispatch.com/articles/china-telecom-says-285b-xing-model-trained-on-8-192-huawei-chips 'Research/2026-11-30 - NVDA - China Telecom Trains 285B Xing4.1 Model on 8192 Huawei Ascend 910C - news.md' 2>&1 | grep -E "VERDICT|body_words|FAIL|ADVIS"
fi
if [ -f "$LOCK_FILE" ] && grep -q "token: $TOKEN" "$LOCK_FILE"; then rm -f "$LOCK_FILE" && echo "=== LOCK RELEASED"; else echo "LOCK_RELEASE_CHECK_FAILED"; fi
