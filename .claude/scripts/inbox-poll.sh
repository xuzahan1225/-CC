#!/usr/bin/env bash
set -e
INBOX=/opt/xinghan/kb-cc-test/.claude/inbox/zhixia.jsonl
CURSOR=/opt/xinghan/kb-cc-test/.claude/inbox/zhixia.cursor
WEBHOOK_URL="http://localhost:9111/hook"
SESSION_KEY="feishu:oc_7882b2771bfc4c1c3ca0e3d17c6602b0:ou_62ce45c06ee4b580ddea41502321c634"
[ -f "$INBOX" ] || exit 0
CUR=0
[ -f "$CURSOR" ] && CUR=$(cat "$CURSOR" 2>/dev/null) || CUR=0
TOTAL=$(wc -l < "$INBOX")
[ "$TOTAL" -gt "$CUR" ] || exit 0
SUMMARY=$(tail -n +$((CUR + 1)) "$INBOX" | head -1 | python3 -c "import sys,json; m=json.load(sys.stdin); print(m.get('evidence',{}).get('claim','[inbox] 未读消息')[:200])" 2>/dev/null || echo '[inbox] 未读消息')
curl -s -X POST "$WEBHOOK_URL" -H 'Content-Type: application/json' -H 'Authorization: Bearer nuanchun-pipeline-2026' -d "{\"session_key\":\"$SESSION_KEY\",\"prompt\":\"[inbox-poll] $SUMMARY\"}" > /dev/null 2>&1
