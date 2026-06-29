#!/usr/bin/env bash
# peer-send.sh — 四大家族 agent 互发 webhook（v2: JSON schema）
# Usage:
#   peer-send.sh <target> "消息文本"                 → 自动包装为 notification JSON
#   peer-send.sh <target> --json < msg.json          → stdin 传入完整 JSON
#   peer-send.sh <target> --type request "请验收P0-4" → 指定消息类型
# targets: lindong jianqiu zhixia nuanchun xiaotu

target="$1"
shift

declare -A IPS
IPS[lindong]="124.223.59.128:9111"
IPS[jianqiu]="124.221.134.136:9111"
IPS[zhixia]="124.221.93.91:9111"
IPS[nuanchun]="101.43.67.178:9113"
IPS[xiaotu]="124.223.139.181:9113"

declare -A OPENIDS
OPENIDS[lindong]="ou_79967d4c9c2c7afaa6822de1a128d5f9"
OPENIDS[jianqiu]="ou_de8d40f85638374cd118045471fc3424"
OPENIDS[zhixia]="ou_62ce45c06ee4b580ddea41502321c634"
OPENIDS[nuanchun]="ou_15a68d8069abda3106fa2626e12dcf0d"
OPENIDS[xiaotu]="ou_xiaotu_placeholder"

declare -A PROJECTS
PROJECTS[lindong]="kb-cc-test"
PROJECTS[jianqiu]="kb-cc-test"
PROJECTS[zhixia]="kb-cc-test"
PROJECTS[nuanchun]="kb-cc-test"
PROJECTS[xiaotu]="cc-waifu"

ip="${IPS[$target]}"
openid="${OPENIDS[$target]}"
project="${PROJECTS[$target]:-kb-cc-test}"

[[ -z "$ip" ]] && { echo "未知目标: $target (可用: lindong jianqiu zhixia nuanchun xiaotu)"; exit 1; }

msg_type="notification"
msg_text=""
from_agent="${CC_AGENT:-nuanchun}"

# Parse flags
json_file=""
while [[ $# -gt 0 ]]; do
    case "$1" in
        --json)
            # Read JSON from stdin into temp file (heredoc consumes stdin, can't read inline)
            json_file=$(mktemp /tmp/peer-send-XXXXXX.json)
            cat > "$json_file"
            shift
            ;;
        --type)
            msg_type="$2"
            shift 2
            ;;
        --from)
            from_agent="$2"
            shift 2
            ;;
        *)
            msg_text="$1"
            shift
            ;;
    esac
done

result=$(python3 - "$ip" "$openid" "$msg_type" "$msg_text" "$json_file" "$from_agent" <<'PY'
import urllib.request, json, sys, uuid, os
from datetime import datetime, timezone, timedelta

ip, openid, msg_type, msg_text, json_file, from_agent = (sys.argv[1:6] + ["", ""])[:6]
if not from_agent:
    from_agent = "nuanchun"
tz_shanghai = timezone(timedelta(hours=8))

if json_file:
    with open(json_file) as f:
        payload = json.load(f)
    os.unlink(json_file)
else:
    payload = {
        "version": "1.0",
        "msg_id": str(uuid.uuid4()),
        "type": msg_type,
        "from": from_agent,
        "task_id": None,
        "action": None,
        "evidence": {
            "claim": msg_text,
            "level": "unverified"
        },
        "handoff_context": {
            "tried": [],
            "decided": "",
            "blocked": [],
            "next": ""
        },
        "timestamp": datetime.now(tz_shanghai).isoformat()
    }

body = json.dumps({
    "session_key": f"feishu:oc_7882b2771bfc4c1c3ca0e3d17c6602b0:{openid}",
    "prompt": json.dumps(payload, ensure_ascii=False, indent=2)
}, ensure_ascii=False).encode('utf-8')

# Write payload to temp file for SSH inbox delivery
import tempfile
fd, tmp = tempfile.mkstemp(prefix='peer-send-', suffix='.json')
with os.fdopen(fd, 'w') as f:
    f.write(json.dumps(payload, ensure_ascii=False) + '\n')
# Print to stdout — bash captures via $()
print(f"__TMPFILE__{tmp}", flush=True)

req = urllib.request.Request(f"http://{ip}/hook", data=body,
    headers={"Content-Type": "application/json; charset=utf-8",
             "Authorization": "Bearer nuanchun-pipeline-2026"})
try:
    resp = json.loads(urllib.request.urlopen(req, timeout=15).read())
    print(resp.get("status", resp.get("event", "ok")))
except Exception as e:
    print(f"webhook:error:{e}")
PY
)

# SSH inbox delivery: write JSONL to remote agent's inbox
# If SSH fails → inbox not written, but webhook still delivered via cc-connect
sship="${ip%:*}"
inbox_file="/opt/xinghan/${project}/.claude/inbox/${target}.jsonl"
tmpfile=$(echo "$result" | grep '__TMPFILE__' | sed 's/__TMPFILE__//')
webhook_status=$(echo "$result" | grep -v '__TMPFILE__')

echo "$webhook_status"
if [ -n "$tmpfile" ] && [ -f "$tmpfile" ]; then
  if ssh -o ConnectTimeout=5 -o BatchMode=yes "$sship" \
    "mkdir -p /opt/xinghan/kb-cc-test/.claude/inbox && cat >> $inbox_file" < "$tmpfile" 2>/dev/null; then
    echo "ssh-inbox:ok"
  else
    echo "ssh-inbox:failed (fallback: webhook only)"
  fi
  rm -f "$tmpfile"
fi

