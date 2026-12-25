"""Redraw the README pictures: python docs/make_assets.py"""
from pathlib import Path

OUT = Path(__file__).parent / "assets"
RED, INK, FONT = "#B3261E", "#1F2430", "font-family='Segoe UI,Arial,sans-serif'"

def svg(name, w, h, body):
    (OUT / name).write_text(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' {FONT}>{body}</svg>", encoding="utf-8")

svg("title_bar.svg", 900, 170,
    "<style>.p{animation:p 2s ease-in-out infinite}@keyframes p{50%{opacity:.35}}</style>"
    f"<rect width='900' height='170' rx='16' fill='{RED}'/>"
    "<circle cx='85' cy='85' r='44' fill='#fff'/>"
    f"<path class='p' d='M72 62 L112 85 L72 108 Z' fill='{RED}'/>"
    "<text x='160' y='82' font-size='34' font-weight='700' fill='#fff'>Automated Content Engine for YouTube</text>"
    "<text x='160' y='118' font-size='19' fill='#FFE3E0'>One video in. Blog, SEO, captions, thumbnail ideas and Hindi out.</text>")

cards = [("8", "dashboard pages"), ("8", "content assets"), ("2", "languages"), ("7", "offline tests")]
svg("stat_cards.svg", 900, 120, "".join(
    f"<g transform='translate({i * 228},0)'><rect x='2' y='2' width='212' height='114' rx='12' fill='#fff' stroke='{RED}' stroke-width='2'/>"
    f"<text x='108' y='62' font-size='44' font-weight='700' fill='{RED}' text-anchor='middle'>{n}</text>"
    f"<text x='108' y='95' font-size='17' fill='{INK}' text-anchor='middle'>{t}</text></g>"
    for i, (n, t) in enumerate(cards)))

svg("divider.svg", 900, 16,
    f"<line x1='0' y1='8' x2='420' y2='8' stroke='{RED}' stroke-width='2'/>"
    f"<path d='M440 1 L462 8 L440 15 Z' fill='{RED}'/>"
    f"<line x1='480' y1='8' x2='900' y2='8' stroke='{RED}' stroke-width='2'/>")
