# Codeforces 题目集（按 rating 分类）

本目录收集了 [Codeforces](https://codeforces.com) 平台上 rating 1000–2000（步长 100）的所有题目题面，按 rating 分别存放在 `by_rating/` 目录下。

## 目录结构

```
cf-problems/
├── README.md              # 本文件
├── fetch_problems.py      # 题目爬取脚本（支持自定义 rating 区间）
├── split_by_rating.py     # 按 rating 拆分脚本
└── by_rating/             # 按 rating 分类的题目文件
    ├── rating_1000.md     # 396 题
    ├── rating_1100.md     # 438 题
    ├── rating_1200.md     # 454 题
    ├── rating_1300.md     # 467 题
    ├── rating_1400.md     # 455 题
    ├── rating_1500.md     # 471 题
    ├── rating_1600.md     # 520 题
    ├── rating_1700.md     # 512 题
    ├── rating_1800.md     # 491 题
    ├── rating_1900.md     # 534 题
    └── rating_2000.md     # 489 题
```

**合计 5227 题**，与 Codeforces API 数据完全一致。

## 文件格式

每个 `rating_XXXX.md` 文件内，每道题目格式如下：

```markdown
---

## 2236F1 (rating 1700)
**Title:** Elections in Saransk (easy version)
*time limit: 4 seconds | memory limit: 256 megabytes | input: standard input | output: standard output*

This is the easy version of the problem. ...
（完整题面，不压缩）
```

- **题目 ID**：由 contest 编号 + 字母组成（如 `2236F1`），即标题中 `## ` 后的部分。
- **rating**：标题括号内标注。
- **题面**：完整保留，不压缩。仅省略输入输出样例（sample-tests）。
- **PDF 题面**：少数题目的题面以 PDF 形式提供，会标注 `*来源: PDF 题面*`，文本由 pymupdf 提取。

## 使用方法

### 1. 安装依赖

```bash
pip install requests beautifulsoup4 lxml pymupdf
```

或使用 conda：

```bash
conda create -n cf-problem-fetch python=3.11 requests beautifulsoup4 lxml -y
conda install -n cf-problem-fetch -c conda-forge pymupdf -y
conda activate cf-problem-fetch
```

### 2. 爬取指定 rating 区间的题目

```bash
python fetch_problems.py --lo 1000 --hi 1800 --output cf_problems_1000_1800.md
```

参数说明：
- `--lo` / `--hi`：rating 区间下限/上限（必填）
- `--output`：输出文件名（可选，默认 `cf_problems_<lo>_<hi>.md`）
- `--limit`：仅抓前 N 题（测试用，0=不限）

特性：断点续传（`.progress.json`）、自动处理 HTML 与 PDF 两种题面格式。

### 3. 按 rating 拆分

```bash
python split_by_rating.py --input cf_problems_1000_1800.md --outdir by_rating
```

将合并文件按 rating 拆分为独立文件，每个 rating 一个 md 文件。

## 依赖

- Python 3.8+
- `requests`、`beautifulsoup4`、`lxml`：HTML 题面抓取与解析
- `pymupdf`（fitz）：PDF 题面文本提取

## 数据说明

- 数据来源：Codeforces 官方 API（`/api/problemset.problems`）+ 题目页面。
- 题面完整性：所有题面完整保存，未做任何压缩或裁剪（仅去除样例）。
- 数学公式：HTML 题面中的数学结构保留语义（下标→`_`、上标→`^`）。
