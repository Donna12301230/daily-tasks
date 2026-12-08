# -*- coding: utf-8 -*-
"""把 Academic Word List（tools/vocab_awl.txt）加進單字的內建單字庫（apps/vocab/index.html 的 BUILTIN）。

用法：python tools/vocab_awl.py
改了 vocab_awl.txt 之後執行一次就好；build.py 同步單字網站時也會自動套用，不會被原本的 vocab-trainer 蓋掉。
每 60 個字一組，第 1–10 組就是 AWL 的子表 1–10（第 10 組 30 個字）。
"""
import json
import os

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
SRC = os.path.join(TOOLS, "vocab_awl.txt")
HTML = os.path.join(ROOT, "apps", "vocab", "index.html")
MARK = "const BUILTIN = "
SIZES = [60] * 9 + [30]


def load():
    subs, words, ids = [], [], []
    for n, raw in enumerate(open(SRC, encoding="utf-8"), 1):
        line = raw.strip()
        if not line:
            continue
        if line.startswith("# 子表"):
            subs.append(0)
            continue
        if line.startswith("#"):
            continue
        cells = [c.strip() for c in line.split("|")]
        if len(cells) != 6 or not subs:
            raise SystemExit(f"vocab_awl.txt 第 {n} 行格式不對：{line}")
        i, w, pos, zh, de, fam = cells
        note = "" if fam in ("", "—") else "字族：" + fam
        ids.append(int(i))
        words.append([w, pos, zh, de, note])
        subs[-1] += 1
    if subs != SIZES:
        raise SystemExit(f"每個子表的字數不對：{subs}（應該是 {SIZES}）")
    if len(set(ids)) != len(ids):
        raise SystemExit("編號重複")
    if len({w[0].lower() for w in words}) != len(words):
        raise SystemExit("單字重複")
    return {"id": "awl", "name": "AWL 學術單字 570", "size": 60,
            "source": "Academic Word List（第 1–10 組＝子表 1–10）",
            "credit": "單字：Coxhead, A. (2000). A New Academic Word List. TESOL Quarterly, 34(2)（Victoria University of Wellington）。"
                      "570 個字首對照過官方字表；分組（子表）依記憶整理，中文、詞性、解釋與字族為自行補充。",
            "ids": ids, "words": words}


def apply(html):
    i = html.find(MARK)
    if i < 0:
        raise SystemExit("單字網站裡找不到 BUILTIN")
    i += len(MARK)
    banks, end = json.JSONDecoder().raw_decode(html[i:])
    banks = [b for b in banks if b.get("id") != "awl"] + [load()]
    out = json.dumps(banks, ensure_ascii=False, separators=(",", ":"))
    return html[:i] + out + html[i + end:]


if __name__ == "__main__":
    html = open(HTML, encoding="utf-8").read()
    new = apply(html)
    open(HTML, "w", encoding="utf-8", newline="\n").write(new)
    print(f"AWL：{len(load()['words'])} 個字，寫進 {os.path.relpath(HTML, ROOT)}")
