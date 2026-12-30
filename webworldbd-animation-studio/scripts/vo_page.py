#!/usr/bin/env python3
"""project.json-এর প্রতিটি scene-এর "vo" থেকে কপি বাটনসহ VO স্ক্রিপ্ট পেজ বানায়।"""
import argparse, html, json, pathlib

ap = argparse.ArgumentParser()
ap.add_argument("project")
ap.add_argument("--out", default="vo-script.html")
a = ap.parse_args()
scenes = json.loads(pathlib.Path(a.project).read_text(encoding="utf-8"))["scenes"]
rows, lines, start = [], [], 0
for s in scenes:
    end, vo = start + s["duration"], s.get("vo", "")
    rows.append(f"<tr><td>{start:g}–{end:g} সে.</td><td>{html.escape(vo)}</td></tr>")
    if vo:
        lines.append(vo)
    start = end
page = f"""<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>VO স্ক্রিপ্ট</title><style>body{{font-family:'Hind Siliguri','Noto Sans Bengali',sans-serif;max-width:720px;margin:auto;padding:16px;line-height:1.7}}
td{{border:1px solid #ccc;padding:8px;vertical-align:top}}table{{border-collapse:collapse;width:100%}}button{{padding:10px 18px}}</style>
<h2>সম্পূর্ণ স্ক্রিপ্ট</h2><p id="full">{html.escape(" ".join(lines))}</p><button id="copy">কপি করুন</button>
<h2>সময় অনুযায়ী</h2><table><tr><th>সময়</th><th>কথা</th></tr>{"".join(rows)}</table>
<script>document.getElementById('copy').onclick=function(){{var p=document.getElementById('full');
var r=document.createRange();r.selectNodeContents(p);var s=getSelection();s.removeAllRanges();s.addRange(r);
document.execCommand('copy');this.textContent='কপি হয়েছে'}}</script>"""
pathlib.Path(a.out).write_text(page, encoding="utf-8")
