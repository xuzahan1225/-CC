#!/usr/bin/env python3
"""
Delta Manifest — 增量编译跟踪系统

用法:
  python3 delta-manifest.py --check          # 检查变更，输出待编译列表
  python3 delta-manifest.py --update         # 更新 manifest（编译后调用）
  python3 delta-manifest.py --init           # 初始化 manifest（首次运行）
  python3 delta-manifest.py --status         # 查看 manifest 状态
  python3 delta-manifest.py --mark-compiled  # 标记所有源文件为已编译（首次部署后调用）

配置文件: raw/.manifest.json
"""

import json
import hashlib
import os
import sys
import time
from datetime import datetime, timezone

MANIFEST_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "raw", ".manifest.json")
RAW_DIR = os.path.dirname(MANIFEST_PATH)
DRAFTS_DIR = os.path.join(os.path.dirname(MANIFEST_PATH), "..", "wiki", "drafts")

IGNORE = {".manifest.json", ".git", "__pycache__", ".DS_Store", "node_modules"}
# Only track files that can be compiled into wiki drafts
COMPILABLE = {".md", ".mdx"}


def md5_file(path):
    """Compute MD5 hash of a file."""
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def walk_sources():
    """Walk raw/ directory and return only compilable files (.md, .mdx)."""
    files = {}
    for root, dirs, filenames in os.walk(RAW_DIR):
        # Skip ignored dirs
        dirs[:] = [d for d in dirs if d not in IGNORE]
        for f in filenames:
            if f in IGNORE:
                continue
            ext = os.path.splitext(f)[1].lower()
            if ext not in COMPILABLE:
                continue
            rel = os.path.relpath(os.path.join(root, f), RAW_DIR)
            abspath = os.path.join(root, f)
            stat = os.stat(abspath)
            files[rel] = {
                "path": rel,
                "size": stat.st_size,
                "mtime": stat.st_mtime,
                "md5": md5_file(abspath),
            }
    return files


def load_manifest():
    """Load existing manifest."""
    if not os.path.exists(MANIFEST_PATH):
        return None
    with open(MANIFEST_PATH, "r") as f:
        return json.load(f)


def save_manifest(manifest):
    """Save manifest to disk."""
    os.makedirs(os.path.dirname(MANIFEST_PATH), exist_ok=True)
    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"  ✓ Manifest updated: {MANIFEST_PATH}")


def init_manifest():
    """Create initial manifest from current state."""
    now = datetime.now(timezone.utc).isoformat()
    current = walk_sources()
    manifest = {
        "version": 1,
        "created_at": now,
        "updated_at": now,
        "total_sources": len(current),
        "total_drafts": count_drafts(),
        "files": {},
    }
    for rel, info in current.items():
        manifest["files"][rel] = {
            "md5": info["md5"],
            "mtime": info["mtime"],
            "size": info["size"],
            "first_compiled": None,
            "last_compiled": None,
        }
    save_manifest(manifest)
    print(f"\n  ✓ Initialized manifest: {len(current)} source files tracked")
    return manifest


def count_drafts():
    """Count current draft files."""
    if not os.path.exists(DRAFTS_DIR):
        return 0
    count = 0
    for root, dirs, filenames in os.walk(DRAFTS_DIR):
        dirs[:] = [d for d in dirs if d not in IGNORE]
        count += len([f for f in filenames if f.endswith(".md")])
    return count


def check_delta():
    """Compare current sources with manifest, return delta."""
    manifest = load_manifest()
    if manifest is None:
        print("\n  ⚠ No manifest found. Run --init first.")
        return None

    current = walk_sources()
    recorded = manifest.get("files", {})

    new_files = []
    changed_files = []
    unchanged_files = []
    deleted_files = []
    skipped = 0

    for rel, info in current.items():
        if rel in recorded:
            prev = recorded[rel]
            if info["md5"] and prev.get("md5") and info["md5"] == prev["md5"]:
                unchanged_files.append(rel)
            else:
                changed_files.append(rel)
        else:
            new_files.append(rel)

    for rel in recorded:
        if rel not in current:
            deleted_files.append(rel)

    result = {
        "new": sorted(new_files),
        "changed": sorted(changed_files),
        "unchanged": len(unchanged_files),
        "deleted": sorted(deleted_files),
        "skipped": skipped,
        "total_sources": len(current),
        "total_drafts": count_drafts(),
        "to_process": len(new_files) + len(changed_files) + len(deleted_files),
    }
    return result


