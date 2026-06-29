#!/usr/bin/env python3
"""
修复双 frontmatter 中错误添加的 sources: unknown。
对于第一个 frontmatter 有 sources: unknown 且第二个有真实 sources 的文件，
删除第一个中的 sources: unknown。

注意：第二个 frontmatter 未必有闭合 ---（部分文件直接从 fm 内容过渡到正文），
所以不做完整 frontmatter 解析，而是扫描第一个 --- 之后的内容找 sources。
"""
import glob

WIKI_DIR = "wiki/drafts"
ALL_MD = glob.glob(f"{WIKI_DIR}/**/*.md", recursive=True)
ALL_MD = [f for f in ALL_MD if not f.endswith('.bak')]

fixed = 0
for fpath in sorted(ALL_MD):
    with open(fpath, encoding='utf-8') as f:
        content = f.read()

    if not content.startswith('---'):
        continue

    # 找第一个 frontmatter 的闭合
    end1 = content.find('---', 3)
    if end1 == -1:
        continue

    fm1 = content[3:end1]

    # 检查第一个有没有 sources: unknown
    if 'sources: unknown' not in fm1:
        continue

    # 找第一个 FM 之后的第二个 --- （第二个 frontmatter 的起始）
    rest = content[end1+3:]
    sec_start = rest.find('---')
    if sec_start == -1 or sec_start > 200:
        continue

    # 第二个 --- 之后的内容（可能包含完整或不完整的 frontmatter + 正文）
    after_second_marker = rest[sec_start+3:]

    # 检查有没有真实的 sources 值
    has_real_sources = False
    for line in after_second_marker.split('\n'):
        ls = line.strip()
        if ls.startswith('sources:') and 'sources: ""' not in ls and 'sources: unknown' not in ls:
            value_part = ls[len('sources:'):].strip()
            if value_part:  # 同行有值
                has_real_sources = True
                break
            # 多行列表：检查后续行有无 - xxx
            idx = after_second_marker.split('\n').index(line)
            next_lines = after_second_marker.split('\n')[idx+1:]
            for nl in next_lines:
                if nl.strip().startswith('- '):
                    has_real_sources = True
                    break
                if nl.strip() and not nl.strip().startswith('#'):
                    break

    if not has_real_sources:
        continue

    # 修复：从第一个 frontmatter 中移除 sources: unknown
    original = content
    content = content.replace('sources: unknown\n', '', 1)
    if content != original:
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(content)
        fixed += 1

print(f"已修复: {fixed} 文件")
