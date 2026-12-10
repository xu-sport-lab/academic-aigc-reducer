#!/usr/bin/env python3
"""
中文学术论文降 AIGC 率表层特征辅助扫描脚本（对应方法论规则 1-4、11-12、16）。
仅作表层特征快速定位，不替代人工语义重构与 18 项交付前强制自查清单。
"""

import argparse
import re
import sys
from pathlib import Path
from typing import List, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")


FORBIDDEN_PATTERNS: List[Tuple[str, str]] = [
    ("禁用词「赋能」", r"赋能"),
    ("禁用词「不过」", r"不过"),
    ("禁用句式「不是……而是……」", r"不是[^。！？\n]{1,40}而是"),
]

TEMPLATE_CONNECTORS: List[Tuple[str, str]] = [
    ("套路衔接「首先/其次/再次」", r"首先|其次|再次"),
    ("套路衔接「第一/第二/第三」", r"第一[，、]|第二[，、]|第三[，、]"),
    ("套路衔接「值得一提的是」", r"值得一提的是"),
]

HIGH_FREQ_SKELETONS: List[Tuple[str, str]] = [
    ("常见动宾+了", r"(?:研究|发现|提出|明确|揭示|梳理|论证|验证|分析)了"),
    ("高频情态/功能词", r"需要|应当|能够|有助于"),
    ("因果套路「通过……从而……」", r"通过[^，。！？\n]{1,30}从而"),
    ("并列套路「既……也……」", r"既[^，。！？\n]{1,25}也"),
    ("并列套路「不仅……还……」", r"不仅[^，。！？\n]{1,25}还"),
]


