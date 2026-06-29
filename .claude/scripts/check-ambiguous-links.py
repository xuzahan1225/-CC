#!/usr/bin/env python3
"""Analyze ambiguous wikilink sources for disambiguation strategy."""
import glob, re
from collections import defaultdict

WIKI_DIR = 'wiki/drafts'
ALL_MD = sorted(glob.glob(f'{WIKI_DIR}/**/*.md', recursive=True))
ALL_MD = [f for f in ALL_MD if not f.endswith('.bak')]

# Build basename -> directory mapping
base_dir_map = {}
for fpath in ALL_MD:
    parts = fpath.split('/')
    base = parts[-1].removesuffix('.md')
    d = parts[-2]
    base_dir_map.setdefault(base, []).append(d)

# Scan each file for basename-only wikilinks
ambiguous_links = {}
for fpath in ALL_MD:
    with open(fpath) as f:
        content = f.read()
    parts = fpath.split('/')
    source_dir = parts[-2]

    for m in re.finditer(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]', content):
        ref = m.group(1)
        if '/' in ref:
            continue
        if ref not in base_dir_map or len(base_dir_map[ref]) <= 1:
            continue
        if ref not in ambiguous_links:
            ambiguous_links[ref] = {'dirs': base_dir_map[ref], 'count': 0, 'by_source_dir': defaultdict(int)}
        ambiguous_links[ref]['count'] += 1
        ambiguous_links[ref]['by_source_dir'][source_dir] += 1

print(f'歧义 basename 数: {len(ambiguous_links)}')
total_refs = sum(v['count'] for v in ambiguous_links.values())
print(f'歧义引用总数: {total_refs}')
print()

# Resolvable count: how many have source_dir matching one of the targets
resolvable = 0
unresolvable = 0
for ref, info in sorted(ambiguous_links.items(), key=lambda x: -x[1]['count']):
    for src_dir, count in info['by_source_dir'].items():
        if src_dir in info['dirs']:
            resolvable += count
        else:
            unresolvable += count

print(f'可自动消歧义（源目录=目标目录之一）: {resolvable}')
print(f'无法自动消歧义（源目录不在目标列表中）: {unresolvable}')
print()

print('Top 20 歧义 link 的源目录分布:')
count = 0
for ref, info in sorted(ambiguous_links.items(), key=lambda x: -x[1]['count'])[:20]:
    dir_str = '/'.join(info['dirs'])
    sources = ', '.join(f'{d}:{c}' for d, c in sorted(info['by_source_dir'].items(), key=lambda x: -x[1])[:4])
    print(f'  [[{ref}]] ({info["count"]}x) → [{dir_str}], 来自: [{sources}]')
    count += 1

print(f'\n-- 无法自动消歧义的 ref 统计 --')
unresolvable_refs = defaultdict(int)
for ref, info in sorted(ambiguous_links.items(), key=lambda x: -x[1]['count']):
    for src_dir, count in info['by_source_dir'].items():
        if src_dir not in info['dirs']:
            target_dirs = '/'.join(info['dirs'])
            unresolvable_refs[f'{ref}→[{target_dirs}] from {src_dir}'] += count

for entry, count in sorted(unresolvable_refs.items(), key=lambda x: -x[1])[:20]:
    print(f'  {count:4d}x {entry}')
