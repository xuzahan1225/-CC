#!/bin/bash
# second-brain-lint: 确定性检查 CC 编译的 wiki 页面质量
FILE="$1"
ISSUES=0

[ -z "$FILE" ] && echo msg:No file specified && exit 1
[ ! -f "$FILE" ] && echo msg:File not found: '' && exit 1

# 检查1: 有来源标注吗？
if ! grep -q "> 来源:" "$FILE"; then
    echo "  ❌ 缺少来源标注"
    ISSUES=$((ISSUES+1))
fi

# 检查2: 有状态标记吗？
if ! grep -qE "[✅📖⚠️🕐]" "$FILE"; then
    echo "  ❌ 缺少状态标记"
    ISSUES=$((ISSUES+1))
fi

# 检查3: 有空内容段吗？
if grep -qE "^$" "$FILE" && [ $(wc -l < "$FILE") -lt 20 ]; then
    echo "  ⚠️ 内容偏少（<20行）"
    ISSUES=$((ISSUES+1))
fi

# 检查4: 有疑似编造内容吗？（"probably" "might be" "看起来"）
if grep -qiE "probably|might be|看起来|应该是|推测" "$FILE"; then
    echo "  ⚠️ 含推测性语言"
    ISSUES=$((ISSUES+1))
fi

echo "{\"issues\":$ISSUES,\"file\":\"$FILE\"}"
exit $ISSUES
