#!/usr/bin/env python3
"""
P5.1 修复：从第二 FM 复制 sources 到第一 FM。
对于双 frontmatter 文件中，第一 FM 缺 sources 但第二 FM 有的情况，
复制 sources 到第一 FM。
"""
import glob, re

WIKI_DIR = "wiki/drafts"
ALL_MD = glob.glob(f"{WIKI_DIR}/**/*.md", recursive=True)
ALL_MD = [f for f in ALL_MD if not f.endswith('.bak')]

def has_sources(fm_text):
    """Check if frontmatter text has a sources field."""
    for line in fm_text.split('\n'):
        ls = line.strip()
        if ls.startswith('sources:'):
            return True
    return False

def extract_sources_block(fm_text):
    """Extract the complete sources: block (including multi-line) from FM text."""
    lines = fm_text.split('\n')
    src_start = None
    src_lines = []
    for i, line in enumerate(lines):
        ls = line.strip()
        if ls.startswith('sources:'):
            src_start = i
            src_lines.append(line)
            break
    if src_start is None:
        return None

    # Collect continuation lines (indented)
    for i in range(src_start + 1, len(lines)):
        if lines[i].startswith(' ') or lines[i].startswith('\t'):
            src_lines.append(lines[i])
        elif lines[i].strip() == '':
            continue  # skip blank lines in block
        else:
            break

    return '\n'.join(src_lines)

fixed_sources = 0
fixed_seed = 0

for fpath in sorted(ALL_MD):
    with open(fpath, encoding='utf-8') as f:
        content = f.read()

    if not content.startswith('---'):
        continue

    end1 = content.find('---', 3)
    if end1 == -1:
        continue

    fm1 = content[3:end1]
    rest = content[end1+3:].lstrip('\n')
    sec_start = rest.find('---')
    if sec_start == -1 or sec_start > 200:
        continue

    # Don't try to parse complete 2nd FM — scan raw content after 2nd ---
    post_second = rest[sec_start+3:]  # content after the opening --- of 2nd FM

    # Extract sources: block from this content (may be within FM or in body)
    src_block = extract_sources_block(post_second)
    if src_block is None:
        continue

    # Check if sources is actually meaningful (not empty/unknown)
    src_value_line = [l for l in src_block.split('\n') if l.strip().startswith('sources:')][0]
    value = src_value_line.split(':', 1)[1].strip() if ':' in src_value_line else ''
    if not value or value == 'unknown' or value == '""':
        lines_after = src_block.split('\n')[1:]
        has_actual = any(l.strip().startswith('- ') for l in lines_after)
        if not has_actual:
            continue

    # Check FM1 — add sources if missing
    if has_sources(fm1):
        continue

    # Insert sources block into FM1 (before trailing empty lines)
    fm1_lines = fm1.split('\n')
    insert_pos = len(fm1_lines)
    while insert_pos > 0 and fm1_lines[insert_pos-1].strip() == '':
        insert_pos -= 1
    fm1_lines.insert(insert_pos, src_block)
    new_fm1 = '\n'.join(fm1_lines)

    # Also handle seed→draft upgrade for the fixed files
    file_lines = content.count('\n')
    if 'status: seed' in new_fm1 and file_lines >= 60:
        new_fm1 = new_fm1.replace('status: seed', 'status: draft')
        fixed_seed += 1

    content = f'---{new_fm1}---{content[end1+3:]}'

    with open(fpath, 'w', encoding='utf-8') as f:
        f.write(content)
    fixed_sources += 1

print(f"复制 sources 到第一 FM: {fixed_sources} 文件")
print(f"同时 seed→draft 升级: {fixed_seed} 文件")
