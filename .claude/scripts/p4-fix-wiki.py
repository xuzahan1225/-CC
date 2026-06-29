#!/usr/bin/env python3
"""
wiki 批量修复脚本 — P4 质量修复
修复内容：
1. 删除 .bak 编译残余（.relclean_bak, .fmfix_bak, .v7bak）
2. 修复标题行中的 wikilink 污染（# [[xxx|显示文本]] 多余内容 → 显示文本 多余内容）
3. 修复代码块中不应出现的 wikilink 语法（转为纯文本）
"""

import os
import re
import glob

WIKI_DIR = "wiki/drafts"
MD_GLOB = os.path.join(WIKI_DIR, "**", "*.md")


def delete_bak_files():
    """删除所有 .bak 编译残余文件"""
    bak_patterns = ["*.relclean_bak", "*.fmfix_bak", "*.v7bak"]
    total = 0
    for pattern in bak_patterns:
        full_pattern = os.path.join(WIKI_DIR, "**", pattern)
        for f in glob.glob(full_pattern, recursive=True):
            os.remove(f)
            total += 1
            if total <= 5:
                print(f"  删除: {f}")
    print(f"  → 共删除 {total} 个 .bak 文件")
    return total


def fix_wikilink_in_heading(match):
    """处理标题行中的 wikilink: # [[page|display]] extra → # display extra
    以及 # [[page]] extra → # page extra"""
    hashtag = match.group(1)  # # 或 ## 或 ###
    content = match.group(2).strip()

    # 替换标题内所有 wikilink: [[page|display]] → display, [[page]] → page
    def replace_wikilink_with_text(m):
        if m.group(2):  # 有显示文本
            return m.group(2)
        return m.group(1)  # 无显示文本就用页面名

    def replace_wikilink_no_text(m):
        return m.group(1)  # [[page]] → page

    content = re.sub(r'\[\[([^\]|]+)\|([^\]]+)\]\]', replace_wikilink_with_text, content)
    content = re.sub(r'\[\[([^\]]+)\]\]', replace_wikilink_no_text, content)

    # 清理多余空格
    content = re.sub(r' +', ' ', content).strip()

    return f"{hashtag} {content}"


def fix_wikilinks_in_codeblock(content):
    """修复代码块中的 wikilink 语法，转为纯文本"""

    def replace_inside_code(match):
        code_content = match.group(1)
        # 替换 [[page|display]] → display
        code_content = re.sub(r'\[\[([^\]|]+)\|([^\]]+)\]\]', r'\2', code_content)
        # 替换 [[page]] → page
        code_content = re.sub(r'\[\[([^\]|]+)\]\]', r'\1', code_content)
        return "```" + code_content + "```"

    # 匹配所有代码块（``` 包围的）
    content = re.sub(r'```(.*?)```', replace_inside_code, content, flags=re.DOTALL)
    return content


def fix_title_pollution(content):
    """修复标题行中的 wikilink 污染"""
    # 匹配 # 开头的标题行，处理其中的 wikilink
    heading_pattern = r'^(#{1,6})\s+(.+)$'

    def fix_heading(match):
        return fix_wikilink_in_heading(match)

    lines = content.split('\n')
    fixed_lines = []
    changed = False
    for line in lines:
        m = re.match(heading_pattern, line)
        if m and ('[[' in line):
            new_line = fix_heading(m)
            fixed_lines.append(new_line)
            if new_line != line:
                changed = True
        else:
            fixed_lines.append(line)

    return '\n'.join(fixed_lines), changed


def fix_wikilinks_in_inline_code(content):
    """修复行内代码 `` 中的 wikilink 语法"""
    def replace_inline_code(match):
        code = match.group(1)
        code = re.sub(r'\[\[([^\]|]+)\|([^\]]+)\]\]', r'\2', code)
        code = re.sub(r'\[\[([^\]]+)\]\]', r'\1', code)
        return f'`{code}`'

    return re.sub(r'`([^`]+)`', replace_inline_code, content)


def process_file(filepath):
    """处理单个文件"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    original = content

    # 1. 修复代码块中的 wikilink
    content = fix_wikilinks_in_codeblock(content)

    # 2. 修复行内代码中的 wikilink
    content = fix_wikilinks_in_inline_code(content)

    # 3. 修复标题污染
    content, title_changed = fix_title_pollution(content)

    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False


def main():
    print("=" * 50)
    print("P4 质量修复：wiki/drafts/")
    print("=" * 50)

    # Step 1: 删除 .bak 文件
    print("\n[Step 1] 删除 .bak 编译残余...")
    bak_count = delete_bak_files()

    # Step 2: 修复 wikilink 问题
    print("\n[Step 2] 修复标题污染 + 代码块 wikilink...")
    md_files = glob.glob(MD_GLOB, recursive=True)
    # 排除 .bak 文件
    md_files = [f for f in md_files if not any(f.endswith(suf) for suf in ['.relclean_bak', '.fmfix_bak', '.v7bak'])]

    fixed_count = 0
    for filepath in sorted(md_files):
        if process_file(filepath):
            fixed_count += 1
            if fixed_count <= 10:
                print(f"  修复: {filepath}")

    print(f"  → 共修复 {fixed_count} 个文件")

    # Summary
    print("\n" + "=" * 50)
    print("修复完成")
    print(f"  删除 .bak 文件: {bak_count}")
    print(f"  修复 wikilink 问题: {fixed_count} 个文件")
    print("=" * 50)


if __name__ == "__main__":
    main()
