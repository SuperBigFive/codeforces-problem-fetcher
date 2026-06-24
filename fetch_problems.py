# -*- coding: utf-8 -*-
"""
Codeforces 题目爬取器
=====================
功能：
  1. 通过 CF API 获取指定 rating 区间内所有题目清单（contestId + index）。
  2. 逐题抓取题目页 HTML，解析 <div class="problem-statement">，
     递归转换为纯文本，保留数学结构（下标->_、上标->^），仅去除样例（sample-tests）。
  3. 自动识别并以 PDF 形式提供的题目，用 pymupdf 提取文本。
  4. 支持断点续传（progress.json 记录已完成的题目 key）。
  5. 支持自定义 rating 区间与输出文件名。

用法：
  python fetch_problems.py --lo 1000 --hi 1800 --output cf_problems_1000_1800.md
"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import argparse, json, os, re, time, io, traceback
import requests
from bs4 import BeautifulSoup, NavigableString, Tag

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
       "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
HEADERS = {"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"}
SESSION = requests.Session()
SESSION.headers.update(HEADERS)

# ---------- HTML -> 文本递归转换 ----------
SUB_MAP = str.maketrans({"₀":"0","₁":"1","₂":"2","₃":"3","₄":"4",
                         "₅":"5","₆":"6","₇":"7","₈":"8","₉":"9"})
SUP_MAP = str.maketrans({"⁰":"0","¹":"1","²":"2","³":"3","⁴":"4",
                         "⁵":"5","⁶":"6","⁷":"7","⁸":"8","⁹":"9"})


def render_node(node):
    """递归把 BeautifulSoup 节点渲染为纯文本，保留数学语义。"""
    if isinstance(node, NavigableString):
        s = str(node)
        s = s.translate(SUB_MAP).translate(SUP_MAP)
        return s
    if not isinstance(node, Tag):
        return ""
    name = node.name

    # 样例区域整块跳过
    if name == "div" and node.get("class") and "sample-tests" in node.get("class"):
        return ""

    # header 区域跳过（标题与限制信息已在 meta 中单独提取，避免重复）
    if name == "div" and node.get("class") and "header" in node.get("class"):
        return ""

    # 数学/公式 span：把内部 <i> 变量直接取出文本，<sub>/<sup> 加标记
    if name == "span" and node.get("class") and "tex-span" in node.get("class"):
        return render_children(node)

    # 下标
    if name == "sub":
        return "_" + render_children(node)
    # 上标
    if name == "sup":
        return "^(" + render_children(node) + ")"

    # 图片：用 alt 或 title
    if name == "img":
        alt = node.get("alt") or node.get("title") or ""
        return f"[img:{alt}]" if alt else "[img]"

    # 换行类
    if name in ("br",):
        return "\n"
    if name in ("p", "div", "li", "ul", "ol", "h1", "h2", "h3", "h4"):
        inner = render_children(node)
        return inner + "\n"

    # 斜体/粗体等行内标签，直接取内部文本
    return render_children(node)


def render_children(node):
    return "".join(render_node(c) for c in node.children)


def collapse_ws(text):
    """压缩多余空白但保留段落换行。"""
    lines = text.split("\n")
    out = []
    for ln in lines:
        ln = " ".join(ln.split())
        out.append(ln)
    # 合并连续空行
    result = []
    prev_blank = False
    for ln in out:
        if ln == "":
            if not prev_blank:
                result.append("")
            prev_blank = True
        else:
            result.append(ln)
            prev_blank = False
    return "\n".join(result).strip()


def parse_problem(html, pid, rating, title):
    """从题目页 HTML 解析题面，返回 (meta_line, body_text)。"""
    soup = BeautifulSoup(html, "lxml")
    ps = soup.find("div", class_="problem-statement")
    if not ps:
        return None, None

    # 提取 header 限制值（排除 property-title 标签文本，避免重复）
    def limit_val(clsname):
        el = ps.find("div", class_=clsname)
        if not el:
            return ""
        texts = []
        for child in el.children:
            if isinstance(child, NavigableString):
                t = str(child).strip()
                if t:
                    texts.append(t)
            elif isinstance(child, Tag):
                if child.get("class") and "property-title" in child.get("class"):
                    continue
                t = child.get_text(strip=True)
                if t:
                    texts.append(t)
        return " ".join(texts)

    tlim = limit_val("time-limit")
    mlim = limit_val("memory-limit")
    infile = limit_val("input-file") or limit_val("input-standard")
    outfile = limit_val("output-file") or limit_val("output-standard")

    # 渲染整个 problem-statement（header 与 sample-tests 会被跳过）
    body = render_node(ps)
    body = collapse_ws(body)
    # 归一化 MathJax 分隔符 $$$ -> $（数学内容不变，仅清理分隔符）
    body = body.replace("$$$", "$")

    meta = []
    if tlim: meta.append(f"time limit: {tlim}")
    if mlim: meta.append(f"memory limit: {mlim}")
    if infile: meta.append(f"input: {infile}")
    if outfile: meta.append(f"output: {outfile}")
    meta_line = " | ".join(meta)

    return meta_line, body


# ---------- 网络 ----------
def get_problem_list(lo, hi):
    r = SESSION.get("https://codeforces.com/api/problemset.problems", timeout=60)
    r.raise_for_status()
    data = r.json()
    if data.get("status") != "OK":
        raise RuntimeError("API status not OK: " + str(data))
    problems = data["result"]["problems"]
    seen = set()
    out = []
    for p in problems:
        rating = p.get("rating")
        cid = p.get("contestId")
        idx = p.get("index")
        if rating is None or cid is None or idx is None:
            continue
        if lo <= rating <= hi:
            key = (cid, idx)
            if key in seen:
                continue
            seen.add(key)
            out.append({"contestId": cid, "index": idx,
                        "rating": rating, "name": p.get("name", "")})
    return out


def fetch_problem_html(cid, idx, max_retries=5):
    """抓取题目页，返回 (kind, payload)。
    kind="html" -> payload 为 HTML 文本(str)
    kind="pdf"  -> payload 为 PDF 原始字节(bytes)
    失败返回 None。
    """
    url = f"https://codeforces.com/contest/{cid}/problem/{idx}"
    for attempt in range(1, max_retries + 1):
        try:
            r = SESSION.get(url, timeout=30)
            if r.status_code == 200:
                # 优先判断 PDF（部分题目整页是 PDF）
                if r.content[:5] == b"%PDF-":
                    return ("pdf", r.content)
                if "problem-statement" in r.text:
                    return ("html", r.text)
            if r.status_code == 404:
                return None
            # 429 / 503 等，退避
            time.sleep(2 * attempt)
        except requests.RequestException:
            time.sleep(2 * attempt)
    return None


def parse_pdf_problem(pdf_bytes):
    """从 PDF 字节提取题面文本。返回 body_text（不压缩内容，仅清理多余空行）。"""
    import fitz  # pymupdf
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    parts = []
    for page in doc:
        parts.append(page.get_text("text"))
    doc.close()
    raw = "\n".join(parts)
    raw = raw.replace("\r\n", "\n").replace("\r", "\n")
    raw = re.sub(r"\n{3,}", "\n\n", raw)
    return raw.strip()


# ---------- 主流程 ----------
def file_size(path):
    try:
        return os.path.getsize(path)
    except OSError:
        return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lo", type=int, default=1000, help="rating 下限")
    ap.add_argument("--hi", type=int, default=1800, help="rating 上限")
    ap.add_argument("--output", type=str, default=None, help="输出文件名")
    ap.add_argument("--limit", type=int, default=0, help="只抓前 N 题（测试用，0=不限）")
    args = ap.parse_args()

    if args.output is None:
        args.output = f"cf_problems_{args.lo}_{args.hi}.md"

    out_dir = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(out_dir, exist_ok=True)
    progress_path = args.output + ".progress.json"

    # 加载进度
    done = set()
    if os.path.exists(progress_path):
        with io.open(progress_path, "r", encoding="utf-8") as f:
            done = set(json.load(f).get("done", []))
        print(f"[resume] 已完成 {len(done)} 题，继续...")

    # 获取题目清单
    print(f"[fetch] 获取 rating [{args.lo},{args.hi}] 题目清单...")
    problems = get_problem_list(args.lo, args.hi)
    print(f"[fetch] 共 {len(problems)} 题")
    if args.limit > 0:
        problems = problems[:args.limit]
        print(f"[fetch] 测试模式：仅处理前 {args.limit} 题")

    # 打开输出文件（追加模式）
    write_mode = "a" if done else "w"
    out_f = io.open(args.output, write_mode, encoding="utf-8")

    success = 0
    failed = 0
    skipped = 0
    total = len(problems)
    start_time = time.time()

    for i, prob in enumerate(problems, 1):
        cid = prob["contestId"]
        idx = prob["index"]
        key = f"{cid}{idx}"
        if key in done:
            skipped += 1
            continue

        result = fetch_problem_html(cid, idx)
        if result is None:
            print(f"[fail] {key} ({i}/{total}) — 抓取失败")
            failed += 1
            done.add(key)  # 标记为已处理避免反复重试同一失败题
            continue

        kind, payload = result
        is_pdf = False
        if kind == "pdf":
            try:
                body = parse_pdf_problem(payload)
                meta_line = ""
                is_pdf = True
            except Exception as e:
                print(f"[fail] {key} ({i}/{total}) — PDF 解析失败: {e}")
                failed += 1
                done.add(key)
                continue
        else:
            meta_line, body = parse_problem(payload, key, prob["rating"], prob["name"])
            if body is None:
                print(f"[fail] {key} ({i}/{total}) — 无 problem-statement")
                failed += 1
                done.add(key)
                continue

        # 写入（Markdown 格式）
        block = []
        block.append(f"\n\n---\n\n## {key} (rating {prob['rating']})\n")
        block.append(f"**Title:** {prob['name']}\n")
        if is_pdf:
            block.append("*来源: PDF 题面*\n\n")
        elif meta_line:
            block.append(f"*{meta_line}*\n\n")
        block.append(body)
        block.append("\n")
        chunk = "".join(block)
        out_f.write(chunk)
        out_f.flush()
        done.add(key)
        success += 1

        if i % 20 == 0 or i == total:
            elapsed = time.time() - start_time
            rate = (success + skipped) / elapsed if elapsed > 0 else 0
            size_mb = file_size(args.output) / 1048576.0
            print(f"[progress] {i}/{total} | ok={success} fail={failed} skip={skipped} "
                  f"| size={size_mb:.1f}MB | {rate:.1f} prob/s")

        # 保存进度（每 20 题一次）
        if i % 20 == 0:
            with io.open(progress_path, "w", encoding="utf-8") as f:
                json.dump({"done": sorted(done)}, f)

        # 礼貌延时
        time.sleep(0.3)

    out_f.close()
    with io.open(progress_path, "w", encoding="utf-8") as f:
        json.dump({"done": sorted(done)}, f)

    final_size = file_size(args.output)
    print(f"\n[done] 成功 {success}，失败 {failed}，跳过 {skipped}")
    print(f"[done] 输出文件: {args.output} ({final_size/1048576.0:.2f} MB)")
    print(f"[done] 已完成题目数: {len(done)}")


if __name__ == "__main__":
    main()
