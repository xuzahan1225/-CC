#!/usr/bin/env python3
"""
更新 wiki 中所有 cold-/autumn- wikilink 引用（文件已重命名，需更新引用）。
策略：对非冲突的 cold-/autumn- 前缀去掉前缀。
冲突文件 (8个) 保持引用不变。
"""

import os
import re
import glob

WIKI_DIR = "wiki/drafts"
ALL_MD = glob.glob(os.path.join(WIKI_DIR, "**", "*.md"), recursive=True)
ALL_MD = [f for f in ALL_MD if not f.endswith('.bak')]

# 冲突的 bare name（不含 .md）— 这些保留了前缀
CONFLICT_NAMES = {
    "cold-character_text_splitter", "cold-documentation", "cold-overview", "cold-recursive_text_splitter",
    "autumn-code", "autumn-code_splitter", "autumn-overview", "autumn-split_by_token",
}

def is_conflict(name):
    """检查是否是冲突文件名（保留前缀的）"""
    return name in CONFLICT_NAMES

def fix_wikilinks_in_content(content):
    """扫描内容中所有 wikilink，非冲突的 cold-/autumn- 去掉前缀"""
    def replace_wikilink(m):
        full_ref = m.group(1)  # e.g., "langchain/cold-exa" or "langchain/cold-exa|display text"
        if '|' in full_ref:
            ref_path, display = full_ref.split('|', 1)
            has_display = True
        else:
            ref_path = full_ref
            display = ''
            has_display = False

        if '/' in ref_path:
            domain, name = ref_path.split('/', 1)
        else:
            domain = ''
            name = ref_path

        # 检查是否以 cold- 或 autumn- 开头
        prefix = None
        if name.startswith('cold-'):
            prefix = 'cold-'
            stripped = name[5:]
        elif name.startswith('autumn-'):
            prefix = 'autumn-'
            stripped = name[7:]
        else:
            # 非 cold-/autumn- 引用，不变
            return m.group(0)

        # 跳过冲突文件
        if is_conflict(name):
            return m.group(0)

        # 重建引用
        new_ref_path = f"{domain}/{stripped}" if domain else stripped
        if has_display:
            return f"[[{new_ref_path}|{display}]]"
        else:
            return f"[[{new_ref_path}]]"

    return re.sub(r'\[\[([^\]]+)\]\]', replace_wikilink, content)


updated = 0
total_changes = 0

for fpath in sorted(ALL_MD):
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    original = content
    content = fix_wikilinks_in_content(content)
    if content != original:
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(content)
        diff = sum(1 for a, b in zip(original.split('\n'), content.split('\n')) if a != b)
        total_changes += diff
        updated += 1

print(f"更新完成: {updated} 个文件, ~{total_changes} 行变化")
