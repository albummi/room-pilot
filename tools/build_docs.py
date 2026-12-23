#!/usr/bin/env python3
"""Baut die Doku-Website docs/index.html aus docs/manual.md (GitHub Pages: Branch main, Ordner /docs).

Aufruf:  pip install markdown && python tools/build_docs.py
"""
from pathlib import Path
import markdown

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
DONATE = "https://www.paypal.com/donate/?hosted_button_id=QBFETK4U74HK4"
REPO = "https://github.com/albummi/roompilot-card"

md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "attr_list"], extension_configs={"toc": {"toc_depth": "2-3", "permalink": False}})
body = md.convert((DOCS / "manual.md").read_text(encoding="utf-8"))
toc = md.toc

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RoomPilot manual - the room card for Home Assistant</title>
<meta name="description" content="RoomPilot is a room card for Home Assistant with a light bar in the color of your light, sensors, windows, locks, switches, covers, batteries, offline devices, alarms, now playing and custom buttons. Visual editor, 4 languages.">
<meta property="og:title" content="RoomPilot - the room card for Home Assistant">
<meta property="og:description" content="Light bar, windows, locks, batteries, alarms and more in one card. Free on HACS.">
<meta property="og:image" content="screenshots/marketing-facebook.png">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath fill='%23ff9800' d='M12 3 2 12h3v8h6v-6h2v6h6v-8h3z'/%3E%3C/svg%3E">
<style>
:root{--bg:#f6f7fb;--fg:#1f2328;--muted:#5b6472;--card:#fff;--line:#dfe3ea;--accent:#e67e00;--code:#f0f2f7}
@media (prefers-color-scheme:dark){:root{--bg:#0f1220;--fg:#e8ebff;--muted:#a6aecb;--card:#171c30;--line:#2a3150;--accent:#ffa733;--code:#1e2440}}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--fg)}
header{position:sticky;top:0;z-index:5;background:var(--card);border-bottom:1px solid var(--line);display:flex;gap:14px;align-items:center;padding:10px 20px}
header .brand{font-weight:800;font-size:20px;color:var(--fg);text-decoration:none}header .sp{flex:1}
a{color:var(--accent)}
.btn{display:inline-block;padding:8px 14px;border-radius:999px;border:1px solid var(--line);text-decoration:none;color:var(--fg);font-size:14px;font-weight:600}
.btn.donate{background:#ffc439;color:#111;border-color:#ffc439}
.wrap{display:flex;gap:32px;max-width:1280px;margin:0 auto;padding:24px 20px}
nav{width:260px;flex:none;position:sticky;top:70px;align-self:flex-start;max-height:calc(100vh - 90px);overflow:auto;font-size:14px}
nav ul{list-style:none;margin:0;padding-left:14px}nav>div>ul{padding-left:0}nav a{display:block;padding:3px 0;color:var(--muted);text-decoration:none}nav a:hover{color:var(--accent)}
main{min-width:0;flex:1;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:8px 32px 32px}
h1{font-size:34px;margin:24px 0 8px}h2{font-size:26px;margin:40px 0 10px;padding-top:12px;border-top:1px solid var(--line)}h3{font-size:19px;margin:26px 0 6px}
img{max-width:100%;height:auto;border-radius:10px;border:1px solid var(--line);margin:8px 0}
table{border-collapse:collapse;display:block;overflow-x:auto;margin:12px 0;font-size:15px}th,td{border:1px solid var(--line);padding:7px 11px;vertical-align:top;text-align:left}th{background:var(--code)}
td img{margin:0;max-width:240px}
code{background:var(--code);padding:1px 5px;border-radius:5px;font-size:.92em}
pre{background:var(--code);padding:14px 16px;border-radius:10px;overflow:auto}pre code{background:none;padding:0}
.donate-box{margin:28px 0 0;padding:18px 20px;border:1px solid var(--line);border-radius:12px;display:flex;gap:16px;align-items:center;flex-wrap:wrap}
footer{max-width:1280px;margin:0 auto;padding:0 20px 40px;color:var(--muted);font-size:14px}
@media (max-width:900px){nav{display:none}main{padding:8px 16px 24px}}
</style>
</head>
<body>
<header>
<a class="brand" href="#">🏠 RoomPilot</a><span class="sp"></span>
<a class="btn" href="__REPO__">GitHub</a>
<a class="btn donate" href="__DONATE__" target="_blank" rel="noopener">♥ Donate</a>
</header>
<div class="wrap">
<nav><div>__TOC__</div></nav>
<main>
__BODY__
<div class="donate-box"><div><b>RoomPilot is free.</b><br>If it makes your dashboard better, a small donation is very welcome.</div><a class="btn donate" href="__DONATE__" target="_blank" rel="noopener">♥ Donate with PayPal</a></div>
</main>
</div>
<footer>RoomPilot · MIT license · <a href="__REPO__">GitHub</a> · <a href="__REPO__/issues">Report an issue</a></footer>
<script>
// Klick auf ein Bild öffnet es in voller Größe
document.querySelectorAll("main img").forEach(function(i){i.style.cursor="zoom-in";i.addEventListener("click",function(){window.open(i.src,"_blank")})});
</script>
</body>
</html>
"""
out = PAGE.replace("__TOC__", toc).replace("__BODY__", body).replace("__DONATE__", DONATE).replace("__REPO__", REPO)
(DOCS / "index.html").write_text(out, encoding="utf-8")
(DOCS / ".nojekyll").write_text("", encoding="utf-8")
print(f"docs/index.html gebaut ({len(out) // 1024} KB)")