def print_delta(result):
    """Pretty-print delta result."""
    if result is None:
        return

    print(f"\n{'='*50}")
    print(f"  Delta Manifest Report")
    print(f"{'='*50}")
    print(f"  Sources tracked: {result['total_sources']}")
    print(f"  Drafts existing: {result['total_drafts']}")
    print(f"  Unchanged:       {result['unchanged']}")
    print(f"  New:             {len(result['new'])}")
    print(f"  Changed:         {len(result['changed'])}")
    print(f"  Deleted:         {len(result['deleted'])}")
    print(f"  Needs compile:   {result['to_process']}")
    print(f"{'='*50}")

    if result["new"]:
        print(f"\n  📄 NEW files ({len(result['new'])}):")
        for f in result["new"][:20]:
            print(f"    + {f}")
        if len(result["new"]) > 20:
            print(f"    ... and {len(result['new']) - 20} more")

    if result["changed"]:
        print(f"\n  🔄 CHANGED files ({len(result['changed'])}):")
        for f in result["changed"][:20]:
            print(f"    ~ {f}")
        if len(result["changed"]) > 20:
            print(f"    ... and {len(result['changed']) - 20} more")

    if result["deleted"]:
        print(f"\n  ❌ DELETED files ({len(result['deleted'])}):")
        for f in result["deleted"][:20]:
            print(f"    - {f}")
        if len(result["deleted"]) > 20:
            print(f"    ... and {len(result['deleted']) - 20} more")

    print()


def update_manifest():
    """Update manifest after compilation."""
    manifest = load_manifest()
    if manifest is None:
        print("\n  ⚠ No manifest found. Run --init first.")
        return

    now = datetime.now(timezone.utc).isoformat()
    current = walk_sources()
    recorded = manifest.get("files", {})

    # Update existing entries and add new ones
    for rel, info in current.items():
        if rel in recorded:
            prev_info = recorded[rel]
            if info["md5"] and prev_info.get("md5") and info["md5"] == prev_info["md5"]:
                # Unchanged — skip
                pass
            else:
                # Changed — update, keep first_compiled, update last_compiled
                recorded[rel].update({
                    "md5": info["md5"],
                    "mtime": info["mtime"],
                    "size": info["size"],
                    "last_compiled": now,
                })
        else:
            # New file — add with both timestamps
            recorded[rel] = {
                "md5": info["md5"],
                "mtime": info["mtime"],
                "size": info["size"],
                "first_compiled": now,
                "last_compiled": now,
            }

    # Remove deleted files from manifest
    for rel in list(recorded.keys()):
        if rel not in current:
            del recorded[rel]

    manifest["updated_at"] = now
    manifest["total_sources"] = len(current)
    manifest["total_drafts"] = count_drafts()
    manifest["files"] = recorded

    save_manifest(manifest)
    print(f"  ✓ {len(current)} sources synced, {count_drafts()} drafts tracked")


def show_status():
    """Display manifest status."""
    manifest = load_manifest()
    if manifest is None:
        print("\n  ⚠ No manifest. Run: python3 delta-manifest.py --init")
        return

    tracked = len(manifest.get("files", {}))
    compiled = sum(1 for f in manifest.get("files", {}).values() if f.get("last_compiled"))
    never = sum(1 for f in manifest.get("files", {}).values() if not f.get("last_compiled"))

    print(f"\n{'='*50}")
    print(f"  Manifest Status")
    print(f"{'='*50}")
    print(f"  Created:       {manifest.get('created_at', '?')}")
    print(f"  Updated:       {manifest.get('updated_at', '?')}")
    print(f"  Version:       {manifest.get('version', '?')}")
    print(f"  Sources tracked: {tracked}")
    print(f"  Ever compiled: {compiled}")
    print(f"  Never compiled: {never}")
    print(f"  Drafts on disk: {manifest.get('total_drafts', '?')}")
    print(f"{'='*50}\n")


def mark_compiled():
    """Mark all source files as already compiled (for initial deployment)."""
    manifest = load_manifest()
    if manifest is None:
        print("\n  ⚠ No manifest. Run --init first.")
        return

    now = datetime.now(timezone.utc).isoformat()
    count = 0
    for rel, info in manifest.get("files", {}).items():
        if not info.get("last_compiled"):
            info["first_compiled"] = now
            info["last_compiled"] = now
            count += 1

    manifest["updated_at"] = now
    save_manifest(manifest)
    print(f"  ✓ {count} source files marked as compiled (existing drafts preserved)")
    print(f"  ✓ Next --check will only show genuinely new/changed files")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    cmd = sys.argv[1]

    if cmd == "--init":
        init_manifest()
    elif cmd == "--check":
        result = check_delta()
        print_delta(result)
    elif cmd == "--update":
        update_manifest()
    elif cmd == "--status":
        show_status()
    elif cmd == "--mark-compiled":
        mark_compiled()
    else:
        print(f"Unknown option: {cmd}")
        print(__doc__)
        sys.exit(1)
