#!/usr/bin/env python3
"""
P4.2 修复: 重命名 cold-/autumn- 前缀文件 + 更新所有引用
策略：
- 无冲突文件: 去掉 cold-/autumn- 前缀
- 有冲突文件 (8个): 保留原名
- 全局更新 wikilink: [[langchain/cold-xxx]] → [[langchain/xxx]] 等
"""

import os
import re
import glob

WIKI_DIR = "wiki/drafts"

# 冲突文件列表（有同名文件存在，不能重命名）
COLD_CONFLICTS = {"cold-character_text_splitter.md", "cold-documentation.md", "cold-overview.md", "cold-recursive_text_splitter.md"}
AUTUMN_CONFLICTS = {"autumn-code.md", "autumn-code_splitter.md", "autumn-overview.md", "autumn-split_by_token.md"}

# 所有 wiki 文件
ALL_MD_FILES = glob.glob(os.path.join(WIKI_DIR, "**", "*.md"), recursive=True)
ALL_MD_FILES = [f for f in ALL_MD_FILES if not any(f.endswith(s) for s in ['.relclean_bak', '.fmfix_bak', '.v7bak'])]


def collect_candidates(directory, prefix, conflicts):
    """收集可重命名的文件，返回 (old_path, new_path, old_name, new_name) 列表"""
    candidates = []
    pattern = os.path.join(directory, f"{prefix}*.md")
    for fpath in sorted(glob.glob(pattern)):
        fname = os.path.basename(fpath)
        if fname in conflicts:
            print(f"  跳过(冲突): {fpath}")
            continue
        new_name = fname[len(prefix):]
        new_path = os.path.join(directory, new_name)
        candidates.append((fpath, new_path, fname, new_name))
    return candidates


def main():
    print("=" * 50)
    print("P4.2 修复: 重命名 cold-/autumn- 前缀文件")
    print("=" * 50)

    # Step 1: 收集所有可重命名文件
    all_candidates = []
    for directory, prefix, conflicts in [
        ("wiki/drafts/langchain", "cold-", COLD_CONFLICTS),
        ("wiki/drafts/langchain", "autumn-", AUTUMN_CONFLICTS),
        ("wiki/drafts/langsmith", "autumn-", set()),
    ]:
        label = f"{prefix}* in {os.path.basename(directory)}/"
        candidates = collect_candidates(directory, prefix, conflicts)
        print(f"\n[收集] {label}: {len(candidates)} 个文件")
        all_candidates.extend(candidates)

    # Step 2: 建立映射关系
    rename_map = {}  # old_bare (无.md) → new_bare
    for old_path, new_path, old_name, new_name in all_candidates:
        old_bare = old_name[:-3]
        new_bare = new_name[:-3]
        rename_map[old_bare] = new_bare

    # Step 3: 重命名文件
    print(f"\n[重命名] 共 {len(all_candidates)} 个文件...")
    renamed = 0
    for old_path, new_path, old_name, new_name in all_candidates:
        os.rename(old_path, new_path)
        print(f"  {old_name} → {new_name}")
        renamed += 1
    print(f"  完成: {renamed} 个文件重命名")

    # Step 4: 更新 wikilink 引用（重新扫描文件列表，rename 后已变化）
    updated_md_files = glob.glob(os.path.join(WIKI_DIR, "**", "*.md"), recursive=True)
    updated_md_files = [f for f in updated_md_files if not any(f.endswith(s) for s in ['.relclean_bak', '.fmfix_bak', '.v7bak'])]
    print(f"\n[更新引用] 扫描 {len(updated_md_files)} 个文件...")
    updated_files = 0

    # 构建所有替换对
    patterns = []
    replacements = []

    # 按旧名长度降序排列（先匹配长的，避免 cold-xxx 与 cold-xxxyy 冲突）
    for old, new in sorted(rename_map.items(), key=lambda x: -len(x[0])):
        # 域名内引用: [[langchain/cold-xxx]] → [[langchain/xxx]]
        for domain in ["langchain", "langsmith"]:
            patterns.append(f"[[{domain}/{old}")
            replacements.append(f"[[{domain}/{new}")
        # 无域名引用: [[cold-xxx]] → [[xxx]]
        patterns.append(f"[[{old}")
        replacements.append(f"[[{new}")

    for filepath in sorted(ALL_MD_FILES):
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        original = content
        for p, r in zip(patterns, replacements):
            content = content.replace(p, r)

        if content != original:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            updated_files += 1

    print(f"\n{'=' * 50}")
    print("P4.2 修复完成")
    print(f"  重命名文件: {renamed}")
    print(f"  更新引用的文件: {updated_files}")
    print(f"{'=' * 50}")


if __name__ == "__main__":
    main()
