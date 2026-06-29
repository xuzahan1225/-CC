#!/bin/bash
# 将markdown日报转换为飞书友好格式

file="$1"
date_str=$(basename "$file" .md)

echo "📰 知夏日报 · $date_str"
echo ""

# 提取引言
grep "^>" "$file" | head -1
echo ""

# 转换板块内容
awk '
BEGIN { in_section = 0 }
/^## / {
    if (in_section) print ""
    gsub(/^## /, "")
    print $0
    in_section = 1
    next
}
/^- / {
    gsub(/^- /, "• ")
    gsub(/\[/, "")
    gsub(/\]/, " —")
    gsub(/ → .*$/, "")
    print $0
}
/^监控命中/ { print ""; print $0 }
' "$file"

echo ""
echo "📅 $date_str | 共 $(grep -c "^- " "$file") 条"
