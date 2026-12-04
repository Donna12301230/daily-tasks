# -*- coding: utf-8 -*-
"""考古題每日進度（中山計概、MIS，iPAS 初級管理、技術，多益 Vol.7、Vol.8）：從中山資管考古題（apps/nsysu/index.html）排出計概、MIS 的題目順序，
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


# 多益官方全真試題 Vol.7、Vol.8（各 2 回）：一天一個 Part，每一回的 Part 都做完後，在下一個週六計時做一次整回
PARTS = [("Part 1", "聽力・照片描述 6 題"), ("Part 2", "聽力・應答問題 25 題"), ("Part 3", "聽力・簡短對話 39 題"), ("Part 4", "聽力・簡短獨白 30 題"),
         ("Part 5", "閱讀・句子填空 30 題"), ("Part 6", "閱讀・段落填空 16 題"), ("Part 7", "閱讀・單篇／多篇閱讀 54 題")]


def toeic(v):
    out = []
    for t in (1, 2):
        for pt, d in PARTS:
            out.append([["Vol.%d Test %d %s" % (v, t, pt), "", d, "T%d" % t]])
        out.append([["Vol.%d Test %d 整回" % (v, t), "", "模擬考 200 題・計時 2 小時，做完再對答案", "full"]])   # 這一回的 Part 做完後的週六
    return out


# 多益聽力（testtoeic.com）：Part 1→2→3→4 輪流，每個 Part 18 份（Practice Test 01–10、Simulation 2026 Test 3–10），一天一份，只排平日。
# 每一筆 [標籤, "", 說明, "L", "", 網址]；平台排成工作台事項，點「開啟 ↗」到那一份
LISTEN = [
    "toeic-practice-test-01-TOETA36OM",
    "toeic-practice-test-01-TOE5MM0NR",
    "toeic-practice-test-01-TOEPD6B7L",
    "toeic-practice-test-01-TOEEV059J",
    "toeic-practice-test-02-TOE8F3T4T",
    "toeic-practice-test-02-TOEV5SLAC",
    "toeic-practice-test-02-TOES59IO6",
    "toeic-practice-test-02-TOE0P4KQM",
    "toeic-practice-test-03-TOEOY07SH",
    "toeic-practice-test-03-TOEH4QER0",
    "toeic-practice-test-03-TOEMYA6UH",
    "toeic-practice-test-03-TOEPPIELM",
    "toeic-practice-test-04-TOER9L6Q5",
    "toeic-practice-test-04-TOEHSHPGM",
    "toeic-practice-test-04-TOE67B97K",
    "toeic-practice-test-04-TOEBT1LI8",
    "toeic-practice-test-05-TOE01Y1V2",
    "toeic-practice-test-05-TOESGA1YV",
    "toeic-practice-test-05-TOELGPAZS",
    "toeic-practice-test-05-TOEQNK4P4",
    "toeic-practice-test-06-TOEGMCRRL",
    "toeic-practice-test-06-TOEECJ0O4",
    "toeic-practice-test-06-TOE24UJHE",
    "toeic-practice-test-06-TOEROQO1I",
    "toeic-practice-test-07-TOE4YQEHE",
    "toeic-practice-test-07-TOEJM6QSP",
    "toeic-practice-test-07-TOEZMEH6J",
    "toeic-practice-test-07-TOEE5ECBT",
    "toeic-practice-test-08-TOESC3HOZ",
    "toeic-practice-test-08-TOE8EGI7Y",
    "toeic-practice-test-08-TOEHJVV67",
    "toeic-practice-test-08-TOETZCCR7",
    "toeic-practice-test-09-TOEPMO79U",
    "toeic-practice-test-09-TOESE1RMP",
    "toeic-practice-test-09-TOEQ8F735",
    "toeic-practice-test-09-TOEXEZR43",
    "toeic-practice-test-10-TOE5AUJS7",
    "toeic-practice-test-10-TOEWFVWW9",
    "toeic-practice-test-10-TOEHPP7AQ",
    "toeic-practice-test-10-TOE0O0QLM",
    "test-3-simulation-set-2026-DAULM9VEH",
    "test-3-simulation-set-2026-DAUTSBIWZ",
    "test-3-simulation-set-2026-DAUDXZDTI",
    "test-3-simulation-set-2026-DAUFZOF8N",
    "test-4-simulation-set-2026-DAU3BQSBK",
    "test-4-simulation-set-2026-DAUS7EIZT",
    "test-4-simulation-set-2026-DAUHS1VPI",
    "test-4-simulation-set-2026-DAUERNDK5",
    "test-5-simulation-set-2026-DAU673OCY",
    "test-5-simulation-set-2026-DAUHIY79J",
    "test-5-simulation-set-2026-DAUOTQ1P4",
    "test-5-simulation-set-2026-DAUCX1NP1",
    "test-6-simulation-set-2026-DAUILN2EQ",
    "test-6-simulation-set-2026-DAUCBMYMG",
    "test-6-simulation-set-2026-DAUOV8WP6",
    "test-6-simulation-set-2026-DAU9973OD",
    "test-7-simulation-set-2026-DAUIO4O9E",
    "test-7-simulation-set-2026-DAUXEWJE5",
    "test-7-simulation-set-2026-DAU5NCYQ3",
    "test-7-simulation-set-2026-DAU42L1VR",
    "test-8-simulation-set-2026-DAUPVKSUJ",
    "test-8-simulation-set-2026-DAU49GJJI",
    "test-8-simulation-set-2026-DAUEU61AX",
    "test-8-simulation-set-2026-DAUI6U243",
    "test-9-simulation-set-2026-DAUEUEJFJ",
    "test-9-simulation-set-2026-DAUA4ZF6A",
    "test-9-simulation-set-2026-DAU9C7NZJ",
    "test-9-simulation-set-2026-DAU2OEHG3",
    "test-10-simulation-set-2026-DAU0PC6Y9",
    "test-10-simulation-set-2026-DAU2TVZCD",
    "test-10-simulation-set-2026-DAUHXFTUF",
    "test-10-simulation-set-2026-DAUUVMUKG",
]
LISTEN_PART = [("照片描述", 6), ("應答問題", 25), ("簡短對話", 39), ("簡短獨白", 30)]


def listen():
    out = []
    for i, s in enumerate(LISTEN):
        pt = i % 4
        m = re.match(r"toeic-practice-test-(\d+)", s)
        lb = "Practice Test %d" % int(m.group(1)) if m else "Simulation 2026 Test " + re.match(r"test-(\d+)-", s).group(1)
        nm, q = LISTEN_PART[pt]
        out.append([["Part %d %s・%s" % (pt + 1, nm, lb), "", "%d 題，做完看解析、把聽錯的句子再聽一次" % q, "L", "", "https://testtoeic.com/test/toeic/part-%d-%s.html" % (pt + 1, s)]])
    return out


# 新制多益單字大全（國際學村，Hackers TOEIC Vocabulary）：p.22–559 平均分到 TSL 兩輪做完之後、多益第一場考前兩週之間的平日（平台照天數裝，一天幾頁，同一天不跨 DAY）。
# 目錄：(起始頁, 單元, 主題)；實戰 Test 各自一天。每一頁一筆 [標籤, key, 說明, 單元代號, 單元名稱]
VOCAB_PAGES = (22, 559)
VOCAB_TOC = [
    (22, "DAY 01 擺脫失業", "雇用"), (40, "DAY 02 服裝規定", "規則、法律"), (58, "DAY 03 工作達人", "一般工作（1）"),
    (76, "DAY 04 工作祕訣", "一般工作（2）"), (94, "DAY 05 祕密武器", "一般工作（3）"), (112, "DAY 06 假日休息", "休閒、社交"),
    (130, "DAY 07 銷售策略", "行銷（1）"), (150, "DAY 08 國際行銷", "行銷（2）"), (168, "DAY 09 挽救經濟", "經濟"),
    (184, "DAY 10 購物高手", "購物"), (202, "實戰 Test 1", "DAY 01–10"),
    (204, "DAY 11 新產品上市", "產品開發"), (222, "DAY 12 工廠自動化", "生產"), (240, "DAY 13 顧客至上", "顧客服務"),
    (258, "DAY 14 出差的目的", "旅遊、機場"), (276, "DAY 15 談判的鬼才", "契約"), (294, "DAY 16 貿易協定", "商業"),
    (312, "DAY 17 限時配送", "貿易、貨運"), (330, "DAY 18 特別料理", "住宿、餐廳"), (346, "DAY 19 獎金呢？", "收益"),
    (364, "DAY 20 節省經費", "會計"), (382, "實戰 Test 2", "DAY 11–20"),
    (384, "DAY 21 辦公室氣氛", "公司動向"), (402, "DAY 22 緊急會議", "會議"), (422, "DAY 23 將心比心", "員工福利"),
    (440, "DAY 24 升遷第一天", "人事異動"), (456, "DAY 25 開車", "交通"), (474, "DAY 26 存款與盡孝", "銀行"),
    (492, "DAY 27 友情與投資", "投資"), (508, "DAY 28 古典風味？", "建築、住宅"), (524, "DAY 29 天氣預報", "環境"),
    (542, "DAY 30 重大疾病", "健康"), (558, "實戰 Test 3", "DAY 21–30"),
]


def vocab_book():
    out = []
    for n in range(VOCAB_PAGES[0], VOCAB_PAGES[1] + 1):
        i = max(k for k, x in enumerate(VOCAB_TOC) if x[0] <= n)
        _, unit, topic = VOCAB_TOC[i]
        desc = (topic + " 的小測驗，做完對答案（正確答案和解析在 p.562 起）") if unit.startswith("實戰") else (topic + "｜背這幾頁的單字、聽音檔跟讀，不熟的標起來")
        out.append([["p.%d" % n, "vb-p%d" % n, desc, "vb%02d" % i, unit]])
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


plan = {"cs": groups("cs") + mock("cs"), "mis": groups("mis") + mock("mis"), "ipm": book("I11"), "ipt": book("I12"), "ipr": ipas("I21"), "ipd": ipas("I22"), "toeic7": [], "toeic8": toeic(8), "toel": listen(), "tovb": vocab_book()}   # Vol.7 給多益第一場：工作台原本的多益線已經排了整回模考、檢討、重寫，這條線只排 Vol.8（第二場）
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
print("模擬考 %d 份（含在計概、MIS 那兩條線的最後）" % sum(1 for k in ("cs", "mis") for g in plan[k] if g[0][3] == "mock"))
print("計概 %d 天、MIS %d 天、中級規劃 %d 題、中級防護 %d 題、多益 Vol.7 %d 天、Vol.8 %d 天" % tuple(len(plan[k]) for k in ("cs", "mis", "ipr", "ipd", "toeic7", "toeic8")))
for k in ("ipm", "ipt"):
    print("iPAS %s：%d 小節、%d 頁、%d 題" % ("管理" if k == "ipm" else "技術", len(plan[k]), sum(x["n"] for x in plan[k]), sum(len(x["q"]) for x in plan[k])))
