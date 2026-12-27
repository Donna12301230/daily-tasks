# -*- coding: utf-8 -*-
"""每一頁加上 Content-Security-Policy（只允許平台用到的外部來源）。

用法：python tools/csp.py   （build.py 同步網站時也會自動套用）
要加新的外部服務（CDN、嵌入影片…）時，改下面的 CSP 再執行一次。
"""
import glob
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSP = "; ".join([
    "default-src 'self'",
    # 內嵌 script／onclick 很多，先保留 'unsafe-inline'；外部只允許 Firebase、Google 登入、genai 用的 CDN
    "script-src 'self' 'unsafe-inline' https://www.gstatic.com https://apis.google.com https://cdn.jsdelivr.net",
    "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com https://cdn.jsdelivr.net",
    "font-src 'self' data: https://fonts.gstatic.com https://cdn.jsdelivr.net",
    "img-src 'self' data: blob: https:",
    "connect-src 'self' https://*.googleapis.com https://*.firebaseapp.com https://apis.google.com https://www.gstatic.com",
    "frame-src 'self' https://*.firebaseapp.com https://accounts.google.com https://apis.google.com https://www.youtube-nocookie.com https://www.youtube.com",
    "object-src 'none'",
    "base-uri 'self'",
    "form-action 'self'",
])
TAG = '<meta http-equiv="Content-Security-Policy" content="%s">' % CSP
OLD = re.compile(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n?')
CHARSET = re.compile(r'<meta charset=[^>]*>', re.I)


def apply(html):
    html = OLD.sub("", html)
    m = CHARSET.search(html)
    if not m:
        raise ValueError("找不到 <meta charset>")
    return html[:m.end()] + TAG + html[m.end():]


def pages():
    return [os.path.join(ROOT, "index.html")] + sorted(glob.glob(os.path.join(ROOT, "apps", "**", "*.html"), recursive=True))


if __name__ == "__main__":
    for p in pages():
        s = open(p, encoding="utf-8").read()
        t = apply(s)
        if t != s:
            open(p, "w", encoding="utf-8", newline="\n").write(t)
            print("CSP:", os.path.relpath(p, ROOT))
