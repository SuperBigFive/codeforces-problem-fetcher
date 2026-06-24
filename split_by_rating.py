#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
按 rating 拆分已收集的题目。
读取单个合并的 md 文件，按 rating 分组，每个 rating 写入一个独立 md 文件。

用法:
    python split_by_rating.py --input cf_problems_1000_1800.md --outdir by_rating
"""
import sys, io, os, re, argparse

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

# 题目块的分隔符：每个块以 "\n\n---\n\n## ID (rating N)" 开头
BLOCK_SPLIT_RE = re.compile(r"\n\n---\n\n## (\S+) \(rating (\d+)\)")
HEADER_RE = re.compile(r"^## (\S+) \(rating (\d+)\)", re.MULTILINE)


def split_blocks(text):
    """把整篇 md 拆成 [(key, rating, block_text), ...]。"""
    blocks = []
    # 找到所有块的起始位置
    matches = list(BLOCK_SPLIT_RE.finditer(text))
    if not matches:
        return blocks
    for i, m in enumerate(matches):
        start = m.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        # 块文本包含前导的 "\n\n---\n\n"
        block_text = text[start:end]
        key = m.group(1)
        rating = int(m.group(2))
        blocks.append((key, rating, block_text))
    return blocks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="输入的合并 md 文件")
    ap.add_argument("--outdir", default="by_rating", help="输出目录")
    args = ap.parse_args()

    script_dir = os.path.dirname(os.path.abspath(args.input)) or os.getcwd()
    in_path = args.input if os.path.isabs(args.input) else os.path.join(script_dir, args.input)
    out_dir = args.outdir if os.path.isabs(args.outdir) else os.path.join(script_dir, args.outdir)
    os.makedirs(out_dir, exist_ok=True)

    with io.open(in_path, "r", encoding="utf-8") as f:
        text = f.read()

    blocks = split_blocks(text)
    print(f"[split] 共解析 {len(blocks)} 个题目块")

    # 按 rating 分组
    from collections import defaultdict, OrderedDict
    groups = defaultdict(list)
    for key, rating, block_text in blocks:
        groups[rating].append((key, block_text))

    # 每个 rating 内按题目 ID 排序（contestId 数字升序，再按 index 字母）
    def sort_key(item):
        key = item[0]
        m = re.match(r"(\d+)([A-Za-z0-9]+)", key)
        if m:
            return (int(m.group(1)), m.group(2))
        return (0, key)

    total_written = 0
    summary_lines = []
    for rating in sorted(groups):
        items = sorted(groups[rating], key=sort_key)
        out_path = os.path.join(out_dir, f"rating_{rating}.md")
        with io.open(out_path, "w", encoding="utf-8") as f:
            # 文件头
            f.write(f"# Codeforces Rating {rating} 题目集\n\n")
            f.write(f"共 {len(items)} 题\n\n")
            for key, block_text in items:
                # 去掉块前导的空白和分隔符，标准化
                # block_text 形如 "\n\n---\n\n## ID (rating N)\n..."
                f.write(block_text.rstrip() + "\n")
        total_written += len(items)
        print(f"[split] rating {rating}: {len(items)} 题 -> {os.path.basename(out_path)}")
        summary_lines.append((rating, len(items), os.path.getsize(out_path)))

    print(f"\n[split] 完成。共写入 {total_written} 题，{len(summary_lines)} 个文件，目录: {out_dir}")
    print("[split] 各文件大小:")
    for r, n, sz in summary_lines:
        print(f"  rating_{r}.md: {n} 题, {sz/1024:.1f} KB")


if __name__ == "__main__":
    main()