def split_sentences(text: str) -> List[str]:
    """按段落与中文句末标点切分句子，保留非空句。"""
    sentences: List[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        parts = re.split(r"(?<=[。！？；])", stripped)
        for part in parts:
            s = part.strip()
            if s:
                sentences.append(s)
    return sentences


def is_likely_heading(sentence: str) -> bool:
    """粗略判断是否为标题或纯编号行（无句末标点且较短）。"""
    if len(sentence) <= 30 and not re.search(r"[。！？；，,]$", sentence):
        if re.match(r"^(第[一二三四五六七八九十\d]+[章节部分]|[一二三四五六七八九十]+、|\d+(\.\d+)*\s|#+\s)", sentence):
            return True
    return False


def audit_text(text: str) -> str:
    """对输入文本执行表层特征扫描并生成中文报告。"""
    lines: List[str] = []
    lines.append("=" * 60)
    lines.append("【学术论文表层特征辅助扫描报告】")
    lines.append("说明：本报告仅用于快速定位显性表层问题，不可替代语义重构与 18 项强制自查。")
    lines.append("=" * 60)

    sentences = split_sentences(text)
    total_chars = len(re.sub(r"\s+", "", text))
    lines.append(f"文本统计：约 {total_chars} 字符，{len(sentences)} 个切分句。\n")

    # 1. 明确禁用表达与套路衔接
    lines.append("【1. 明确禁用表达与套路衔接（规则 16）】")
    found_forbidden = False
    for label, pattern in FORBIDDEN_PATTERNS + TEMPLATE_CONNECTORS:
        matches = list(re.finditer(pattern, text))
        if matches:
            found_forbidden = True
            samples = " | ".join(m.group(0) for m in matches[:5])
            lines.append(f"  - [命中 {len(matches)} 次] {label}：{samples}")
    if not found_forbidden:
        lines.append("  - 未检出显性禁用词或套路衔接词。")

    # 2. 弱指代代词统计
    lines.append("\n【2. 代词频率提示（规则 14、16：少用“其/它/该”，确保指代明确）】")
    pronouns = {p: len(re.findall(p, text)) for p in ("其", "它", "该")}
    lines.append(
        f"  - 「其」{pronouns['其']} 次，「它」{pronouns['它']} 次，「该」{pronouns['该']} 次"
    )

    # 3. 高频句式与动宾+了密度
    lines.append("\n【3. 高频骨架与“动宾+了”密度（规则 2、4、16）】")
    for label, pattern in HIGH_FREQ_SKELETONS:
        matches = list(re.finditer(pattern, text))
        if matches:
            samples = " | ".join(m.group(0) for m in matches[:6])
            lines.append(f"  - [{len(matches)} 次] {label}：{samples}")

    # 4. 逐句结构检查（顿号/和/与密集连接、分号拼接、疑落单句、超长句）
    lines.append("\n【4. 逐句结构预警（规则 1、3、16）】")
    alerts: List[str] = []
    for idx, sent in enumerate(sentences, start=1):
        if is_likely_heading(sent):
            continue

        dunhao_cnt = sent.count("、")
        he_yu_cnt = sent.count("和") + sent.count("与")
        semicolon_cnt = sent.count("；") + sent.count(";")
        comma_cnt = sent.count("，") + sent.count(",")

        reasons: List[str] = []
        if dunhao_cnt >= 2 or (dunhao_cnt + he_yu_cnt) >= 3:
            reasons.append(f"名词连接密集(顿号{dunhao_cnt}/和与{he_yu_cnt})")
        if semicolon_cnt >= 1:
            reasons.append(f"含分号({semicolon_cnt}个，检查是否强行拼接)")
        if comma_cnt == 0 and sent.endswith(("。", "！", "？")) and len(sent) <= 45:
            reasons.append("疑为落单短句(无分句)")
        if len(sent) > 120:
            reasons.append(f"句子过长({len(sent)}字，建议按逻辑层次拆分)")

        if reasons:
            preview = sent if len(sent) <= 48 else sent[:45] + "..."
            alerts.append(f"  - 句#{idx} [{'；'.join(reasons)}]：{preview}")

    if alerts:
        lines.extend(alerts[:30])
        if len(alerts) > 30:
            lines.append(f"  ... 其余 {len(alerts) - 30} 条预警已省略。")
    else:
        lines.append("  - 未检出明显的密集连接、分号拼接、落单短句或超长句预警。")

    # 5. 中英文标点混用检测（中文行内出现英文半角双引号或包裹中文的半角括号）
    lines.append("\n【5. 中英文标点混用检测（规则 16：中文正文严禁混用英文半角引号/括号）】")
    punct_alerts: List[str] = []
    for idx, sent in enumerate(sentences, start=1):
        if not re.search(r"[\u4e00-\u9fff]", sent):
            continue
        has_ascii_quote = '"' in sent
        has_ascii_paren_cn = bool(re.search(r"\([^()]*[\u4e00-\u9fff][^()]*\)", sent))
        if has_ascii_quote or has_ascii_paren_cn:
            tags = []
            if has_ascii_quote:
                tags.append('英文半角引号"')
            if has_ascii_paren_cn:
                tags.append("半角括号包裹中文()")
            preview = sent if len(sent) <= 48 else sent[:45] + "..."
            punct_alerts.append(f"  - 句#{idx} [{'、'.join(tags)}]：{preview}")
    if punct_alerts:
        lines.extend(punct_alerts[:20])
        if len(punct_alerts) > 20:
            lines.append(f"  ... 其余 {len(punct_alerts) - 20} 条标点预警已省略。")
    else:
        lines.append("  - 未检出中文行混用英文半角引号或半角括号。")

    # 6. 文献综述“学者姓名+年份”检测（规则 13）
    lines.append("\n【6. 文献综述“学者姓名+年份”残留检测（规则 13）】")
    author_year_matches = list(
        re.finditer(r"[\u4e00-\u9fff]{2,4}(?:等)?[（(](?:19|20)\d{2}[）)]", text)
    )
    if author_year_matches:
        samples = " | ".join(m.group(0) for m in author_year_matches[:10])
        lines.append(
            f"  - [命中 {len(author_year_matches)} 处] 疑似“学者姓名+年份”（建议改为议题/结论主语并保留上标引用）：{samples}"
        )
    else:
        lines.append("  - 未检出“学者姓名+年份”表述。")

    lines.append("\n" + "=" * 60)
    lines.append("复核提醒：请结合上下文逐项完成《18 项交付前强制自查清单》，勿仅依赖表层扫描。")
    lines.append("=" * 60)
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="中文学术论文降 AIGC 率表层特征辅助扫描脚本"
    )
    parser.add_argument("--file", "-f", help="待扫描的 UTF-8 纯文本文件路径；省略则从标准输入读取")
    args = parser.parse_args()

    if args.file:
        path = Path(args.file)
        if not path.is_file():
            print(f"错误：找不到文件 {path}", file=sys.stderr)
            return 1
        text = path.read_text(encoding="utf-8")
    else:
        if sys.stdin.isatty():
            print("请通过 --file 指定文本文件，或通过管道传入 UTF-8 文本。", file=sys.stderr)
            return 1
        text = sys.stdin.read()

    if not text.strip():
        print("输入文本为空。", file=sys.stderr)
        return 1

    print(audit_text(text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
