"""Builds the AI From Zero home page (index.html, robots.txt, sitemap.xml, img/) from the course files."""
import html
import re
import shutil
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
MA = Path(r"C:\Ahmed Shawky\Bequite projects\Multi agents")
(ROOT / "fonts").mkdir(exist_ok=True)
(ROOT / "img").mkdir(exist_ok=True)
for f in ("Geist-Regular.ttf", "Geist-SemiBold.ttf", "OFL.txt"):
    shutil.copy(MA / "xp/brand/fonts" / f, ROOT / "fonts" / f)
for s, d in (("thumb_v0", "intro"), ("thumb_v1", "lesson-1"), ("thumb_v2", "lesson-2")):
    Image.open(MA / f"xp/brand/cover/{s}.png").convert("RGB").resize((1280, 720)).save(ROOT / f"img/{d}.jpg", quality=85)
Image.open(MA / "xp/brand/channel/icon_800.png").convert("RGB").resize((256, 256)).save(ROOT / "img/icon.jpg", quality=90)

src = (MA / "xp/series/web/README.md").read_text(encoding="utf-8")
intro = re.search(r"## Introduction \(full text\)\n\n(.*?)\n\n## Lesson 1", src, re.S).group(1).strip()
l1 = re.search(r"## Lesson 1: .*?\(full text\)\n\n.*?\n\n(.*)$", src, re.S).group(1).strip()


def paras(t):
    out, cur = [], []
    for x in re.split(r"(?<=[.?!])\s+", t):
        cur.append(x)
        if len(" ".join(cur)) > 380:
            out.append(" ".join(cur))
            cur = []
    if cur:
        out.append(" ".join(cur))
    return "\n".join(f"<p>{html.escape(p)}</p>" for p in out)


CH0 = [("0:00", "Is AI stupid, or powerful?", 0), ("0:18", "The pencil", 18), ("1:00", "What this course is", 60),
       ("1:32", "What you will be able to do", 92), ("2:01", "How the lessons work", 121), ("2:21", "One question before you go", 141)]
CH1 = [("0:00", "When did you start using AI?", 0), ("0:30", "Your morning: Face ID, spam, maps", 30), ("1:40", "AI is not only a chatbot", 100),
       ("2:12", "Search, YouTube and your bank", 132), ("3:11", "What the six things share", 191), ("3:33", "AI is older than ChatGPT", 213),
       ("3:53", "Game: AI or not AI?", 233), ("4:59", "A puzzle for the next lesson", 299), ("5:29", "Recap and your task", 329)]


CH2 = [("0:00", "Three rules, one caught", 0), ("0:19", "Two words", 19), ("0:49", "What is an algorithm?", 49), ("1:26", "Is a calculator AI?", 86),
       ("2:10", "Three rules for spam", 130), ("2:58", "Three tricks that beat the rules", 178), ("4:15", "Why written rules break", 255),
       ("4:39", "Two boxes change places", 279), ("4:52", "What is machine learning?", 292), ("5:24", "What is a label?", 324),
       ("5:44", "What is a prediction?", 344), ("6:27", "Algorithm vs machine learning", 387), ("6:57", "Why the map is AI", 417), ("7:27", "Recap and your task", 447)]
l2 = " ".join(l.split("	", 1)[1].strip() for l in (MA / "xp/series/subs/ep2_en.txt").read_text(encoding="utf-8").splitlines() if "	" in l)


def chap(vid, ch):
    items = "".join(f"<li><a href='https://www.youtube.com/watch?v={vid}&amp;t={s}s'>{t}</a> {html.escape(n)}</li>" for t, n, s in ch)
    return f"<ol class='ch'>{items}</ol>"


VERIFY = (ROOT / "verify.txt").read_text().strip() if (ROOT / "verify.txt").exists() else ""
verify_tag = f'<meta name="google-site-verification" content="{VERIFY}">' if VERIFY else ""

page = (ROOT / "template.html").read_text(encoding="utf-8")
page = (page.replace("{{VERIFY}}", verify_tag)
            .replace("{{CH0}}", chap("5J5Y1jcbAS0", CH0)).replace("{{CH1}}", chap("3MafJK6A7Lw", CH1))
            .replace("{{INTRO}}", paras(intro)).replace("{{L1}}", paras(l1))
            .replace("{{CH2}}", chap("TKFac9nPzGA", CH2)).replace("{{L2}}", paras(l2)))
(ROOT / "index.html").write_text(page, encoding="utf-8")
(ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://xpshawky.github.io/sitemap.xml\n")
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                  "<url><loc>https://xpshawky.github.io/</loc><lastmod>2026-11-30</lastmod></url></urlset>\n")
print("index.html", len(page), "bytes; verification tag:", bool(VERIFY))
