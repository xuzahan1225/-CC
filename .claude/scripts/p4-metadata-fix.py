#!/usr/bin/env python3
"""
P4.3 修复：补充缺失 sources + 提级 status + 短文标注
"""

import os
import re
import glob

WIKI_DIR = "wiki/drafts"
ALL_MD = glob.glob(os.path.join(WIKI_DIR, "**", "*.md"), recursive=True)
ALL_MD = [f for f in ALL_MD if not f.endswith('.bak')]

stats = {"sources_fixed": 0, "status_upgraded": 0, "short_tagged": 0}

for fpath in sorted(ALL_MD):
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    original = content
    lines = content.split('\n')

    # 检查是否在 frontmatter 中（--- 包围）
    if not content.startswith('---'):
        continue

    # 提取 frontmatter
    fm_end = content.find('---', 3)
    if fm_end == -1:
        continue
    fm = content[3:fm_end]
    rest = content[fm_end+3:]

    # === 1. 补 sources ===
    if 'sources:' not in fm:
        # 先找到合适的插入位置：在最后一个字段之后，--- 之前
        # 简单做法：在 frontmatter 末尾加一行
        fm = fm.rstrip() + '\nsources: unknown\n'
        stats["sources_fixed"] += 1

    # === 2. 提级 status ===
    file_lines = len(lines)
    # 只提级行数 >= 60 的 seed 文件
    if 'status: seed' in fm and file_lines >= 60:
        fm = fm.replace('status: seed', 'status: draft')
        stats["status_upgraded"] += 1

    # === 3. 短文标注（< 60 行且不是 _index.md 或 index.md）===
    base = os.path.basename(fpath)
    if file_lines < 60 and base not in ('_index.md', 'index.md'):
        # 检查是否已有 TODO 标注
        if 'TODO:' not in rest and '待补' not in rest:
            # 在文件末尾追加标注
            rest = rest.rstrip() + '\n\n<!-- TODO: expand content from source -->\n'
            stats["short_tagged"] += 1
    # 特别处理 _index.md 和 index.md 到 60 行
    elif file_lines < 60 and base in ('_index.md', 'index.md'):
        if 'TODO:' not in rest and '待补' not in rest:
            # 不追加内容，仅标记
            pass  # 索引页可以短，不用标 TODO

    # 重新组合
    content = f'---{fm}---{rest}'
    if content != original:
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(content)


print(f"补充 sources: {stats['sources_fixed']} 文件")
print(f"提级 status: {stats['status_upgraded']} 文件 (seed→draft, >=60行)")
print(f"短文标注 TODO: {stats['short_tagged']} 文件")
