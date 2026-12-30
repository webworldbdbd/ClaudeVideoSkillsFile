#!/usr/bin/env python3
"""project.json থেকে নিঃশব্দ MP4 বানায়। --stills দিলে যাচাইয়ের ছবি দেয়।"""
import argparse, base64, json, mimetypes, pathlib, subprocess, sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent

def data_uri(base, name):
    p = base / name
    if not p.is_file():
        sys.exit(f"ফাইল পাওয়া যায়নি: {p}")
    mime = mimetypes.guess_type(p.name)[0] or "image/png"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()

def build_html(path, engine):
    project = json.loads(path.read_text(encoding="utf-8"))
    if project.get("logo"):
        project["logo"] = data_uri(path.parent, project["logo"])
    for scene in project["scenes"]:
        if scene.get("image"):
            scene["image"] = data_uri(path.parent, scene["image"])
    js = json.dumps(project, ensure_ascii=False).replace("</", "<\\/")
    html = engine.read_text(encoding="utf-8")
    return project, html.replace("<script>", f"<script>window.PROJECT={js};</script><script>", 1)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--out", default="video.mp4")
    ap.add_argument("--stills", help="কমা দিয়ে সেকেন্ড, যেমন 1,4,8")
    ap.add_argument("--engine", default=str(ROOT / "assets" / "engine.html"), help="কাস্টমাইজ করা engine.html")
    a = ap.parse_args()
    project, html = build_html(pathlib.Path(a.project).resolve(), pathlib.Path(a.engine))
    w, h = project.get("size", [1080, 1920])
    fps = project.get("fps", 30)
    total = sum(s["duration"] for s in project["scenes"])
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": w, "height": h})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.set_content(html, wait_until="load")
        page.evaluate("document.fonts.ready")
        if errors:
            sys.exit("পেজে ত্রুটি: " + errors[0])
        if a.stills:
            for t in a.stills.split(","):
                page.evaluate(f"render({float(t)})")
                page.screenshot(path=f"still_{t}.png")
        else:
            ff = subprocess.Popen(
                ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(fps),
                 "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
                 "-movflags", "+faststart", a.out], stdin=subprocess.PIPE)
            for i in range(round(total * fps)):
                page.evaluate(f"render({i / fps})")
                ff.stdin.write(page.screenshot(type="jpeg", quality=93))
            ff.stdin.close()
            if ff.wait():
                sys.exit("ffmpeg ব্যর্থ হয়েছে")
        browser.close()

if __name__ == "__main__":
    main()
