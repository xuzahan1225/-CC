#!/usr/bin/env python3
"""
P5.2 修复: 消歧义 basename-only wikilink。
将 [[name]] 改写为 [[directory/name]] 当 name 存在多个目录时。

规则：
1. 源文件目录匹配目标目录之一 → 用源目录
2. 源目录不匹配:
   a. concepts/ 是候选 → 排除(通用页面,优先家族专用版)
   b. cc-ls-* 前缀 → 优先 langsmith/
   c. lc-* 优先 langchain/; langgraph-* 优先 langgraph/; deepagents-* 优先 deepagents/
   d. 仍歧义 → 跳过(留手工)
"""
import glob, re, os

WIKI_DIR = "wiki/drafts"
ALL_MD = sorted(glob.glob(f"{WIKI_DIR}/**/*.md", recursive=True))
ALL_MD = [f for f in ALL_MD if not f.endswith('.bak')]

# Build basename → [directory] mapping
base_dir_map = {}
for fpath in ALL_MD:
    base = os.path.basename(fpath).removesuffix('.md')
    d = fpath.split('/')[-2]
    base_dir_map.setdefault(base, []).append(d)

# Track ambiguous basenames
ambiguous = {k: v for k, v in base_dir_map.items() if len(v) > 1}


def pick_target(basename, candidates, source_dir):
    """Determine the best target directory for a basename-only link."""
    if source_dir in candidates:
        return source_dir  # direct match

    # Exclude concepts/ when other options exist
    non_concept = [d for d in candidates if d != 'concepts']
    if len(non_concept) == 1:
        return non_concept[0]
    if len(non_concept) > 1:
        candidates = non_concept

    # Prefix-based preference
    if basename.startswith('cc-ls-') and 'langsmith' in candidates:
        return 'langsmith'
    if basename.startswith('lc-') and 'langchain' in candidates:
        return 'langchain'
    if basename.startswith('langgraph-') and 'langgraph' in candidates:
        return 'langgraph'
    if basename.startswith('deepagent-') and 'deepagents' in candidates:
        return 'deepagents'

    return None  # unresolvable


def fix_wikilinks_in_content(content, source_dir):
    """Rewrite ambiguous basename-only wikilinks."""
    def replacer(m):
        ref = m.group(1)
        display = m.group(2)  # may be None
        if '/' in ref:
            return m.group(0)  # already qualified
        if ref not in ambiguous:
            return m.group(0)

        target = pick_target(ref, ambiguous[ref], source_dir)
        if target is None:
            return m.group(0)  # skip, can't resolve

        new_ref = f'{target}/{ref}'
        if display:
            return f'[[{new_ref}|{display}]]'
        else:
            return f'[[{new_ref}]]'

    return re.sub(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]', replacer, content)


updated = 0
total_changes = 0
fixed_counts = {}

for fpath in ALL_MD:
    source_dir = fpath.split('/')[-2]
    with open(fpath, encoding='utf-8') as f:
        content = f.read()
    original = content

    content = fix_wikilinks_in_content(content, source_dir)
    if content != original:
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(content)
        updated += 1
        for m in re.finditer(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]', content):
            ref = m.group(1)
            if '/' in ref:
                old_base = ref.split('/')[1] if '/' in ref else ref
                if old_base in ambiguous:
                    old_ref = old_base
                    new_ref = ref
                    if old_ref not in fixed_counts:
                        fixed_counts[old_ref] = 0
                    fixed_counts[old_ref] += 1

print(f"已消歧义文件数: {updated}")
print(f"总修改引用数: {sum(fixed_counts.values())}")
print("\nTop fixes:")
for ref, count in sorted(fixed_counts.items(), key=lambda x: -x[1])[:20]:
    dirs = '/'.join(ambiguous.get(ref, ['?']))
    print(f"  [[{ref}]] ({count}x) → 写入 [[{{dir}}/{ref}]]")
