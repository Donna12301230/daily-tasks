# -*- coding: utf-8 -*-
"""每日進度的題目順序（iPAS 初級管理、技術，iPAS 中級規劃、防護，雅思劍橋真題的聽力、閱讀、寫作）。以前也排中山計概、MIS（從 apps/nsysu/index.html），
現在中山只準備甄試，計概、MIS 不再排；多益也拿掉了。以下是原本中山的說明：
寫進工作台（apps/workbench/index.html 的 EXAM_PLAN）。工作台第一次打開時會把計概(一)、MIS 課本、
補充和它們的看題／做題換成「一天 1–2 題」的考古題（見 examPlan()）。
順序：依章節（照考古題網站「依章節」的順序），同一章裡新的年度在前、同一年照原卷題號；同一天不跨章節。選擇題一天 2 題，問答／填充／申論一天 1 題。
計概的 C 語言章節（含二元樹）也照章節排進來。
近三年（MOCK_FROM 學年度起，之後新增的年度也算）不拆進章節進度，整份留到考前一個月當模擬考，
接在計概、MIS 各自那條線的最後（見 mock()）。
用法：python tools/exam_plan.py"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, "apps/nsysu/index.html"), encoding="utf-8").read()
D = json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>', src, re.S).group(1))
names = {k["c"]: k["name"] for k in D["cs"] + D["mis"]}


def is_c(c):
    return (c.startswith("c") and not c.startswith("cs")) or c == "bt"


def topic(c):
    n = names.get(c, "")
    n = re.sub(r"^(計概|MIS) ", "", n)
    return n.replace("新議題：", "")


# 近三年的考卷留著考前限時整份寫，不拆進章節進度
MOCK_FROM = 113


def groups(s):
    # 依章節（照考古題網站「依章節」的順序），同一章裡新的年度在前、同一年照原卷題號；同一天不跨章節
    order = {k["c"]: i for i, k in enumerate(D[s])}
    qs = []
    for p in D["papers"]:
        if p["s"] != s or p["y"] >= MOCK_FROM:
            continue
        for n, q in enumerate(p["qs"]):
            qs.append((order.get(q["c"], 999), -p["y"], n, p, q))
    qs.sort(key=lambda x: x[:3])
    out, cur, curc = [], [], None
    for _, _, _, p, q in qs:
        ref = [q["id"], "y%s%d-p%d-%s" % (s, p["y"], q["p"], re.sub(r"\s", "", q["id"])), (q.get("t") or "") + "｜" + topic(q["c"]), q["c"]]
        if cur and (q["k"] != "選" or q["c"] != curc):
            out.append(cur); cur = []
        if q["k"] != "選":
            out.append([ref])
        else:
            cur.append(ref); curc = q["c"]
            if len(cur) == 2:
                out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out


# iPAS 初級、中級：依章節（tools/ipas_chapters.py 標的 c），同一章裡新的場次在前（樣題最後）；每題一筆，一天幾題由平台照期限平均分
IP = json.load(open(os.path.join(ROOT, "apps/ipas/data.json"), encoding="utf-8"))


# 中級：官方 115-2 加上參考題（ref.json 108～115-1，網路整理、答案多數為 Claude 解答；沒有答案的題目不排）
_REF2 = [p for p in json.load(open(os.path.join(ROOT, "apps/ipas/ref.json"), encoding="utf-8"))["papers"] if p["s"] in ("I21", "I22")] if os.path.exists(os.path.join(ROOT, "apps/ipas/ref.json")) else []


def ipas(s):
    order = {c: i for i, (c, _) in enumerate(IP["ch"][s])}
    names = dict(IP["ch"][s])
    rows = []
    for p in IP["papers"] + _REF2:
        if p["s"] != s:
            continue
        rnd = p.get("rk") or (p["y"] + "-" + p["r"] if p["y"] else "樣題")
        for n, q in enumerate(p["qs"], 1):
            if not q.get("a"):
                continue
            yk = -int(p["y"]) * 10 - int(p["r"]) if p["y"] else 0
            rows.append((order[q["c"]], yk, n, [rnd + " #" + str(n), "year/" + p["id"] + "/" + str(n), names[q["c"]].split("：")[0], q["c"]]))
    rows.sort(key=lambda x: x[:3])
    return [[r[3]] for r in rows]


# iPAS 初級以書為主：照《iPAS 初級資安工程師攻略》的小節順序，每一小節帶著配到它的題目（tools/ipas_chapters.py 標的 u）。
# 平台照期限把小節分成每天一份（看頁數和題數），所以每天是「讀幾個小節＋這幾節的考古題」。
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ipas_books  # noqa: E402


# 初級參考題（ref.json：107、108、108 樣題、113-2、114-1、114-2，官方沒有公開或已撤下，題目取自阿摩、答案為 Claude 解答）也排進每日進度；
# 場次標籤用 rk（例如「108 樣題」），沒有就是「年-次」
_RP = os.path.join(ROOT, "apps/ipas/ref.json")
REFP = [p for p in json.load(open(_RP, encoding="utf-8"))["papers"] if p["s"] in ("I11", "I12")] if os.path.exists(_RP) else []


def book(s):
    qs = {}
    for p in IP["papers"] + REFP:
        if p["s"] != s:
            continue
        rnd = p.get("rk") or p["y"] + "-" + p["r"] if p["y"] else "樣題"
        yk = -int(p["y"]) * 10 - int(p["r"]) if p["y"] else 0
        for n, q in enumerate(p["qs"], 1):
            qs.setdefault(q["u"], []).append((yk, n, [rnd + " #" + str(n), "year/" + p["id"] + "/" + str(n)]))
    out = []
    for x in ipas_books.units(s):
        out.append({"u": x["u"], "t": x["t"], "p": x["p"], "n": x["n"], "q": [r[2] for r in sorted(qs.get(x["u"], []), key=lambda r: r[:2])]})
    return out


# 雅思（學術組）：劍橋雅思 C5–C21（每本 4 回，聽、說、讀、寫都有）。照書號排，key 用真實書號（iel-b12-t1-s1 是 C12 Test 1 Section 1）。
# 最新的 3 本留著整回模考（最接近現在的考試）：第一次考前 C19 Test 1–4＋C20 Test 1–2，第二次考前 C20 Test 3–4＋C21 Test 1–4
# （接在聽力那條線的最後，到考前 3 天，隔天檢討）。其餘拆開練，份量照每條線可以排的天數分
# （聽力明天起每個平日一個 Section、約 30 分鐘；閱讀二四、寫作一三五從 2027/1/1 起；iPAS 初級考前一個月閱讀、寫作暫停）：
#   第一次（期限 2027/8/14，約可排聽力 160 天、閱讀 50 篇、寫作 75 題）：聽力 C6–C14（144 天）、閱讀從新的開始 C18→C15（48 篇）、寫作 C5–C13（Task 1、2，72 題）
#   第二次（期限 2027/12/25，約可排聽力 72 天、閱讀 29 篇、寫作 43 題）：聽力 C15–C18（64 天）、閱讀接著往舊的 C14→C13＋C12 Test 1（27 篇）、寫作 C14–C18（40 題）
#   沒排進去的（時間夠再自己做）：聽力 C5、閱讀 C5–C11、C12 Test 2–4
# 每一筆 [標籤, "", 說明, 類別, 固定 key]；模考 [標籤, "", 說明, "mock", key]，隔天檢討 [標籤, "", 說明, "rev", key]
BOOK_NAME = lambda b: "劍橋 C%d" % b
LISTEN = {1: [(1, b) for b in range(6, 15)], 2: [(1, b) for b in range(15, 19)]}   # (第幾輪, 書號)；第二輪（聽寫）的寫法還留著，現在不排
READ = {1: [(b, t) for b in (18, 17, 16, 15) for t in range(1, 5)], 2: [(b, t) for b in (14, 13) for t in range(1, 5)] + [(12, 1)]}   # (書號, Test)
WRITE = {1: list(range(8, 14)), 2: list(range(14, 19))}   # 第一次前面先做《30 天雅思寫作 7+ 攻略》（WRITE_BOOK），劍橋寫作從 C8 開始
MOCKS = {1: [(19, 1), (19, 2), (19, 3), (19, 4), (20, 1), (20, 2)], 2: [(20, 3), (20, 4), (21, 1), (21, 2), (21, 3), (21, 4)]}
SECTION = {1: "生活對話（表格、筆記填空）", 2: "生活獨白（導覽、地圖）", 3: "學術討論（選擇、配對）", 4: "學術講座（筆記填空）"}


def ielts_listen(k):
    out = []
    for rd, b in LISTEN[k]:
        for t in range(1, 5):
            for sc in range(1, 5):
                if rd == 1:
                    out.append([["%s Test %d Section %d" % (BOOK_NAME(b), t, sc), "", "約 30 分鐘・%s・10 題，做完對答案，聽錯的句子精聽（聽寫），錯的字記進錯字本" % SECTION[sc], "L", "iel-b%d-t%d-s%d" % (b, t, sc)]])
                else:
                    out.append([["%s Test %d Section %d（第二輪）" % (BOOK_NAME(b), t, sc), "", "%s・不看題目先整段聽寫，再對原文找出聽不到的地方（連音、同義替換），跟讀一次" % SECTION[sc], "L2", "iel2-b%d-t%d-s%d" % (b, t, sc)]])
    for b, t in MOCKS[k]:
        out.append([["%s Test %d 整回" % (BOOK_NAME(b), t), "", "聽力 30 分、閱讀 60 分、寫作 60 分，照正式考試計時；做完對答案、換算分數", "mock", "iel-mock-b%d-t%d" % (b, t)]])
        out.append([["檢討 %s Test %d" % (BOOK_NAME(b), t), "", "聽力、閱讀的錯題找原因（同義替換、拼字、漏聽），寫作對照範文或 AI 批改再改寫一次", "rev", "iel-rev-b%d-t%d" % (b, t)]])
    return out


def ielts_read(k):
    return [[["%s Test %d Passage %d" % (BOOK_NAME(b), t, ps), "", "限時 20 分鐘・對完答案，把題目和原文的同義替換畫出來，生字記下來", "R", "ier-b%d-t%d-p%d" % (b, t, ps)]]
            for b, t in READ[k] for ps in range(1, 4)]


# 《30 天雅思寫作 7+ 攻略》（EZTALK，蕭志億）：排在第一次寫作線的最前面（2027/1/1 起的一三五，一天一個 Day），做完才接劍橋寫作題。
# 從 Day 11 開始做到 Day 30，再回頭做 Day 1–3；Day 4–10 已經做過（目錄打勾），不排；Ch2-5 一般組書信不用。(Day, 主題, 頁數, 說明)
WRITE_BOOK = [
    (1, "Task 1：Bar chart＋Line graph", 40, "讀完照書上的步驟寫一篇長條圖或曲線圖（20 分鐘、150 字），對照範文"),
    (2, "Task 1：Table＋Pie chart", 44, "讀完寫一篇表格或圓餅圖，對照範文"),
    (3, "Task 1：Map＋Flow chart", 48, "讀完寫一篇地圖或流程圖，對照範文"),
] + [(d, "Task 2：" + t, pg, "讀完這個主題的範文和詞彙，用書上的題目寫一篇（40 分鐘、250 字），好句子抄進筆記") for d, t, pg in [
    (11, "Communication & Personality", 149), (12, "Government", 157), (13, "Food", 165), (14, "Health", 172), (15, "Language", 180),
    (16, "Reading", 188), (17, "Transport", 196), (18, "Travel", 204), (19, "Society", 211), (20, "Sport", 218), (21, "Work", 227),
    (22, "Art", 234), (23, "Housing", 242)]
] + [(d, "加分句型：" + t, pg, "讀完把這組句型各造 3 句，下一篇作文至少用上一句") for d, t, pg in [
    (24, "開頭句＋結尾句", 251), (25, "因果句型＋強調句", 255), (26, "轉折句型＋讓步句型", 261), (27, "舉例句型＋平行結構", 265),
    (28, "複句＋複合句", 269), (29, "倒裝句", 272), (30, "虛主詞句型", 286)]]


def ielts_write(k):
    task = {1: "Task 1・20 分鐘、150 字以上（圖表描述）", 2: "Task 2・40 分鐘、250 字以上（議論文）"}
    # 順序：從 Day 11 做到 Day 30，再回頭做 Day 1–3（Task 1）
    order = sorted(WRITE_BOOK, key=lambda x: (x[0] < 11, x[0]))
    book = [[["30天寫作 Day %d %s（p.%d）" % (d, t, pg), "", note, "W", "iew-30d-%d" % d]] for d, t, pg, note in order] if k == 1 else []
    return book + [[["%s Test %d Task %d" % (BOOK_NAME(b), t, w), "", task[w] + "；寫完對照範文或請 AI 批改，改寫一次", "W", "iew-b%d-t%d-w%d" % (b, t, w)]]
            for b in WRITE[k] for t in range(1, 5) for w in (1, 2)]


# 《Master IELTS 1 IELTS Vocabulary Focus 高分字彙》（眾文）：接在 TSL 兩輪之後（單字那條線，平日），照頁數平均分到雅思第一次考前三週，
# 同一天不跨主題。Theme 1–15（p.3–208）＋寫作高分重點字彙（Task 1 p.209–220、Task 2 p.221–237）。每一頁 [p.N, key, 說明, 單元, 單元名]
VOCAB_FOCUS = [(1, "Theme 1 Nature・Environment・Global problems", 3), (2, "Theme 2 Society", 20), (3, "Theme 3 Science・Technology", 30),
               (4, "Theme 4 Travel・Culture・Holidays & Festivals", 41), (5, "Theme 5 Health", 59), (6, "Theme 6 Politics", 69),
               (7, "Theme 7 Art・Entertainment・Sports・Leisure", 79), (8, "Theme 8 Business・Finance", 90), (9, "Theme 9 Work", 104),
               (10, "Theme 10 Media・Communication", 112), (11, "Theme 11 Education・Study", 121), (12, "Theme 12 Family・Children", 129),
               (13, "Theme 13 Law・Crime", 145), (14, "Theme 14 People・Character・Emotion", 158), (15, "Theme 15 Word Forms", 173),
               ("w1", "寫作字彙 Task 1（圖表）", 209), ("w2", "寫作字彙 Task 2", 221), (None, "", 238)]


# 順序：Theme 1–8 是兩年前讀過的，先從 Theme 9 讀到 15 和寫作字彙，再回頭讀 Theme 1–8
VOCAB_ORDER = [9, 10, 11, 12, 13, 14, 15, "w1", "w2", 1, 2, 3, 4, 5, 6, 7, 8]


def vocab_focus():
    out = []
    units = list(zip(VOCAB_FOCUS, VOCAB_FOCUS[1:]))
    units.sort(key=lambda x: VOCAB_ORDER.index(x[0][0]))
    for (u, name, a), (_, _, b) in units:
        for n in range(a, b):
            out.append([["p.%d" % n, "vf-p%d" % n, "背這幾頁的單字和例句，不熟的標起來；寫作、口說時試著用上（%s）" % name, "vf%s" % u, name.split(" ", 2)[0] + " " + name.split(" ", 2)[1] if name.startswith("Theme") else name]])
    return out


# 模擬考：MOCK_FROM 學年度起每一年一份整卷（舊的年度在前，最新的一份最接近考試），接在計概、MIS 各自那條線的章節進度後面，
# 每份後面接一天檢討。整卷那一筆 [標籤, "ycs115", 說明, "mock"]，點了打開整份；檢討那一筆 [標題, "", 說明, "rev", 認得做過沒的 key]。
# 平台把章節進度排到考前一個月，模擬考排在之後到考前 3 天，計概和 MIS 的同一年排同一天（照正式考試）。
def mock(s):
    out = []
    nm = "計概" if s == "cs" else "MIS"
    for p in sorted((p for p in D["papers"] if p["s"] == s and p["y"] >= MOCK_FROM), key=lambda p: p["y"]):
        out.append([["%s %d 整卷" % (nm, p["y"]), "y%s%d" % (s, p["y"]), "照正式考試限時、不看筆記，寫完再對答案（%d 題）" % len(p["qs"]), "mock"]])
        out.append([["檢討 %s %d 錯題" % (nm, p["y"]), "", "把錯的題目整理進錯題本，回頭補那一章的觀念", "rev", "rev-%s%d" % (s, p["y"])]])
    return out


# 中山資管筆試不準備了（只準備甄試）：計概、MIS 不再排進每日進度（groups()、mock() 留著，之後要再排加回 plan 就好）
plan = {"ipm": book("I11"), "ipt": book("I12"), "ipr": ipas("I21"), "ipd": ipas("I22"),
        "iel1": ielts_listen(1), "iel2": ielts_listen(2), "ier1": ielts_read(1), "ier2": ielts_read(2), "iew1": ielts_write(1), "iew2": ielts_write(2), "iev": vocab_focus()}
js = "const EXAM_PLAN = " + json.dumps(plan, ensure_ascii=False, separators=(",", ":")) + ";"
path = os.path.join(ROOT, "apps/workbench/index.html")
html = open(path, encoding="utf-8").read()
new, n = re.subn(r"  // EXAM_PLAN:BEGIN\n.*?\n  // EXAM_PLAN:END", lambda m: "  // EXAM_PLAN:BEGIN\n  " + js + "\n  // EXAM_PLAN:END", html, flags=re.S)
if not n:
    raise SystemExit("工作台裡找不到 EXAM_PLAN 標記")
open(path, "w", encoding="utf-8").write(new)
# 每一科題目的指紋寫進平台（index.html 的 EXAM_REV）：題目有增減時，平台打開就會把那一科明天起還沒做的重排
import hashlib
rev = {k: hashlib.md5(json.dumps(v, ensure_ascii=False).encode("utf-8")).hexdigest()[:8] for k, v in plan.items()}
ipath = os.path.join(ROOT, "index.html")
ih = open(ipath, encoding="utf-8").read()
ih2, n2 = re.subn(r"  // EXAM_REV:BEGIN\n.*?\n  // EXAM_REV:END", lambda m: "  // EXAM_REV:BEGIN\n  const EXAM_REV = " + json.dumps(rev) + ";\n  // EXAM_REV:END", ih, flags=re.S)
if not n2:
    raise SystemExit("平台裡找不到 EXAM_REV 標記")
open(ipath, "w", encoding="utf-8").write(ih2)
print("中級規劃 %d 題、中級防護 %d 題" % (len(plan["ipr"]), len(plan["ipd"])))
for k in (1, 2):
    print("雅思第%s次：聽力 %d 天（含模考與檢討）、閱讀 %d 篇、寫作 %d 題" % ("一" if k == 1 else "二", len(plan["iel%d" % k]), len(plan["ier%d" % k]), len(plan["iew%d" % k])))
for k in ("ipm", "ipt"):
    print("iPAS %s：%d 小節、%d 頁、%d 題" % ("管理" if k == "ipm" else "技術", len(plan[k]), sum(x["n"] for x in plan[k]), sum(len(x["q"]) for x in plan[k])))
