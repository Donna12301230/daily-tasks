# -*- coding: utf-8 -*-
"""iPAS 資安考古題的內建解析：把 tools/ipas_notes/*.txt 轉成跟中山資管考古題一樣的解析格式，寫進 apps/ipas/data.json 的 notes。

用法：python tools/ipas_notes.py

一份考卷一個檔案，檔名是考卷 id（例如 115-2-I21.txt）。檔案格式：
    # 開頭是註解
    ## 6                     ← 第 6 題開始
    * **題目**：…            ← 「題目翻譯與核心概念」的一點（**粗體**）
    > (A) 某某 — 錯誤        ← 一個選項的標題（整行粗體），依 A、B、C、D 的順序
      - 說明…                ← 這個選項的說明（縮排、- 開頭），可以有好幾行
「這題的正確答案是 …」那一行會依 data.json 的答案自動產生。

data.json 的 notes：{ "<考卷 id>/<題號>": { answer, items, opts_title, opts: [{ h, x }] } }，
每段文字是 [[文字, 是否粗體], …]（跟 apps/nsysu 的 DATA.notes 一樣）。
ipas_extract.py 重新產生 data.json 時會保留 notes；改了 txt 之後重跑這支即可。
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "apps", "ipas", "data.json")
SRC = os.path.join(ROOT, "tools", "ipas_notes")
LET = "ABCD"


def runs(text):
    """「**粗體**」切成 [[文字, 粗體?], …]"""
    out = []
    for i, part in enumerate(re.split(r"\*\*(.+?)\*\*", text.strip())):
        if part:
            out.append([part, i % 2 == 1])
    return out


def parse(path):
    notes, cur, num = {}, None, None
    for ln, line in enumerate(open(path, encoding="utf-8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("# "):
            continue
        m = re.match(r"^## (\d+)\s*$", line)
        if m:
            num = int(m.group(1))
            if num in notes:
                sys.exit("%s:%d 第 %d 題重複" % (path, ln, num))
            cur = notes[num] = {"items": [], "opts": []}
        elif cur is None:
            sys.exit("%s:%d 在「## 題號」之前有內容" % (path, ln))
        elif line.startswith("* "):
            cur["items"].append(runs(line[2:]))
        elif line.startswith("> "):
            cur["opts"].append({"h": [[line[2:].strip(), True]], "x": []})
        elif re.match(r"^\s+- ", line):
            if not cur["opts"]:
                sys.exit("%s:%d 選項說明前面沒有選項標題" % (path, ln))
            cur["opts"][-1]["x"].append(runs(re.sub(r"^\s+- ", "", line)))
        else:
            sys.exit("%s:%d 看不懂這一行：%s" % (path, ln, line))
    return notes


def main():
    data = json.load(open(DATA, encoding="utf-8"))
    papers = {p["id"]: p for p in data["papers"]}
    out = dict(data.get("notes") or {})
    for path in sorted(glob.glob(os.path.join(SRC, "*.txt"))):
        pid = os.path.splitext(os.path.basename(path))[0]
        if pid not in papers:
            sys.exit("%s：data.json 沒有考卷 %s" % (path, pid))
        p = papers[pid]
        for key in [k for k in out if k.startswith(pid + "/")]:
            del out[key]
        notes = parse(path)
        for n, nt in sorted(notes.items()):
            if not 1 <= n <= len(p["qs"]):
                sys.exit("%s：第 %d 題不存在" % (path, n))
            q = p["qs"][n - 1]
            heads = [o["h"][0][0] for o in nt["opts"]]
            if len(heads) != len(q["o"]) or any(not h.startswith("(%s)" % LET[i]) for i, h in enumerate(heads)):
                sys.exit("%s：第 %d 題的選項標題要依序寫 (A)～(%s)" % (path, n, LET[len(q["o"]) - 1]))
            ans = "、".join("(%s) %s" % (L, q["o"][LET.index(L)]) for L in q["a"])
            answer = [["這題的正確答案是 ", False], [ans, True], ["。", False]]
            if q.get("free"):     # 疑義後全體送分
                answer = [["這題官方公告", False], ["全體送分", True], ["（原答案 " + ans + "）。", False]]
            elif q.get("fix"):    # 原卷答案劃掉更正
                answer += [["官方已更正答案，原本是 (%s)。" % q["fix"], False]]
            elif q.get("ok"):     # 疑義後另一個答案也給分
                alt = "、".join("(%s) %s" % (L, q["o"][LET.index(L)]) for L in q["ok"] if L not in q["a"])
                answer += [["官方另公告 ", False], [alt, True], [" 也給分。", False]]
            out["%s/%d" % (pid, n)] = {
                "answer": answer,
                "items": nt["items"],
                "opts_title": "各選項解析",
                "opts": nt["opts"],
            }
        missing = [i + 1 for i in range(len(p["qs"])) if i + 1 not in notes]
        print("%s：%d 題%s" % (pid, len(notes), "（還沒寫：" + "、".join(map(str, missing)) + "）" if missing else ""))
    data["notes"] = out
    json.dump(data, open(DATA, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("共 %d 題解析，已寫進 %s" % (len(out), os.path.relpath(DATA, ROOT)))


if __name__ == "__main__":
    main()
