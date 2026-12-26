#!/usr/bin/env python3
"""Builds the static pages of unlimiteddailies.com into ./site (deploy that folder)."""
import json, os, shutil, datetime
import printables

DOMAIN = "https://unlimiteddailies.com"
SITE = "Unlimited Dailies"
EMAIL = "contact@unlimiteddailies.com"
TODAY = datetime.date.today().isoformat()
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
V = "33"  # bump to bust asset cache
INDEXNOW_KEY = "3753766b9ea89f1d1682ceed22f858eb"  # IndexNow key file served at /<key>.txt

NAV = [("/sumbreak-unlimited/", "Sumbreak"), ("/queens-unlimited/", "Queens"), ("/tango-unlimited/", "Tango"), ("/zip-unlimited/", "Zip"), ("/mini-sudoku-unlimited/", "Mini Sudoku"), ("/patches-unlimited/", "Patches"), ("/pips-unlimited/", "Pips"), ("/nerdle-unlimited/", "Nerdle"), ("/mathler-unlimited/", "Mathler"), ("/digits-unlimited/", "Digits"), ("/sumplete-unlimited/", "Sumplete"), ("/nonogram-unlimited/", "Nonogram"), ("/calcudoku-unlimited/", "Calcudoku"), ("/killer-sudoku-unlimited/", "Killer Sudoku"), ("/kakuro-unlimited/", "Kakuro"), ("/hashi-unlimited/", "Hashi"), ("/futoshiki-unlimited/", "Futoshiki"), ("/skyscrapers-unlimited/", "Skyscrapers"), ("/light-up-unlimited/", "Light Up"), ("/slitherlink-unlimited/", "Slitherlink"), ("/tents-unlimited/", "Tents"), ("/hitori-unlimited/", "Hitori"), ("/nurikabe-unlimited/", "Nurikabe"), ("/masyu-unlimited/", "Masyu"), ("/suguru-unlimited/", "Suguru")]

def head(title, desc, path, extra_schema=None, noindex=False):
    url = DOMAIN + path
    schemas = [{
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "name": (title.split(" – ")[0].split(" | ")[0] if path != "/" else SITE) + " breadcrumb",
        "itemListElement": [{"@type": "ListItem", "position": 1, "name": SITE, "item": DOMAIN + "/"}] +
        ([{"@type": "ListItem", "position": 2, "name": title.split(" – ")[0].split(" | ")[0], "item": url}] if path != "/" else [])
    }]
    if extra_schema:
        schemas += extra_schema
    sch = "\n".join('<script type="application/ld+json">%s</script>' % json.dumps(s, ensure_ascii=False) for s in schemas)
    return f"""<!doctype html>
<html lang="en">
<head>
<script>
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({{'gtm.start': new Date().getTime(), event: 'gtm.js'}});
  function gtag(){{dataLayer.push(arguments);}}
</script>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-52WF64FM"></script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
{'<meta name="robots" content="noindex">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2f6fed">
<meta name="monetag" content="c643b64e9fb0e1e28f59dc44caa0c5cc">
<meta name="msvalidate.01" content="DCD9377743936F2F6B4B5754198E0DD4">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css?v={V}">
{sch}
</head>
<body>
<header class="site"><div class="wrap">
<a class="logo" href="/"><span>∞</span> Unlimited Dailies</a>
<nav class="top">{''.join(f'<a href="{h}">{t}</a>' for h, t in NAV)}</nav>
</div></header>
<main><div class="wrap">
"""

FOOT = f"""</div></main>
<footer class="site"><div class="wrap">
<p><a href="/">Home</a><a href="/sumbreak-unlimited/">Sumbreak Unlimited</a><a href="/sumbreak-solver/">Sumbreak Solver</a><a href="/how-to-play-sumbreak/">How to Play Sumbreak</a><a href="/queens-unlimited/">Queens Unlimited</a><a href="/queens-solver/">Queens Solver</a><a href="/tango-unlimited/">Tango Unlimited</a><a href="/tango-solver/">Tango Solver</a><a href="/zip-unlimited/">Zip Unlimited</a><a href="/zip-solver/">Zip Solver</a><a href="/mini-sudoku-unlimited/">Mini Sudoku Unlimited</a><a href="/mini-sudoku-solver/">Mini Sudoku Solver</a><a href="/patches-unlimited/">Patches Unlimited</a><a href="/patches-solver/">Patches Solver</a><a href="/pips-unlimited/">Pips Unlimited</a><a href="/pips-solver/">Pips Solver</a><a href="/nerdle-unlimited/">Nerdle Unlimited</a><a href="/nerdle-solver/">Nerdle Solver</a><a href="/mathler-unlimited/">Mathler Unlimited</a><a href="/mathler-solver/">Mathler Solver</a><a href="/digits-unlimited/">Digits Unlimited</a><a href="/digits-solver/">Digits Solver</a><a href="/sumplete-unlimited/">Sumplete Unlimited</a><a href="/sumplete-solver/">Sumplete Solver</a><a href="/nonogram-unlimited/">Nonogram Unlimited</a><a href="/nonogram-solver/">Nonogram Solver</a><a href="/calcudoku-unlimited/">Calcudoku Unlimited</a><a href="/calcudoku-solver/">Calcudoku Solver</a><a href="/killer-sudoku-unlimited/">Killer Sudoku Unlimited</a><a href="/killer-sudoku-solver/">Killer Sudoku Solver</a><a href="/kakuro-unlimited/">Kakuro Unlimited</a><a href="/kakuro-solver/">Kakuro Solver</a><a href="/hashi-unlimited/">Hashi Unlimited</a><a href="/hashi-solver/">Hashi Solver</a><a href="/futoshiki-unlimited/">Futoshiki Unlimited</a><a href="/futoshiki-solver/">Futoshiki Solver</a><a href="/skyscrapers-unlimited/">Skyscrapers Unlimited</a><a href="/skyscrapers-solver/">Skyscrapers Solver</a><a href="/light-up-unlimited/">Light Up Unlimited</a><a href="/light-up-solver/">Light Up Solver</a><a href="/slitherlink-unlimited/">Slitherlink Unlimited</a><a href="/slitherlink-solver/">Slitherlink Solver</a><a href="/tents-unlimited/">Tents Unlimited</a><a href="/tents-solver/">Tents Solver</a><a href="/hitori-unlimited/">Hitori Unlimited</a><a href="/hitori-solver/">Hitori Solver</a><a href="/nurikabe-unlimited/">Nurikabe Unlimited</a><a href="/nurikabe-solver/">Nurikabe Solver</a><a href="/masyu-unlimited/">Masyu Unlimited</a><a href="/masyu-solver/">Masyu Solver</a><a href="/suguru-unlimited/">Suguru Unlimited</a><a href="/suguru-solver/">Suguru Solver</a><a href="/free-printable-puzzles/">Free Printable Puzzles</a><a href="/about/">About</a><a href="/contact/">Contact</a><a href="/privacy-policy/">Privacy</a><a href="/terms/">Terms</a></p>
<p>© {datetime.date.today().year} {SITE}. Free, unofficial practice puzzles. Not affiliated with, endorsed by or connected to LinkedIn Corporation, Microsoft, The New York Times Company or the makers of Nerdle or Mathler. "Sumbreak", "Queens", "Tango", "Zip", "Mini Sudoku", "Patches", "Pips", "Nerdle", "Mathler" and "Digits" are used only to describe puzzle styles.</p>
</div></footer>
"""

def page(path, title, desc, body, scripts="", schema=None, noindex=False):
    html = head(title, desc, path, schema, noindex) + body + FOOT + scripts + ("" if noindex else ADS) + "\n</body>\n</html>\n"
    d = os.path.join(OUT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(html)

def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def faq_html(faqs):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs) + "</div>"

ADS = """<script>
/* Monetag vignette: loaded a few seconds after the page opens so the first view is never blocked.
   Vignette ads only appear when the visitor follows a link (e.g. "Next puzzle" after a win),
   never in the middle of a game. */
(function(){var load=function(){var s=document.createElement('script');s.dataset.zone='12312406';s.src='https://n6wxm.com/vignette.min.js';s.async=true;document.body.appendChild(s);};
if(document.readyState==='complete')setTimeout(load,4000);else window.addEventListener('load',function(){setTimeout(load,4000);});})();
</script>"""

GAME = """
<div id="game" data-default="{default}">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span> · Merges <span data-moves>0</span></span></div>
  <div class="board" aria-label="Puzzle board"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">🎉 Puzzle solved!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/zip-unlimited/">Zip Unlimited</a> – one path through every square – <a href="/queens-unlimited/">Queens Unlimited</a> or <a href="/tango-unlimited/">Tango Unlimited</a>.</p>
  </div>
</div>
"""
GAME_JS = f'<script src="/assets/core.js?v={V}"></script>\n<script src="/assets/game.js?v={V}"></script>'

QGAME = """
<div id="qgame" data-default="{default}">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="qboard" aria-label="Queens puzzle board"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <label class="autox"><input type="checkbox" data-autox> Auto ✕: cross out squares a queen rules out</label>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">👑 Puzzle solved!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/zip-unlimited/">Zip Unlimited</a> – one path through every square – <a href="/tango-unlimited/">Tango Unlimited</a> or <a href="/sumbreak-unlimited/">Sumbreak Unlimited</a>.</p>
  </div>
</div>
"""
QGAME_JS = f'<script src="/assets/queens-core.js?v={V}"></script>\n<script src="/assets/queens.js?v={V}"></script>'

TGAME = """
<div id="tgame" data-default="{default}">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="tboard" aria-label="Tango puzzle board"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">☀️ Puzzle solved!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/mini-sudoku-unlimited/">Mini Sudoku Unlimited</a> – 6×6 sudoku – <a href="/zip-unlimited/">Zip Unlimited</a> or <a href="/queens-unlimited/">Queens Unlimited</a>.</p>
  </div>
</div>
"""
TGAME_JS = f'<script src="/assets/tango-core.js?v={V}"></script>\n<script src="/assets/tango.js?v={V}"></script>'

ZGAME = """
<div id="zgame" data-default="{default}">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="zboard" aria-label="Zip puzzle board"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">⚡ Puzzle solved!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/mini-sudoku-unlimited/">Mini Sudoku Unlimited</a> – 6×6 sudoku – <a href="/patches-unlimited/">Patches Unlimited</a> – fill the grid with rectangles – or <a href="/tango-unlimited/">Tango Unlimited</a>.</p>
  </div>
</div>
"""
ZGAME_JS = f'<script src="/assets/zip-core.js?v={V}"></script>\n<script src="/assets/zip.js?v={V}"></script>'

SGAME = """
<div id="sgame" data-default="{default}">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert 9×9</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="sboard" aria-label="Mini Sudoku puzzle board"></div>
  <div class="spad" aria-label="Number pad"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="notes" aria-pressed="false">✏️ Notes: off</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">🔢 Puzzle solved!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/queens-unlimited/">Queens Unlimited</a> – one queen per colour – <a href="/tango-unlimited/">Tango Unlimited</a> or <a href="/zip-unlimited/">Zip Unlimited</a>.</p>
  </div>
</div>
"""
SGAME_JS = f'<script src="/assets/sudoku-core.js?v={V}"></script>\n<script src="/assets/sudoku.js?v={V}"></script>'

PGAME = """
<div id="pgame" data-default="{default}">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="pboard" aria-label="Patches puzzle board"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">🧩 Puzzle solved!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/pips-unlimited/">Pips Unlimited</a> – the domino logic puzzle – <a href="/zip-unlimited/">Zip Unlimited</a> or <a href="/mini-sudoku-unlimited/">Mini Sudoku Unlimited</a>.</p>
  </div>
</div>
"""
PGAME_JS = f'<script src="/assets/patches-core.js?v={V}"></script>\n<script src="/assets/patches.js?v={V}"></script>'

DGAME = """
<div id="dgame" data-default="{default}">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="dboard" aria-label="Pips puzzle board"></div>
  <div class="dtray" aria-label="Domino tray"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="rotate">⟳ Turn</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">🁫 Puzzle solved!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/patches-unlimited/">Patches Unlimited</a> – fill the grid with rectangles – <a href="/mini-sudoku-unlimited/">Mini Sudoku Unlimited</a> or <a href="/zip-unlimited/">Zip Unlimited</a>.</p>
  </div>
</div>
"""
DGAME_JS = f'<script src="/assets/pips-core.js?v={V}"></script>\n<script src="/assets/pips.js?v={V}"></script>'

def game_archive(launch, path):
    """Links to every past daily board of a game (query-string replays on the same page, not separate pages)."""
    days = (datetime.date.today() - launch).days + 1
    return '<ul class="archive">' + "".join(
        f'<li><a href="{path}?daily={n}">#{n} · {(launch + datetime.timedelta(days=n - 1)).isoformat()}{" (today)" if n == days else ""}</a></li>'
        for n in range(days, 0, -1)) + '</ul>'

def build():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(os.path.dirname(OUT), "assets"), os.path.join(OUT, "assets"))
    for f in ["favicon.svg", "og.png", "_headers", "_redirects", INDEXNOW_KEY + ".txt"]:
        src = os.path.join(os.path.dirname(OUT), "static", f)
        if os.path.exists(src):
            shutil.copy(src, OUT)

    # ---------- Sumbreak Unlimited (main page) ----------
    faqs = [
        ("What is Sumbreak Unlimited?", "Sumbreak Unlimited is a free, unofficial practice version of the Sumbreak-style number puzzle. Instead of one puzzle a day, you can play as many boards as you like in Easy, Medium, Hard and Expert, plus a free daily puzzle of our own with an archive of every past daily."),
        ("Is this the official LinkedIn Sumbreak game?", "No. The official game is played on LinkedIn. This site is an independent fan-made practice tool that uses the same simple idea (merging identical neighbouring numbers) and creates its own puzzles. We are not affiliated with LinkedIn."),
        ("How do you play Sumbreak?", "Drag a number onto an identical number right next to it (up, down, left or right). The two tiles combine into their sum, and the tile you moved leaves an empty dead spot. Keep merging until only one number is left on the board."),
        ("Can I play Sumbreak puzzles online for free without LinkedIn?", "Yes. This page runs the Sumbreak game style in any web browser, on phone or computer, with no LinkedIn account, no download and no sign-up. Every board is free and unlimited, from a quick 3×3 warm-up to a 6×6 board with wildcard tiles."),
        ("Can I play Sumbreak more than once a day?", "The official game gives one puzzle per day. Here you can play unlimited puzzles: every time you press New puzzle you get a fresh, solvable board."),
        ("Is every puzzle solvable?", "Yes. Every board is built backwards from a single finished tile, so there is always at least one correct order of merges. If you get stuck, use Undo or the Hint button."),
        ("Do I need an account or download?", "No. The game runs in your browser on phone, tablet or computer. There is no sign-up, and your stats are saved only on your own device."),
        ("What is the difference between Easy, Medium, Hard and Expert?", "Easy is a 3×3 board with plain numbers. Medium is 4×4 with one wildcard tile, Hard is 5×5 with two wildcards, and Expert is a big 6×6 board with 36 tiles and two wildcards."),
        ("Is there a bigger version of Sumbreak?", "Yes. Choose Expert for the big 6×6 version: 36 tiles, two wildcards and much longer chains of merges than the usual daily board. It is the best way to practise planning several moves ahead, and the <a href=\"/sumbreak-solver/\">Sumbreak solver</a> accepts 6×6 boards too if you get stuck."),
        ("What are the ×2 and +3 tiles?", "They are wildcard tiles. A wildcard can merge with any number next to it, not just an identical one: ×2 doubles the number and +3 adds three to it. The result is a normal number that then has to find its own identical partner."),
        ("Where should I start on a Sumbreak board?", "Start with the smallest numbers, especially any that sit on an edge or in a corner. They have the fewest neighbours, so they are the first tiles to get stranded. Then check that the merge you pick drops the result next to the number it has to meet next."),
        ("Why won't two numbers merge?", "Two plain numbers merge only when they are exactly the same and share a side. A 4 next to an 8 cannot merge, and neither can two 4s that only touch at a corner. If one of the tiles is a wildcard (×2 or +N) it can merge with any number it touches, but two wildcards can never merge with each other."),
        ("Can I play past daily puzzles?", "Yes. Every daily puzzle we have published is kept in the daily archive on our home page. Pick any number to replay it; solved ones get a tick. Archive games count towards your stats, but only today's puzzle extends your streak."),
        ("Does using a hint or undo affect my streak?", "No. Hints and undo are there to help you learn, so they never reset your streak or your stats. Your best time is simply the time on the clock when you finish."),
        ("Can I play with a keyboard?", "Yes. Press Tab to move between tiles, Enter or Space to pick a tile, then Enter or Space on a neighbour to merge. On touch screens you can drag, or tap one tile and then the other."),
        ("I'm stuck – what does the Hint button do?", "Hint highlights the next merge on a correct path. If your current position can no longer be finished, it takes you back to your last good position first and then shows the next merge, so you never have to restart from scratch."),
        ("Are there games like Sumbreak?", "Yes. If you enjoy planning number moves, try <a href=\"/digits-unlimited/\">Digits Unlimited</a>, where you combine six numbers with + − × ÷ to hit a target, or <a href=\"/pips-unlimited/\">Pips Unlimited</a>, where dominoes must meet number conditions. For a pure logic grid with numbers, <a href=\"/mini-sudoku-unlimited/\">Mini Sudoku Unlimited</a> is a quick 6×6 challenge. All of them are free and unlimited here."),
    ]
    game_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Sumbreak Unlimited", "url": DOMAIN + "/sumbreak-unlimited/",
        "description": "Free unlimited Sumbreak-style number merge puzzles in the browser. Easy, Medium, Hard and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Math puzzle", "Logic puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    body = f"""
<h1>Sumbreak Unlimited – Play Free Sumbreak Puzzles With No Daily Limit</h1>
<p class="lead">Free, unlimited, no sign-up: merge identical neighbouring numbers until only one tile is left. Unlimited 3×3 to 6×6 boards with ×2 and +3 wildcard tiles, a free daily puzzle, hints and undo – no login needed.</p>
{GAME.format(default="easy")}
<div class="ad-slot"></div>

<h2>How to play Sumbreak Unlimited</h2>
<ol>
<li><strong>Find a pair.</strong> Look for two identical numbers that touch side by side or above and below each other. Diagonal tiles do not count.</li>
<li><strong>Merge them.</strong> Drag one number onto the other (or tap one, then tap the other). They combine into their sum: 4 + 4 becomes 8.</li>
<li><strong>Watch the dead spot.</strong> The tile you moved leaves an empty space behind. Empty spaces can never be filled again, so they can cut the board into pieces.</li>
<li><strong>Use wildcards wisely.</strong> Purple ×2 and +N tiles merge with <em>any</em> neighbouring number: ×2 doubles it, +3 adds three. Medium, Hard and Expert boards include them, just like the wildcard tiles in the newer official puzzles.</li>
<li><strong>Finish with one tile.</strong> The puzzle is solved when a single number remains. Every board here is guaranteed to have a solution.</li>
</ol>
<p>New to the puzzle? Read our full <a href="/how-to-play-sumbreak/">Sumbreak rules and strategy guide</a>. Stuck on today's official board? Type it into the <a href="/sumbreak-solver/">Sumbreak solver</a> to get the answer step by step.</p>

<h2>About the Sumbreak game – and the puzzles on this page</h2>
<p>Sumbreak is the number-merge daily puzzle that LinkedIn added to its games in November 2026: one board a day, where equal numbers that touch combine into their sum until a single tile remains. This page is an independent practice version of that game style. The rules are the same, but every board is made by our own generator, so you can play Sumbreak puzzles back to back instead of waiting for tomorrow. Pick the board that fits the time you have:</p>
<div class="tbl"><table>
<thead><tr><th>Level</th><th>Board</th><th>Wildcards</th><th>Best for</th></tr></thead>
<tbody>
<tr><td>Easy</td><td>3×3 (9 tiles)</td><td>none</td><td>learning the merge rule</td></tr>
<tr><td>Medium</td><td>4×4 (16 tiles)</td><td>1</td><td>a warm-up before the daily board</td></tr>
<tr><td>Hard</td><td>5×5 (25 tiles)</td><td>2</td><td>practising wildcards</td></tr>
<tr><td>Expert</td><td>6×6 (36 tiles)</td><td>2</td><td>long chains – the big version</td></tr>
<tr><td>Daily</td><td>4×4, the same board for everyone</td><td>1</td><td>one shared board a day and a streak</td></tr>
</tbody>
</table></div>
<p>The Medium board is the closest match to a typical daily board, so it is the best warm-up before you play the official puzzle.</p>

<h2>Why play unlimited Sumbreak puzzles?</h2>
<p>The daily version is over in a minute or two, and then you have to wait until midnight Pacific Time for the next one. Practising here helps you spot the patterns that matter – which small numbers to clear first, which merges leave a tile stranded, and when to merge <em>towards</em> the big numbers instead of away from them. Players who practise a few boards usually solve the daily puzzle faster and with fewer mistakes.</p>

<h2>Features</h2>
<ul>
<li><strong>Unlimited puzzles</strong> in four difficulty levels – 3×3, 4×4, 5×5 and a 6×6 Expert board – each with its own puzzle number you can share.</li>
<li><strong>Wildcard tiles</strong> (×2 and +1 to +3) on Medium, Hard and Expert, so you can practise the trickiest part of the real game.</li>
<li><strong>Daily puzzle</strong> – one shared board for everyone each day, with a streak counter and an <a href="/#archive">archive of every past daily</a> to replay.</li>
<li><strong>Hint, Undo and Restart</strong> so you can learn instead of guessing. Hint also rewinds you to your last good position when you hit a dead end.</li>
<li><strong>Timer and best times</strong> saved on your device.</li>
<li><strong>Works everywhere</strong> – drag on touch screens, click or use the keyboard on desktop.</li>
</ul>

<h2>Quick tips</h2>
<ul>
<li>Clear the <strong>smallest numbers first</strong>. A 1 or 2 that ends up alone can never be merged, because no new small numbers are ever created.</li>
<li>Count each value: an <strong>odd number of the smallest tile</strong> on the board means something has already gone wrong.</li>
<li>Before each merge, check that you are not <strong>cutting the board in two</strong> with a new dead spot.</li>
<li>Merge so the result lands <strong>next to a matching number</strong>, keeping chains going.</li>
<li>Treat a <strong>wildcard as a rescue tool</strong>: look for the one number on the board that has no possible partner (an odd one like 13, or a lonely 8 surrounded by bigger tiles) – that is usually where the wildcard belongs.</li>
<li>Remember that <strong>two wildcards never merge</strong> with each other, so don't let them end up side by side with no number around them.</li>
</ul>

<h2>Worked example: using a ×2 wildcard</h2>
<p>Imagine a corner that reads <code>4 4 / ×2 16</code>. Merging the two 4s first gives 8, but then the ×2 has to double that 8 into 16 to meet the 16 – so the order matters: merge the right-hand 4 onto the left-hand 4 so the new 8 sits directly above the wildcard, then drag that 8 onto the ×2. The 16 lands where the wildcard was – right next to the other 16 – and the last merge makes 32. If you had used the ×2 on one of the 4s first, you would be left with an 8 and a 4 that can never meet. Wildcards are powerful, but only at the right moment.</p>

<h2>Frequently asked questions</h2>
{faq_html(faqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by LinkedIn Corporation or Microsoft. All puzzles on this page are generated by our own code.</p>
"""
    page("/sumbreak-unlimited/", "Sumbreak Unlimited – Free, No Sign-Up, No Daily Limit",
         "Play Sumbreak unlimited for free – no sign-up, no daily limit. Merge numbers until one tile is left on 3×3 to 6×6 boards, with wildcards, hints and undo.",
         body, GAME_JS, [game_schema, faq_schema(faqs)])

    # ---------- Solver ----------
    sfaqs = [
        ("How do I get today's Sumbreak answer?", "Open today's puzzle on LinkedIn, choose the matching board size here, type each number into the same position (leave dead spots blank) and press Solve. You will get the full list of merges in order."),
        ("Can it find Sumbreak answers for older puzzles too?", "Yes. The solver does not look anything up – it works out the answer from the numbers you type. So it gives the answer for yesterday's board, a screenshot a friend sent you or any older puzzle just as well as for today's. If a board can be finished in more than one way, it shows one correct order of merges."),
        ("Why does the solver say there is no solution?", "Usually one number was typed in the wrong cell or a wildcard is missing. On boards without wildcards, all the numbers add up to a power of two such as 64, 128, 256 or 512 – a quick way to check your typing."),
        ("Does the solver handle the ×2 and +3 wildcard tiles?", "Yes. Type a wildcard as x2, ×2 or +3 (or use the wildcard buttons under the grid). The solver knows that a wildcard can merge with any neighbouring number and that two wildcards cannot merge with each other."),
        ("What board sizes are supported?", "Every size from 3×3 up to 6×6, including rectangular boards such as 4×5 and 5×6. Leave empty or dead spots blank."),
        ("Can I get a Sumbreak hint for today without seeing the whole answer?", "Yes. After you press Solve, only the first merge is shown. Press Show next step to reveal one more merge at a time, or Show all steps for the full answer."),
        ("Does the solver work for unlimited puzzles too?", "Yes. It works for any board that follows the merge rules: identical numbers that touch up, down, left or right combine into their sum, and wildcards change any number they touch."),
        ("Is there a Sumbreak hint that works on every board?", "Yes: count the smallest number. If there is an odd number of 1s (or of whatever the smallest tile is) and no wildcard, the board cannot be finished, so check your earlier merges. Also look for a small number that touches nothing it can merge with – that tile has to move first or it will be stranded."),
        ("When does today's Sumbreak change?", "The official LinkedIn puzzle changes at midnight Pacific Time. In winter that is 3:00 in New York, 8:00 in London and 19:00 in Sydney. The solver works for whichever board is on your screen, so you can use it for today's puzzle or one you saved earlier."),
        ("Is there only one correct Sumbreak answer?", "Often not. Many boards can be finished in more than one order, and every order that ends with a single tile is correct. On boards without wildcards the last tile is the same either way: the total of all the numbers. The solver shows one correct order; if your own moves differ but still end in one tile, you solved it too."),
        ("Is using the solver cheating?", "That is up to you. Many players only reveal the first step or two, then finish the puzzle themselves. If you want practice instead, play our unlimited boards."),
    ]
    body = f"""
<h1>Sumbreak Solver – Today's Sumbreak Answer, Step by Step</h1>
<div class="stuck"><strong>Stuck on today's Sumbreak?</strong> Type your board below and get the answer in seconds – a single hint first, or every merge in the right order. Free, wildcards included, no sign-up.</div>
<form id="solver" class="card" autocomplete="off">
  <label>Board size:
    <select name="size"><option>3x3</option><option>3x4</option><option>4x3</option><option>4x4</option><option>4x5</option><option>5x4</option><option>5x5</option><option>5x6</option><option>6x5</option><option>6x6</option></select>
  </label>
  <div class="solver-grid"></div>
  <div class="op-bar" aria-label="Insert a wildcard into the selected cell"><span style="font-size:.9rem;color:var(--muted);align-self:center">Wildcard:</span><button type="button" data-op="x2">×2</button><button type="button" data-op="x3">×3</button><button type="button" data-op="+1">+1</button><button type="button" data-op="+2">+2</button><button type="button" data-op="+3">+3</button><button type="button" data-op="">Clear cell</button></div>
  <p style="font-size:.9rem;color:var(--muted)">Type numbers, wildcards as x2 or +3, and leave empty / dead spots blank. Rows go top to bottom, columns left to right.</p>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="solver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on today's Sumbreak? Get the answer in three steps</h2>
<ol>
<li><strong>Pick the board size</strong> that matches the puzzle on your screen (most daily boards so far are 3×3).</li>
<li><strong>Copy the tiles</strong> row by row. Numbers go in as they are; wildcard tiles go in as x2 or +3 – the buttons under the grid make this quick on a phone. If you have already made some merges, just enter what is left and leave the empty squares blank.</li>
<li><strong>Press Solve</strong> and reveal one step at a time, or the whole answer at once. Each step shows a small picture of the board with the two tiles to merge highlighted.</li>
</ol>

<h2>Sumbreak hints for today's board – before you use the solver</h2>
<p>If you would rather crack today's puzzle yourself, try these checks first. They work on every board, official or unlimited:</p>
<ul>
<li><strong>Add up the board.</strong> Without wildcards the total is always a power of two – 64, 128, 256 or 512 – and that is the number your last tile will show.</li>
<li><strong>Find the loneliest small tile.</strong> A 2 whose only neighbours are bigger numbers and dead spots must be helped first: something has to become a 2 next to it, or a wildcard has to reach it.</li>
<li><strong>Count pairs.</strong> Each value needs a partner. Three 4s mean one of them must wait until another 4 is made from two 2s.</li>
<li><strong>Do not split the board.</strong> Every merge leaves a dead spot. Avoid merges that cut a group of tiles off from the rest.</li>
</ul>
<p>Still stuck? Enter the board above and press <em>Solve</em>. Only the first merge is shown, so you can take one hint and carry on by yourself.</p>

<h2>Today's Sumbreak: what to check before you type the board</h2>
<p>The official puzzle is new every day, and most "no solution" messages come from a small typing slip rather than a hard board. Before you press <em>Solve</em>, run through this quick list:</p>
<div class="tbl"><table>
<tr><th>Check</th><th>Why it matters</th></tr>
<tr><td>Board size matches your screen</td><td>A 4×4 board typed into a 3×3 grid loses a whole row and column of tiles.</td></tr>
<tr><td>Total is a power of two (no wildcards)</td><td>2, 4, 8 … 64, 128, 256, 512. Any other total means a number is missing or mistyped.</td></tr>
<tr><td>Wildcards typed as x2 or +3</td><td>A ×2 typed as 2 turns a free tile into a plain number and can make the board impossible.</td></tr>
<tr><td>Dead spots left blank</td><td>If you have already merged a few tiles, enter only what is left; the empty squares block paths exactly as in the game.</td></tr>
</table></div>
<p>If all four checks pass and the solver still finds no answer, one of the merges you already made has stranded a tile. Restart today's board in the game and enter the starting position instead.</p>

<h2>How the Sumbreak solver works</h2>
<p>The solver tries merges the same way you would, but much faster. It starts with the smallest numbers, because those are the tiles most likely to get stranded, and skips any position that cannot be finished – for example when a dead spot splits the board in two, or when an odd number of the smallest tile is left. As soon as it finds an order of merges that ends in one tile, it shows you the full path.</p>
<p>Wildcard tiles make the search harder, because a ×2 or +3 can join any number and therefore opens many more possible moves. The solver handles this by checking the numbers first: if the smallest number on the board has neither an identical partner nor a wildcard left to use, that branch is dropped straight away. It also spots tiles that can never move again – for example a 4 that is surrounded only by bigger numbers and empty squares. The search runs in the background of your browser, so the page stays responsive even on 6×6 boards.</p>
<h2>Worked example: a 3×3 board in eight merges</h2>
<p>Here is a small board we made for this page: <code>2 2 4 / 8 16 4 / 8 16 4</code>. Its numbers add up to 64, a power of two, so a full solution is possible. The solver's answer shows why order matters:</p>
<ol>
<li>Merge the two 2s in the top row into the middle square: now <code>· 4 4</code>.</li>
<li>Merge that 4 into the top-right 4, making 8 in the corner.</li>
<li>Merge the bottom-right 4 up into the 4 in the middle of the right column, making 8 there.</li>
<li>Drop the corner 8 onto that 8: the right column now holds a single 16 in its middle square.</li>
<li>Merge the two 8s in the left column, making 16 at the bottom left.</li>
<li>Merge the right-hand 16 into the centre 16, making 32 in the centre.</li>
<li>Merge the bottom-left 16 into the bottom-middle 16, making 32 below the centre.</li>
<li>Merge the centre 32 down onto it: one tile, 64. Solved.</li>
</ol>
<p>Notice that the solver starts with the smallest tiles and keeps every new number next to a partner. Merge the two 16s in the middle column first instead and the board can no longer be finished – the 32 is left without a partner it can ever reach, and the solver will tell you there is no solution. Press <em>Load example</em> above and then <em>Solve</em> to watch the same order with a picture of the board for every step.</p>
<h2>Want to get better instead?</h2>
<p>Practise with unlimited boards in <a href="/sumbreak-unlimited/">Sumbreak Unlimited</a>, or read the <a href="/how-to-play-sumbreak/">strategy guide</a> to learn the patterns the solver uses.</p>
<h2>FAQ</h2>
{faq_html(sfaqs)}
<p class="disclaimer">Unofficial tool. Not affiliated with LinkedIn. The solver runs entirely in your browser; the numbers you type are not sent anywhere.</p>
"""
    page("/sumbreak-solver/", "Today's Sumbreak Answer & Hints – Free Sumbreak Solver",
         "Stuck on today's Sumbreak? Type your board and get the solution in seconds – one hint at a time or every merge at once. Wildcards and 3×3 to 6×6 boards.",
         body, f'<script src="/assets/core.js?v={V}"></script>\n<script src="/assets/solver.js?v={V}"></script>',
         [faq_schema(sfaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Sumbreak Solver",
          "url": DOMAIN + "/sumbreak-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- How to play ----------
    hfaqs = [
        ("Can tiles merge diagonally in Sumbreak?", "No. Only tiles that share a side – up, down, left or right – can be merged."),
        ("Can you merge two different numbers?", "Not two plain numbers. A 4 can merge with a 4 to make 8, but never with a 2 or an 8. The only exception is a wildcard tile such as ×2 or +3, which can merge with any number."),
        ("What happens to the tile you drag?", "It disappears and leaves an empty dead spot. The sum appears where you dropped it."),
        ("What is the final number in Sumbreak?", "On a board without wildcards it is the total of all numbers on the starting board, which is always a power of two (for example 128 in the first puzzle). Wildcard tiles change the total, so on those boards the final number is worked out as you play."),
        ("How do wildcard tiles work in Sumbreak?", "A wildcard such as ×2 or +3 merges with any number next to it and applies its operation to that number. Two wildcards cannot merge together, and the resulting number then needs an identical neighbour as usual."),
        ("Where can I play Sumbreak?", "The official daily Sumbreak puzzle is in the Games section of LinkedIn, in the app and on the website, and you need a LinkedIn account for it. To play more Sumbreak boards without an account – easy 3×3 to 6×6 with wildcards – use Sumbreak Unlimited on this site, plus our own free daily Sumbreak-style puzzle on the home page."),
        ("When does Sumbreak reset?", "The official LinkedIn puzzle changes every day at midnight Pacific Time. Our unlimited boards never run out."),
        ("Is Sumbreak like 2048?", "Only a little. Both games add equal numbers together, but in 2048 every tile slides when you swipe and new tiles appear at random. In Sumbreak nothing slides and nothing new appears: you choose each merge yourself, every board can be solved, and the challenge is the order of moves rather than luck."),
    ]
    body = f"""
<h1>How to Play Sumbreak: Rules, Tips and Strategy</h1>
<p class="lead">Everything you need to solve Sumbreak-style merge puzzles – from the basic rules to the tricks that stop you getting stuck.</p>
<div class="stuck"><strong>Sumbreak rules in 30 seconds</strong>
<ul>
<li>Drag a tile onto a neighbour with the <strong>same number</strong> (up, down, left or right). They add together: 4 + 4 = 8.</li>
<li>The tile you dragged leaves an <strong>empty dead spot</strong>; nothing slides into it.</li>
<li><strong>Wildcards</strong> such as ×2 or +3 merge with any number and change it.</li>
<li>You win when <strong>one tile</strong> is left. Pair the smallest numbers first and never cut the board in two.</li>
</ul></div>
<p><a class="btn primary" href="/sumbreak-unlimited/" style="text-decoration:none;display:inline-block">▶ Practise now – unlimited puzzles</a></p>

<h2>What is Sumbreak?</h2>
<p>Sumbreak is a daily math-and-logic puzzle that launched on LinkedIn on 18 November 2026. You start with a grid of numbered tiles. Merging two identical neighbours adds them together, and you win when only one tile is left. It feels a little like 2048, but there is no sliding and no luck: every move is your choice, and one careless merge can leave a number with no partner.</p>

<h2>The rules</h2>
<ol>
<li>You may merge two number tiles only if they show the <strong>same number</strong> (wildcard tiles are the exception – see below).</li>
<li>The two tiles must be <strong>orthogonal neighbours</strong> – sharing a side, not just a corner.</li>
<li>Drag one tile onto the other. The target becomes the <strong>sum</strong>; the tile you dragged becomes an <strong>empty dead spot</strong>.</li>
<li>Dead spots stay empty for the rest of the puzzle. Tiles never slide or fall.</li>
<li>The puzzle is solved when exactly <strong>one tile</strong> remains.</li>
</ol>

<h2>Wildcard tiles (×2 and +3)</h2>
<p>Some puzzles include special wildcard tiles that show an operation instead of a number, such as <strong>×2</strong> or <strong>+3</strong>. They follow slightly different rules:</p>
<ul>
<li>A wildcard can merge with <strong>any number</strong> it touches – the numbers do not have to match.</li>
<li>The operation is applied to that number: ×2 turns an 8 into 16, +3 turns a 5 into 8. The new number lands on the square you dropped onto, and the wildcard is used up.</li>
<li>Two wildcards can never merge with each other.</li>
<li>After a wildcard is used, the new number follows the normal rules again and needs an identical neighbour.</li>
</ul>
<p>Because wildcards change the total, the final tile is no longer simply the sum of the board. The trick is to find the number that has no natural partner – often an odd number or a lone tile – and save the wildcard for it. You can practise wildcard boards on Medium, Hard and Expert in <a href="/sumbreak-unlimited/">Sumbreak Unlimited</a>.</p>

<h2>Strategy guide</h2>
<h3>1. Start with the smallest numbers</h3>
<p>No move ever creates a small number – merges only make bigger ones. So if a 1 or a 2 is left without a partner, the puzzle is lost. Pair up the smallest tiles early while they still have neighbours.</p>
<h3>2. Count before you merge</h3>
<p>The smallest value on the board must always appear an even number of times (unless only one tile is left). If you count three 2s and no 1s, one of those 2s can never be paired – undo and try another route.</p>
<h3>3. Don't split the board</h3>
<p>Every merge leaves a dead spot. If the dead spots form a wall that cuts the tiles into two separate groups, those groups can never join again. Before merging, ask: will the tile I'm moving away from still be connected?</p>
<h3>4. Choose which tile moves</h3>
<p>Merging A onto B is not the same as merging B onto A. The result stays where you drop it, and the empty spot appears where you started. Drop the result next to the number it needs to meet next, and move the tile that sits on the edge or in a corner.</p>
<h3>5. Work towards the big tile</h3>
<p>Large numbers (like 64 or 256) usually can't move until late in the puzzle. Build matching numbers next to them, step by step, instead of dragging small tiles far away from the big ones.</p>
<h3>6. Check the total</h3>
<p>On boards without wildcards, add up all the numbers. The final tile will be that total, and it is always a power of two. This also helps you check that you copied a board correctly into the <a href="/sumbreak-solver/">solver</a>.</p>

<h2>Worked example: which tile should move?</h2>
<p>Picture a row that reads <code>2 2 4</code>, with nothing else touching those three tiles. Both 2s can merge, but the direction decides whether you can carry on:</p>
<ul>
<li><strong>Drag the middle 2 onto the left 2:</strong> the new 4 appears on the far left and the middle square becomes a dead spot. Now the two 4s are separated by a hole and can never meet – a dead end.</li>
<li><strong>Drag the left 2 onto the middle 2:</strong> the new 4 appears in the middle, right next to the other 4. One more merge makes 8, and the row is finished.</li>
</ul>
<p>The rule of thumb: move the tile that is <em>further away</em> from the number the result needs to meet next, so the sum lands on the side that keeps the chain going.</p>

<h2>Common Sumbreak mistakes (and how to avoid them)</h2>
<ul>
<li><strong>Merging the big tiles first.</strong> A pair of 32s looks satisfying, but merging it early often leaves small tiles stranded on the other side. Big tiles can wait; small ones cannot.</li>
<li><strong>Dropping the sum in a corner.</strong> A new number in a corner has only two neighbours, so it has fewer chances to meet its partner. Drop sums towards the middle unless the partner is already in the corner.</li>
<li><strong>Using a wildcard on the first number it touches.</strong> A ×2 or +3 is your one way to fix an odd number out. Count the board first and keep the wildcard for the tile that has no natural partner.</li>
<li><strong>Not counting before the last few merges.</strong> With five or six tiles left, add them up. If the total is not what a single tile can become, look for the move that went wrong and undo back to it.</li>
</ul>

<h2>Worked example: a full board</h2>
<p>Take the board <code>1 1 64 / 4 2 32 / 4 4 16</code> (total 128). First merge the two 1s into a 2 – it now sits next to the other 2. Merge those into a 4, then pair up the 4s into 8s and 16s, building up to 32 and 64 until a single 128 remains. Try it yourself in the <a href="/sumbreak-solver/">solver</a> using <em>Load example</em>.</p>

<h2>Daily puzzle or unlimited practice?</h2>
<p>The official game gives you one board a day, and so does our own <a href="/">free daily puzzle</a>, which keeps a streak if you come back every day. If you missed a day, replay it from the <a href="/#archive">daily archive</a>. When you want to practise a specific skill – wildcards, big 6×6 boards or simply speed – switch to <a href="/sumbreak-unlimited/">Sumbreak Unlimited</a> and play as many boards as you like at the level you choose.</p>

<h2>FAQ</h2>
{faq_html(hfaqs)}
<p class="disclaimer">This guide is written by Unlimited Dailies and is not affiliated with LinkedIn. Rules are described as they appear in the public game.</p>
"""
    page("/how-to-play-sumbreak/", "How to Play Sumbreak: Rules in 30 Seconds + Tips",
         "Sumbreak rules made simple: merge equal neighbours, avoid dead spots and use ×2 / +3 wildcards wisely. Quick rules, common mistakes and worked examples.",
         body, "", [faq_schema(hfaqs), {"@context": "https://schema.org", "@type": "Article",
          "headline": "How to Play Sumbreak – Rules, Tips & Strategy Guide", "datePublished": TODAY, "dateModified": TODAY,
          "author": {"@type": "Organization", "name": SITE}, "publisher": {"@type": "Organization", "name": SITE},
          "mainEntityOfPage": DOMAIN + "/how-to-play-sumbreak/"}])

    # ---------- Queens Unlimited ----------
    qfaqs = [
        ("What is Queens Unlimited?", "Queens Unlimited is a free, unofficial practice version of the Queens-style logic puzzle. You place one queen in every row, every column and every coloured region, and no two queens may touch. Instead of one board a day, you can play as many boards as you like from 6×6 to 10×10, plus a free daily board of our own."),
        ("Is this the official LinkedIn Queens game?", "No. The official Queens game is played on LinkedIn. This site is an independent practice tool that uses the same well-known rules (a variant of the classic star battle puzzle) and creates every board with its own generator. We are not affiliated with LinkedIn."),
        ("Can I play the Queens game online without LinkedIn?", "Yes. Queens Unlimited runs in any web browser on a phone, tablet or computer, with no LinkedIn account, no app and no sign-up. Pick a board from 6×6 up to 10×10 or play our own daily board, as many times as you like."),
        ("What are the rules of Queens?", "Place exactly one queen in each row, each column and each coloured region. Queens may not touch each other – not side by side and not diagonally. The puzzle is solved when the board holds one queen per row, column and colour."),
        ("Can I play Queens more than once a day?", "Yes. The official game gives one board per day, but here every press of New puzzle creates a fresh board, so you can play unlimited Queens puzzles at any level."),
        ("Does every board have only one solution?", "Yes. Each board is checked by our solver before you see it, and it is only used if exactly one arrangement of queens works. That means you can always solve it by logic, without guessing."),
        ("What are the ✕ marks for?", "Tap a square once to mark it with ✕ when you know a queen cannot go there. Tap again to place a queen, and a third time to clear the square. You can also drag across several squares to mark them all with ✕ in one go."),
        ("What is the difference between the levels?", "Easy is a 6×6 board, Medium 7×7, Hard 9×9 and Expert a big 10×10 board. The daily puzzle is 8×8. Bigger boards have more regions and longer chains of deductions."),
        ("What does the Hint button do?", "If you have a queen or ✕ in the wrong place, Hint clears that mistake first. Otherwise it places one correct queen in the smallest unsolved region, which is usually where a human solver would look next."),
        ("What does Auto ✕ do?", "When Auto ✕ is switched on, placing a queen automatically crosses out its row, its column, its colour region and the eight squares around it. It saves taps on big boards; switch it off if you prefer to do every deduction yourself."),
        ("Do hints or undo affect my stats?", "Undo never affects anything. Hints are counted only in the result you share, so you can be honest with friends; your solved count and streak still go up."),
        ("Is there a Queens solver?", "Yes. If you are stuck on a board, open our Queens solver, colour the regions to match your puzzle and it shows the queens one at a time."),
        ("Is my progress saved if I close the page?", "Yes. Your queens, ✕ marks, hints and time on the current board are saved in this browser as you play. Open the same board again – from the same link, level or daily – and you continue where you stopped. Restart clears the saved board."),
    ]
    qgame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Queens Unlimited", "url": DOMAIN + "/queens-unlimited/",
        "description": "Free unlimited Queens-style logic puzzles in the browser: one queen per row, column and colour region. 6×6 to 10×10 boards and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Logic puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    body = f"""
<h1>Queens Unlimited – Play Free Queens Puzzles With No Daily Limit</h1>
<p class="lead">Place one queen in every row, column and colour – without any two queens touching. Unlimited 6×6 to 10×10 boards, a free daily puzzle, hints and undo. No login, no download.</p>
{QGAME.format(default="easy")}
<div class="ad-slot"></div>

<h2>How to play Queens</h2>
<ol>
<li><strong>One queen per row and column.</strong> Every horizontal row and every vertical column ends up with exactly one queen.</li>
<li><strong>One queen per colour.</strong> The board is split into coloured regions, and each region gets exactly one queen too.</li>
<li><strong>Queens never touch.</strong> No queen may sit next to another one – not beside it, above it, below it or diagonally on any of the eight surrounding squares.</li>
<li><strong>Mark what you rule out.</strong> Tap once to put ✕ on a square that cannot hold a queen, tap twice to place a queen. Drag across squares to cross out a whole row or region quickly.</li>
<li><strong>Finish the board.</strong> When every row, column and colour has its queen and nothing clashes, the puzzle is solved. Clashing queens turn red so you notice mistakes at once.</li>
</ol>
<p>Stuck on a board – maybe today's official one? Colour it into the <a href="/queens-solver/">Queens solver</a> and reveal the answer one queen at a time.</p>

<h2>Why practise with unlimited Queens puzzles?</h2>
<p>The daily Queens board on LinkedIn takes most players a minute or two, and then the wait for tomorrow begins. The fastest solvers are not quicker because they guess better – they recognise a handful of patterns instantly: a region squeezed into a single row, two regions sharing the same two columns, a square that would block a whole region. The only way to learn those patterns is to see a lot of boards. Here every board is new, every board has exactly one solution, and you can pick the size that matches what you want to train.</p>

<h2>Features</h2>
<ul>
<li><strong>Unlimited boards</strong> in four sizes – 6×6, 7×7, 9×9 and a 10×10 Expert board – each with a puzzle number you can share.</li>
<li><strong>Always one solution</strong>: every board is checked by our solver before it reaches you, so it can be solved with pure logic.</li>
<li><strong>Daily Queens puzzle</strong> – one 8×8 board for everyone each day, with a streak counter.</li>
<li><strong>✕ marks, drag-to-mark, optional Auto ✕, Undo, Restart and Hint</strong>, plus red highlighting when two queens clash.</li>
<li><strong>Timer, best times and a share button</strong> to post your result to friends or colleagues.</li>
<li><strong>Keyboard play</strong>: arrow keys to move, Q for a queen, X for a mark, Enter to cycle.</li>
</ul>

<h2>Queens daily archive</h2>
<p>Missed a day? Every daily 8×8 Queens board we have published stays playable here. Archive boards count towards your solved total and best time; only today's board extends your streak.</p>
{game_archive(datetime.date(2026, 11, 24), "/queens-unlimited/")}

<h2>Queens strategy: five techniques that solve most boards</h2>
<h3>1. Start with the smallest region</h3>
<p>A region with only two or three squares leaves very few options. If all its squares sit in one row, the queen of that row must be inside that region – so you can cross out every other square of the row.</p>
<h3>2. Regions locked into a line</h3>
<p>The same idea works for columns, and for groups: if two regions fit entirely inside the same two rows, those two rows are "used up" by them. Every other square in those two rows can be marked with ✕.</p>
<h3>3. Cross out the neighbours of every queen</h3>
<p>As soon as you place a queen, mark its row, its column, its region and all eight squares around it. Our drag-to-mark makes this fast. Many boards then fall like dominoes.</p>
<h3>4. Test a square by its consequences</h3>
<p>When a square looks possible, imagine a queen there and see what it would cover. If it would wipe out every remaining square of some other region, that square must be ✕. This "what would it block?" check is the key to Hard and Expert boards.</p>
<h3>5. Count what is left</h3>
<p>Near the end, count open rows, columns and regions. If one region has squares in only one open column, its queen is forced. Counting is also a quick way to notice a mistake before the board turns red.</p>

<h2>Worked example: a two-square region</h2>
<p>Suppose a small yellow region covers just two squares, side by side in row 3. Whichever of the two holds the queen, row 3 is now spoken for, so every other square in row 3 gets an ✕. And because the two squares are neighbours, the squares directly above and below <em>both</em> of them touch the queen either way – so those can be crossed out too. One tiny region has just removed up to a dozen squares, without placing a single queen.</p>

<h2>Frequently asked questions</h2>
{faq_html(qfaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by LinkedIn Corporation or Microsoft. "Queens" is used only to describe the puzzle style. All boards on this page are generated by our own code.</p>
"""
    page("/queens-unlimited/", "Queens Unlimited – Free Queens Puzzles, No Daily Limit",
         "Play Queens unlimited for free: one queen per row, column and colour region. 6×6 to 10×10 boards, a daily puzzle, hints and undo. No login needed.",
         body, QGAME_JS, [qgame_schema, faq_schema(qfaqs)])

    # ---------- Queens solver ----------
    qsfaqs = [
        ("How do I get the answer to today's Queens puzzle?", "Choose the board size that matches your puzzle, pick a colour and paint each region of the grid the same way it looks in the game (drag across squares to paint quickly). Press Solve and the solver reveals one queen at a time, or all of them at once."),
        ("Do my colours have to match the official colours?", "No. Only the shape of each region matters. Use any colour for any region – just make sure squares that belong to the same region get the same colour and that you use exactly as many colours as there are rows."),
        ("Why does the solver say there is no solution?", "Almost always one square was painted with the wrong colour. Compare the board row by row with your puzzle, fix the square and press Solve again."),
        ("What sizes does the Queens solver support?", "Every square board from 5×5 up to 11×11, which covers all common Queens and star battle puzzles with one queen per row."),
        ("Can I get a hint instead of the full answer?", "Yes. After you press Solve, only one queen is shown – the one in the smallest region, where you would usually start. Press Show next queen to reveal more, one at a time."),
        ("Does this Queens solver work for the LinkedIn Queens puzzle?", "Yes. It works for any Queens board that follows the usual rules – one queen in every row, column and colour region, and no two queens touching – including the daily LinkedIn puzzle. Copy the region shapes from your screen; you do not need a LinkedIn account. It is an independent tool and is not connected to LinkedIn."),
        ("Is my board sent anywhere?", "No. The solver runs completely in your browser. Nothing you paint is uploaded or saved on our servers."),
    ]
    body = f"""
<h1>Queens Solver – Today's Queens Answer, One Queen at a Time</h1>
<p class="lead">Stuck on a Queens puzzle, like the daily one on LinkedIn? This free Queens solver works for any board: paint the colour regions below, press Solve, and reveal the queens one by one – or all at once.</p>
<form id="qsolver" class="card" autocomplete="off">
  <label>Board size:
    <select name="size"><option value="5">5×5</option><option value="6">6×6</option><option value="7">7×7</option><option value="8" selected>8×8</option><option value="9">9×9</option><option value="10">10×10</option><option value="11">11×11</option></select>
  </label>
  <div class="qpalette" aria-label="Choose a colour to paint with"></div>
  <div class="qboard" aria-label="Paint the regions of your puzzle"></div>
  <p style="font-size:.9rem;color:var(--muted)">Pick a colour, then tap or drag over the squares of one region. Repeat for every region. Colours do not have to match the game – only the shapes matter.</p>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="qsolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on today's Queens? Get the answer in three steps</h2>
<ol>
<li><strong>Pick the size.</strong> Count the rows of your puzzle – daily boards are usually between 7×7 and 10×10 – and choose that size.</li>
<li><strong>Paint the regions.</strong> Choose colour 1 and paint every square of one region, then colour 2 for the next region, and so on. Dragging your finger or mouse paints many squares at once; the eraser fixes slips.</li>
<li><strong>Press Solve.</strong> The first queen appears on the board. Use <em>Show next queen</em> if you only want a nudge, or <em>Show all queens</em> for the full answer.</li>
</ol>

<h2>How the Queens solver works</h2>
<p>The solver places queens row by row. In each row it only tries columns that are still free, in regions that do not have a queen yet, and never next to the queen in the row above. After every placement it checks that each region without a queen still has at least one usable square further down the board; if one does not, that whole branch is dropped immediately. This pruning means even an 11×11 board is solved in a fraction of a second on a phone.</p>
<p>The solver also keeps looking for a second solution. Real Queens puzzles have exactly one answer, so if your board has more than one, the solver tells you – a strong sign that a square was painted with the wrong colour.</p>
<p>When it shows the answer, it starts with the queen in the smallest region. That is the same place a good human solver looks first, so revealing a single queen is often enough to get you going again.</p>

<h2>Solve it yourself next time</h2>
<p>Three habits solve most boards without help: start with the smallest region, cross out the row and column of any region that sits completely in one line, and after every queen mark all eight squares around it. Practise them on fresh boards in <a href="/queens-unlimited/">Queens Unlimited</a> – every board there is checked to have exactly one solution. Stuck on a sun-and-moon grid instead? The <a href="/tango-solver/">Tango solver</a> explains every square it fills, and the <a href="/patches-solver/">Patches solver</a> reveals a rectangle-splitting board one patch at a time.</p>

<h2>FAQ</h2>
{faq_html(qsfaqs)}
<p class="disclaimer">Unofficial tool. Not affiliated with LinkedIn. The solver runs entirely in your browser; your board is not sent anywhere.</p>
"""
    page("/queens-solver/", "Queens Solver – Today's Queens Answer, Step by Step",
         "Free Queens solver: paint your board's colour regions and reveal the answer one queen at a time. Works for 5×5 to 11×11 Queens and star battle boards.",
         body, f'<script src="/assets/queens-core.js?v={V}"></script>\n<script src="/assets/queens-solver.js?v={V}"></script>',
         [faq_schema(qsfaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Queens Solver",
          "url": DOMAIN + "/queens-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Tango Unlimited ----------
    SUN = '<span class="sym-sun" aria-label="sun"></span>'
    MOON = '<span class="sym-moon" aria-label="moon"></span>'
    tfaqs = [
        ("What is Tango Unlimited?", "Tango Unlimited is a free, unofficial practice version of the Tango-style sun and moon logic puzzle. You fill a grid so every row and column has the same number of suns and moons, never three of a kind in a row, and every = or × sign between two squares is respected. Instead of one board a day you can play as many as you like, plus a free daily board of our own."),
        ("Is this the official LinkedIn Tango game?", "No. The official Tango game is played on LinkedIn. This site is an independent practice tool that uses the same well-known binary-grid rules (also known as Takuzu or binary puzzles) and creates every board with its own generator. We are not affiliated with LinkedIn."),
        ("Can I play Tango online without a LinkedIn account?", "Yes. Tango Unlimited works in your browser without logging in to anything. Choose Easy, Medium, Hard or the 8×8 Expert grid, or play our free daily board – your stats stay on your own device."),
        ("What are the rules of Tango?", "Fill every square with a sun or a moon. Each row and each column must contain the same number of suns and moons (three of each on a 6×6 board). No more than two identical symbols may be next to each other in a row or column. Two squares joined by = must be the same, and two squares joined by × must be opposite."),
        ("What does the × sign mean in Tango?", "× means the two squares it sits between must hold different symbols: one sun and one moon. It does not tell you which one goes where – you find that out from the rest of the row or column."),
        ("Is there a daily Tango puzzle here?", "Yes. Press Daily for our own 6×6 Tango of the day – the same board for everyone, new at midnight UTC. Solving it on the day extends your streak, and every earlier daily stays playable in the archive on this page. It is not the LinkedIn daily board, which we never copy."),
        ("Can I play Tango more than once a day?", "Yes. The official game gives one board per day, but here every press of New puzzle creates a fresh board, so you can play unlimited Tango puzzles at four difficulty levels."),
        ("Does every board have exactly one solution?", "Yes. Every board is checked by our logic solver before you see it. It is only used if it can be completed square by square without guessing, which also proves that the answer is unique."),
        ("What is the difference between the levels?", "Easy, Medium and Hard are 6×6 boards like the daily puzzle on LinkedIn: Easy starts with many symbols filled in, Medium with fewer, and Hard with only the minimum needed. Expert is a bigger 8×8 board with four suns and four moons per line."),
        ("What does the Hint button do?", "If a symbol you placed is wrong, Hint removes it first. Otherwise it fills one square that can be worked out right now and tells you which row or column proves it, so you learn the reasoning instead of just copying an answer."),
        ("Do hints or undo affect my stats?", "Undo never affects anything. Hints are shown in the result you share, but your solved count, best times and daily streak still go up."),
        ("Can I play with a keyboard?", "Yes. Use the arrow keys to move, press S or 1 for a sun, M or 2 for a moon, and Backspace to clear a square. Tapping or clicking cycles sun → moon → empty."),
        ("How is Tango different from Queens and Sumbreak?", "Tango is about balance: two symbols, equal counts per line and = / × signs between squares. <a href=\"/queens-unlimited/\">Queens</a> is about placement: one queen per row, column and colour region, with no two queens touching. <a href=\"/sumbreak-unlimited/\">Sumbreak</a> is a number puzzle where you merge equal neighbours until one tile is left. All three are logic puzzles you can play free and unlimited here."),
        ("Is there a Tango solver?", "Yes. If you are stuck, open our Tango solver, enter the suns, moons and signs from your board and it fills the grid one square at a time, explaining which row or column forces each step."),
    ]
    tgame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Tango Unlimited", "url": DOMAIN + "/tango-unlimited/",
        "description": "Free unlimited Tango-style sun and moon logic puzzles in the browser: balance every row and column, never three in a row, follow the = and × signs. 6×6 and 8×8 boards and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Logic puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    body = f"""
<h1>Tango Unlimited – Play Free Tango Puzzles With No Daily Limit</h1>
<p class="lead">Fill the grid with suns and moons: the same number of each in every row and column, never three in a row, and every = and × sign respected. Unlimited boards, a free daily puzzle, hints that explain themselves – no login.</p>
{TGAME.format(default="easy")}
<div class="ad-slot"></div>

<h2>How to play Tango</h2>
<ol>
<li><strong>Fill every square.</strong> Tap a square once for a sun {SUN}, twice for a moon {MOON}, and a third time to clear it. Squares with a grey background are given and cannot be changed.</li>
<li><strong>Balance each line.</strong> Every row and every column needs exactly as many suns as moons – three of each on a 6×6 board, four of each on the 8×8 Expert board.</li>
<li><strong>Never three in a row.</strong> Two identical symbols may sit side by side, but a third one next to them, horizontally or vertically, breaks the rule.</li>
<li><strong>Follow the signs.</strong> An <strong>=</strong> between two squares means they hold the same symbol; a <strong>×</strong> means they hold opposite symbols.</li>
<li><strong>Finish the grid.</strong> Anything that breaks a rule is striped in red at once, and the puzzle is solved the moment the last square is filled correctly.</li>
</ol>
<p>Stuck on a board – maybe today's official one? Enter it into the <a href="/tango-solver/">Tango solver</a> and reveal the answer one square at a time, with the reason for each step.</p>

<h2>Why practise with unlimited Tango puzzles?</h2>
<p>The daily Tango board takes most people a minute or two, and fast players finish in well under thirty seconds. They are not guessing faster – they spot a few patterns instantly: a pair that must be closed off on both ends, a gap between two equal symbols, a line that already has its three suns. Seeing those patterns takes repetition, and one board a day is not much of it. Here every board is fresh, every board has exactly one answer that can be found without guessing, and you can choose how much help the board gives you at the start.</p>

<h2>Features</h2>
<ul>
<li><strong>Unlimited boards</strong> at four levels – Easy, Medium and Hard 6×6 plus an 8×8 Expert grid – each with a puzzle number you can share.</li>
<li><strong>No guessing needed</strong>: every board is checked by our logic solver, so the answer is unique and reachable step by step.</li>
<li><strong>Daily Tango puzzle</strong> – one 6×6 board for everyone each day, with a streak counter.</li>
<li><strong>Instant rule check</strong>: three-in-a-row, overfull lines and broken signs are highlighted the moment they happen.</li>
<li><strong>Hint that teaches</strong>: it fixes a mistake if you have one, otherwise it fills one forced square and names the row or column that proves it.</li>
<li><strong>Undo, Restart, timer, best times and a Share button</strong> to post your time to friends or colleagues.</li>
<li><strong>Keyboard play</strong>: arrows to move, S or 1 for a sun, M or 2 for a moon, Backspace to clear.</li>
</ul>

<h2>Tango daily archive</h2>
<p>Every daily Tango board we have published stays here, so you can catch up on days you missed. Archive boards count towards your stats; only today's board extends your streak.</p>
{game_archive(datetime.date(2026, 11, 25), "/tango-unlimited/")}

<h2>Tango strategy: six patterns that solve most boards</h2>
<h3>1. Close off every pair</h3>
<p>Whenever two identical symbols sit side by side, the squares at both ends of the pair must be the opposite symbol. Two suns together? Put a moon on each side. This is the single most common move in the game.</p>
<h3>2. Fill the gap</h3>
<p>If two identical symbols have exactly one empty square between them – sun, gap, sun – the gap must be the opposite symbol, otherwise you would get three suns in a row.</p>
<h3>3. Complete a full half</h3>
<p>On a 6×6 board, once a row has three suns, every remaining square in that row is a moon (and the other way round). Count after every move: this rule often finishes a line in one go.</p>
<h3>4. Chain the signs</h3>
<p>Signs pass information along. If A = B and B × C, then A and C are opposite. A run of signs across a row can fix three or four squares as soon as one of them is known.</p>
<h3>5. Two moons left, three gaps</h3>
<p>Near the end of a line, look at which arrangements are still possible. If a row needs two more moons and one sun in three empty squares, and the sun cannot go in the middle without creating a triple, the options shrink fast. Checking the few possible arrangements of one line is exactly how our hint finds its next square.</p>
<h3>6. Switch between rows and columns</h3>
<p>Every square belongs to one row and one column. When a row stops giving you anything, look at the column of the square you just filled – each new symbol is a new clue in the other direction.</p>

<h2>Common Tango mistakes (and how to avoid them)</h2>
<ul>
<li><strong>Reading × as "empty".</strong> The × sign never means "leave blank" – every square gets a symbol. It only says the two squares differ.</li>
<li><strong>Checking only rows.</strong> A row can look perfect while its columns already hold four suns. After each symbol, glance down its column as well as across its row.</li>
<li><strong>Forgetting the gap rule.</strong> Most players spot pairs at once but miss sun–gap–sun. Scan for one-square gaps between equal symbols on every pass.</li>
<li><strong>Guessing on Hard boards.</strong> Every board here can be solved without guessing. If you feel stuck, look for the line with the fewest empty squares and list its possible arrangements – usually only one or two remain.</li>
<li><strong>Racing the clock too early.</strong> Speed comes from recognising patterns, not from tapping faster. Solve Easy and Medium boards cleanly first, then chase times on the daily.</li>
</ul>

<h2>Worked example: one row, one sign</h2>
<p>Imagine a 6×6 row where the first two squares already hold suns, the sixth square holds a moon, and there is an <strong>=</strong> sign between the third and fourth squares. Because of the pair, square 3 must be a moon. The = sign then makes square 4 a moon too. The row now has two suns and three moons, so the last empty square, square 5, must be the third sun – giving sun, sun, moon, moon, sun, moon, with no triple anywhere. A sun, a pair and one sign filled three squares without any guessing – and each of them now gives you a new clue in its column.</p>

<h2>Frequently asked questions</h2>
{faq_html(tfaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by LinkedIn Corporation or Microsoft. "Tango" is used only to describe the puzzle style. All boards on this page are generated by our own code, and the sun and moon symbols are our own drawings.</p>
"""
    page("/tango-unlimited/", "Tango Unlimited – Free Tango Puzzles, No Daily Limit",
         "Play Tango unlimited for free: fill the grid with suns and moons, balance every line and follow the = and × signs. 4 levels, a daily puzzle, smart hints.",
         body, TGAME_JS, [tgame_schema, faq_schema(tfaqs)])

    # ---------- Tango solver ----------
    tsfaqs = [
        ("How do I get the answer to today's Tango puzzle?", "Choose the board size (the daily LinkedIn board is 6×6), tap each square that already shows a sun or moon until it matches, and tap the small circles between squares to add the = and × signs. Press Solve: the solver fills one square at a time and tells you which row or column forces it, or shows the full answer at once."),
        ("How do I enter the = and × signs?", "Between every two neighbouring squares there is a small circle. Tap it once for =, twice for ×, and a third time to remove the sign again."),
        ("Why does the solver say there is no solution?", "One of the symbols or signs was entered differently from your puzzle. Compare row by row – a single wrong sign is enough to make the board impossible."),
        ("Why does it say there is more than one answer?", "Real Tango boards have exactly one solution. If the solver finds two, part of the puzzle is missing – usually a sign or a starting symbol that was not entered."),
        ("Can I just get a hint instead of the whole answer?", "Yes. After Solve, only the first square is shown, together with the reason. Press Show next square for more, one at a time."),
        ("What sizes does the Tango solver support?", "4×4, 6×6, 8×8 and 10×10 boards – every even size used by Tango, Takuzu and binary puzzles with balanced rows and columns."),
        ("Is my board sent anywhere?", "No. The solver runs completely in your browser. Nothing you enter is uploaded or stored on our servers."),
        ("Can you show today's Tango answer?", "We do not copy or publish the official daily board. Instead, enter today's board yourself – it takes about a minute on a 6×6 grid – and the solver shows the answer square by square, so you can stop as soon as you have the hint you need."),
        ("Is Tango the same as Takuzu or a binary puzzle?", "Almost. All three need equal numbers of each symbol in every row and column and never three alike in a line. Classic Takuzu also forbids two identical rows or columns, while Tango drops that rule and adds = and × signs between squares. This solver follows the Tango rules, so it also handles Takuzu boards that have no duplicate rows."),
    ]
    body = f"""
<h1>Tango Solver – Today's Tango Answer, Square by Square</h1>
<p class="lead">Stuck on a Tango puzzle? Enter the suns, moons and = / × signs from your board, press Solve, and reveal the answer one square at a time – each with the reason it is forced.</p>
<form id="tsolver" class="card" autocomplete="off">
  <label>Board size:
    <select name="size"><option value="4">4×4</option><option value="6" selected>6×6</option><option value="8">8×8</option><option value="10">10×10</option></select>
  </label>
  <div class="tboard" aria-label="Enter your Tango board"></div>
  <p style="font-size:.9rem;color:var(--muted)">Tap a square for a sun, again for a moon, again to clear. Tap the small circles between squares: once for =, twice for ×.</p>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="tsolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on today's Tango? Get the answer in three steps</h2>
<ol>
<li><strong>Pick the size.</strong> The daily Tango board on LinkedIn is 6×6, which is selected already. Use 8×8 or 10×10 for bigger binary puzzles.</li>
<li><strong>Copy the board.</strong> Tap each pre-filled square until it shows the same symbol as your puzzle ({SUN} or {MOON}). Then tap the circle between two squares to add an = or a × sign wherever your puzzle has one.</li>
<li><strong>Press Solve.</strong> The first forced square turns green on the board with a short explanation. Press <em>Show next square</em> for another nudge, or <em>Show full answer</em> to see everything.</li>
</ol>

<h2>How the Tango solver works</h2>
<p>The solver thinks in whole lines, the way experienced players do. For every row and column it lists all the arrangements that are still allowed: the right number of suns and moons, never three in a row, matching every symbol already on the board and every sign inside that line. If one square has the same symbol in all of those arrangements, that symbol is forced – the solver writes it in and remembers which line proved it.</p>
<p>Every new symbol also narrows the crossing column or row, so the solver keeps going round the board until nothing changes. Proper Tango puzzles are finished this way without a single guess. If a board cannot be completed by logic alone, the solver switches to a careful search, and it tells you if it finds no answer or more than one – the most common sign that something was entered wrongly.</p>
<p>Because each step names its row or column, the list of steps doubles as a lesson: look at the line it mentions and try to see why the square is forced before you reveal the next one.</p>

<h2>Stuck? Check for these forced moves in order</h2>
<p>When you are stuck, a fixed checklist is faster than staring at the board. Go through these five checks, in this order, for every row and column:</p>
<ol>
<li><strong>Signs next to a filled square.</strong> An = beside a sun is a sun; a × beside a moon is a sun. These are free moves and are easy to miss.</li>
<li><strong>Pairs.</strong> Two equal symbols side by side must have the opposite symbol on both ends.</li>
<li><strong>Gaps.</strong> One empty square between two equal symbols must be the opposite symbol.</li>
<li><strong>Full counts.</strong> On a 6×6 board, a line that already has three suns gets moons in every empty square.</li>
<li><strong>Two left, one way.</strong> If a line has two empty squares and one of each symbol still to place, try both orders – one of them usually creates three in a row or breaks a sign.</li>
</ol>
<p>Here is check 5 on a row of our own: sun, sun, moon, empty, moon, empty. The row still needs one sun and one moon. Putting the moon in square 4 would make three moons in a row (squares 3–5), so square 4 is a sun and square 6 is a moon. That single idea finishes many boards that look stuck. The solver uses the same line reasoning, so when it reveals a square, look at the line it names and you will usually find one of these five patterns.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to fill a 6×6 board from our own generator, then <em>Solve</em>. Here is the order in which a careful player can find the patches:</p>
<ol>
<li><strong>The 1 in the top-left corner</strong> is a patch of one square – nothing to decide.</li>
<li><strong>The 5 in row 1, column 4</strong> has only one rectangle that holds no other clue and stays on the board: the strip across row 1 from column 2 to column 6.</li>
<li><strong>The wide 2 in row 2, column 6</strong> must be row 2, columns 5–6, and <strong>the tall 8 in row 4, column 6</strong> must be the 2-wide, 4-tall block in columns 5–6, rows 3–6.</li>
<li><strong>The tall 8 in row 5, column 2</strong> becomes columns 1–2, rows 2–5, and the 1 in row 6, column 4 is a single square.</li>
<li><strong>The square 4 in row 3, column 4</strong> had two possible outlines at the start; now only rows 2–3, columns 3–4 is left. The 2 in row 4, column 4 then runs down to row 5, the tall 3 in row 5, column 3 fills column 3 from row 4 to row 6, and the 2 in row 6, column 2 takes the last two squares in the bottom-left corner.</li>
</ol>
<p>Notice the pattern: six of the ten clues had only one possible rectangle from the start. On most boards, finding those first does half the work.</p>

<h2>Solve it yourself next time</h2>
<p>Most boards fall to three habits: put the opposite symbol at both ends of every pair, fill the gap between two equal symbols, and finish any line that already has its full share of one symbol. Practise them on fresh boards in <a href="/tango-unlimited/">Tango Unlimited</a> – every board there is checked to have exactly one solution that can be reached without guessing.</p>

<h2>FAQ</h2>
{faq_html(tsfaqs)}
<p class="disclaimer">Unofficial tool. Not affiliated with LinkedIn. The solver runs entirely in your browser; your board is not sent anywhere.</p>
"""
    page("/tango-solver/", "Tango Solver – Free, Enter Your Board, Step by Step",
         "Free Tango solver: enter your board's suns, moons and = / × signs and get today's answer square by square, with the reason for each step. No sign-up.",
         body, f'<script src="/assets/tango-core.js?v={V}"></script>\n<script src="/assets/tango-solver.js?v={V}"></script>',
         [faq_schema(tsfaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Tango Solver",
          "url": DOMAIN + "/tango-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Zip unlimited ----------
    zfaqs = [
        ("What is Zip Unlimited?", "Zip Unlimited is a free practice version of the Zip path puzzle. Draw one line that starts on 1, passes every numbered square in order and fills the whole grid. Every board is made by our own generator, so you can play as many as you like instead of waiting for tomorrow's puzzle."),
        ("Is this the official LinkedIn Zip game?", "No. Unlimited Dailies is an independent site and is not connected to LinkedIn. We only use the general rules of the puzzle style; every board here is generated by our own code and looks different from the official game."),
        ("Can I play Zip online without LinkedIn?", "Yes. Zip Unlimited needs no LinkedIn account and no download – draw your path with a finger, mouse or keyboard on boards from 5×5 to 8×8, with walls on the harder levels, as often as you want."),
        ("Does every Zip board have exactly one answer?", "Yes. Before a board is shown, our solver searches for a second path. If one exists, the generator adds a number or a wall and checks again, so every board has exactly one solution."),
        ("Do I have to fill every square?", "Yes. The path must cover every square of the grid exactly once and finish on the highest number. Reaching the last number early is not allowed, which is why the game stops you if you try."),
        ("What are the thick lines between some squares?", "They are walls. Your path cannot cross a wall, so treat it like the edge of the board. Walls appear on Hard, Expert and Daily boards and often force the path into a single direction."),
        ("How do I go back if I took a wrong turn?", "Drag back over your own line to erase it square by square, tap any square of your path to continue from there, or press Undo to remove your last stroke. Restart clears the board."),
        ("What does the Hint button do?", "If your path has gone the wrong way, Hint cuts it back to the last correct square. If everything is right so far, it draws the next few squares of the answer, up to the next number, and highlights where it stopped."),
        ("Can I play Zip with a keyboard?", "Yes. Click the board and press any arrow key to start on 1, then use the arrow keys to extend the path. Moving back onto the previous square erases it, and Backspace removes the last square."),
        ("When does the daily Zip change?", "The daily board changes at midnight UTC and is the same for everyone that day. Solving it on the day adds to your streak, and older dailies stay playable in the archive below."),
        ("Can I play the LinkedIn Zip game unlimited times?", "The official Zip game gives you one board a day. Zip Unlimited uses the same style of rules – one path, numbers in order, every square filled – but our own generator makes a new board whenever you press New, so you can play as many as you like, free and without an account."),
        ("Which Zip level should I start with?", "Start on Easy 5×5, which has no walls, until you solve it in under a minute. Then move to Medium 6×6, the same size as the daily, and to Hard and Expert once walls no longer slow you down."),
        ("Is there a Zip solver?", "Yes. If you are stuck on any Zip board, open our Zip solver, tap in the numbers and walls from your board and reveal the path five squares at a time, or all at once."),
    ]
    zgame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Zip Unlimited", "url": DOMAIN + "/zip-unlimited/",
        "description": "Free unlimited Zip-style path puzzles in the browser: draw one line from 1 through every numbered square in order that fills the whole grid. 5×5 to 8×8 boards, walls, hints and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Logic puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    body = f"""
<h1>Zip Unlimited – Play Free Zip Path Puzzles With No Daily Limit</h1>
<p class="lead">Free, unlimited, no sign-up. Draw one line from 1 to the last number, passing every number in order and filling every square of the grid. Boards from 5×5 to 8×8, walls, a free daily puzzle and hints – no login, no download.</p>
{ZGAME.format(default="easy")}
<div class="ad-slot"></div>

<h2>How to play Zip</h2>
<ol>
<li><strong>Start on 1.</strong> Press the square with the number 1 and drag your finger or mouse to draw the path. You can also tap neighbouring squares one at a time.</li>
<li><strong>Visit the numbers in order.</strong> Your line must reach 2 before 3, 3 before 4 and so on. The game will not let you enter a number out of turn.</li>
<li><strong>Fill every square.</strong> The path has to pass through every square on the board exactly once. It moves only up, down, left or right – never diagonally – and it can never cross itself.</li>
<li><strong>Respect the walls.</strong> A thick bar between two squares is a wall; your path must go around it.</li>
<li><strong>Finish on the highest number.</strong> When the line covers the whole grid and ends on the last number, the puzzle is solved.</li>
</ol>
<p>Made a wrong turn? Drag back along your line to erase it, or tap any square of the path to continue from there. Stuck on a board from somewhere else – perhaps today's official one? Enter it into the <a href="/zip-solver/">Zip solver</a> and reveal the path a few squares at a time.</p>

<h2>Why practise with unlimited Zip puzzles?</h2>
<p>A daily Zip board is over in a minute, and the fastest players finish in a few seconds. What separates them from everyone else is not quick fingers but a handful of patterns they see instantly: corners that can only be entered one way, narrow corridors that must be walked straight through, and walls that split the board into rooms. Those patterns only become automatic with practice. Here you get a fresh board every time, four sizes to grow into, and a hint that shows you where your path went wrong instead of just finishing the puzzle for you.</p>

<h2>Features</h2>
<ul>
<li><strong>Unlimited boards</strong> at four levels: Easy 5×5, Medium 6×6, Hard 7×7 with walls and Expert 8×8 with walls. Every board has a number you can share or replay.</li>
<li><strong>Exactly one answer</strong>: each board is checked by our solver before you see it.</li>
<li><strong>Daily Zip puzzle</strong> – one 6×6 board for everyone each day, with a streak counter and an archive of earlier dailies.</li>
<li><strong>Smooth drawing</strong> on phones and desktops: drag to draw, drag back to erase, tap any square of your line to continue from it.</li>
<li><strong>Helpful hints</strong> that cut a wrong path back to the last correct square or draw the next stretch up to the next number.</li>
<li><strong>Undo, Restart, timer, best times and a Share button</strong> to compare results with friends or colleagues.</li>
<li><strong>Keyboard play</strong> with the arrow keys and Backspace.</li>
</ul>

<h2>Zip levels at a glance</h2>
<p>Every level follows the same rules; the board grows and walls appear as you move up. Every board has exactly one answer.</p>
<table>
<thead><tr><th>Level</th><th>Board</th><th>Squares to fill</th><th>Walls</th></tr></thead>
<tbody>
<tr><td>Easy</td><td>5×5</td><td>25</td><td>No</td></tr>
<tr><td>Medium</td><td>6×6</td><td>36</td><td>No</td></tr>
<tr><td>Daily</td><td>6×6</td><td>36</td><td>Yes</td></tr>
<tr><td>Hard</td><td>7×7</td><td>49</td><td>Yes</td></tr>
<tr><td>Expert</td><td>8×8</td><td>64</td><td>Yes</td></tr>
</tbody>
</table>
<p>Walls look like they make a board harder, but they also take away exits, so the squares beside them are often forced – see strategy tip 2 below. If you enjoy one-line puzzles, <a href="/masyu-unlimited/">Masyu Unlimited</a> asks for a closed loop instead of a path.</p>

<h2>Zip daily archive</h2>
<p>Every daily Zip board we have published stays here, so you can catch up on days you missed. Archive boards count towards your stats; only today's board extends your streak.</p>
{game_archive(datetime.date(2026, 11, 26), "/zip-unlimited/")}

<h2>Zip strategy: patterns that solve most boards</h2>
<h3>1. Corners have only two doors</h3>
<p>A corner square touches just two neighbours. Unless the corner holds 1 or the final number, the path must come in through one of them and leave through the other – so both of those links are fixed before you draw anything. Mark the corners first and the edges of the board often fall into place.</p>
<h3>2. Squares with two exits are fixed</h3>
<p>The same idea works anywhere: if a square has only two open neighbours left – because of walls, the edge of the board or your own line – the path must use both. Walls create these squares all the time, which is why boards with walls are often easier to read than they look.</p>
<h3>3. Never leave a dead end behind</h3>
<p>Before each move, check the squares next to your line. If one of them now has only a single open neighbour, the path can enter it but never leave, so it must be the very last square. If it is not the final number, you have taken a wrong turn – back up straight away.</p>
<h3>4. Do not cut the board in two</h3>
<p>If your line separates a group of empty squares from the rest of the board, you can never come back to finish them. Sweeping along the edge, or filling one region completely before leaving it, keeps every empty square reachable.</p>
<h3>5. Count the distance to the next number</h3>
<p>The squares between two numbers must be filled before you reach the second one. If 4 and 5 are right next to each other but a whole corner of the board is still empty, that corner has to be visited later – on the way from 5 to 6 or further on.</p>
<h3>6. Think in chessboard colours</h3>
<p>Colour the grid like a chessboard. Every step changes colour, so on a board with an odd number of squares the path must start and end on the more common colour. This quick check tells you which of two routes can possibly be right without drawing either of them.</p>

<h2>Common Zip mistakes</h2>
<ul>
<li><strong>Racing to the next number.</strong> The shortest way from 3 to 4 is rarely the right one; the empty squares around it still need to be filled later.</li>
<li><strong>Ignoring walls.</strong> A wall is not just an obstacle – it reduces the exits of the squares beside it, and those squares are often forced.</li>
<li><strong>Leaving single gaps.</strong> One empty square trapped between your line and the edge is almost always a dead end.</li>
<li><strong>Starting over too quickly.</strong> Drag back to the point where things went wrong instead of restarting; most of your path is usually right.</li>
</ul>

<h2>Worked example: a corner that solves itself</h2>
<p>Picture the top-left corner of a board where 1 sits two squares to the right of the corner and no number is in the corner itself. The corner square can only be reached from the square below it or the square to its right, so the path must use both links: below-corner → corner → right-of-corner. That right-hand neighbour sits directly next to 1. Unless the path is to end in this corner, the line from 1 has to start by turning left into it, run through the corner and continue straight down the left edge. Three squares are fixed before you draw a single line – and the next corner usually works the same way.</p>

<h2>Frequently asked questions</h2>
{faq_html(zfaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by LinkedIn Corporation or Microsoft. "Zip" is used only to describe the puzzle style. All boards on this page are generated by our own code.</p>
"""
    page("/zip-unlimited/", "Zip Unlimited – Free Zip Path Puzzles, No Daily Limit",
         "Play Zip unlimited free: draw one path from 1 through every number in order and fill the whole grid. 5×5 to 8×8 boards, walls, hints and a daily puzzle.",
         body, ZGAME_JS, [zgame_schema, faq_schema(zfaqs)])

    # ---------- Zip solver ----------
    zsfaqs = [
        ("How do I get the answer to today's Zip puzzle?", "Pick the board size, tap the squares in the order of their numbers (the first tap places 1, the next 2 and so on), switch to Walls and tap between squares to add any walls, then press Solve. The path appears five squares at a time, or all at once if you choose."),
        ("I placed a number in the wrong square. How do I fix it?", "Tap the number again to remove it. The next tap on an empty square places the lowest missing number, so you can put it back in the right place."),
        ("How do I add walls?", "Press the Walls button. Small dots appear between the squares; tap a dot to add a wall there and tap it again to remove it. Press Numbers to go back to placing numbers."),
        ("Why does the solver say there is no path?", "A number is in the wrong square, a number is missing, or a wall was added where the puzzle has none. Compare your board with the original square by square."),
        ("Why does it say there is more than one answer?", "Proper Zip boards have exactly one path. If the solver finds two, something from the puzzle – usually a wall or a number – has not been entered yet. It still shows one valid path."),
        ("What sizes does the Zip solver support?", "Any square board from 4×4 to 9×9. Most daily Zip boards are 6×6, 7×7 or 8×8."),
        ("Is my board sent anywhere?", "No. The solver runs entirely in your browser, in the background so the page never freezes. Nothing you enter is uploaded or stored."),
    ]
    body = f"""
<h1>Zip Solver – Today's Zip Answer, a Few Squares at a Time</h1>
<p class="lead">Stuck on a Zip puzzle? Tap in the numbers and walls from your board, press Solve and reveal the path five squares at a time – or the whole answer at once.</p>
<form id="zsolver" class="card" autocomplete="off">
  <label>Board size:
    <select name="size"><option value="4">4×4</option><option value="5">5×5</option><option value="6" selected>6×6</option><option value="7">7×7</option><option value="8">8×8</option><option value="9">9×9</option></select>
  </label>
  <div class="modebar" role="group" aria-label="What to enter"><button type="button" data-mode="num" aria-pressed="true">Numbers</button><button type="button" data-mode="wall" aria-pressed="false">Walls</button></div>
  <div class="zboard" aria-label="Enter your Zip board"></div>
  <p style="font-size:.9rem;color:var(--muted)">Numbers: tap squares in order – 1, then 2, then 3… Tap a number again to remove it. Walls: tap the dot between two squares.</p>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="zsolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on today's Zip? Get the answer in three steps</h2>
<ol>
<li><strong>Pick the size.</strong> Count the squares in one row of your puzzle and choose the matching size – 6×6 is selected already.</li>
<li><strong>Copy the board.</strong> Tap the square with 1, then the square with 2, and so on until every number is in place. If your board has walls, press <em>Walls</em> and tap the dot between the two squares each wall separates.</li>
<li><strong>Press Solve.</strong> The first five squares of the path are drawn on your board. Press <em>Show next 5 squares</em> for another nudge, or <em>Show full answer</em> to see the complete path.</li>
</ol>

<h2>How the Zip solver works</h2>
<p>The solver walks the path forward from 1, one square at a time, and tries each possible direction. After every step it checks three things that let it throw away hopeless routes early. First, every empty square still needs two open neighbours – one to come in and one to leave – except the final square, which needs only one. Second, the empty squares must all still be connected to the head of the path; if a group gets cut off, the route is abandoned. Third, it uses the chessboard rule: each step changes colour, so the number of empty light and dark squares has to match what the remaining path can cover.</p>
<p>With those checks, a typical 6×6 to 8×8 board is solved in a fraction of a second. The solver then keeps searching for a second answer. If it finds one, it tells you, because a real Zip board has exactly one path and a second answer means part of the board is missing.</p>

<h2>Solve it yourself next time</h2>
<p>Three habits crack most Zip boards: fix the corners first, because a corner square can only be entered and left one way; never leave an empty square with just one open neighbour; and never cut a group of empty squares off from the rest of the board. Practise them on fresh boards in <a href="/zip-unlimited/">Zip Unlimited</a> – every board there has exactly one solution, and the hint shows you exactly where a path went wrong. For another LinkedIn-style grid with step-by-step reasons, try the <a href="/tango-solver/">Tango solver</a> or the <a href="/patches-solver/">Patches solver</a>, which shows the answer one rectangle at a time.</p>

<h2>FAQ</h2>
{faq_html(zsfaqs)}
<p class="disclaimer">Unofficial tool. Not affiliated with LinkedIn. The solver runs entirely in your browser; your board is not sent anywhere.</p>
"""
    page("/zip-solver/", "Zip Solver – Today's Zip Answer, Step by Step",
         "Free Zip solver: tap in the numbers and walls from your board and reveal the path five squares at a time or all at once. Works for any 4×4 to 9×9 board.",
         body, f'<script src="/assets/zip-core.js?v={V}"></script>\n<script src="/assets/zip-solver.js?v={V}"></script>',
         [faq_schema(zsfaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Zip Solver",
          "url": DOMAIN + "/zip-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Mini Sudoku unlimited ----------
    sfaqs = [
        ("What is Mini Sudoku Unlimited?", "Mini Sudoku Unlimited is a free practice version of the 6×6 mini sudoku puzzle. Fill the grid so every row, every column and every 2×3 box contains the numbers 1 to 6 exactly once. Every board is made by our own generator, so you can play as many as you like instead of waiting for tomorrow's puzzle."),
        ("Is this the official LinkedIn Mini Sudoku?", "No. Unlimited Dailies is an independent website and is not connected to LinkedIn. Sudoku rules are a classic, public puzzle format; every board on this page is created by our own code and none is copied from LinkedIn or any other publisher."),
        ("Can I play Mini Sudoku online without LinkedIn?", "Yes. Mini Sudoku Unlimited runs in any browser with no account: play 6×6 boards at three levels, a classic 9×9 Expert board or our daily puzzle, with notes and hints, for free."),
        ("What are the rules of mini sudoku?", "The board is 6 squares wide and 6 tall, split into six boxes of 2 rows × 3 columns. Place the numbers 1 to 6 so that no number repeats in any row, any column or any box. Some numbers are given at the start and cannot be changed."),
        ("Does every board have exactly one answer?", "Yes. Before a board is shown, our solver fills it using only logical steps – no guessing. If it cannot finish, the board is thrown away. A board that can be completed step by step this way can only have one solution."),
        ("What is the difference between the levels?", "Easy, Medium and Hard are 6×6 boards. Easy starts with 18 numbers, Medium with 13, and Hard with as few as our generator can leave while keeping one logical answer – usually 9 to 11. Expert is a classic 9×9 sudoku with 3×3 boxes."),
        ("How do notes (pencil marks) work?", "Press Notes to switch note mode on. Now a number you tap is written small in the corner of the square instead of being placed. Tap it again to remove it. When you place a real number, the same note is cleared from its row, column and box automatically."),
        ("What does the Hint button do?", "If a number you placed is wrong, Hint removes it and tells you which square it was. Otherwise it fills one square that can be worked out right now and explains why – for example that a 4 can only go in one square of a row, or that a square has only one number left."),
        ("Can I play more than one mini sudoku a day?", "Yes. The official game gives one puzzle per day. Here every press of New puzzle creates a fresh board at the level you choose, and there is also a free daily board of our own with an archive of past days."),
        ("Does the daily Mini Sudoku get harder during the week?", "Yes. Our daily board follows a weekly ramp: Monday starts with 18 given numbers, and each day gives fewer, down to Saturday's 11 and a Sunday board with only the minimum our generator can leave. Every day still has exactly one answer that can be found without guessing."),
        ("Is my progress saved if I close the page?", "Yes. The board you are working on, your notes, hints and the clock are saved in your own browser after every move. Open the same puzzle again and you continue where you stopped. Nothing is sent to our servers."),
        ("Can I play with a keyboard?", "Yes. Click a square, then use the arrow keys to move, type 1–6 (or 1–9 on Expert) to place a number, Backspace to clear it and N to switch notes on or off."),
        ("Do hints or undo affect my stats?", "Undo never affects anything. Hints are shown in the result you share, but your solved count, best times and daily streak still go up."),
        ("Is there a mini sudoku solver?", "Yes. If you are stuck on a board from anywhere – a newspaper, an app or the daily puzzle – open our Mini Sudoku solver, type in the starting numbers and reveal the answer one square at a time, each with the reason."),
        ("How is Mini Sudoku different from Queens, Tango and Zip?", "Mini Sudoku is about numbers: each 1 to 6 once per row, column and box. <a href=\"/queens-unlimited/\">Queens</a> is about placing one queen per row, column and colour region, <a href=\"/tango-unlimited/\">Tango</a> balances suns and moons, and <a href=\"/zip-unlimited/\">Zip</a> draws one path through every square. All of them are free and unlimited here."),
    ]
    sgame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Mini Sudoku Unlimited", "url": DOMAIN + "/mini-sudoku-unlimited/",
        "description": "Free unlimited 6×6 mini sudoku puzzles in the browser: fill every row, column and 2×3 box with 1–6. Easy, Medium and Hard 6×6, an Expert 9×9 level, notes, explained hints and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Logic puzzle", "Sudoku"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    body = f"""
<h1>Mini Sudoku Unlimited – Play Free 6×6 Sudoku With No Daily Limit</h1>
<p class="lead">Fill the 6×6 grid so every row, column and 2×3 box holds the numbers 1 to 6 once. Unlimited boards, a free daily puzzle, notes and hints that explain themselves – no login.</p>
{SGAME.format(default="easy")}
<div class="ad-slot"></div>

<h2>How to play Mini Sudoku</h2>
<ol>
<li><strong>Pick a square.</strong> Tap any empty square – its row, column and box light up so you can see what it is up against. Grey squares with dark numbers are given and cannot be changed.</li>
<li><strong>Place a number.</strong> Tap a number on the pad below the board (or type it). Each row, each column and each of the six 2×3 boxes must end up with 1, 2, 3, 4, 5 and 6 exactly once.</li>
<li><strong>Use notes when unsure.</strong> Switch on Notes to write small candidates in a square. They are cleared automatically when the number is placed elsewhere in the same row, column or box.</li>
<li><strong>Watch for red.</strong> A number that repeats in a row, column or box turns red at once, so you never get far down a wrong path without noticing.</li>
<li><strong>Finish the grid.</strong> The puzzle is solved the moment the last square is filled correctly. Share your time, or go straight to the next board.</li>
</ol>
<p>Stuck on a board from somewhere else – maybe today's official one? Type it into the <a href="/mini-sudoku-solver/">Mini Sudoku solver</a> and reveal the answer one square at a time, with the reason for each step.</p>
<p class="more-games"><strong>Prefer sudoku on paper?</strong> Try our <a href="/free-printable-puzzles/">free printable large print puzzles</a>, or our book <a href="https://www.amazon.com/dp/B0HW1Z4273" rel="nofollow noopener" target="_blank">Large Print Sudoku for Seniors</a> has 100 easy to medium 9×9 puzzles, one big puzzle per page, with full solutions – a nice gift for parents and grandparents.</p>

<h2>Why practise with unlimited mini sudoku?</h2>
<p>A 6×6 sudoku looks small, but it uses exactly the same thinking as the full 9×9 puzzle: scanning a box for the one place a number fits, and spotting a square whose row and column already rule out every number but one. Because the board is small, you can do a full puzzle in a minute or two – perfect for a coffee break – and you get many more repetitions of those two skills than with a big sudoku. One puzzle a day is a nice habit; a dozen in a row is how you actually get fast. When 6×6 starts to feel easy, the Expert level gives you a classic 9×9 board with the same tools.</p>

<h2>Features</h2>
<ul>
<li><strong>Unlimited boards</strong> at four levels – Easy, Medium and Hard 6×6 plus a classic 9×9 Expert – each with a puzzle number you can share or replay.</li>
<li><strong>No guessing needed</strong>: every board is solved by our logic solver before you see it, so it has one answer that can be found step by step.</li>
<li><strong>Daily Mini Sudoku</strong> – one 6×6 board for everyone each day that gets harder through the week (gentle on Monday, toughest on Sunday), with a streak counter and an archive of past days.</li>
<li><strong>Progress saved automatically</strong>: close the tab halfway through and the board, your notes and the clock are waiting when you come back.</li>
<li><strong>Notes (pencil marks)</strong> with automatic clean-up, plus highlighting of the row, column, box and matching numbers of the selected square.</li>
<li><strong>Hint that teaches</strong>: it removes a wrong number if you have one, otherwise it places one square and tells you exactly why it is forced.</li>
<li><strong>Undo, Restart, timer, best times and a Share button</strong> to post your time to friends or colleagues.</li>
<li><strong>Keyboard play</strong>: arrows to move, number keys to fill, Backspace to clear, N for notes.</li>
</ul>

<h2>Mini Sudoku daily archive</h2>
<p>Every daily mini sudoku we have published stays here, so you can catch up on days you missed. Archive boards count towards your stats; only today's board extends your streak.</p>
{game_archive(datetime.date(2026, 11, 27), "/mini-sudoku-unlimited/")}

<h2>Mini sudoku strategy: five techniques that solve every board here</h2>
<h3>1. Scan one number across the boxes</h3>
<p>Pick a number – say 3 – and look at every box that does not have it yet. Each 3 already on the board blocks its whole row and column. Often only one square in a box is left unblocked, and that is where the 3 goes. Sweep the numbers 1 to 6 one after another; this alone solves most Easy boards.</p>
<h3>2. Look for the last number in a line</h3>
<p>A row, column or box with five numbers filled is a free square: the missing number is the only one left. On a 6×6 board this happens far more often than on a 9×9 board, so check for it after every move.</p>
<h3>3. Count what a square can see</h3>
<p>For a single empty square, list the numbers already in its row, its column and its box. If five different numbers appear, the sixth is the answer. This "only candidate" step is what our hint calls "its row, column and box already hold every other number".</p>
<h3>4. Use the box pairs</h3>
<p>The six boxes sit in three bands of two. If a number appears in one box of a band, it is ruled out of that row in the neighbouring box. On a 6×6 board each box only has two rows, so knowing one row is ruled out often pins the number to the other row straight away.</p>
<h3>5. Write notes only where it pays</h3>
<p>On Hard boards, pencil in the two or three candidates of the most crowded squares rather than every square. As soon as one of them is filled, the notes in the same row, column and box are cleaned up for you and a new single usually appears.</p>

<h2>Common mini sudoku mistakes</h2>
<ul>
<li><strong>Forgetting the box.</strong> A number can be fine in its row and column and still clash inside its 2×3 box. Remember the boxes are wide (three columns) and short (two rows).</li>
<li><strong>Guessing on Hard.</strong> No board here needs a guess. If you are stuck, go back to scanning each number across the boxes – there is always one forced square somewhere.</li>
<li><strong>Filling notes everywhere.</strong> Pencil marks on every square slow you down on a small board. Use them on the two or three squares that matter.</li>
<li><strong>Racing too early.</strong> Speed comes from spotting the two techniques above at a glance. Solve Easy and Medium cleanly first, then chase times on the daily.</li>
</ul>

<h2>Worked example: one box, one number</h2>
<p>Imagine the top-left box (rows 1–2, columns 1–3) still needs a 5. Row 1 already has a 5 further to the right, so neither square of row 1 in this box can take it. That leaves row 2 – but column 1 also has a 5 lower down the board, and column 2 is already filled. Only row 2, column 3 is left, so the 5 goes there. Two given numbers outside the box were enough to place a number inside it, without any guessing – and that new 5 now blocks row 2 and column 3 for the rest of the board.</p>

<h2>Frequently asked questions</h2>
{faq_html(sfaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by LinkedIn Corporation, Microsoft or any puzzle publisher. "Mini Sudoku" is used only to describe the puzzle style. All boards on this page are generated by our own code.</p>
"""
    page("/mini-sudoku-unlimited/", "Mini Sudoku Unlimited – Free 6×6 Sudoku, No Limit",
         "Play Mini Sudoku unlimited for free: 6×6 boards with 1–6 in every row, column and box. Easy to Hard plus 9×9 Expert, notes, smart hints and a daily puzzle.",
         body, SGAME_JS, [sgame_schema, faq_schema(sfaqs)])

    # ---------- Mini Sudoku solver ----------
    ssfaqs = [
        ("How do I get the answer to today's Mini Sudoku?", "Keep 6×6 selected, tap the first square that has a number in your puzzle and type it (or use the number pad). The cursor moves on automatically. When every starting number is in, press Solve: the solver shows one square at a time with the reason, or the full answer at once."),
        ("Why does the solver say there is no solution?", "One of the numbers was entered in the wrong square, or a number is missing. Compare the board row by row with your puzzle – a single misplaced number is enough to make it impossible."),
        ("Why does it say there is more than one answer?", "A proper sudoku has exactly one solution. If the solver finds two, a starting number was left out. Add the missing number and solve again."),
        ("Can I just get a hint instead of the whole answer?", "Yes. After Solve, only the first square is filled, together with the reason it is forced. Press Show next square for one more at a time."),
        ("Does it solve normal 9×9 sudoku too?", "Yes. Choose 9×9 in the size box. The solver uses the same logical steps first and switches to a fast search if a very hard 9×9 puzzle needs more advanced techniques."),
        ("Is my board sent anywhere?", "No. The solver runs completely in your browser. Nothing you type is uploaded or stored on our servers."),
    ]
    body = f"""
<h1>Mini Sudoku Solver – Today's 6×6 Sudoku Answer, Step by Step</h1>
<p class="lead">Stuck on a mini sudoku? Type in the starting numbers, press Solve and reveal the answer one square at a time – each with the reason it is forced. Works for 6×6 and classic 9×9 boards.</p>
<form id="ssolver" class="card" autocomplete="off">
  <label>Board size:
    <select name="size"><option value="6" selected>6×6 (2×3 boxes)</option><option value="9">9×9 (3×3 boxes)</option></select>
  </label>
  <div class="sboard" aria-label="Enter your sudoku board"></div>
  <div class="spad" aria-label="Number pad"></div>
  <p style="font-size:.9rem;color:var(--muted)">Tap a square, then a number (or type it). The cursor moves to the next square after each number; ⌫ clears a square.</p>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="ssolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on today's Mini Sudoku? Get the answer in three steps</h2>
<ol>
<li><strong>Keep 6×6 selected.</strong> The daily Mini Sudoku on LinkedIn is a 6×6 board with six 2×3 boxes. Switch to 9×9 for a classic sudoku from a newspaper or app.</li>
<li><strong>Copy the starting numbers.</strong> Tap a square and type its number. Empty squares stay empty – just tap past them. A number entered twice in a row, column or box is shown in red straight away.</li>
<li><strong>Press Solve.</strong> The first forced square turns green with a short explanation. Press <em>Show next square</em> for another nudge, or <em>Show full answer</em> to see everything.</li>
</ol>

<h2>How the Mini Sudoku solver works</h2>
<p>The solver uses the same two moves a person uses, in the same order. First it looks for <strong>hidden singles</strong>: inside one row, column or box, a number that fits in only one empty square. Then it looks for <strong>naked singles</strong>: a square whose row, column and box already contain every number except one. Each time it places a number, it remembers which move proved it, and it repeats until the board is full.</p>
<p>Almost every 6×6 puzzle is finished this way. For a hard 9×9 board that needs more advanced logic, the solver switches to a fast search that tries the square with the fewest candidates first. Either way, it also checks for a second solution and tells you if there is one – the usual sign that a starting number was missed.</p>
<p>Because each step names its row, column or box, the list of steps doubles as a lesson: look at the place it mentions and try to see why the number is forced before revealing the next one.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to put one of our own Hard 6×6 boards on the solver – it starts with only nine numbers – then press Solve. The first step reads "Row 1, column 4: 2 – the only square in row 1 where 2 fits". Look along row 1: every other empty square in it already sees a 2, either in its own column or inside its 2×3 box, so the 2 has nowhere else to go. The next three steps all happen in row 5 in the same way, and each new number opens up the column and box around it. Scanning one number along one row, column or box is enough to finish this whole board. On other boards you will also meet steps that say "its row, column and box already hold every other number": count the numbers around that square and only one is missing.</p>

<h2>Solve it yourself next time</h2>
<p>Two habits crack most mini sudokus: sweep each number from 1 to 6 across the six boxes, and check any row, column or box that has only one or two empty squares left. Practise them on fresh boards in <a href="/mini-sudoku-unlimited/">Mini Sudoku Unlimited</a> – every board there has exactly one answer, and the hint explains each move. If you like line-by-line logic, the <a href="/tango-solver/">Tango solver</a> works the same way with suns and moons.</p>

<h2>FAQ</h2>
{faq_html(ssfaqs)}
<p class="disclaimer">Unofficial tool. Not affiliated with LinkedIn or any puzzle publisher. The solver runs entirely in your browser; your board is not sent anywhere.</p>
"""
    page("/mini-sudoku-solver/", "Mini Sudoku Solver – Today's Answer, Step by Step",
         "Free Mini Sudoku solver: type the numbers from your 6×6 or 9×9 board and reveal the answer one square at a time, with the reason for each step.",
         body, f'<script src="/assets/sudoku-core.js?v={V}"></script>\n<script src="/assets/sudoku-solver.js?v={V}"></script>',
         [faq_schema(ssfaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Mini Sudoku Solver",
          "url": DOMAIN + "/mini-sudoku-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Patches unlimited ----------
    pfaqs = [
        ("What is Patches Unlimited?", "Patches Unlimited is a free practice version of the Patches rectangle puzzle. Split the whole grid into rectangles so that every rectangle holds exactly one clue and matches that clue's number and shape. Every board is made by our own generator, so you can play as many as you like instead of waiting for tomorrow's puzzle."),
        ("Is this the official LinkedIn Patches game?", "No. Unlimited Dailies is an independent site and is not connected to LinkedIn. We only use the general rules of this rectangle-splitting puzzle style, which is related to the classic Shikaku puzzle; every board, colour and icon here is our own."),
        ("Can I play Patches online without LinkedIn?", "Yes. Patches Unlimited works in your browser on phone or computer without a LinkedIn account or app. Draw rectangles on boards from 5×5 to 8×8 or play the free daily board, with no limit on how many you solve."),
        ("What do the number and the little shape on a clue mean?", "The number is the area of the patch – how many squares it covers. The shape tells you its outline: a solid square means width and height are equal, a wide box means wider than tall, a tall box means taller than wide, and a dotted oval means any rectangle is allowed."),
        ("What is a numberless patch (a clue with a question mark)?", "A numberless patch is a clue that shows only a shape and a question mark instead of a number. You meet them on Hard, Expert and some Daily boards. The patch must still contain that clue and have that shape, but you work out its size from the clues around it."),
        ("Does every Patches board have exactly one answer?", "Yes. Before a board is shown, our solver searches for every way to split it. If it finds more than one, the generator makes a clue stricter and checks again, so every board has exactly one solution that you can reach by logic."),
        ("How do I draw and remove a patch?", "Press on a square and drag to the opposite corner, then let go. A new patch replaces any patch it overlaps. Tap a patch once to remove it, or use Undo. Tapping an empty square creates a one-square patch."),
        ("What does the Hint button do?", "If one of your patches is not part of the answer, Hint removes it. Otherwise it places the patch for the clue with the fewest possible positions left and tells you how many options that clue had."),
        ("Can I play with a keyboard?", "Yes. Move with the arrow keys, press Enter or Space to start a patch, stretch it with the arrows and press Enter again to place it. Escape cancels and Delete removes the patch under the cursor."),
        ("Do hints or undo affect my stats?", "Undo never affects anything. Hints are mentioned in the result you share, but your solved count, best times and daily streak still go up."),
        ("Is there a Patches solver?", "Yes. If you are stuck on any board, open our Patches solver, enter each clue with its number and shape, and reveal the answer one patch at a time."),
        ("Is my progress saved if I close the page?", "Yes. The patches you have drawn, your hints and your time are saved in this browser as you play, so you can come back to the same board later and carry on. Restart clears the saved board."),
        ("Can I play LinkedIn-style Patches unlimited times?", "Yes. The game on LinkedIn gives one board a day; here you can press New puzzle as often as you like, on four levels, with no account. The rules are the same, but every board is our own, so it is practice rather than a copy of the official puzzle."),
        ("Which Patches level should I start with?", "Start on Easy: 5×5 boards where every clue shows its number and a fixed shape. Move to Medium when you solve Easy in under a minute – the 6×6 boards add dotted any-shape clues. Hard and Expert bring 7×7 and 8×8 grids and clues without a number."),
    ]
    pgame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Patches Unlimited", "url": DOMAIN + "/patches-unlimited/",
        "description": "Free unlimited Patches-style rectangle puzzles in the browser: split the grid into patches that each hold one clue and match its area and shape. 5×5 to 8×8 boards and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Logic puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    ICO = lambda s: f'<span class="pico {s}" style="display:inline-block;vertical-align:middle;margin:0 2px"></span>'
    body = f"""
<h1>Patches Unlimited – Play Free Patches Puzzles With No Daily Limit</h1>
<p class="lead">Free, unlimited, no sign-up. Cover the whole grid with rectangles: each patch holds exactly one clue, its area matches the number and its outline matches the shape. Endless boards, a free daily puzzle and hints that explain themselves.</p>
{PGAME.format(default="easy")}
<div class="ad-slot"></div>

<h2>How to play Patches</h2>
<ol>
<li><strong>Draw a patch.</strong> Press on a square and drag to the opposite corner of the rectangle you want, then let go. The dashed preview shows its size while you drag.</li>
<li><strong>One clue per patch.</strong> Every patch must contain exactly one clue – never zero, never two.</li>
<li><strong>Match the number.</strong> The number on a clue is the patch's area. A 6 can be 1×6, 2×3, 3×2 or 6×1 – as long as it fits the shape.</li>
<li><strong>Match the shape.</strong> {ICO("square")} square: equal width and height. {ICO("wide")} wide: wider than it is tall. {ICO("tall")} tall: taller than it is wide. {ICO("any")} dotted oval: any rectangle, squares included.</li>
<li><strong>Cover everything.</strong> The puzzle is solved when every square belongs to exactly one correct patch. Patches that break a rule are striped in red at once.</li>
</ol>
<p>Stuck on a board – maybe today's official one? Enter it into the <a href="/patches-solver/">Patches solver</a> and reveal the answer one patch at a time.</p>

<h2>Why practise with unlimited Patches puzzles?</h2>
<p>The daily Patches board is over in a minute or two, and that is the problem: one board a day is not enough to learn how the shapes and numbers work together. Strong players do not test rectangles at random – they see at a glance that a corner clue can only grow one way, that a big number has nowhere to go but the open middle, or that two neighbouring clues are fighting over the same strip. That kind of vision comes from repetition. Here every board is fresh, every board has exactly one answer, and you can move from a gentle 5×5 to an 8×8 grid with numberless clues whenever you are ready.</p>

<h2>Features</h2>
<ul>
<li><strong>Unlimited boards</strong> at four levels – Easy 5×5, Medium 6×6, Hard 7×7 and Expert 8×8 – each with a puzzle number you can share.</li>
<li><strong>One answer, always</strong>: every board is checked by our solver before you see it.</li>
<li><strong>Daily Patches puzzle</strong> – one 6×6 board for everyone each day, with a streak counter and an archive of past days.</li>
<li><strong>Instant rule check</strong>: a patch with no clue, two clues, the wrong area or the wrong shape is striped straight away.</li>
<li><strong>Hint that teaches</strong>: it removes a wrong patch if you have one, otherwise it places the most constrained clue and tells you how many options it had.</li>
<li><strong>Undo, Restart, timer, best times and a Share button</strong> to post your time without spoiling the board.</li>
<li><strong>Touch, mouse and keyboard</strong> play.</li>
</ul>

<h2>Patches levels at a glance</h2>
<p>Every level uses the same rules. As the board grows, more clues allow any shape and, from Hard on, some clues hide their number. Figures are averages from our generator.</p>
<table>
<thead><tr><th>Level</th><th>Board</th><th>Largest patch</th><th>Clues per board</th><th>Any-shape clues</th><th>Clues without a number</th></tr></thead>
<tbody>
<tr><td>Easy</td><td>5×5</td><td>6 squares</td><td>about 7</td><td>none</td><td>none</td></tr>
<tr><td>Medium</td><td>6×6</td><td>8 squares</td><td>about 10</td><td>about 5</td><td>none</td></tr>
<tr><td>Daily</td><td>6×6</td><td>8 squares</td><td>about 10</td><td>about 3</td><td>sometimes 1</td></tr>
<tr><td>Hard</td><td>7×7</td><td>10 squares</td><td>about 12</td><td>about 7</td><td>often 1</td></tr>
<tr><td>Expert</td><td>8×8</td><td>12 squares</td><td>about 14</td><td>about 9</td><td>1–2</td></tr>
</tbody>
</table>
<p>A clue without a number is the hardest kind: you find its size by counting the squares no other clue can reach (strategy tip 4 below). If you like splitting a grid into regions, <a href="/suguru-unlimited/">Suguru Unlimited</a> and <a href="/nurikabe-unlimited/">Nurikabe Unlimited</a> use the same kind of thinking.</p>

<h2>Patches daily archive</h2>
<p>Every daily board we have published stays here, so you can catch up on days you missed. Archive boards count towards your stats; only today's board extends your streak.</p>
{game_archive(datetime.date(2026, 11, 28), "/patches-unlimited/")}

<h2>Patches strategy: six habits that solve most boards</h2>
<h3>1. Start with the clue that has the fewest options</h3>
<p>Before drawing anything, look for a clue that can only be placed one way. A square clue with the number 4 has just one outline, 2×2, and next to a wall or in a corner it often has only one position. A 1 is always a single square. Place these first; every placed patch removes options from its neighbours.</p>
<h3>2. Use the edges and corners</h3>
<p>A clue in a corner can only grow away from the corner. A tall clue on the top edge can only extend downwards. Edges cut the number of possible rectangles roughly in half, which is why experienced players work from the outside in.</p>
<h3>3. Look for squares no one else can reach</h3>
<p>Every square must belong to some patch. If an empty square can be reached by only one clue – because every other clue is too small, too far away or the wrong shape – that clue's patch must include it. This single idea solves most of the harder boards.</p>
<h3>4. Count what is left</h3>
<p>When a region of the board is fenced off by finished patches, the numbers inside it must add up to its size. If a region of nine squares holds a 4 and a clue without a number, the numberless patch must be exactly 5 squares.</p>
<h3>5. Let wide and tall clues guide you</h3>
<p>A wide clue with the number 6 can only be 1×6 or 2×3, and a tall 6 only 6×1 or 3×2. On a 6×6 board a wide 6 is very often a full row. Shape icons are as much information as numbers – read both.</p>
<h3>6. Leave the "any shape" clues for later</h3>
<p>The dotted "any shape" clue allows every rectangle, including a square. It is the least informative clue, so leave it until its neighbours are placed and the space around it has shrunk.</p>

<h2>Common Patches mistakes</h2>
<ul>
<li><strong>Swallowing a second clue.</strong> A rectangle that looks perfect but touches another clue is never correct. Check the edges of every patch you draw.</li>
<li><strong>Mixing up wide and tall.</strong> Wide means the patch is longer from left to right; tall means it is longer from top to bottom. A square is neither.</li>
<li><strong>Leaving orphan squares.</strong> After each patch, glance at the empty squares next to it. If one of them can no longer be reached by any clue, the patch you just drew is wrong.</li>
<li><strong>Guessing on big numbers.</strong> Large numbers have many possible outlines. Place the small, fixed clues around them first and the big patch usually has only one shape left.</li>
</ul>

<h2>Worked example: a corner and a strip</h2>
<p>Picture the top row of a 5×5 board. In the top-left corner there is a clue showing 2 with the wide shape, and two squares to its right, in the third column, a clue showing 3 with the wide shape. The 2 can only be 1×2, and from the corner it can only grow to the right – so it covers columns 1 and 2. The 3 is wide too, so it is 1×3; it cannot reach left any more, so it covers columns 3, 4 and 5. Two clues, two forced patches, and the whole top row is finished without trying a single alternative. The second row now starts with a clean edge above it, which usually makes the next clue just as easy.</p>

<h2>Frequently asked questions</h2>
{faq_html(pfaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by LinkedIn Corporation or Microsoft. "Patches" is used only to describe the puzzle style. All boards on this page are generated by our own code, and the colours and clue icons are our own design.</p>
"""
    page("/patches-unlimited/", "Patches Unlimited – Free Patches Puzzles, No Daily Limit",
         "Play Patches unlimited for free: split the grid into rectangles that match each clue's number and shape. 4 levels, a daily puzzle, archive and smart hints.",
         body, PGAME_JS, [pgame_schema, faq_schema(pfaqs)])

    # ---------- Patches solver ----------
    psfaqs = [
        ("How do I get the answer to today's Patches puzzle?", "Choose the board size, tap each square that holds a clue in your puzzle, type its number (leave it empty if the clue has no number) and pick its shape. Press Solve: the answer appears one patch at a time, starting with the clue that has the fewest options, or all at once with Show full answer."),
        ("Which shape should I pick for a clue?", "Square for a clue whose patch has equal sides, Wide for wider than tall, Tall for taller than wide, and Any when the clue allows every rectangle. If you are unsure, Any always works – the solver just has more to check."),
        ("Why does the solver say there is no solution?", "A clue was probably entered with the wrong number or shape, or a clue is missing. If all clues have numbers, they must add up to the number of squares on the board – the solver checks that first."),
        ("Why does it say there is more than one answer?", "Real Patches boards have exactly one solution. If the solver finds two, part of the puzzle is missing – usually a shape entered as Any that is really wide, tall or square."),
        ("What sizes does the Patches solver support?", "Boards from 4×4 to 10×10, with any mix of numbered and numberless clues."),
        ("Does it work for the LinkedIn Patches game?", "Yes. The solver uses the same general rules as the Patches puzzle on LinkedIn – split the board into rectangles, one clue in each, matching its number and shape – so you can type in the board you are stuck on and reveal as much or as little of the answer as you want. No LinkedIn puzzle is stored or copied on this site."),
        ("Can I see just one patch as a hint?", "Yes. After Solve, only the first patch is shown – the one with the fewest possible outlines. Press Show next patch for one more, or stop and finish the board yourself."),
        ("Is my board sent anywhere?", "No. The solver runs completely in your browser, in a background thread so the page stays responsive. Nothing you enter is uploaded or stored."),
    ]
    body = f"""
<h1>Patches Solver – Today's Patches Answer, Patch by Patch</h1>
<p class="lead">Stuck on a Patches puzzle? Tap in each clue with its number and shape, press Solve, and reveal the answer one rectangle at a time – starting with the patch that is easiest to find.</p>
<form id="psolver" class="card" autocomplete="off">
  <label>Board size:
    <select name="size"><option value="4">4×4</option><option value="5">5×5</option><option value="6" selected>6×6</option><option value="7">7×7</option><option value="8">8×8</option><option value="9">9×9</option><option value="10">10×10</option></select>
  </label>
  <div class="pboard" aria-label="Enter your Patches board"></div>
  <div class="pedit" hidden>
    <strong data-where></strong>
    <label>Number: <input name="area" type="number" min="1" max="100" inputmode="numeric" placeholder="none"></label>
    <button type="button" class="btn" data-shape="any">Any</button>
    <button type="button" class="btn" data-shape="square">Square</button>
    <button type="button" class="btn" data-shape="wide">Wide</button>
    <button type="button" class="btn" data-shape="tall">Tall</button>
    <button type="button" class="btn" data-remove>Remove clue</button>
    <button type="button" class="btn" data-done>Done</button>
  </div>
  <p style="font-size:.9rem;color:var(--muted)">Tap a square that holds a clue, type its number and choose its shape. Leave the number empty for a clue without one.</p>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="psolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on today's Patches? Get the answer in three steps</h2>
<ol>
<li><strong>Pick the size</strong> of your board. 6×6 is selected already; every size from 4×4 to 10×10 works.</li>
<li><strong>Enter the clues.</strong> Tap each square that shows a clue, type the number and choose the shape: {ICO("square")} Square, {ICO("wide")} Wide, {ICO("tall")} Tall or {ICO("any")} Any. Leave the number empty if the clue has only a shape.</li>
<li><strong>Press Solve.</strong> The first patch appears on the board with a short note on why it is the natural place to start. Press <em>Show next patch</em> for another nudge, or <em>Show full answer</em> to see the whole split.</li>
</ol>

<h2>How the Patches solver works</h2>
<p>For every clue the solver first lists every rectangle that could belong to it: rectangles that contain the clue, contain no other clue, stay inside the board and match the clue's area and shape. A corner clue with a small number might have only one or two such rectangles; an "any shape" clue in the middle of the board can have dozens.</p>
<p>It then fills the board the way a careful player would. It always works on the clue with the fewest rectangles still available, places one, and checks that every empty square can still be reached by at least one remaining clue. If a square becomes unreachable, that choice was wrong and the solver steps back. Because it tries the most constrained clue first, real puzzles are solved in a fraction of a second.</p>
<p>After the first answer is found, the solver keeps looking for a second one. Proper Patches boards have exactly one solution, so if it finds two it tells you – the most common sign that a shape or number was entered differently from your puzzle.</p>
<p>The revealed order is chosen to teach: each step names the clue and how many rectangles it still had at that moment. "The only patch that still fits" is a deduction you can make yourself next time.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to fill a 6×6 board from our own generator, then <em>Solve</em>. Here is the order in which a careful player can find the patches:</p>
<ol>
<li><strong>The 1 in the top-left corner</strong> is a patch of one square – nothing to decide.</li>
<li><strong>The 5 in row 1, column 4</strong> has only one rectangle that holds no other clue and stays on the board: the strip across row 1 from column 2 to column 6.</li>
<li><strong>The wide 2 in row 2, column 6</strong> must be row 2, columns 5–6, and <strong>the tall 8 in row 4, column 6</strong> must be the 2-wide, 4-tall block in columns 5–6, rows 3–6.</li>
<li><strong>The tall 8 in row 5, column 2</strong> becomes columns 1–2, rows 2–5, and the 1 in row 6, column 4 is a single square.</li>
<li><strong>The square 4 in row 3, column 4</strong> had two possible outlines at the start; now only rows 2–3, columns 3–4 is left. The 2 in row 4, column 4 then runs down to row 5, the tall 3 in row 5, column 3 fills column 3 from row 4 to row 6, and the 2 in row 6, column 2 takes the last two squares in the bottom-left corner.</li>
</ol>
<p>Notice the pattern: six of the ten clues had only one possible rectangle from the start. On most boards, finding those first does half the work.</p>

<h2>Solve it yourself next time</h2>
<p>Most boards fall to three habits: start with corner and edge clues, place clues whose shape and number allow just one outline, and look for empty squares that only one clue can reach. Practise them on fresh boards in <a href="/patches-unlimited/">Patches Unlimited</a> – every board there has exactly one solution, and the hint tells you which clue is the most constrained.</p>

<h2>FAQ</h2>
{faq_html(psfaqs)}
<p class="disclaimer">Unofficial tool. Not affiliated with LinkedIn. The solver runs entirely in your browser; your board is not sent anywhere.</p>
"""
    page("/patches-solver/", "Patches Solver – Today's Patches Answer, Step by Step",
         "Free Patches solver: enter your clues with their numbers and shapes and reveal the answer one rectangle at a time. Works for 4×4 to 10×10 boards.",
         body, f'<script src="/assets/patches-core.js?v={V}"></script>\n<script src="/assets/patches-solver.js?v={V}"></script>',
         [faq_schema(psfaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Patches Solver",
          "url": DOMAIN + "/patches-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Pips unlimited ----------
    dfaqs_p = [
        ("What is Pips Unlimited?", "Pips Unlimited is a free practice version of the Pips domino logic puzzle. Place every domino from the tray on the board so that each coloured region meets its condition – a total, a less-than or more-than limit, all equal or all different. Our own generator builds every board, so you can play as many as you like instead of one a day."),
        ("Can I play the Pips game unlimited times?", "Yes. The official Pips gives you one set of puzzles a day, but here every New game button deals a fresh domino board, from Easy with 5 dominoes up to Expert with 12. There is no daily limit, no account and no app to install, and each board still has exactly one answer."),
        ("Is this the official New York Times Pips game?", "No. Unlimited Dailies is an independent website and is not connected to The New York Times. We only use the general rules of this domino-placement puzzle style; every board, colour and drawing on this page is our own, and nothing is copied from the official puzzle."),
        ("What do the region labels mean?", "A plain number means the pips in that region must add up to exactly that number. A label like <5 means the total must be less than 5, and >8 means more than 8. = means every square in the region shows the same number of pips, and ≠ means every square shows a different number. Grey squares without a label are free: any pips can go there."),
        ("How do I place and turn a domino?", "Tap a domino in the tray to pick it up, then tap the square where its left (or top) half should go – the other half goes to the right of it. Tap the picked domino again, or press R, to turn it: it cycles through across, down, flipped across and flipped down. Tap a domino on the board to take it back."),
        ("Does every board have exactly one answer?", "Yes. Before a board is shown, our solver searches every way to lay the dominoes. If it finds a second answer, the generator sharpens a condition and checks again, so every board has exactly one solution you can reach by logic."),
        ("What is the difference between Easy, Medium, Hard and Expert?", "Easy uses 5 dominoes with mostly exact totals. Medium has 8 dominoes and starts to use <, > and ≠ regions. Hard has 11 dominoes and Expert 12, with bigger regions and more limits instead of exact totals, so you have to combine several clues to pin a domino down."),
        ("Do I have to use every domino?", "Yes. The puzzle is solved only when every domino from the tray is on the board, every square is covered and every region label has turned green."),
        ("What does the Hint button do?", "If a domino you placed is not part of the answer, Hint takes it back to the tray. Otherwise it places the correct domino on the square with the fewest free neighbours – the square a careful player would look at first – and highlights it."),
        ("Is there a Pips solver?", "Yes. If you are stuck on any board, open our Pips solver, tap in the board shape and its regions, type the dominoes and reveal the answer one domino at a time."),
        ("Is my progress saved if I close the page?", "Yes. The dominoes you have placed, your hints and your time are saved in this browser as you play, so you can come back to the same board and carry on. Restart clears it."),
        ("Can I play Pips more than once a day?", "Yes. Our daily board is one shared puzzle per day, but the Easy, Medium, Hard and Expert levels never run out – every New puzzle press gives a fresh board, and each one has a number you can share."),
        ("Can I play old Pips puzzles?", "Yes. Every daily board we have published since Pips Unlimited started is listed in the daily archive on this page. Tap any number to replay it as often as you like – archive boards count towards your solved total, while only today's board extends your streak. These are our own boards, not the official New York Times archive."),
        ("Are there other games like Pips?", "If you like placing pieces to meet conditions, try <a href=\"/patches-unlimited/\">Patches Unlimited</a>, where you split a grid into rectangles that match each clue, or <a href=\"/mini-sudoku-unlimited/\">Mini Sudoku Unlimited</a> for a pure number grid. For a maths puzzle with a different twist, <a href=\"/nerdle-unlimited/\">Nerdle Unlimited</a> asks you to find a hidden equation from colour clues."),
    ]
    dgame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Pips Unlimited", "url": DOMAIN + "/pips-unlimited/",
        "description": "Free unlimited Pips-style domino logic puzzles in the browser: place every domino so each region meets its sum, less-than, more-than, equal or different condition. Four levels and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Logic puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    body = f"""
<h1>Pips Unlimited – Play Free Pips Domino Puzzles With No Daily Limit</h1>
<p class="lead">Lay every domino on the board so each coloured region meets its condition: an exact total, less than, more than, all equal or all different. Unlimited boards from easy to expert, a free daily puzzle and hints – no login, no subscription.</p>
{DGAME.format(default="easy")}
<div class="ad-slot"></div>

<h2>How to play Pips</h2>
<ol>
<li><strong>Pick up a domino.</strong> Tap a domino in the tray under the board. Each domino has two halves with 0 to 6 pips.</li>
<li><strong>Put it down.</strong> Tap the square for its left half – the right half lands on the square next to it. Tap the domino again (or press R) first to turn it upright or flip it.</li>
<li><strong>Meet every condition.</strong> A number means the pips in that region add up to exactly that number. <strong>&lt;N</strong> means less than N, <strong>&gt;N</strong> more than N, <strong>=</strong> all squares equal and <strong>≠</strong> all squares different. Grey squares are free.</li>
<li><strong>Use every domino and cover every square.</strong> A label turns green when its region is full and correct, and red as soon as it can no longer work.</li>
</ol>
<p>Stuck on a board – maybe today's official one? Enter it into the <a href="/pips-solver/">Pips solver</a> and reveal the answer one domino at a time.</p>

<h2>Why practise with unlimited Pips puzzles?</h2>
<p>Pips is a puzzle about counting and pairing at the same time. A region that must total 12 over two squares can only be 6+6, a 0 can only sit where nothing needs to grow, and a domino with a double is the only thing that can fill a two-square "=" region on its own. Seeing those links quickly is a skill, and one board a day is too few to build it – especially at the hard end, where a dozen dominoes and a handful of loose limits have to be combined. Here you can play board after board, start with five dominoes and work up to twelve, and every board has exactly one answer, so a clean logical path always exists.</p>

<h2>Features</h2>
<ul>
<li><strong>Unlimited boards</strong> at four levels – Easy (5 dominoes), Medium (8), Hard (11) and Expert (12) – each with a puzzle number you can share.</li>
<li><strong>One answer, always</strong>: every board is checked by our solver before you see it.</li>
<li><strong>Daily Pips puzzle</strong> – one board for everyone each day, with a streak counter and an archive of past days.</li>
<li><strong>Live region check</strong>: labels turn green when a region is right and red the moment it cannot work any more.</li>
<li><strong>Hint that teaches</strong>: it takes back a wrong domino first, then places the one on the tightest square.</li>
<li><strong>Undo, Restart, timer, best times, auto-save and a Share button</strong> to post your time without spoiling the board.</li>
<li><strong>Touch, mouse and keyboard</strong> play: Tab between dominoes and squares, Enter to pick or place, R to turn.</li>
</ul>

<h2>Pips daily archive</h2>
<p>Every daily board we have published stays here, so you can catch up on days you missed. Archive boards count towards your stats; only today's board extends your streak.</p>
{game_archive(datetime.date(2026, 11, 29), "/pips-unlimited/")}

<h2>Pips strategy: seven habits that solve most boards</h2>
<h3>1. Start with the extreme totals</h3>
<p>Some totals allow only one combination. Two squares that must make 12 are 6 and 6; two squares that must make 0 are both blank; a single square with a number is simply that number. Find these first and check which dominoes in the tray can even supply those halves – often only one can.</p>
<h3>2. Read the tray, not just the board</h3>
<p>The tray is the second half of the puzzle. If there is only one domino with a 6 on it, there is only one 6 on the whole board. If there are three blanks, three squares end up empty. Counting the pips you have is as important as reading the labels.</p>
<h3>3. Squares with one free neighbour decide the domino's direction</h3>
<p>A square in a dead-end corner of the board touches only one other free square, so whatever domino covers it must also cover that neighbour. Chains of these forced pairs often run right through a board – follow them.</p>
<h3>4. Use "=" regions with doubles and neighbours</h3>
<p>Every square in an equal region shows the same value. A two-square "=" region filled by one domino needs a double (like 3–3); if no double fits, the region must be covered by halves of two different dominoes that share the value.</p>
<h3>5. "≠" regions spread the values out</h3>
<p>A region where every square is different cannot hold two of the same value. In a four-square "≠" region next to a tray full of 1s and 2s, the region needs the rarer values, which tells you where those dominoes go.</p>
<h3>6. Turn limits into ranges</h3>
<p>A region marked &lt;3 over two squares allows totals of 0, 1 or 2 – so neither square can be 3 or more. A region marked &gt;10 over two squares needs at least a 5 and a 6, or 6 and 6. Write the possible values down in your head and intersect them with what the tray offers.</p>
<h3>7. Free squares are your buffer</h3>
<p>Grey squares accept anything, which makes them the natural home for the leftover halves of dominoes that are forced elsewhere. Fill the constrained regions first and let the free squares absorb whatever is left.</p>

<h2>Common Pips mistakes</h2>
<ul>
<li><strong>Forgetting the other half.</strong> A domino that fits perfectly in one region still drops its second half into the neighbouring square – check that square's region too.</li>
<li><strong>Running out of a value.</strong> Spending the only 6 in a free square leaves nothing for the "12" region later. Before placing a rare value, make sure nothing else needs it.</li>
<li><strong>Reading &lt; and &gt; the wrong way round.</strong> &lt;4 means the total is smaller than 4 – 3 at most. &gt;4 means 5 or more.</li>
<li><strong>Leaving an isolated square.</strong> If a placement leaves an empty square with no empty neighbour, no domino can ever cover it. Undo and place differently.</li>
</ul>

<h2>Worked example: a corner and a total of 12</h2>
<p>Picture a board whose top-left square is a single-square region labelled 4, with the square to its right in a two-square region labelled 12. The tray holds 4–6, 6–6, 1–3 and 2–5. The 12 region can only be 6 and 6, and there are exactly three 6 halves in the tray. The 4 square needs a 4, and only the 4–6 domino has one – so the 4–6 goes across the top-left corner, 4 on the corner and 6 next to it. The second 6 of the 12 region must then come from the 6–6 double, which also places a 6 in the square below or beside it. Two dominoes are down without a single guess, and the remaining two now have only a few squares left to choose from.</p>

<h2>Frequently asked questions</h2>
{faq_html(dfaqs_p)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by The New York Times Company. "Pips" is used only to describe the puzzle style. All boards on this page are generated by our own code, and the colours, labels and domino drawings are our own design.</p>
"""
    page("/pips-unlimited/", "Pips Unlimited – Free Pips Domino Puzzles, No Daily Limit",
         "Play Pips unlimited for free: place every domino so each region meets its sum, <, >, = or ≠ condition. 4 levels, daily puzzle, archive and hints. No login.",
         body, DGAME_JS, [dgame_schema, faq_schema(dfaqs_p)])

    # ---------- Pips solver ----------
    dsfaqs = [
        ("How do I get the answer to today's Pips puzzle?", "Set the width and height of your board, tap the squares that belong to it, then switch to Regions and paint each coloured region with its condition. Type the dominoes from the tray, like 3-5 0-6 2-2, and press Solve. The answer appears one domino at a time, starting with the most constrained square, or all at once with Show full answer."),
        ("How do I enter a region like <4, >9, = or ≠?", "Press Regions, choose the condition in the list (sum equals, less than, more than, all equal or all different), type the number if it needs one and tap New region. Then tap every square of that region. Repeat for the next region. Squares you never paint are free squares."),
        ("Why does the solver say no arrangement fits?", "Usually a domino or a condition was typed differently from your puzzle, or a square is missing from the board. The solver also checks that you entered exactly half as many dominoes as there are squares."),
        ("Why does it say there is more than one answer?", "Some boards can be finished in more than one way, and any arrangement that meets every condition counts. The solver shows one valid answer. If you expected a single answer, check for a region entered as free or a limit entered as < or > that should be an exact total."),
        ("How big a board can the Pips solver handle?", "Any board inside a 10×10 box, with up to 50 dominoes. Typical daily boards with 5 to 16 dominoes are solved in well under a second, in a background thread so the page stays responsive."),
        ("Is my board sent anywhere?", "No. The solver runs completely in your browser. Nothing you enter is uploaded or stored."),
        ("Does it help with Easy, Medium and Hard Pips boards?", "Yes. The solver does not care about the difficulty label – it only needs the board, the regions and the dominoes. Hard boards simply take a little longer to type in. If you only want help, not the full solution, reveal one domino, place it in your game and try to finish from there."),
    ]
    sizeopts = lambda sel: "".join(f'<option value="{n}"{" selected" if n == sel else ""}>{n}</option>' for n in range(3, 11))
    body = f"""
<h1>Pips Solver – Today's Pips Answer, Domino by Domino</h1>
<p class="lead">Stuck on a Pips puzzle? Tap in the board, its regions and the dominoes in your tray, press Solve, and reveal the answer one domino at a time – beginning with the square that has the fewest options.</p>
<form id="dsolver" class="card" autocomplete="off">
  <div class="dedit">
    <label>Width: <select name="bw">{sizeopts(7)}</select></label>
    <label>Height: <select name="bh">{sizeopts(6)}</select></label>
    <button type="button" class="btn" data-mode="board" aria-pressed="true">1. Board squares</button>
    <button type="button" class="btn" data-mode="region" aria-pressed="false">2. Regions</button>
    <button type="button" class="btn" data-mode="erase" aria-pressed="false">Erase region</button>
  </div>
  <div class="dedit" data-regedit hidden>
    <label>Condition: <select name="cond"><option value="sum">Sum equals</option><option value="lt">Sum less than (&lt;)</option><option value="gt">Sum more than (&gt;)</option><option value="eq">All equal (=)</option><option value="ne">All different (≠)</option></select></label>
    <label>Number: <input name="cval" type="number" min="0" max="99" value="0" inputmode="numeric" style="width:5em"></label>
    <button type="button" class="btn" data-newreg>New region</button>
    <span data-cur style="font-size:.9rem;color:var(--muted)"></span>
  </div>
  <div class="dboard" aria-label="Enter your Pips board"></div>
  <p style="font-size:.9rem;color:var(--muted)" data-count></p>
  <label style="display:block;margin:8px 0">3. Dominoes in the tray: <input name="doms" type="text" placeholder="e.g. 3-5 0-6 2-2 1-4" style="width:100%;max-width:420px;font:inherit;padding:6px 8px;border-radius:8px;border:1px solid var(--line);background:var(--card);color:var(--ink)"></label>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="dsolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on today's Pips? Get the answer in four steps</h2>
<ol>
<li><strong>Set the box size.</strong> Count the columns and rows your board spans and choose them as width and height.</li>
<li><strong>Tap the board squares.</strong> With <em>Board squares</em> selected, tap every square that is part of the puzzle. Tap again to remove one.</li>
<li><strong>Paint the regions.</strong> Press <em>Regions</em>, pick the condition and number, press <em>New region</em> and tap its squares. Do this for every labelled region; leave free squares unpainted.</li>
<li><strong>Type the dominoes and press Solve.</strong> Write each domino as two numbers from 0 to 6 – "3-5", "0 6" and "2|2" all work. The first domino appears on the board; press <em>Show next domino</em> for another nudge or <em>Show full answer</em> for everything.</li>
</ol>

<h2>How the Pips solver works</h2>
<p>The solver fills the board the way a careful player would. At every step it looks at each empty square and asks two questions: how many empty neighbours does it have, and how many pip values could still go there without breaking its region's condition? The square with the smallest product of the two is the tightest spot on the board, so the solver tries dominoes there first. A square with one free neighbour and one possible value leaves no choice at all.</p>
<p>After each placement it checks every region it touched. An exact total must still be reachable with the pips left in the tray, a less-than region must not already be too big, a more-than region must still be able to grow enough, an equal region must not contain two different values and a different region must not repeat one. If any check fails, that placement is undone and the next one is tried.</p>
<p>When the first complete answer is found, the solver keeps going to see whether a second, different layout exists, and tells you if it does. The order in which it reveals the dominoes is the order it placed them, so the first steps are always the most forced ones – the ones you could have spotted yourself.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to put one of our own Medium boards with eight dominoes into the solver, then press Solve. The first domino usually lands on a corner or dead-end square: it has only one free neighbour, so the domino's direction is fixed, and its region often allows just one value. Each following step takes the next-tightest square. Watching those first two or three steps is the quickest way to learn where to start on your own boards.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to fill a 6×6 board from our own generator, then <em>Solve</em>. Here is the order in which a careful player can find the patches:</p>
<ol>
<li><strong>The 1 in the top-left corner</strong> is a patch of one square – nothing to decide.</li>
<li><strong>The 5 in row 1, column 4</strong> has only one rectangle that holds no other clue and stays on the board: the strip across row 1 from column 2 to column 6.</li>
<li><strong>The wide 2 in row 2, column 6</strong> must be row 2, columns 5–6, and <strong>the tall 8 in row 4, column 6</strong> must be the 2-wide, 4-tall block in columns 5–6, rows 3–6.</li>
<li><strong>The tall 8 in row 5, column 2</strong> becomes columns 1–2, rows 2–5, and the 1 in row 6, column 4 is a single square.</li>
<li><strong>The square 4 in row 3, column 4</strong> had two possible outlines at the start; now only rows 2–3, columns 3–4 is left. The 2 in row 4, column 4 then runs down to row 5, the tall 3 in row 5, column 3 fills column 3 from row 4 to row 6, and the 2 in row 6, column 2 takes the last two squares in the bottom-left corner.</li>
</ol>
<p>Notice the pattern: six of the ten clues had only one possible rectangle from the start. On most boards, finding those first does half the work.</p>

<h2>Solve it yourself next time</h2>
<p>Most boards fall to three habits: start with squares that have only one free neighbour, fill regions whose total allows a single combination, and count the values left in the tray before you spend a rare one. Practise them on fresh boards in <a href="/pips-unlimited/">Pips Unlimited</a> – every board there has exactly one answer, and the hint shows you the tightest square.</p>

<h2>FAQ</h2>
{faq_html(dsfaqs)}
<p class="disclaimer">Unofficial tool. Not affiliated with The New York Times Company. The solver runs entirely in your browser; your board is not sent anywhere.</p>
"""
    page("/pips-solver/", "Pips Solver – Free, Enter Your Board, Get the Answer",
         "Free Pips solver: tap in your board, regions and dominoes and get today's answer one domino at a time – sums, <, >, = and ≠. Instant, no sign-up.",
         body, f'<script src="/assets/pips-core.js?v={V}"></script>\n<script src="/assets/pips-solver.js?v={V}"></script>',
         [faq_schema(dsfaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Pips Solver",
          "url": DOMAIN + "/pips-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Nerdle unlimited ----------
    nfaqs = [
        ("What is Nerdle Unlimited?", "Nerdle Unlimited is a free, unofficial practice version of the Nerdle-style maths guessing game. You have six tries to find a hidden equation such as 12+35=47. After every guess the squares change colour to show which numbers and signs are in the right place. Every equation here is made by our own generator, so you can keep playing instead of waiting for tomorrow."),
        ("Is this the official Nerdle game?", "No. Unlimited Dailies is an independent website and is not connected to the makers of Nerdle. We only use the general idea of guessing an equation with colour feedback; every puzzle, the colours, the keyboard and all the text on this page are our own."),
        ("What do the colours mean?", "Green means the number or sign is in exactly the right square. Orange means it is in the equation but in a different square. Grey means it is not in the equation – or, if you typed the same character more times than it appears, that this copy is one too many."),
        ("What counts as a valid guess?", "Every guess must be a true equation that fills all the squares: digits and + − × ÷ on the left, one = sign, and a single whole number on the right. Numbers cannot start with a zero (05 is not allowed, 0 on its own is), there are no minus signs in front of numbers, and division has to come out as a whole number."),
        ("Does × and ÷ come before + and −?", "Yes. The usual order of operations applies, so 3+4×2=11, not 14. If an equation looks wrong to you, check whether a multiplication or division should be worked out first."),
        ("What is the difference between the levels?", "Easy equations are 6 squares long with one sign (like 9×7=63), Medium are 7 squares, and Hard and the Daily use the classic 8 squares with one or two signs. Expert is a long 10-square equation with up to three signs and three-digit numbers."),
        ("Is there an infinite Nerdle mode?", "Yes – this page works as infinite Nerdle. Every time you finish (or press New puzzle) our generator makes a brand-new equation, so there is no limit and no waiting until tomorrow. Each equation also has its own number in the address bar, so you can replay it or send it to a friend."),
        ("Can I practise shorter, Mini-style equations?", "Yes. Choose Easy for 6-square equations with a single sign, such as 9×7=63, or Medium for 7 squares. They are a good warm-up before the classic 8-square length, and you can play as many as you like."),
        ("When does the daily equation change?", "Our own daily equation changes at midnight UTC, which is the evening before in the Americas and the morning in Asia. Older dailies stay playable in the archive on this page."),
        ("Can I play Nerdle more than once a day?", "Yes. That is the point of this page: press New puzzle as often as you like and a fresh equation appears. There is also one free daily equation of our own that is the same for everyone and keeps a streak."),
        ("Can I replay old Nerdle-style puzzles?", "Yes. Every daily equation we have published stays in the archive on this page, so you can catch up on days you missed. Archive games count towards your solved total and best times but not your streak. For brand-new equations, simply keep playing the unlimited levels – the Nerdle game here never runs out."),
        ("Is there an Octo Nerdle or multi-board mode here?", "Not at the moment. Every game here is one equation at a time, so you can play as many single boards as you like rather than eight at once. For a longer challenge, choose Expert: 10 squares with up to three signs takes real planning, much like a multi-board round."),
        ("How do I type × and ÷ on a keyboard?", "Use * or x for ×, and / or : for ÷. Enter checks your guess and Backspace deletes the last square. On a phone, use the keys under the board."),
        ("What does the Hint button do?", "It reveals one square of the equation that you have not yet found in green. The character appears in small green type in your current row, so you still have to type it yourself. Hints are counted in the result you share."),
        ("Is there a Nerdle solver?", "Yes. If you are stuck on any Nerdle-style puzzle, open our <a href=\"/nerdle-solver/\">Nerdle solver</a>, type the guesses you have made, tap in their colours and it lists every equation that still fits, plus the best next guess."),
        ("How is this different from Sumbreak or Mini Sudoku?", "Nerdle is a deduction game: you learn about a hidden answer from colour clues. <a href=\"/sumbreak-unlimited/\">Sumbreak</a> is a number-merge puzzle and <a href=\"/mini-sudoku-unlimited/\">Mini Sudoku</a> a 6×6 logic grid – both show you the whole puzzle from the start. All three are free and unlimited here."),
        ("Do unlimited games count towards my streak?", "No. Only the Daily equation, solved on its own day, adds to your streak, so it means the same for everyone. Every other game you finish – on any level, or an older daily from the archive – still counts in your solved total and best time for that level."),
        ("What is the difference between Nerdle and Mathler?", "In Nerdle you must find the whole equation, including the answer after the = sign, and you get no starting help. In a Mathler-style puzzle the result is shown from the start and you only look for the calculation on the left, such as 3×12+5 for 41. Nerdle trains spotting where the = sign goes; Mathler trains building a number from parts. You can try both: <a href=\"/mathler-unlimited/\">Mathler Unlimited</a> uses the same colours and keyboard as this page."),
    ]
    ngame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Nerdle Unlimited", "url": DOMAIN + "/nerdle-unlimited/",
        "description": "Free unlimited Nerdle-style maths puzzles: guess the hidden equation in six tries with colour clues. 6, 7, 8 and 10-square equations and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Math puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    keys = "".join(f'<button type="button" data-k="{k}" aria-label="{a}">{t}</button>' for k, t, a in
                   [(c, c, c) for c in "1234567890"] + [("+", "+", "plus"), ("-", "−", "minus"), ("*", "×", "times"), ("/", "÷", "divided by"), ("=", "=", "equals")])
    ngame = f"""
<div id="ngame" data-default="{{default}}">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="nboard" role="grid" aria-label="Your guesses"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="nkeys" aria-label="Keyboard">{keys}<button type="button" class="wide" data-key="Backspace">⌫ Delete</button><button type="button" class="wide" data-key="Enter">Enter</button></div>
  <div class="ctrl">
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">🧮 Equation found!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/sumbreak-unlimited/">Sumbreak Unlimited</a> – merge numbers to one tile – <a href="/mini-sudoku-unlimited/">Mini Sudoku Unlimited</a> or <a href="/pips-unlimited/">Pips Unlimited</a>.</p>
  </div>
</div>
"""
    body = f"""
<h1>Nerdle Unlimited – Play Free Nerdle Maths Puzzles With No Daily Limit</h1>
<p class="lead">Find the hidden equation in six guesses. Every guess must be a true sum; the colours tell you which numbers and signs are right. <strong>Free, unlimited, no sign-up</strong> – four lengths and a daily puzzle, and a new equation the moment you finish.</p>
{ngame.format(default="hard")}
<div class="ad-slot"></div>

<h2>How to play Nerdle</h2>
<ol>
<li><strong>Type a true equation.</strong> Fill every square with digits, signs (+ − × ÷) and one = sign, for example <strong>12+35=47</strong>. The right side must be a single number, and the equation has to be correct.</li>
<li><strong>Press Enter and read the colours.</strong> <span style="color:#16866b;font-weight:700">Green</span>: right character, right square. <span style="color:#d9822b;font-weight:700">Orange</span>: the character is in the answer, but somewhere else. Grey: it is not in the answer (or not that many times).</li>
<li><strong>Use what you learned.</strong> Keep greens where they are, move oranges to new squares and avoid greys. Each new equation narrows the answer down.</li>
<li><strong>Find it within six tries.</strong> When every square turns green you win. Run out of guesses and the answer is shown, so you can learn from it and try a new one straight away.</li>
</ol>
<p>Stuck on a board – perhaps today's official one? Type your guesses and colours into the <a href="/nerdle-solver/">Nerdle solver</a> and it lists every equation that still fits.</p>

<h2>Why play unlimited Nerdle?</h2>
<p>One equation a day is a nice ritual, but it is not much practice. Good Nerdle players are not better at arithmetic; they are better at choosing the first guess, reading a mix of orange and grey, and spotting where the = sign has to go. Those habits only come from repetition. Here you can play ten equations in a row, switch to the short 6-square Easy board to warm up, or try a 10-square Expert equation with three signs when the classic size feels too easy.</p>

<h2>Features</h2>
<ul>
<li><strong>Unlimited equations</strong> at four lengths – Easy 6, Medium 7, Hard 8 and Expert 10 squares – each with a puzzle number you can share.</li>
<li><strong>Daily Nerdle-style puzzle</strong> – one 8-square equation for everyone each day, with a streak counter.</li>
<li><strong>Clear error messages</strong>: if a guess is not a valid equation, you are told why (and what the left side really equals).</li>
<li><strong>Hint</strong> that reveals one square you have not found yet, without filling it in for you.</li>
<li><strong>Coloured keyboard</strong> that remembers what you have learned about every digit and sign.</li>
<li><strong>Share button</strong> with an emoji grid of your guesses – no spoilers – plus a timer, best times and solve rate per level.</li>
</ul>

<h2>Nerdle strategy: how to find the equation in three or four guesses</h2>
<h3>1. Start with many different characters</h3>
<p>A first guess with eight different characters tests eight things at once. Equations such as 48-29=19 repeat a digit and waste a square; something like 57-48=9 on a 7-square board or 9×8-7=65 on 8 squares tests more. Using two different signs in the first guess also tells you early whether the answer has a × or ÷.</p>
<h3>2. Find the = sign first</h3>
<p>On an 8-square board the = sign is almost always in square 6 or 7, because the answer has one or two digits. If your = turns green, you know how long the result is; if it turns orange, move it one square. Knowing the length of the result removes most possible equations.</p>
<h3>3. Let the result do the arithmetic</h3>
<p>Once you know the last two squares, work backwards. If the answer ends in =72, ask which small sums or products make 72 and still use the digits you know are in the equation. A short list of candidates is easier than guessing from the front.</p>
<h3>4. Remember grey can mean "no more copies"</h3>
<p>If you guess 11+22=33 and the first 1 is orange while the second 1 is grey, the answer has exactly one 1. Grey on a repeated character limits how many times it appears; it does not always mean the character is missing.</p>
<h3>5. Mind the order of operations</h3>
<p>× and ÷ are worked out before + and −. 3+4×5 is 23, not 35. Many "this should be right" mistakes come from reading the equation left to right.</p>

<h2>Worked example</h2>
<p>Say the hidden equation is 8 squares long. You start with <strong>12+35=47</strong>. The 2 turns green, the 5, = , 4 and 7 turn orange, and 1, + and 3 are grey. So square 2 is a 2, there is no + and no 1 or 3, and the = sits somewhere else – most likely square 7, which would make the result a single digit. Next you try <strong>9×8−1=71</strong>: the − and = are orange, the 8 and 7 are orange, the rest grey. Now you know the answer has a − but no ×, so it probably uses ÷ with a 7, 8, 4 and 5 left to place. Putting 2 in square 2 and = in square 7 leaves very few options: <strong>72÷8−4=5</strong> or <strong>72÷8−5=4</strong>. One more guess settles it. That is the kind of reasoning the <a href="/nerdle-solver/">solver</a> also shows you.</p>
<p>Prefer a puzzle where you are given the result and only have to find the calculation? Try <a href="/mathler-unlimited/">Mathler Unlimited</a>, our target-number version – and if today's Mathler has you stuck, the <a href="/mathler-solver/">Mathler solver</a> gives hints from your own clues.</p>

<h2>Mini, classic or Maxi: which Nerdle length should you play?</h2>
<p>Nerdle-style puzzles come in several lengths, and each one plays differently. Our four levels cover the common sizes:</p>
<div class="tbl"><table>
<tr><th>Level here</th><th>Squares</th><th>Similar to</th><th>What it trains</th></tr>
<tr><td>Easy</td><td>6</td><td>Mini Nerdle</td><td>One sign, short results – quick warm-ups and learning the colours</td></tr>
<tr><td>Medium</td><td>7</td><td>between Mini and classic</td><td>Placing the = sign when the result can be one or two digits</td></tr>
<tr><td>Hard / Daily</td><td>8</td><td>classic Nerdle</td><td>The standard game: two signs, order of operations, two-digit results</td></tr>
<tr><td>Expert</td><td>10</td><td>Maxi Nerdle</td><td>Three signs and longer numbers – real planning before each guess</td></tr>
</table></div>
<p>If you are new, play three or four Easy boards first: with only six squares you see quickly how a grey square differs from an orange one. Then move to 8 squares, which is the size most people mean when they say "Nerdle". Expert is best once you regularly solve 8-square boards in four guesses or fewer. Your best time and solve rate are saved separately for each length, so you can watch every level improve on its own.</p>

<h2>Nerdle daily archive</h2>
<p>Every daily equation we have published stays here. Archive puzzles count towards your stats; only today's puzzle extends your streak.</p>
{game_archive(datetime.date(2026, 12, 1), "/nerdle-unlimited/")}

<h2>Frequently asked questions</h2>
{faq_html(nfaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by Nerdle or its makers. "Nerdle" is used only to describe the puzzle style. Every equation on this page is created by our own code.</p>
"""
    page("/nerdle-unlimited/", "Nerdle Unlimited – Infinite Nerdle Game, Free to Play",
         "Play the Nerdle game unlimited: solve one equation, then start the next. Mini, classic and Maxi-style lengths, hints and a daily – free, no sign-up.",
         body, f'<script src="/assets/nerdle-core.js?v={V}"></script>\n<script src="/assets/nerdle.js?v={V}"></script>', [ngame_schema, faq_schema(nfaqs)])

    # ---------- Nerdle solver ----------
    nsfaqs = [
        ("How do I get help with today's Nerdle?", "Choose the length of your puzzle (8 squares for the classic game), type the first equation you guessed and press Add guess. Tap each square until it has the same colour as in your game – grey, orange or green – and press Find the answer. Add your other guesses the same way to narrow it down."),
        ("What does \"best next guess\" mean?", "Out of all the equations that still fit, the solver picks the one that would split the rest into the smallest groups, whatever colours come back. Playing it usually leaves only a handful of possibilities."),
        ("Why does the solver say no equation fits?", "Usually one square has the wrong colour, or the guess was typed differently from the one in your game. Check each row; a single orange that should be grey is enough to rule everything out."),
        ("Which equations does the solver know?", "Every equation that follows the standard rules: digits and + − × ÷ on the left, one = sign, a single whole number on the right, no leading zeros, no minus sign in front of a number and only whole-number division. It builds that list itself in your browser; nothing is downloaded from another site."),
        ("Where does the = sign go in an 8-square Nerdle?", "Always in the 5th, 6th or 7th square, because the answer after it has one, two or three digits. Our solver counted every valid 8-square equation: 53,495 of 65,704 (about 81%) have = in the 7th square, 10,891 in the 6th and only 1,318 in the 5th. So if your first guess shows = in grey or orange, move it to one of the other two squares – the solver does this check for you."),
        ("What is a good first guess in Nerdle?", "Pick an equation with eight different characters and a × sign, because a repeated digit tests nothing new. We scored over 400 opening equations against all 65,704 valid 8-square equations our solver knows. The best, 2×67=134, leaves on average about 306 equations after its colours; 4×92=368 and 7×52=364 leave about 315. The popular 12+35=47 leaves about 634, and 98−76=22, which repeats the 2, leaves about 1,150. After the first guess, the solver's best-next-guess button takes over."),
        ("What is today's Nerdle answer?", "We do not publish the official answer – it changes every day and it is the publisher's puzzle. Instead, type the guesses you have already made and their colours into the solver above. It works out the answer from your own clues, usually in two or three guesses, and it can give you hints first if you would rather not see the whole answer."),
        ("Can I get a Nerdle hint for today without the answer?", "Yes. Enter your guesses, press Find the answer and then Just a hint, please. Each press reveals one more clue: first where the = sign is, then which signs the equation uses, then one square that is certain. You can stop as soon as you see the solution yourself."),
        ("What do the colours mean in Nerdle?", "Green means the character is in the right square. The second colour – purple in the original game, orange in our solver – means the character is in the equation but in another square. Black or grey means it is not in the equation at all (or not again, for a repeated character). Use our orange wherever your game shows the 'right character, wrong square' colour."),
        ("Is there a Nerdle answer finder?", "Yes – this page is one. Enter the guesses you have played and their colours, press Find the answer and it lists every equation that still fits, the best next guess and, when only one is left, the answer itself. It works from your own clues, so it finds the answer for today's puzzle, an older one or a game a friend shared."),
        ("Does the solver work for Mini Nerdle?", "Yes. Choose 6 squares for the mini format; 7 and 8 squares (classic) are supported too. Mini boards are quick to crack: there are only 476 valid 6-square equations, each with exactly one sign, so two well-chosen guesses usually leave just a few candidates."),
        ("Is my game sent anywhere?", "No. The solver runs completely in your browser. The guesses you type are not uploaded or stored."),
    ]
    body = """
<h1>Nerdle Solver – Find Today's Nerdle Answer From Your Clues</h1>
<div class="stuck"><strong>Stuck on today's Nerdle?</strong> Enter your guesses and their colours below and get a hint or the full answer to today's classic 8-square Nerdle in seconds. A free Nerdle answer finder for 6-, 7- and 8-square games – no sign-up.</div>
<form id="nsolver" class="card" autocomplete="off" style="--nl:8">
  <label>Length:
    <select name="len"><option value="6">6 squares (mini)</option><option value="7">7 squares</option><option value="8" selected>8 squares (classic)</option></select>
  </label>
  <p><label>Your guess: <input name="guess" inputmode="text" maxlength="12" placeholder="e.g. 12+35=47" style="font:inherit;padding:6px 10px;border:1px solid var(--line);border-radius:8px;width:12em;background:var(--card);color:var(--ink)"></label>
  <button class="btn" type="submit">Add guess</button></p>
  <div class="nsrows"></div>
  <p style="font-size:.9rem;color:var(--muted)">Tap a square to change its colour: grey → orange → green. Use * or x for ×, / for ÷.</p>
  <button class="btn primary" type="button" data-solve>Find the answer</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="nsolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on today's Nerdle? Three steps to the answer</h2>
<ol>
<li><strong>Pick the length.</strong> The classic daily Nerdle has 8 squares, which is already selected. Choose 6 for the mini format or 7 for a 7-square game.</li>
<li><strong>Enter your guesses.</strong> Type the first equation you played and press Add guess. Tap each square until its colour matches your game, then add your next guess the same way.</li>
<li><strong>Press Find the answer.</strong> You see how many equations are still possible, the best guess to play next and a list of the candidates. When only one is left, the solver shows it as the answer.</li>
</ol>

<h2>Today's Nerdle hints – without spoiling the answer</h2>
<p>Many players do not want the answer handed to them; they want a nudge. After you press <em>Find the answer</em>, press <strong>Just a hint, please</strong> and the solver reveals one clue at a time, worked out from every equation that still fits your colours:</p>
<ol>
<li><strong>Where the = sign is.</strong> Once you know that, you know how many digits the result has, which is often the biggest step.</li>
<li><strong>Which signs the equation uses</strong> – for example "the answer uses × and −". That rules out whole families of equations at once.</li>
<li><strong>One square that is certain</strong>, then another, but only squares you have not already turned green.</li>
</ol>
<p>Hints never guess: a hint only appears when it is true for every remaining equation. If no square is certain yet, the solver tells you so and you can play its best next guess instead. You stay in charge of how much you see, from a single hint to the full answer.</p>

<h2>How the Nerdle solver works</h2>
<p>There are only so many true equations of a given length. For 8 squares the solver writes out every one of them – a little over 65,000 under the standard rules – in a background thread so the page stays responsive. Then it replays each of your guesses against every candidate: if the candidate had been the answer, would your guess have produced exactly the colours you entered? Candidates that would have produced different colours are thrown away.</p>
<p>What is left is the list of possible answers. To suggest a next guess, the solver tries candidates one by one and groups the rest by the colours each would show. The guess whose groups are smallest on average is the most informative one to play. In our tests this finds the 8-square answer in about three guesses on average.</p>
<p>The colour rules follow the usual convention: green squares are matched first, and a repeated character only gets as many orange squares as there are unmatched copies of it in the answer. That is why a second copy of a digit can be grey even when the first one is orange.</p>

<h2>Nerdle tips from 65,704 equations</h2>
<p>Because the solver lists every valid equation, it can also tell you what Nerdle answers usually look like. We counted all of them for each length. These numbers describe every equation that follows the rules, not a list of past official answers:</p>
<div class="tbl"><table>
<tr><th></th><th>6 squares (mini)</th><th>7 squares</th><th>8 squares (classic)</th></tr>
<tr><td>Valid equations</td><td>476</td><td>11,705</td><td>65,704</td></tr>
<tr><td>Use ×</td><td>50%</td><td>36%</td><td>60%</td></tr>
<tr><td>Use ÷</td><td>31%</td><td>25%</td><td>34%</td></tr>
<tr><td>Use +</td><td>9%</td><td>37%</td><td>20%</td></tr>
<tr><td>Use −</td><td>9%</td><td>36%</td><td>17%</td></tr>
<tr><td>Only one sign</td><td>100%</td><td>59%</td><td>55%</td></tr>
<tr><td>Contain a 0</td><td>64%</td><td>53%</td><td>80%</td></tr>
</table></div>
<p>Three tips follow from this. First, on the classic 8-square board a × is the best bet for your first guess: six in ten equations use one, while + and − are each found in fewer than one in five. Second, do not leave 0 out of your early guesses – eight in ten 8-square equations contain at least one zero. Third, expect repeats: about 95% of 8-square equations use some character twice, so once a digit turns green, ask whether it could appear again before you rule it out. On the 6-square mini board every equation has exactly one sign, and half of them are multiplications, so a guess like 4×9=36 tests the most likely shape straight away.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to see two guesses from a real game. After <strong>12+35=47</strong> (2 green; 5, =, 4 and 7 orange) and <strong>9×8−1=71</strong> (−, =, 8 and 7 orange), only two equations remain: 72÷8−4=5 and 72÷8−5=4. The solver suggests one of them; if it is not right, the other one is.</p>

<h2>Solve it yourself next time</h2>
<p>Three habits make the solver unnecessary most days: start with eight different characters, pin down the = sign early so you know how long the result is, and work backwards from the result once you have it. Practise them on fresh equations in <a href="/nerdle-unlimited/">Nerdle Unlimited</a> – as many as you like, at four different lengths. Stuck on a target-number puzzle instead, where only the result is shown? The <a href="/mathler-solver/">Mathler solver</a> works from your target and colour clues and can give a hint without the answer.</p>

<h2>FAQ</h2>
""" + faq_html(nsfaqs) + """
<p class="disclaimer">Unofficial tool. Not affiliated with Nerdle or its makers. The solver runs entirely in your browser; your guesses are not sent anywhere.</p>
"""
    page("/nerdle-solver/", "Nerdle Solver – Enter Your Board, Get Today's Answer",
         "Free Nerdle solver and answer finder: enter your guesses and colours, see every equation that still fits and the best next guess. Instant, no sign-up.",
         body, f'<script src="/assets/nerdle-core.js?v={V}"></script>\n<script src="/assets/nerdle-solver.js?v={V}"></script>',
         [faq_schema(nsfaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Nerdle Solver",
          "url": DOMAIN + "/nerdle-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Mathler unlimited ----------
    mfaqs = [
        ("What is Mathler Unlimited?", "Mathler Unlimited is a free, unofficial practice version of the Mathler-style maths puzzle. You are given a target number and six tries to find the hidden calculation that makes it, such as 3×12+5 for 41. After each guess the squares change colour to show which digits and signs are in the right place. Every puzzle is made by our own generator, so you never run out."),
        ("Is this the official Mathler game?", "No. Unlimited Dailies is an independent website and has no connection to the makers of Mathler. We only use the general idea of finding a calculation for a target number with colour feedback; the puzzles, colours, keyboard and text here are our own."),
        ("How do you play the Mathler game?", "You see a target number, for example 41. Type a calculation that fills every square and equals the target, such as 3×12+5, and press Enter. The squares then turn green, orange or grey to show which digits and signs are right. Use those clues to change your next guess; you have six tries. In Mathler Unlimited you can start a new target as soon as you finish."),
        ("How is Mathler different from Nerdle?", "In <a href=\"/nerdle-unlimited/\">Nerdle Unlimited</a> you must find a whole equation, including the result and the = sign, without knowing the answer. Here the result is given: you only type the left-hand side, and every guess has to equal the target. Knowing the target changes the strategy completely – you reason from the number backwards."),
        ("What counts as a valid guess?", "A guess must fill every square, use digits and at least one of + − × ÷, and come out exactly to the target. Numbers cannot start with a zero, there are no minus signs in front of numbers and division must give a whole number."),
        ("Is 12×3+5 accepted if the answer is 3×12+5?", "Yes. If your guess uses exactly the same digits and signs as the answer and still equals the target, it counts as solved and every square turns green. Swapping the order of a sum or product does not cost you the puzzle."),
        ("What do the colours mean?", "Green: the character is in the right square. Orange: it is in the answer but in another square. Grey: it is not in the answer, or you used it more times than it appears."),
        ("Does × and ÷ come before + and −?", "Yes. Multiplication and division are worked out first, so 2+3×4 is 14, not 20. Our error message tells you what your guess really equals if it misses the target."),
        ("What are the difficulty levels?", "Easy has 5 squares, Medium and the Daily have the classic 6 squares, Hard has 7 and Expert 8 squares with up to four numbers. Longer puzzles allow many more ways to reach the target, so the colours matter more."),
        ("Is there an easy Mathler?", "Yes. Choose Easy: the calculation has only 5 squares, such as 6×7−1 for 41, so there are far fewer ways to reach the target and most puzzles are solved in three or four guesses. It is the best level for children and for warming up before the classic 6-square game."),
        ("Can I play past Mathler puzzles?", "Yes, our own ones. Every daily target puzzle we have published stays playable in the archive on this page, and every unlimited puzzle has a number you can share or replay. We do not copy or republish the official Mathler archive."),
        ("Is there a Mathler solver?", "Yes. Open the <a href=\"/mathler-solver/\">Mathler solver</a>, type the target and your guesses, tap in the colours and it lists every calculation that still fits plus the best next guess."),
    ]
    mgame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Mathler Unlimited", "url": DOMAIN + "/mathler-unlimited/",
        "description": "Free unlimited Mathler-style maths puzzles: find the calculation that equals the target number in six tries with colour clues. 5 to 8 squares and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Math puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    mkeys = "".join(f'<button type="button" data-k="{k}" aria-label="{a}">{t}</button>' for k, t, a in
                    [(c, c, c) for c in "1234567890"] + [("+", "+", "plus"), ("-", "−", "minus"), ("*", "×", "times"), ("/", "÷", "divided by")])
    mgame = ngame.format(default="medium").replace('id="ngame"', 'id="mgame"').replace(
        '<div class="nboard"', '<p class="mtarget">Target: <strong data-target>?</strong></p>\n  <div class="nboard"').replace(
        keys + '<button', mkeys + '<button').replace('🧮 Equation found!', '🎯 Target hit!').replace(
        '<a href="/sumbreak-unlimited/">Sumbreak Unlimited</a> – merge numbers to one tile – <a href="/mini-sudoku-unlimited/">Mini Sudoku Unlimited</a> or <a href="/pips-unlimited/">Pips Unlimited</a>',
        '<a href="/nerdle-unlimited/">Nerdle Unlimited</a> – find a whole equation – <a href="/sumbreak-unlimited/">Sumbreak Unlimited</a> or <a href="/mini-sudoku-unlimited/">Mini Sudoku Unlimited</a>')
    body = f"""
<h1>Mathler Unlimited – Free Target-Number Maths Puzzles, Play Without Limits</h1>
<p class="lead">Free, unlimited, no sign-up. You get the number; find the calculation. Six guesses, colour clues after each one, four levels from Easy to Expert and a free daily.</p>
{mgame}
<div class="ad-slot"></div>

<h2>How to play Mathler</h2>
<ol>
<li><strong>Look at the target.</strong> The number above the board, for example 41, is what the hidden calculation equals.</li>
<li><strong>Type a calculation that hits it.</strong> Fill every square with digits and + − × ÷ – for instance <strong>21+4×5</strong> on a 6-square board. A guess that does not equal the target is not accepted, and you are told what it does equal.</li>
<li><strong>Read the colours.</strong> <span style="color:#16866b;font-weight:700">Green</span>: right character, right square. <span style="color:#d9822b;font-weight:700">Orange</span>: in the answer, wrong square. Grey: not in the answer (or not that many times).</li>
<li><strong>Solve within six tries.</strong> Any guess with the same digits and signs as the answer that still equals the target wins, so 12×3+5 is as good as 3×12+5.</li>
</ol>
<p>Already playing a target-number puzzle somewhere else and stuck? Enter the target and your guesses in the <a href="/mathler-solver/">Mathler solver</a>.</p>

<h2>Why practise with unlimited puzzles?</h2>
<p>With one puzzle a day you see perhaps thirty targets a month. The skills that make the game easy – splitting a number into a product plus a small correction, spotting which square must hold a sign, knowing when a division is possible – come from seeing hundreds of targets. Here you can play as many as you like, start on the short 5-square board, and move up to 8 squares when 6 feels routine. It also works well as a short mental-maths warm-up for students: each puzzle takes two or three minutes and practises order of operations without feeling like homework. If you would rather build the calculation step by step from a set of given numbers, try <a href="/digits-unlimited/">Digits Unlimited</a>. Playing classic Nerdle as well? The <a href="/nerdle-solver/">Nerdle solver</a> turns your colour clues into hints, one at a time.</p>

<h2>Features</h2>
<ul>
<li><strong>Unlimited puzzles</strong> at four sizes: Easy 5, Medium 6, Hard 7 and Expert 8 squares, each with a number you can share.</li>
<li><strong>Daily target puzzle</strong> of our own – the same 6-square puzzle for everyone each day – with a streak and an archive of every past daily.</li>
<li><strong>Helpful messages</strong>: if a guess misses the target you see what it really equals.</li>
<li><strong>Swapped answers count</strong>: 5+3×12 wins if the answer is 3×12+5.</li>
<li><strong>Hint button</strong> that shows one unknown square in small type, a coloured keyboard, a timer and per-level stats.</li>
<li><strong>Share your result</strong> as an emoji grid with your time and the target – no answer is given away.</li>
</ul>

<h2>Easy, Medium, Hard or Expert Mathler: which level?</h2>
<p>All four levels use the same rules and the same six tries; only the length of the hidden calculation changes. Longer calculations allow many more ways to reach the target, so each step up makes the colour clues more important.</p>
<table>
<thead><tr><th>Level</th><th>Squares</th><th>Example for 41</th><th>Good for</th></tr></thead>
<tbody>
<tr><td>Easy</td><td>5</td><td>6×7−1</td><td>Beginners, children, a quick warm-up</td></tr>
<tr><td>Medium / Daily</td><td>6</td><td>3×12+5</td><td>The classic Mathler length</td></tr>
<tr><td>Hard</td><td>7</td><td>48÷6+33</td><td>Players who solve 6 squares in three or four tries</td></tr>
<tr><td>Expert</td><td>8</td><td>12×3+1+4</td><td>Up to four numbers – the hardest, most "extreme" setting</td></tr>
</tbody>
</table>
<p>A good routine is one Easy puzzle to warm up, then the daily, then as many Medium or Hard targets as you like. Stuck on an easy Mathler somewhere else? The <a href="/mathler-solver/">Mathler solver</a> handles 5-square boards too.</p>

<h2>Mathler strategy: from the target to the answer</h2>
<h3>1. Break the target into a product and a correction</h3>
<p>Most targets are easiest to reach as "something times something, plus or minus a little". For 41 that gives 6×7−1, 8×5+1, 4×10+1 or 3×12+5. Writing two or three of these down before the first guess gives you a pool of guesses that test different digits.</p>
<h3>2. Choose a first guess with no repeated characters</h3>
<p>Every square should test something new. 21+4×5 checks five different digits and two signs at once; 20+21 repeats the 2 and wastes a square.</p>
<h3>3. Place the signs early</h3>
<p>On a 6-square board a sign can only sit in squares 2 to 5, and two signs can never be next to each other. Once one sign is green, the possible shapes of the answer – two-digit numbers versus single digits – drop to a handful.</p>
<h3>4. Use the target to rule things out</h3>
<p>If × is grey and the target is 87 on 6 squares, the answer must be a sum or difference of two- and one-digit numbers, such as 90−3 written with three numbers. If ÷ is green, the number before it must be divisible by the number after it. The target constrains far more than the colours alone.</p>
<h3>5. Remember swaps are free</h3>
<p>Because a rearranged answer counts, you do not need to know the exact order when two numbers are being added or multiplied. Concentrate on finding the right numbers and signs first.</p>

<h2>Worked example</h2>
<p>The target is <strong>41</strong> on 6 squares. You open with <strong>21+4×5</strong>. The 5 at the end turns green; 2, 1, + and × turn orange; the 4 is grey. So the answer ends in 5, contains a 2, a 1, a + and a ×, and has no 4. With the 5 fixed, the calculation must look like "a product + 5" with a product of 36 made from a 1 and a 2: 12×3 or 18×2, or the same written as 3×12. Only three answers fit – 12×3+5, 18×2+5 and 3×12+5 – and two of them are the same numbers swapped. Guess 12×3+5: if the 3 and 1, 2 fall into place you have won; if the 8 was needed, 18×2+5 is the only one left.</p>

<h2>Mathler daily archive</h2>
<p>Our past daily puzzles stay playable here. Archive puzzles count towards your stats; only today's puzzle extends your streak.</p>
{game_archive(datetime.date(2026, 12, 2), "/mathler-unlimited/")}

<h2>Frequently asked questions</h2>
{faq_html(mfaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by Mathler or its makers. "Mathler" is used only to describe the puzzle style. Every puzzle on this page is created by our own code.</p>
"""
    page("/mathler-unlimited/", "Mathler Unlimited – Free Mathler Game, Easy to Expert",
         "Play Mathler unlimited for free: find the calculation that hits the target in six tries. Easy 5-square to Expert 8-square puzzles, a daily and an archive.",
         body, f'<script src="/assets/nerdle-core.js?v={V}"></script>\n<script src="/assets/mathler-core.js?v={V}"></script>\n<script src="/assets/mathler.js?v={V}"></script>', [mgame_schema, faq_schema(mfaqs)])

    # ---------- Mathler solver ----------
    msfaqs = [
        ("How do I get help with today's Mathler?", "Type the target number from your game, keep 6 squares selected (or choose 5), enter the first calculation you guessed and press Add guess. Tap each square until its colour matches your game and press Find the answer. Add more guesses the same way to narrow it down."),
        ("What does \"best next guess\" mean?", "Of all the calculations that still fit, it is the one that splits the rest into the smallest groups whatever colours come back – usually leaving one or two possibilities."),
        ("Why does it say no answer fits?", "Usually a square has the wrong colour, the target was typed wrongly, or the guess differs from the one in your game. One wrong orange is enough to rule out everything."),
        ("Which calculations does the solver check?", "Every calculation of the chosen length that equals your target: digits and + − × ÷, no leading zeros, no minus sign in front of a number, whole-number division only and the usual order of operations. It builds the list in your browser."),
        ("Can the solver give me today's Mathler answer?", "Yes, from your own game. We do not publish the official daily answer, but if you type today's target and the guesses you have already made with their colours, the solver usually narrows it down to one calculation after one or two guesses and shows it as the answer."),
        ("Does it work for Easy Mathler?", "Yes. Choose 5 squares (easy) under Length, type the target and your guesses, and press Find the answer. Five-square targets have far fewer possible calculations, so one guess is often enough."),
        ("Which lengths are supported?", "5 and 6 squares. Six squares is the classic size; five is the short easy format."),
        ("Can I get a Mathler hint instead of the answer?", "Yes. After you press Find the answer, press <em>Just a hint, please</em>. The first hint tells you which signs every remaining answer uses; each further press reveals one square that is the same in every remaining answer. The answer itself stays hidden until you open the list."),
        ("Why does the list show answers that look almost the same?", "Because 12×3+5 and 3×12+5 are different strings of squares with the same value. Many target-number games accept such swapped answers as correct, so when only swapped versions are left you have practically solved today's puzzle."),
        ("Is my game sent anywhere?", "No. Everything runs in your browser and nothing you type is uploaded or stored."),
    ]
    body = """
<h1>Mathler Solver – Get Today's Mathler Answer From Your Target and Clues</h1>
<div class="stuck"><strong>Stuck on today's Mathler?</strong> Enter your target and colour clues below and get the answer in seconds – or press <em>Just a hint, please</em> for a spoiler-free nudge. Free, works for the 5-square Easy Mathler format too, no sign-up.</div>
<form id="msolver" class="card" autocomplete="off" style="--nl:6">
  <label>Target: <input name="target" inputmode="numeric" maxlength="5" placeholder="e.g. 41" style="font:inherit;padding:6px 10px;border:1px solid var(--line);border-radius:8px;width:6em;background:var(--card);color:var(--ink)"></label>
  <label>Length:
    <select name="len"><option value="5">5 squares (easy)</option><option value="6" selected>6 squares (classic)</option></select>
  </label>
  <p><label>Your guess: <input name="guess" inputmode="text" maxlength="10" placeholder="e.g. 21+4*5" style="font:inherit;padding:6px 10px;border:1px solid var(--line);border-radius:8px;width:12em;background:var(--card);color:var(--ink)"></label>
  <button class="btn" type="submit">Add guess</button></p>
  <div class="nsrows"></div>
  <p style="font-size:.9rem;color:var(--muted)">Tap a square to change its colour: grey → orange → green. Use * or x for ×, / for ÷.</p>
  <button class="btn primary" type="button" data-solve>Find the answer</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="msolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on today's Mathler? Get the answer in three steps</h2>
<ol>
<li><strong>Type the target</strong> shown in your game and pick the length – 6 squares is the classic size.</li>
<li><strong>Add your guesses.</strong> Type each calculation you played, press Add guess, then tap its squares until the colours match your game.</li>
<li><strong>Press Find the answer.</strong> You see how many calculations are still possible, the best one to play next and the full list. When only one is left, it is shown as the answer.</li>
</ol>

<h2>How the solver works</h2>
<p>A 6-square calculation can only be written in about a million ways, and only a few hundred to a few thousand of them equal any given target – for 41 there are 1,428. The solver writes out all of them in a background thread, so the page never freezes, and replays your guesses against each one: if this calculation were the answer, would your guess have shown exactly the colours you entered? Anything that would not is removed.</p>
<p>To choose a next guess it groups the remaining calculations by the colours each guess would produce and picks the guess with the smallest groups. In our tests on our own puzzles this reaches the answer in at most three guesses on 5- and 6-square boards.</p>
<p>Colours follow the usual rule: greens are matched first, and a repeated character only gets as many oranges as there are unmatched copies in the answer.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em>. The target is 41 and the first guess <strong>21+4×5</strong> showed the final 5 green, the 4 grey and everything else orange. Of 1,428 calculations that make 41, only three survive: 12×3+5, 18×2+5 and 3×12+5. Since swapped answers are accepted in most target-number games, there are really just two choices left.</p>

<h2>Mathler hints for today: a nudge, not the answer</h2>
<p>Many players only want a push in the right direction. After your clues are in, the solver looks at <em>every</em> calculation that still fits and only tells you what is true for all of them, so a hint never gives away more than you ask for:</p>
<ol>
<li><strong>Signs first.</strong> The first hint names the signs every remaining answer uses – for example "the answer uses × and +". That alone often tells you the shape of the calculation.</li>
<li><strong>Then single squares.</strong> Each further press reveals one square that is identical in all remaining answers, such as "square 5 is +". Squares you already have in green are skipped.</li>
<li><strong>Then your own move.</strong> When no safe hint is left, the best next guess or the list of possible answers is one click away.</li>
</ol>
<p>In the worked example above (target 41, first guess 21+4×5), the first hint says the answer uses × and +, and the second shows that square 5 is +. With the green 5 already in square 6, you know the answer ends in +5 and the first four squares must make 36 – enough to find 12×3 yourself.</p>

<h2>Learn to solve without help</h2>
<p>Split the target into a product plus a small correction, open with a guess that repeats nothing, and fix the position of the signs early. You can practise exactly that on endless fresh targets in <a href="/mathler-unlimited/">Mathler Unlimited</a>. If you prefer finding a complete equation, try the <a href="/nerdle-solver/">Nerdle solver</a> instead, or the <a href="/digits-solver/">Digits solver</a> when you have numbers and a target but no colour clues.</p>

<h2>FAQ</h2>
""" + faq_html(msfaqs) + """
<p class="disclaimer">Unofficial tool. Not affiliated with Mathler or its makers. The solver runs entirely in your browser; your guesses are not sent anywhere.</p>
"""
    page("/mathler-solver/", "Today's Mathler Answer & Hints – Free Mathler Solver",
         "Stuck on today's Mathler? Type the target and your colour clues to get a spoiler-free hint or the answer in seconds. Free, Easy Mathler too, no sign-up.",
         body, f'<script src="/assets/nerdle-core.js?v={V}"></script>\n<script src="/assets/mathler-core.js?v={V}"></script>\n<script src="/assets/mathler-solver.js?v={V}"></script>',
         [faq_schema(msfaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Mathler Solver",
          "url": DOMAIN + "/mathler-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Digits unlimited ----------
    dfaqs2 = [
        ("What is Digits Unlimited?", "Digits Unlimited is a free, unofficial practice version of the Digits-style numbers puzzle. You get six numbers and a target, and you combine the numbers two at a time with +, −, × and ÷ until one of them equals the target. Every puzzle is made by our own generator, so you can play as many as you like."),
        ("How many Digits games can I play in a day?", "As many as you like. The original Digits game gave one set of puzzles per day; here every New puzzle press builds a fresh one, on any of the four levels, so the Digits game is truly unlimited. The Daily puzzle is extra: one shared board a day with a streak, if you want that routine too."),
        ("Is this the New York Times Digits game?", "No. The New York Times tested a daily maths game called Digits in 2023 and later retired it. Unlimited Dailies is an independent website with no connection to The New York Times; we only use the general idea of reaching a target from a handful of numbers. The puzzles, design and text here are our own."),
        ("Do I have to use all six numbers?", "No. Each number can be used at most once, but you can stop as soon as any tile shows the target. Many puzzles can be solved with three or four of the six numbers."),
        ("Which calculations are allowed?", "Any two numbers can be added or multiplied. Subtraction is allowed when the result stays positive, and division only when it comes out as a whole number. The result replaces the second number you tapped, so you can keep building on it."),
        ("Is every puzzle solvable?", "Yes. Before a puzzle is shown, our solver checks that the target can be made exactly, and that it needs at least two steps on Easy, three on Medium, Hard and the Daily, and four on Expert, so no level is solved by accident."),
        ("What is the difference between the levels?", "Easy targets are between 20 and 99, Medium between 100 and 249, Hard between 200 and 499 and Expert between 300 and 999 with less friendly large numbers. The Daily puzzle has a target between 100 and 399 and is the same for everyone each day."),
        ("What does the Hint button do?", "It works out a shortest route from the numbers you have left and shows only the next step. If your earlier steps made the target impossible, it tells you to undo instead. Hints are counted in the result you share."),
        ("Is there a Digits solver?", "Yes. In the <a href=\"/digits-solver/\">Digits solver</a> you type any six numbers and a target, and it shows the shortest calculation it can find – or the closest possible number when the target cannot be reached."),
        ("Can I play on my phone?", "Yes. The game works in any modern browser on phone, tablet or computer with no app, account or download. Your stats and streak are kept only on your own device."),
        ("Can I play the Digits game unlimited times?", "Yes. Press New puzzle as often as you like on any level – there is no daily limit, no lives and no waiting. The Daily button gives one shared puzzle per day, and every earlier daily stays playable in the archive below the game."),
        ("Is Digits good for kids and classrooms?", "Yes. Easy targets (20–99) suit confident primary-school pupils who know their times tables, while Medium and Hard practise three-digit arithmetic for older students. Because there is no timer pressure and Undo is free, children can try ideas aloud and compare different routes to the same target."),
    ]
    dgame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Digits Unlimited", "url": DOMAIN + "/digits-unlimited/",
        "description": "Free unlimited Digits-style numbers puzzles: combine six numbers with + − × ÷ to reach the target. Four levels and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Math puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    dgame = """
<div id="dgame" data-default="easy">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <p class="mtarget">Target: <strong data-target>?</strong></p>
  <div class="dtiles" aria-label="Your numbers"></div>
  <div class="dops" role="group" aria-label="Signs"><button type="button" data-op="+" aria-label="plus">+</button><button type="button" data-op="-" aria-label="minus">−</button><button type="button" data-op="*" aria-label="times">×</button><button type="button" data-op="/" aria-label="divided by">÷</button></div>
  <p class="game-msg" aria-live="polite"></p>
  <ol class="dlog" aria-label="Your steps"></ol>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">🎯 Target reached!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/mathler-unlimited/">Mathler Unlimited</a> – find the calculation for a target – <a href="/nerdle-unlimited/">Nerdle Unlimited</a> or <a href="/sumbreak-unlimited/">Sumbreak Unlimited</a>.</p>
  </div>
</div>
"""
    body = f"""
<h1>Digits Unlimited – Free Numbers Game: Reach the Target With + − × ÷</h1>
<p class="lead">Free, unlimited, no sign-up. Six numbers, one target: combine them two at a time until you hit it exactly – endless new puzzles, four levels and a free daily.</p>
{dgame}
<div class="ad-slot"></div>

<h2>How to play Digits</h2>
<ol>
<li><strong>Look at the target</strong> above the six round number tiles – for example 196.</li>
<li><strong>Tap a number, a sign, then a second number.</strong> Tapping 7, + and 15 replaces the 15 with 22 and empties the 7's spot.</li>
<li><strong>Keep combining.</strong> Use each number once at most. Subtraction must stay positive and division must come out whole.</li>
<li><strong>Win when any tile shows the target.</strong> You do not need to use every number. Made a wrong turn? Undo takes back one step.</li>
</ol>
<p>Stuck on a numbers puzzle somewhere else? Type its numbers into the <a href="/digits-solver/">Digits solver</a> and see the shortest way to the target.</p>

<h2>Why play unlimited Digits puzzles?</h2>
<p>A target-from-six-numbers puzzle is one of the best quick workouts for mental arithmetic: in two or three minutes you estimate, multiply, look for factors and correct small differences. With a single puzzle a day you never build real speed. Here you can play one puzzle after another, start with two-digit targets on Easy and climb to three-digit targets on Expert that need four or more steps. Teachers and parents use this kind of puzzle as a warm-up because it rewards number sense, not memorised facts – there is usually more than one route to the answer.</p>

<h2>Digits levels at a glance</h2>
<p>All levels use the same six-number rules; the target grows and the shortest route gets longer as you move up. Our solver checks every puzzle before you see it.</p>
<table>
<thead><tr><th>Level</th><th>Target range</th><th>Shortest route</th><th>Good for</th></tr></thead>
<tbody>
<tr><td>Easy</td><td>20–99</td><td>2+ steps</td><td>Warm-ups, younger players</td></tr>
<tr><td>Medium</td><td>100–249</td><td>3+ steps</td><td>Everyday practice</td></tr>
<tr><td>Daily</td><td>100–399</td><td>3+ steps</td><td>One shared puzzle a day</td></tr>
<tr><td>Hard</td><td>200–499</td><td>3+ steps</td><td>Building speed</td></tr>
<tr><td>Expert</td><td>300–999</td><td>4+ steps</td><td>Awkward large numbers</td></tr>
</tbody>
</table>
<p>If Medium starts to feel routine, try Hard with a self-imposed rule: plan the whole route before your first tap. For a different kind of number puzzle where you guess a hidden calculation from colour clues, play <a href="/mathler-unlimited/">Mathler Unlimited</a>, or crack a whole hidden equation with the <a href="/nerdle-solver/">Nerdle solver</a>.</p>

<h2>Features</h2>
<ul>
<li><strong>Unlimited puzzles</strong> on four levels – Easy, Medium, Hard and Expert – each with a number you can share.</li>
<li><strong>Every puzzle checked by our solver</strong>, so the target can always be reached exactly and no level is solved in one lucky step.</li>
<li><strong>Daily Digits puzzle</strong> of our own, the same for everyone, with a streak and an archive of every past daily.</li>
<li><strong>Undo, restart and a hint</strong> that shows only the next step of a shortest solution.</li>
<li><strong>Share your result</strong> as a row of sign emojis with your time – the numbers stay a secret.</li>
<li>Works on phone and desktop, fast, no sign-up; stats stay on your device.</li>
</ul>

<h2>Strategy: how to reach the target faster</h2>
<h3>1. Find the nearest multiple</h3>
<p>Most targets are a product plus or minus something small. For 196, look for numbers that multiply close to it: 9 × 22 = 198, 20 × 10 = 200, 15 × 13 = 195. Once you are within a few, the small numbers you still have can fix the difference.</p>
<h3>2. Build the factor you need</h3>
<p>If no single tile gives the right multiplier, make one. With 7 and 15 you can make 22; with 9 and 2 you can make 11 or 18. Building one useful factor is often the whole puzzle.</p>
<h3>3. Keep the small numbers for the end</h3>
<p>Ones, twos and threes are the best correction tools. Spend the big numbers on multiplication first and save the small ones to add or subtract at the last step.</p>
<h3>4. Work backwards from the target</h3>
<p>Ask what the last step could be. If the target is 252 and you have a 9, is 252 ÷ 9 = 28 something you can make? Dividing the target by a tile you hold often reveals a much easier sub-target.</p>
<h3>5. Use Undo freely</h3>
<p>Because every step is reversible, trying an idea costs nothing. Strong players test two or three routes quickly instead of planning the whole solution in their head.</p>

<h2>Worked example</h2>
<p>Medium puzzle #1 gives <strong>15, 10, 2, 9, 9, 7</strong> and the target <strong>196</strong>. The nearest easy product is 9 × 22 = 198, which is just 2 too many – and there is a 2 among the numbers. So the plan is: make 22, multiply by 9, subtract 2. Step 1: 7 + 15 = 22. Step 2: 9 × 22 = 198. Step 3: 198 − 2 = 196. Three steps, and the 10 and the second 9 were never needed. Other routes exist too – for example 10 × 20 would also work if you could make 20 and 4 – which is what makes this puzzle style so replayable.</p>

<h2>Digits daily archive</h2>
<p>Past daily puzzles stay playable here. Archive puzzles count towards your stats; only today's puzzle extends your streak.</p>
{game_archive(datetime.date(2026, 12, 3), "/digits-unlimited/")}

<h2>Frequently asked questions</h2>
{faq_html(dfaqs2)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by The New York Times Company. "Digits" is used only to describe the puzzle style. Every puzzle on this page is created by our own code.</p>
"""
    page("/digits-unlimited/", "Digits Game Unlimited – Free Online Math Puzzle, 4 Levels",
         "Play the Digits game unlimited and free in your browser: combine six numbers with + − × ÷ to hit the target. Easy to Expert, a daily, hints, no sign-up.",
         body, f'<script src="/assets/digits-core.js?v={V}"></script>\n<script src="/assets/digits.js?v={V}"></script>', [dgame_schema, faq_schema(dfaqs2)])

    # ---------- Digits solver ----------
    dsfaqs = [
        ("How do I solve today's Digits-style puzzle?", "Type the six numbers from your puzzle, separated by spaces or commas, and the target, then press Solve. The solver shows the shortest list of steps it found, one calculation per line, so you can copy them into your game."),
        ("What if the target cannot be reached?", "Then the solver says so and shows the closest number you can make and how. In games that give stars or points for getting close, that is the best answer available."),
        ("Does it follow the usual rules?", "Yes. Each number is used at most once, subtraction must stay positive, division must be exact and only whole numbers are produced – the same rules as our <a href=\"/digits-unlimited/\">Digits Unlimited</a> game and most target-number puzzles."),
        ("How many numbers can I enter?", "From two to six numbers, each up to 9999, and a target up to 99999. Six numbers is the usual size."),
        ("Is it fast?", "Usually it answers in well under a second. It searches short solutions first and runs in a background thread, so the page never freezes; very large searches stop after eight seconds with the closest result."),
        ("Is my puzzle sent anywhere?", "No. The search runs entirely in your browser and nothing you type is uploaded or stored."),
        ("Can I get a hint instead of the whole answer?", "Yes. Press <em>Hint: first step</em> instead of Solve. You see only the first calculation and how many steps are left, so you can finish the puzzle yourself. Press <em>Show all steps</em> whenever you want the rest."),
        ("Does it work for the New York Times Digits puzzles?", "It works for any puzzle with the same rules: a handful of numbers, a target, and + − × ÷ with whole, positive results. The original Digits beta ended in 2023, so today the solver is mainly used for archived puzzles, number rounds in quiz shows, classroom challenges and our own <a href=\"/digits-unlimited/\">Digits Unlimited</a> boards."),
    ]
    body = """
<h1>Digits Solver – Find the Answer to Any Target Numbers Puzzle</h1>
<p class="lead">Free, instant, no sign-up. Enter your six numbers and the target. The solver finds the shortest way to make it with + − × ÷ – or the closest number if it cannot be made. Want to finish it yourself? Ask for just the first step.</p>
<form id="dsolver" class="card" autocomplete="off">
  <p><label>Your numbers: <input name="nums" inputmode="numeric" placeholder="e.g. 3 5 9 10 15 20" style="font:inherit;padding:6px 10px;border:1px solid var(--line);border-radius:8px;width:14em;max-width:100%;background:var(--card);color:var(--ink)"></label></p>
  <p><label>Target: <input name="target" inputmode="numeric" maxlength="5" placeholder="e.g. 254" style="font:inherit;padding:6px 10px;border:1px solid var(--line);border-radius:8px;width:6em;background:var(--card);color:var(--ink)"></label></p>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="submit" data-hint>Hint: first step</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="dsolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on today's Digits? Get the answer in two steps</h2>
<ol>
<li><strong>Type the numbers</strong> from your puzzle in any order, separated by spaces or commas.</li>
<li><strong>Type the target and press Solve.</strong> You get a numbered list of calculations such as "3 × 5 = 15". Do them in order in your game and the last one lands on the target.</li>
</ol>
<p>Want to check your own idea instead? Work out the first step yourself, then enter the numbers you have left – the solver tells you whether the target is still reachable from there.</p>

<h2>How the solver works</h2>
<p>The solver tries every pair of numbers with every allowed sign, replaces the pair with the result and repeats. It looks for one-step answers first, then two-step answers, and so on, so the first solution it finds is also one of the shortest. Sets of numbers it has already examined are remembered and skipped, which cuts millions of combinations down to a few thousand. Because addition and multiplication do not depend on order, it only tries those once per pair, and it never multiplies or divides by 1 because that changes nothing.</p>
<p>While searching it also keeps the number that came closest to the target. If no exact answer exists, that closest value and its steps are shown instead.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em>: the numbers are 3, 5, 9, 10, 15 and 20 and the target is 254. No two-step or three-step route works, but there is a four-step one: 3 × 5 = 15, then 9 + 20 = 29, then 15 × 15 = 225, and finally 29 + 225 = 254. Notice the trick – the solver made a second 15 so it could square it, then added the 29 it had built on the side. That "build two parts, then join them" pattern solves a lot of hard targets.</p>

<h2>When the target cannot be reached</h2>
<p>Not every set of numbers can make every target. Try the numbers 2, 3, 5, 7, 11 and 13 with the target 30031: even multiplying all six together only gives 30030, and nothing gets closer. In that case the solver says the target cannot be made exactly and shows the closest value with its steps – here 30030, just one away. If a puzzle you are sure is solvable gets this answer, check for a typo first: one wrong number is the usual cause.</p>

<h2>Digits hints: get unstuck without spoiling it</h2>
<p>The <em>Hint: first step</em> button is made for players who want to keep the satisfaction of solving. It shows the first calculation of the shortest route and how many steps remain. Often that one step is enough: once you see which two numbers belong together, the rest of the route becomes obvious. You can also make your own first move, enter the numbers you have left, and ask for a hint from that position – the solver will tell you whether your move still leads to the target.</p>

<h2>Get better without the solver</h2>
<p>Look for the multiple nearest the target, build the factor you are missing, and keep small numbers for the final correction. You can practise those habits on endless fresh puzzles in <a href="/digits-unlimited/">Digits Unlimited</a>. If you like target-number puzzles with colour clues instead, try the <a href="/mathler-solver/">Mathler solver</a>, or the <a href="/nerdle-solver/">Nerdle solver</a> when you need to find a whole equation from colour clues. Merging equal numbers instead? The <a href="/sumbreak-solver/">Sumbreak solver</a> shows the right order of merges.</p>

<h2>FAQ</h2>
""" + faq_html(dsfaqs) + """
<p class="disclaimer">Unofficial tool. Not affiliated with The New York Times Company. The solver runs entirely in your browser; your numbers are not sent anywhere.</p>
"""
    page("/digits-solver/", "Digits Solver – Free, Instant Answer, Step by Step",
         "Free Digits solver: enter your six numbers and the target and get the shortest step-by-step answer instantly, or the closest number. No sign-up needed.",
         body, f'<script src="/assets/digits-core.js?v={V}"></script>\n<script src="/assets/digits-solver.js?v={V}"></script>',
         [faq_schema(dsfaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Digits Solver",
          "url": DOMAIN + "/digits-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Sumplete unlimited ----------
    spfaqs = [
        ("What is Sumplete Unlimited?", "Sumplete Unlimited is a free, unofficial practice version of the Sumplete-style number puzzle. You get a square grid of numbers with a total beside every row and below every column, and you cross out numbers until each row and column adds up to its total. Every grid is made by our own generator, so you can play as many as you like."),
        ("How do I play Sumplete?", "Tap a number once to cross it out and tap it again to circle it as a number you are sure stays. A third tap clears it. The totals turn green as soon as the numbers you have not crossed out add up to them. When every row and column total is green, the puzzle is solved."),
        ("Does every puzzle have exactly one answer?", "Yes. Before a grid is shown, our solver tries every possible way of crossing out numbers and only keeps the grid if exactly one way matches all the totals. That means every puzzle can be solved by reasoning, without guessing."),
        ("What is the difference between the levels?", "Easy is a 4×4 grid, Medium 5×5 and Hard 6×6, all with numbers from 1 to 9. Expert is a 7×7 grid with numbers up to 19, so the sums are bigger and there are many more combinations to consider. The Daily puzzle is a 5×5 grid that is the same for everyone each day."),
        ("What does circling a number do?", "Circling is just a note for yourself: it marks a number you have proved must stay. It does not change the sums, because a number that is not crossed out always counts. Circles help you keep track on bigger grids."),
        ("What does the Hint button do?", "It fixes the first number that you marked the wrong way. If nothing is wrong, it crosses out or circles the next number for you and tells you which one it was. Hints are counted in the result you share."),
        ("Is there a daily Sumplete puzzle?", "Yes. Press Daily above the grid to get the Sumplete daily puzzle: one 5×5 grid that is the same for every player on the same date, with a new one every day. Solving it on consecutive days builds your streak. When you want more, the other levels give you a fresh grid every time, so you never run out of Sumplete puzzles."),
        ("Which Sumplete grid size should I start with?", "Start with Easy (4×4). Once you solve those in under a minute, move to Medium (5×5, the same size as the daily grid), then Hard (6×6). Expert (7×7 with numbers up to 19) is for when the smaller grids feel automatic."),
        ("Is there a Sumplete solver?", "Yes. In the <a href=\"/sumplete-solver/\">Sumplete solver</a> you type the numbers and totals of any grid from 2×2 to 8×8, and it shows which numbers to cross out."),
        ("Is this the official Sumplete game?", "No. Unlimited Dailies is an independent website and is not connected to the makers of Sumplete. We only use the general rule of crossing out numbers to match row and column totals; the puzzles, design and text here are our own."),
        ("Can I play on my phone?", "Yes. The game works in any modern browser on a phone, tablet or computer with no app, account or download. Your stats and daily streak are kept only on your own device."),
    ]
    spgame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Sumplete Unlimited", "url": DOMAIN + "/sumplete-unlimited/",
        "description": "Free unlimited Sumplete-style puzzles: cross out numbers until every row and column matches its total. Four levels and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Math puzzle", "Logic puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    spgame = """
<div id="sgame" data-default="easy">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="sgrid" aria-label="Number grid with row and column totals"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">✅ Grid balanced!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/nonogram-unlimited/">Nonogram Unlimited</a> – fill squares to match the clues – <a href="/digits-unlimited/">Digits Unlimited</a> or <a href="/mini-sudoku-unlimited/">Mini Sudoku Unlimited</a>.</p>
  </div>
</div>
"""
    body = f"""
<h1>Sumplete Unlimited – Free Sumplete Game Online, Endless Grids</h1>
<p class="lead">Free, unlimited, no sign-up: cross out numbers until every row and column adds up to its total. Endless new grids from 4×4 to 7×7 – or press <strong>Daily</strong> for today's Sumplete daily grid.</p>
{spgame}
<div class="ad-slot"></div>

<h2>How to play Sumplete</h2>
<ol>
<li><strong>Read the totals.</strong> The number at the end of each row and below each column is the sum that row or column must reach.</li>
<li><strong>Cross out numbers that do not belong.</strong> Tap a number once to cross it out. Everything you do not cross out counts towards the sums.</li>
<li><strong>Circle the numbers you are sure about.</strong> Tap again to circle a number that must stay; a third tap clears it. Circles are only notes for you.</li>
<li><strong>Balance the whole grid.</strong> A total turns green when its row or column adds up. When all of them are green, you win.</li>
</ol>
<p>Already playing a Sumplete grid somewhere else and stuck? Type it into the <a href="/sumplete-solver/">Sumplete solver</a> to see which numbers go. For number puzzles where equal tiles merge, the <a href="/sumbreak-solver/">Sumbreak solver</a> gives a hint for any board, and <a href="/mathler-unlimited/">Mathler Unlimited</a> trains the same mental maths with a target number.</p>

<h2>Sumplete daily puzzle and grid sizes</h2>
<p>Want one grid a day instead of endless practice? The <strong>Daily</strong> button above the board loads our Sumplete daily puzzle: a 5×5 grid that is the same for every player on the same date. Solve it on consecutive days to build a streak, and replay any day you missed from the archive further down. The other buttons give you a fresh grid every time you press <em>New puzzle</em>:</p>
<div class="tbl"><table>
<thead><tr><th>Level</th><th>Grid</th><th>Numbers</th><th>Good for</th></tr></thead>
<tbody>
<tr><td>Easy</td><td>Sumplete 4×4</td><td>1–9</td><td>Learning the rules</td></tr>
<tr><td>Medium</td><td>5×5</td><td>1–9</td><td>The same size as the daily grid</td></tr>
<tr><td>Hard</td><td>Sumplete 6×6</td><td>1–9</td><td>Practising combinations and parity</td></tr>
<tr><td>Expert</td><td>Sumplete 7×7</td><td>1–19</td><td>Big sums and many options per row</td></tr>
</tbody>
</table></div>
<p>Every grid, on every level, has exactly one answer. If you are stuck on a 7×7 grid from somewhere else, enter it in the <a href="/sumplete-solver/">Sumplete solver</a> to see which numbers to cross out.</p>

<h2>Why play unlimited Sumplete?</h2>
<p>Sumplete looks like simple addition, but every grid is really a small logic puzzle: each row has several ways to reach its total, and only one of them also fits every column. Solving one grid a day is a nice habit; solving ten in a row is how you start to see the patterns – which numbers are too big to stay, which pairs always go together, which columns are already finished. Here there is no daily limit. Start on the 4×4 Easy grids, move up when they take under a minute, and try Expert when you want sums in the fifties and numbers up to 19. It is also a handy addition warm-up for students, because it trains quick mental sums and checking without feeling like a worksheet.</p>

<h2>Features</h2>
<ul>
<li><strong>Unlimited grids</strong> on four levels – Easy 4×4, Medium 5×5, Hard 6×6 and Expert 7×7 – each with a number you can share.</li>
<li><strong>Exactly one answer per grid</strong>, checked by our own solver before you see it, so logic always works and guessing is never needed.</li>
<li><strong>A daily Sumplete-style puzzle</strong> of our own, the same for everyone, with a streak and an archive of past dailies.</li>
<li><strong>Live totals</strong> that turn green when a row or column is right, plus undo, restart and a hint that fixes your first mistake.</li>
<li><strong>Share your result</strong> with your time and grid size – no answers are given away.</li>
<li>Works on phone and desktop, loads fast, no sign-up; stats stay on your device.</li>
</ul>

<h2>Sumplete strategy: tips that solve most grids</h2>
<h3>1. Start with the tightest row or column</h3>
<p>Compare each total with the sum of all numbers in that line. If a row of 7, 2 and 5 has a total of 12, the difference is 2 – so exactly the numbers adding to 2 must be crossed out, and here that can only be the 2. Lines where the difference is small or equal to a single number are the easiest place to begin.</p>
<h3>2. Cross out anything bigger than the gap it would leave</h3>
<p>If a column total is 9 and the column holds a 13 (on Expert), the 13 can never stay. In the same way, a number larger than the whole total of its row is always crossed out. Clearing these first makes the remaining combinations much shorter.</p>
<h3>3. Count the combinations, then check the crossing line</h3>
<p>When a row has two or three possible ways to reach its total, write them down mentally and test each against the columns the numbers sit in. Usually only one option leaves every column still reachable. The cell where the options disagree is the one to look at next.</p>
<h3>4. Use parity</h3>
<p>If a row's total is odd, the numbers you keep must contain an odd count of odd numbers. That simple even/odd check often rules out half the options on big grids.</p>
<h3>5. Circle as you prove</h3>
<p>On 6×6 and 7×7 grids it is easy to forget why you decided a number must stay. Circle it the moment you are sure. Then, when a row's circled numbers already reach the total, every other number in that row can be crossed out at once.</p>

<h2>Worked example</h2>
<p>Medium puzzle #1 starts with the top row <strong>7 9 3 6 3</strong> and a row total of <strong>25</strong>. The whole row adds to 28, so numbers worth exactly 3 must go – one of the two 3s. Now look at row 4: <strong>2 5 2 5 9</strong> with a total of only <strong>7</strong>. The 9 is bigger than 7, so it is crossed out at once, and the kept numbers must be a 2 and a 5. The fourth column (6, 5, 8, 5, 1) must reach 20; its numbers add to 25, so a 5 has to go – and testing both 5s against their rows shows that the one in row 4 is the one to cross out. Keep chaining like this – row gap, column check, cross or circle – and the whole grid falls into place without a single guess.</p>

<h2>Sumplete daily archive</h2>
<p>Past daily puzzles stay playable here. Archive puzzles count towards your stats; only today's puzzle extends your streak.</p>
{game_archive(datetime.date(2026, 12, 4), "/sumplete-unlimited/")}

<h2>Frequently asked questions</h2>
{faq_html(spfaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by the makers of Sumplete. "Sumplete" is used only to describe the puzzle style. Every puzzle on this page is created by our own code.</p>
"""
    page("/sumplete-unlimited/", "Sumplete Unlimited & Daily – Free Online Sumplete Game",
         "Play Sumplete unlimited plus a free Sumplete daily grid: cross out numbers so every row and column hits its total. 4×4 to 7×7, hints, no sign-up.",
         body, f'<script src="/assets/sumplete-core.js?v={V}"></script>\n<script src="/assets/sumplete.js?v={V}"></script>', [spgame_schema, faq_schema(spfaqs)])

    # ---------- Sumplete solver ----------
    spsfaqs = [
        ("How do I solve today's Sumplete puzzle?", "Choose the grid size, type every number of your grid, the total at the end of each row and the total below each column, then press Solve. The numbers to cross out are shown struck through and listed by row and column."),
        ("What if the solver says there is no answer?", "Then no set of crossed-out numbers can match all the totals you typed. Almost always that means one number or total was typed wrong – check the row and column it reports as you compare with your game."),
        ("What if a grid has more than one answer?", "Well-made Sumplete grids have exactly one answer, and the solver tells you when that is the case. If your grid has several, it shows one of them and says so."),
        ("Which grid sizes are supported?", "Any square grid from 2×2 to 8×8, with numbers and totals from 1 to 999. That covers the usual 3×3 to 7×7 Sumplete-style grids and bigger custom ones."),
        ("Is my grid sent anywhere?", "No. The solver runs completely in your browser. Nothing you type is uploaded or stored."),
    ]
    body = """
<h1>Sumplete Solver – Find Which Numbers to Cross Out</h1>
<p class="lead">Type your grid and its row and column totals. The solver finds which numbers to delete – and tells you if the answer is unique.</p>
<form id="spsolver" class="card" autocomplete="off">
  <p><label>Grid size: <select name="size" style="font:inherit;padding:4px 8px;border:1px solid var(--line);border-radius:8px;background:var(--card);color:var(--ink)"><option value="3">3×3</option><option value="4">4×4</option><option value="5" selected>5×5</option><option value="6">6×6</option><option value="7">7×7</option><option value="8">8×8</option><option value="2">2×2</option></select></label></p>
  <div class="sgrid" aria-label="Your grid: numbers, row totals on the right, column totals at the bottom"></div>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="spsolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on today's Sumplete? Get the answer in three steps</h2>
<ol>
<li><strong>Pick the grid size</strong> of your puzzle.</li>
<li><strong>Type the numbers row by row.</strong> The last box of each row is that row's total; the bottom row of boxes holds the column totals.</li>
<li><strong>Press Solve.</strong> Numbers to cross out are struck through, the ones that stay get a green ring, and a list below names each one by row and column.</li>
</ol>
<p>Want only a nudge? Look at a single row in the answer, cross those numbers out in your game, and solve the rest yourself.</p>

<h2>How the solver works</h2>
<p>For every row, the solver first lists each way of keeping numbers that reaches the row total – on a 5×5 grid that is at most 32 options per row, usually far fewer. It then builds the grid row by row, choosing one option per row, and keeps a running count of what each column still needs. As soon as a column would go below zero, or would need more than the numbers left beneath it can give, that branch is dropped. This pruning makes even 8×8 grids solve in a few milliseconds. The search does not stop at the first answer: it looks for a second one, which is how it can tell you whether your puzzle's answer is unique.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to fill a 4×4 grid. Row 1 is <strong>1 5 3 8</strong> with a total of 6. The 8 is already too big, and among 1, 5 and 3 only 1 + 5 makes 6, so the 3 and the 8 are crossed out. Row 3, <strong>9 3 5 6</strong>, has a total of 23 – exactly the sum of all four numbers – so nothing there is crossed out. In row 2, <strong>3 6 3 7</strong> must reach 13: that could be 6 + 7 or 3 + 3 + 7. The second column decides it: 5 + 6 + 3 + 8 = 22 but the total is 16, so a 6 must go, and the 6 in row 2 is the only one. Row 4, <strong>8 8 4 4</strong> with total 16, must lose 8 – either one 8 or both 4s – and the first column (1 + 3 + 9 + 8 = 21, total 13) shows it is the first 8. Four rows, four quick deductions – the solver confirms this is the only answer.</p>

<h2>Practise without the solver</h2>
<p>The fastest way to need the solver less is to play lots of small grids: the gap between a row's sum and its total tells you most of what you need. You can play endless grids with exactly one answer each in <a href="/sumplete-unlimited/">Sumplete Unlimited</a>. If you like number logic with merging tiles instead, try the <a href="/sumbreak-solver/">Sumbreak solver</a>, or the <a href="/digits-solver/">Digits solver</a> for reach-the-target puzzles.</p>

<h2>FAQ</h2>
""" + faq_html(spsfaqs) + """
<p class="disclaimer">Unofficial tool. Not affiliated with the makers of Sumplete. The solver runs entirely in your browser; your grid is not sent anywhere.</p>
"""
    page("/sumplete-solver/", "Sumplete Solver – Today's Sumplete Answer in Seconds",
         "Free Sumplete solver: enter your grid with its row and column totals to see which numbers to cross out, from 2×2 to 8×8, and whether it is unique.",
         body, f'<script src="/assets/sumplete-core.js?v={V}"></script>\n<script src="/assets/sumplete-solver.js?v={V}"></script>',
         [faq_schema(spsfaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Sumplete Solver",
          "url": DOMAIN + "/sumplete-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Nonogram unlimited ----------
    ngfaqs = [
        ("What is Nonogram Unlimited?", "Nonogram Unlimited is a free page where you can play as many nonogram puzzles as you like. A nonogram is a grid with numbers beside every row and above every column; the numbers tell you how many squares in that line are filled and in which groups. Fill the right squares and a pattern appears. Every grid here is made by our own generator."),
        ("How do you play a nonogram?", "Each number is a block of filled squares in a row or column, in the order shown, with at least one empty square between blocks. A clue of 3 1 means a block of three, a gap, then a single square. Use the clues of rows and columns together to work out which squares must be filled and which must stay empty."),
        ("Does every nonogram here have only one answer?", "Yes. Before a grid is shown, our solver works through it using only row-and-column logic, and the grid is kept only if that logic alone fills every square. So each puzzle has exactly one answer and you never need to guess."),
        ("What do the levels mean?", "Easy is a 5×5 grid, Medium 8×8, Hard 10×10 and Expert 15×15. The daily puzzle is a 10×10 grid that is the same for everyone each day. Bigger grids have longer clues that interact more, so they take more steps of reasoning."),
        ("How do I mark a square as empty?", "Switch the mode button to ✕ and tap the square, or right-click it with a mouse. Crosses are notes for you only: the puzzle is solved when the filled squares match every clue, whether or not you crossed out the rest."),
        ("Can I fill several squares at once?", "Yes. Press on a square and drag across a row or column: every square you pass gets the same mark. Undo removes the whole drag in one step."),
        ("What does the Hint button do?", "If you marked a square the wrong way, the hint fixes it first. Otherwise it finds a square that one row or column already forces, marks it and tells you which line to look at, so you learn the reasoning instead of just getting the answer."),
        ("Is there a nonogram solver?", "Yes. In the <a href=\"/nonogram-solver/\">nonogram solver</a> you type the row and column clues of any puzzle up to 25×25 and it shows the finished picture, row by row if you like."),
        ("Do I need an account or an app?", "No. Nonogram Unlimited runs in any modern browser on phones, tablets and computers. Your stats and daily streak are saved only in your own browser."),
    ]
    nggame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Nonogram Unlimited", "url": DOMAIN + "/nonogram-unlimited/",
        "description": "Free unlimited nonogram puzzles: fill squares to match the row and column clues. 5×5 to 15×15 grids and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Logic puzzle", "Nonogram"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    nggame = """
<div id="ngame" data-default="easy">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="ngrid" aria-label="Nonogram grid with row clues on the left and column clues on top"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="mode" aria-pressed="false">Mode: ■ Fill</button>
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">✅ Picture complete!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/queens-unlimited/">Queens Unlimited</a> – one queen per colour – <a href="/tango-unlimited/">Tango Unlimited</a> or <a href="/sumplete-unlimited/">Sumplete Unlimited</a>.</p>
  </div>
</div>
"""
    body = f"""
<h1>Nonogram Unlimited – Play Free Nonogram Puzzles Online</h1>
<p class="lead">Fill the squares that match the numbers beside each row and above each column. Endless fresh grids from 5×5 to 15×15, a daily nonogram, hints and undo – no login.</p>
{nggame}
<div class="ad-slot"></div>

<h2>How to play nonograms</h2>
<ol>
<li><strong>Read a clue.</strong> The numbers next to a row (or above a column) are the lengths of the blocks of filled squares in that line, in order. "2 3" means two filled squares, at least one gap, then three filled squares.</li>
<li><strong>Fill what must be filled.</strong> Tap a square to fill it, or press and drag to fill several in a line.</li>
<li><strong>Cross out what must be empty.</strong> Switch the mode to ✕ (or right-click) to mark squares that can never be filled. Crosses are notes and make the next steps easier to see.</li>
<li><strong>Finish every line.</strong> A clue fades to green when its line matches. When every row and column matches, the picture is solved.</li>
</ol>
<p>Working on a nonogram from a book, app or newspaper and stuck? Type its clues into the <a href="/nonogram-solver/">nonogram solver</a> to see the answer row by row.</p>

<h2>Why play unlimited nonograms?</h2>
<p>Nonograms – also called hanjie, griddlers or paint-by-numbers puzzles – are one of the purest logic puzzles there is: no maths beyond counting, no words, and no luck. Every square is decided by comparing a row with the columns that cross it. Many sites and apps hand out one nonogram a day or lock bigger grids behind a payment. Here you can keep going: start with 5×5 grids to learn the patterns, move to 8×8 and 10×10 once you solve them without hints, and take on 15×15 Expert grids when you want a longer session. Each grid has a number, so you can send the same puzzle to a friend and compare times.</p>

<h2>Features</h2>
<ul>
<li><strong>Unlimited grids</strong> on four levels – Easy 5×5, Medium 8×8, Hard 10×10 and Expert 15×15.</li>
<li><strong>One answer, no guessing:</strong> every grid is checked by our solver and kept only if row-and-column logic alone completes it.</li>
<li><strong>A daily nonogram</strong> of our own, the same for everyone, with a streak and an archive of past dailies.</li>
<li><strong>Drag to paint</strong>, an ✕ mode for empty squares, clues that turn green when a line is right, undo for whole strokes and a hint that explains which line to look at.</li>
<li><strong>Share your result</strong> with your time and grid size, without giving away the picture.</li>
<li>Thick guide lines every five squares on big grids, fast loading, works on phone and desktop, stats saved on your device only.</li>
</ul>

<h2>Nonogram strategy: the techniques that solve most grids</h2>
<h3>1. Start with big clues (the overlap method)</h3>
<p>In a 10-square row with a clue of 7, the block can start anywhere from square 1 to square 4. Whichever way it goes, squares 4 to 7 are always covered – so fill them now. The rule: if a clue is longer than half the line, the middle part is certain. For several blocks, push them all as far left as possible, then as far right; any square covered by the same block in both positions is filled.</p>
<h3>2. Use full lines and zeros</h3>
<p>A clue that adds up exactly to the line, such as "4 5" in a 10-square row (4 + 1 gap + 5 = 10), fixes the whole line at once. A line whose blocks are all placed can have its remaining squares crossed out straight away.</p>
<h3>3. Work from the edges</h3>
<p>If the first square of a row is filled, it must belong to the first block, so that whole block is known and the square after it is empty. Edges and crossed-out squares act like walls: a filled square next to a wall pins its block in place.</p>
<h3>4. Cross out unreachable squares</h3>
<p>Once a block is partly placed, squares too far away for it to reach are empty. In a row with a single clue of 3 where square 6 is filled, only squares 4 to 8 can belong to the block – everything else gets an ✕.</p>
<h3>5. Switch between rows and columns</h3>
<p>Every new mark in a row gives the columns it touches a fresh clue. The fastest solvers sweep all rows, then all columns, then rows again, rather than staring at one stubborn line. Our hint button follows the same idea: it always names the line where a new step is possible.</p>

<h2>Worked example</h2>
<p>Take a 5×5 grid whose row clues are 3, 2 2, 5, 1 1 1 and 3. Row 3 has a clue of 5 in a 5-square line, so it is filled completely. Row 4 is 1 1 1: three single squares with gaps needs exactly 5 squares, so it is squares 1, 3 and 5. The column clues are 3, 3 1, 1 3, 3 1 and 3. Column 2 has the clue 3 1: its three-block must include row 3 and cannot include row 4 (empty there), so it covers rows 1 to 3 and the single square sits in row 5. Each step like this – a certain line, then the crossing lines it unlocks – fills the grid in a few moves, and that is exactly how every puzzle on this page can be solved.</p>

<h2>Daily nonogram archive</h2>
<p>Past daily nonograms stay playable here. Archive puzzles count towards your stats; only today's puzzle extends your streak.</p>
{game_archive(datetime.date(2026, 12, 5), "/nonogram-unlimited/")}

<h2>Frequently asked questions</h2>
{faq_html(ngfaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. Nonograms are a classic public puzzle type; this page is not affiliated with any nonogram app, magazine or publisher. Every puzzle on this page is created by our own code.</p>
"""
    page("/nonogram-unlimited/", "Nonogram Unlimited – Free Nonogram Puzzles Online",
         "Play nonograms unlimited for free: fill squares to match row and column clues. 5×5 to 15×15 grids, a daily nonogram, hints and drag to fill, no sign-up.",
         body, f'<script src="/assets/nonogram-core.js?v={V}"></script>\n<script src="/assets/nonogram.js?v={V}"></script>', [nggame_schema, faq_schema(ngfaqs)])

    # ---------- Nonogram solver ----------
    ngsfaqs = [
        ("How do I enter my nonogram?", "Type the row clues in the first box, one row per line from top to bottom, with the numbers of a row separated by spaces. Type the column clues in the second box, one column per line from left to right. Use 0 or an empty line for a row or column with no filled squares."),
        ("Can it reveal the answer one row at a time?", "Yes. Tick \"Reveal one row at a time\" before you press Solve. You then see only the first row and can uncover the next row whenever you need another nudge."),
        ("What sizes does the solver handle?", "Any grid from 2×2 to 25×25, and the grid does not have to be square – a 15×20 puzzle is fine. Most puzzles solve in a few milliseconds."),
        ("Why does it say the clues do not add up?", "Every filled square is counted once by a row and once by a column, so all row clues together must equal all column clues together. If the totals differ, at least one number was typed wrong."),
        ("What if a nonogram has more than one answer?", "Well-made nonograms have exactly one. The solver keeps searching after the first answer, so it can tell you whether yours is unique, unique but needs trial and error, or has several answers."),
        ("Is my puzzle sent anywhere?", "No. The solver runs completely in your browser and nothing you type is uploaded or stored."),
    ]
    body = """
<h1>Nonogram Solver – Solve Any Nonogram From Its Clues</h1>
<p class="lead">Type the row and column clues of your puzzle and get the finished picture – all at once or one row at a time. Up to 25×25, free, no sign-up.</p>
<form id="nsolver" class="card" autocomplete="off">
  <p><label for="ns-rows"><strong>Row clues</strong> – one row per line, top to bottom (e.g. <code>2 3</code>)</label><br>
  <textarea id="ns-rows" name="rows" rows="6" spellcheck="false"></textarea></p>
  <p><label for="ns-cols"><strong>Column clues</strong> – one column per line, left to right</label><br>
  <textarea id="ns-cols" name="cols" rows="6" spellcheck="false"></textarea></p>
  <p><label><input type="checkbox" name="step"> Reveal one row at a time</label></p>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="nsolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on a nonogram? Get the answer in three steps</h2>
<ol>
<li><strong>Copy the row clues</strong> from your puzzle, one line per row. "1 3 1" means blocks of 1, 3 and 1.</li>
<li><strong>Copy the column clues</strong>, one line per column from left to right. For a column whose numbers are printed top to bottom, write them on one line in that order.</li>
<li><strong>Press Solve.</strong> The finished grid appears with your clues around it. Tick "Reveal one row at a time" first if you only want a hint.</li>
</ol>

<h2>How the solver works</h2>
<p>The solver uses the same reasoning a person does, just much faster. For a single row it works out every legal way the blocks could sit, given the squares already known. A square that is filled in every legal arrangement must be filled; a square that is empty in every arrangement must be empty. It applies this to every row, then every column, and repeats until nothing new appears. Most published nonograms are solved completely by this step. If some squares are still open, it tries one of them both ways and repeats the line logic, and it keeps going after the first answer to check whether a second one exists. That is how it can tell you whether a puzzle is uniquely solvable by logic, unique but harder, or ambiguous.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em>. The 5×5 grid has the row clues 1 1, 5, 1 1, 5, 1 1 and the same column clues. Rows 2 and 4 say 5, so they are completely filled. Columns 2 and 4 also say 5 and fill completely. Now rows 1, 3 and 5 each need "1 1", and squares 2 and 4 of those rows are already filled by the full columns – that uses up both blocks, so squares 1, 3 and 5 of those rows are empty. The result is a hash sign (#). The solver reports that this picture is unique and can be found by logic alone.</p>

<h2>Practise and need the solver less</h2>
<p>The overlap trick – fill the squares a long block covers wherever it sits – solves a surprising amount of every grid. You can practise it on endless fresh puzzles, each with exactly one answer, in <a href="/nonogram-unlimited/">Nonogram Unlimited</a>. If you like grid logic with colours instead of numbers, try the <a href="/queens-solver/">Queens solver</a>.</p>

<h2>FAQ</h2>
""" + faq_html(ngsfaqs) + """
<p class="disclaimer">Unofficial tool. Not affiliated with any nonogram app, magazine or publisher. The solver runs entirely in your browser; your clues are not sent anywhere.</p>
"""
    page("/nonogram-solver/", "Nonogram Solver – Get Any Nonogram Answer Fast",
         "Free nonogram solver: type the row and column clues of any puzzle up to 25×25 and see the answer at once or one row at a time, with a uniqueness check.",
         body, f'<script src="/assets/nonogram-core.js?v={V}"></script>\n<script src="/assets/nonogram-solver.js?v={V}"></script>',
         [faq_schema(ngsfaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Nonogram Solver",
          "url": DOMAIN + "/nonogram-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Calcudoku unlimited ----------
    kkfaqs = [
        ("What is Calcudoku Unlimited?", "Calcudoku Unlimited is a free page where you can play as many calcudoku puzzles as you like. Calcudoku – also known as MathDoku and as KenKen-style puzzles – is a number grid where every row and column uses each number once, and outlined groups of squares called cages must reach a target with a given operation. Every grid here is made by our own generator."),
        ("How do you play calcudoku?", "On a 5×5 grid, fill every square with a number from 1 to 5 so that no number repeats in a row or column. Each cage shows a target and an operation: the numbers inside a 12× cage multiply to 12, a 7+ cage adds up to 7, a 2− cage has two numbers that differ by 2, and a 3÷ cage has two numbers where one is three times the other. A cage with just a number is a single square that holds that number."),
        ("Does every puzzle have exactly one answer?", "Yes. Before a grid is shown, our solver tries every possible filling and only keeps the grid if exactly one of them fits every row, column and cage. So you can always solve it by reasoning, without guessing."),
        ("What is the difference between the levels?", "Easy is a 4×4 grid with mostly two-square cages, Medium is 5×5, Hard is 6×6 with more three-square cages, and Expert is 7×7 with cages of up to four squares. The Daily calcudoku is a 5×5 grid that is the same for everyone each day."),
        ("Can a number repeat inside a cage?", "Yes, as long as the two squares are not in the same row or column. An L-shaped cage can hold the same number twice, which is a classic trap in bigger multiplication cages."),
        ("What does the Hint button do?", "If a square holds a wrong number, the hint fixes it. Otherwise it fills one square in the smallest unfinished cage and tells you which one it was. Hints are counted in the result you share."),
        ("Is there a calcudoku solver?", "Yes. In the <a href=\"/calcudoku-solver/\">calcudoku solver</a> you draw the cages of any puzzle from 3×3 to 9×9, type each target and operation, and it shows the finished grid."),
        ("Is this the official KenKen game?", "No. Unlimited Dailies is an independent website and is not connected to KenKen, Nextoy or The New York Times. We only use the general rules of the calcudoku puzzle type; every puzzle, the design and the text here are our own."),
        ("Can I play with a keyboard or on my phone?", "Both work. On a phone, tap a square and then a number on the pad below the grid. On a computer, click a square or move with the arrow keys and type the number; Backspace clears a square. Stats and your daily streak stay on your own device."),
    ]
    kkgame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Calcudoku Unlimited", "url": DOMAIN + "/calcudoku-unlimited/",
        "description": "Free unlimited calcudoku (KenKen-style) puzzles: fill the grid so no number repeats and every cage hits its target. 4×4 to 7×7 and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Math puzzle", "Logic puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    kkgame = """
<div id="kgame" data-default="easy">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="kgrid" aria-label="Calcudoku grid with cages"></div>
  <div class="kpad" role="group" aria-label="Number pad"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">✅ Grid solved!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/killer-sudoku-unlimited/">Killer Sudoku Unlimited</a> – sudoku with cage sums – <a href="/mini-sudoku-unlimited/">Mini Sudoku Unlimited</a>, <a href="/sumplete-unlimited/">Sumplete Unlimited</a> or <a href="/digits-unlimited/">Digits Unlimited</a> – reach a target with + − × ÷.</p>
  </div>
</div>
"""
    body = f"""
<h1>Calcudoku Unlimited – Free KenKen-Style Maths Puzzles Online</h1>
<p class="lead">Fill the grid so no number repeats in any row or column and every cage hits its target. Endless fresh puzzles from 4×4 to 7×7, a daily calcudoku, hints and undo – no login.</p>
{kkgame}
<div class="ad-slot"></div>

<h2>How to play calcudoku</h2>
<ol>
<li><strong>Use each number once per row and column.</strong> A 4×4 grid uses 1 to 4, a 5×5 grid 1 to 5, and so on – just like a sudoku without boxes.</li>
<li><strong>Read the cages.</strong> Thick lines split the grid into cages. The small label in a cage's corner gives its target and operation: + add, − subtract, × multiply, ÷ divide.</li>
<li><strong>Make every cage reach its target.</strong> For − and ÷ cages, start from the bigger number: 6 and 2 make 4− and 3÷. A cage with only a number is a single square – write that number in.</li>
<li><strong>Fill the whole grid.</strong> Repeated numbers and finished cages that miss their target turn red. When every square is right, you win.</li>
</ol>
<p>Working on a calcudoku or KenKen-style puzzle from a newspaper or app and stuck? Draw it into the <a href="/calcudoku-solver/">calcudoku solver</a> to see the finished grid. For quick target-number maths without a grid, play <a href="/mathler-unlimited/">Mathler Unlimited</a>.</p>

<h2>Why play unlimited calcudoku?</h2>
<p>Calcudoku mixes two kinds of thinking: the row-and-column logic of sudoku and quick mental arithmetic. That mix is why teachers like it and why many people play one every morning. The catch is that most places give you only a few grids a day, often small ones. Here there is no limit. Begin with 4×4 Easy grids to learn which cages are "forced" – a 2÷ cage on a 4×4 grid can only be 1 and 2 or 2 and 4 – then move to 5×5 and 6×6 once you solve them without the hint button, and try 7×7 Expert when you want a real workout. Every grid has a number in the address bar, so you can send the exact same puzzle to a friend or a class and compare times.</p>

<h2>Features</h2>
<ul>
<li><strong>Unlimited grids</strong> on four levels – Easy 4×4, Medium 5×5, Hard 6×6 and Expert 7×7.</li>
<li><strong>Exactly one answer per grid</strong>, proved by our own solver before you see it.</li>
<li><strong>A daily calcudoku</strong> of our own, the same for everyone, with a streak and an archive of past dailies.</li>
<li><strong>Live mistake check</strong>: repeated numbers and wrong cages turn red, plus undo, restart and a hint that fixes your first wrong square.</li>
<li><strong>Number pad and keyboard</strong> – tap on a phone, or use arrow keys and digits on a computer.</li>
<li><strong>Share your result</strong> with your time and grid size; nothing is given away.</li>
</ul>

<h2>Calcudoku strategy: five tips that crack most grids</h2>
<h3>1. Fill single squares and forced cages first</h3>
<p>A cage with a single number is free information. Next look for cages with only one possible pair: on a 5×5 grid, 4− can only be 1 and 5, and 20× can only be 4 and 5. Even when you do not know the order yet, you know which two numbers live in those squares.</p>
<h3>2. List the options for multiplication cages</h3>
<p>Products narrow things down fast. 12× in two squares of a 6×6 grid is 2·6 or 3·4; in three squares it could be 1·3·4, 1·2·6 or 2·2·3 (the two 2s must not share a row or column). Write the options down mentally and test each against the row and column.</p>
<h3>3. Use the row and column totals</h3>
<p>Every row of an n×n grid adds up to the same total: 10 on 4×4, 15 on 5×5, 21 on 6×6 and 28 on 7×7. If a row is covered by cages that sit entirely inside it except for one square, subtract their sums from the row total and you get that last square for free.</p>
<h3>4. Pairs block the rest of the line</h3>
<p>When a two-square cage in one row must hold 1 and 5, no other square of that row can be a 1 or a 5. This "naked pair" trick, borrowed from sudoku, is often what unlocks the hard grids.</p>
<h3>5. Watch out for repeats in L-shaped cages</h3>
<p>A cage that bends around a corner may contain the same number twice. Before ruling out an option like 3·3·2 for an 18× cage, check whether the two 3s could sit in different rows and columns.</p>

<h2>Worked example</h2>
<p>Easy puzzle #1 is a 4×4 grid. The single square in row 2, column 1 shows <strong>3</strong>, so that is where we start. The two squares below it in column 2 – rows 2 and 3 – form a <strong>3+</strong> cage, which on a 4×4 grid can only be 1 and 2. The top-left cage, row 1, columns 1–2, is <strong>6+</strong>: with numbers 1–4 that must be 2 and 4. Column 2 already holds the 1 and the 2 further down, so row 1, column 2 is 4 and row 1, column 1 is 2. The <strong>3÷</strong> cage in column 3 (rows 1–2) must be 1 and 3; row 2 already has a 3, so row 2, column 3 is 1 and row 1, column 3 is 3. That leaves 1 for row 1, column 4, and the <strong>5+</strong> cage below it gives row 2, column 4 = 4. Row 2 now needs a 2 in column 2, so row 3, column 2 is 1 – and the rest of the grid follows the same way, one cage at a time, with no guessing.</p>

<h2>Daily calcudoku archive</h2>
<p>Past daily puzzles stay playable here. Archive puzzles count towards your stats; only today's puzzle extends your streak.</p>
{game_archive(datetime.date(2026, 12, 6), "/calcudoku-unlimited/")}

<h2>Frequently asked questions</h2>
{faq_html(kkfaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by KenKen, Nextoy, LLC or The New York Times. KenKen® is a registered trademark of Nextoy, LLC and is used here only to describe the puzzle style. Calcudoku is a general puzzle type; every puzzle on this page is created by our own code.</p>
"""
    page("/calcudoku-unlimited/", "Calcudoku Unlimited – Free KenKen-Style Maths Puzzles",
         "Play calcudoku unlimited for free: fill the grid so no number repeats and every cage hits its target. 4×4 to 7×7, a daily puzzle, hints, no sign-up.",
         body, f'<script src="/assets/calcudoku-core.js?v={V}"></script>\n<script src="/assets/calcudoku.js?v={V}"></script>', [kkgame_schema, faq_schema(kkfaqs)])

    # ---------- Calcudoku solver ----------
    kksfaqs = [
        ("How do I enter my puzzle?", "Choose the grid size. Tap the squares of one cage, type its target, pick its operation and press Add cage. The cage gets a thick outline and its label. Repeat until no grey squares are left, then press Solve. Tapping a square of a finished cage removes that cage so you can redraw it."),
        ("Can it solve KenKen-style puzzles from newspapers?", "Yes. Any puzzle that follows the usual rules – numbers 1 to n once per row and column, cages with +, −, ×, ÷ or a single given number – can be entered, from 3×3 up to 9×9."),
        ("How do I enter a single-square cage?", "Select the one square, type its number as the target and choose \"= (none)\" as the operation."),
        ("What if the solver says there is no answer?", "Then no grid fits all the cages you entered. Usually a target or an operation was typed wrong, or two cages were joined by mistake. Compare each cage label with your puzzle."),
        ("What if a puzzle has more than one answer?", "Published puzzles have exactly one answer, and the solver confirms it. If your cages allow several, it shows one of them and tells you so."),
        ("Is my puzzle sent anywhere?", "No. The solver runs completely in your browser; nothing you enter is uploaded or stored."),
    ]
    body = """
<h1>Calcudoku Solver – Answers for KenKen-Style Puzzles</h1>
<p class="lead">Draw the cages of your puzzle, type each target and operation, and get the finished grid in a second – with a check that the answer is unique.</p>
<form id="ksolver" class="card" autocomplete="off">
  <p><label>Grid size: <select name="size"><option value="3">3×3</option><option value="4" selected>4×4</option><option value="5">5×5</option><option value="6">6×6</option><option value="7">7×7</option><option value="8">8×8</option><option value="9">9×9</option></select></label></p>
  <div class="kgrid" aria-label="Your grid: tap squares to build a cage"></div>
  <p class="stats" data-left></p>
  <p><label>Target <input name="target" inputmode="numeric" maxlength="6" size="6"></label>
  <label>Operation <select name="op"><option value="+">+ add</option><option value="−">− subtract</option><option value="×">× multiply</option><option value="÷">÷ divide</option><option value="=">= (none)</option></select></label>
  <button class="btn" type="button" data-add>Add cage</button></p>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="ksolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on today's KenKen-style puzzle? Solve it in three steps</h2>
<ol>
<li><strong>Pick the grid size</strong> of your puzzle.</li>
<li><strong>Draw each cage.</strong> Tap its squares (they turn blue), type the target, choose +, −, ×, ÷ or "none", and press <em>Add cage</em>. Squares not yet in a cage stay grey.</li>
<li><strong>Press Solve.</strong> The numbers appear in the grid, and the message tells you whether this is the only possible answer.</li>
</ol>
<p>Only want a nudge? Copy one cage's numbers into your puzzle and carry on by yourself.</p>

<h2>How the solver works</h2>
<p>For every cage, the solver first lists each way of filling it that reaches the target, skipping any option that repeats a number within one row or column of the cage. A 3÷ cage on a 6×6 grid, for example, has only four options: 1 and 3 or 2 and 6, in either order. It then fills the grid cage by cage, always choosing the cage with the fewest options that still fit the numbers already placed in its rows and columns. If a cage has no option left, that branch is dropped at once. This makes even 9×9 puzzles solve in a fraction of a second. The search does not stop at the first answer: it looks for a second one, which is how it can tell you whether your puzzle is unique.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to fill a 4×4 puzzle. The two single squares give 2 in row 1, column 4 and 4 in row 4, column 1. The <strong>3÷</strong> cage in row 1, columns 1–2, must be 1 and 3. The <strong>2÷</strong> cage in column 1, rows 2–3, can be 1 and 2 or 2 and 4 – but column 1 already has a 4 in row 4, so it is 1 and 2, and that forces row 1, column 1 to be 3 and row 1, column 2 to be 1. Row 1 then needs a 4 in column 3, so the <strong>32×</strong> cage (row 1, column 3 and row 2, columns 3–4) is 4 × 2 × 4 with the second 4 in row 2, column 4. The <strong>12×</strong> cage in column 2 is 3 and 4, and the <strong>1−</strong> and <strong>9×</strong> cages fill in the rest. The solver reaches the same grid and confirms it is the only answer.</p>

<h2>Practise without the solver</h2>
<p>The quickest way to need the solver less is to play lots of small grids and learn which cages are forced. You can play endless puzzles with exactly one answer each in <a href="/calcudoku-unlimited/">Calcudoku Unlimited</a>. If you prefer a grid without arithmetic, try the <a href="/mini-sudoku-solver/">Mini Sudoku solver</a> or the <a href="/futoshiki-solver/">futoshiki solver</a> for greater-than and less-than puzzles; for sudoku with cage sums, there is a <a href="/killer-sudoku-solver/">killer sudoku solver</a>.</p>

<h2>FAQ</h2>
""" + faq_html(kksfaqs) + """
<p class="disclaimer">Unofficial tool. Not affiliated with KenKen, Nextoy, LLC or The New York Times. KenKen® is a registered trademark of Nextoy, LLC. The solver runs entirely in your browser; your puzzle is not sent anywhere.</p>
"""
    page("/calcudoku-solver/", "Calcudoku Solver – Free KenKen-Style Puzzle Answers",
         "Free calcudoku solver: draw the cages of any KenKen-style puzzle from 3×3 to 9×9, type targets and operations, and see the answer with a uniqueness check.",
         body, f'<script src="/assets/calcudoku-core.js?v={V}"></script>\n<script src="/assets/calcudoku-solver.js?v={V}"></script>',
         [faq_schema(kksfaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Calcudoku Solver",
          "url": DOMAIN + "/calcudoku-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Killer Sudoku unlimited ----------
    ksfaqs = [
        ("What is Killer Sudoku Unlimited?", "Killer Sudoku Unlimited is a free page where you can play as many killer sudoku puzzles as you like. Killer sudoku is a sudoku with no starting numbers: instead, dashed cages cover the grid and each cage shows the total of the numbers inside it. Every grid here is made by our own generator, so you never run out."),
        ("How do you play killer sudoku?", "Fill the grid so that every row, every column and every box holds each number once – 1 to 9 on a 9×9 grid, 1 to 6 on the 6×6 Easy grid. On top of that, the numbers inside each dashed cage must add up to the small total in its corner, and a number may not appear twice in the same cage."),
        ("Does every killer sudoku here have exactly one answer?", "Yes. Before a grid is shown, our solver searches every possible filling and keeps the grid only if exactly one of them fits all rows, columns, boxes and cages. You can always finish by logic alone."),
        ("What is the difference between the levels?", "Easy is a 6×6 grid with 2×3 boxes and some one-square cages that give numbers away. Medium is a full 9×9 grid with mostly two- and three-square cages. Hard has fewer small cages and more four-square ones, and Expert adds five-square cages, which have many more ways to reach their totals. The Daily killer sudoku is a 9×9 grid that is the same for everyone each day."),
        ("Why does a 9×9 killer sudoku add up to 405?", "Each row holds 1 to 9 once, which adds up to 45, and there are nine rows: 9 × 45 = 405. So all cage totals together always make 405. The same idea works on smaller parts of the grid – any single row, column or box adds up to 45 – and it is the most useful trick in killer sudoku."),
        ("What does the Hint button do?", "If a square holds a wrong number, the hint fixes it. Otherwise it fills one square in the smallest unfinished cage and tells you where. Hints are counted in the result you share."),
        ("Is there a killer sudoku solver?", "Yes. In the <a href=\"/killer-sudoku-solver/\">killer sudoku solver</a> you draw the cages of any 4×4, 6×6 or 9×9 puzzle, type each total, and it shows the finished grid and whether the answer is unique."),
        ("Is this connected to a newspaper or puzzle app?", "No. Unlimited Dailies is an independent website and is not affiliated with any newspaper, magazine or puzzle publisher. Killer sudoku is a general puzzle type; every grid, the design and the text on this page are our own."),
        ("Can I play with a keyboard or on my phone?", "Both work. On a phone, tap a square and then a number on the pad below the grid. On a computer, move with the arrow keys and type a number; Backspace clears a square. Your stats and daily streak are kept only on your own device."),
    ]
    ksgame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Killer Sudoku Unlimited", "url": DOMAIN + "/killer-sudoku-unlimited/",
        "description": "Free unlimited killer sudoku: sudoku rules plus dashed cages whose numbers must add up to a total. Easy 6×6 to Expert 9×9 and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Sudoku", "Logic puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    ksgame = """
<div id="kgame" data-default="easy">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="kgrid killer" aria-label="Killer sudoku grid with cages"></div>
  <div class="kpad" role="group" aria-label="Number pad"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">✅ Killer sudoku solved!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/calcudoku-unlimited/">Calcudoku Unlimited</a> – the KenKen-style maths grid – <a href="/mini-sudoku-unlimited/">Mini Sudoku Unlimited</a>, <a href="/sumplete-unlimited/">Sumplete Unlimited</a> or <a href="/digits-unlimited/">Digits Unlimited</a> – reach a target with + − × ÷.</p>
  </div>
</div>
"""
    body = f"""
<h1>Killer Sudoku Unlimited – Play Free Killer Sudoku Online</h1>
<p class="lead">Sudoku with sums: no starting numbers, just cages and their totals. Endless new grids from an Easy 6×6 to an Expert 9×9, a daily killer sudoku, hints and undo – free, no sign-up.</p>
{ksgame}
<div class="ad-slot"></div>

<h2>How to play killer sudoku</h2>
<ol>
<li><strong>Follow the normal sudoku rules.</strong> Every row, column and box (the areas with thick borders) holds each number once – 1 to 9 on a 9×9 grid, 1 to 6 on the 6×6 Easy grid.</li>
<li><strong>Read the cages.</strong> Dashed lines group squares into cages. The small number in a cage's corner is its total.</li>
<li><strong>Make each cage add up.</strong> The numbers in a cage must reach its total exactly, and no number may appear twice in the same cage – even if the squares are in different rows.</li>
<li><strong>Fill every square.</strong> Repeats and cages that go over their total turn red. When the whole grid is right, you win.</li>
</ol>
<p>Stuck on a killer sudoku from a newspaper, book or app? Draw it into the <a href="/killer-sudoku-solver/">killer sudoku solver</a> to see the answer.</p>

<h2>Why play unlimited killer sudoku?</h2>
<p>Killer sudoku is often called the best of sudoku and arithmetic in one puzzle. Because no numbers are given at the start, the first move always comes from adding up: a two-square cage of 3 can only hold 1 and 2, and a two-square cage of 17 can only hold 8 and 9. Most newspapers print one killer a day at most, and many apps lock the larger grids behind a subscription. Here you can play as many as you like. Start on the 6×6 Easy grids to learn the cage combinations, move to Medium 9×9 once you finish without hints, and keep Hard and Expert for when you want a long, quiet think. Every puzzle has its own number in the address bar, so you can send the same grid to a friend and compare times.</p>

<h2>Features</h2>
<ul>
<li><strong>Unlimited grids</strong> on four levels – Easy 6×6, then Medium, Hard and Expert 9×9 with larger cages at each step.</li>
<li><strong>Exactly one answer per grid</strong>, checked by our own solver before you see it.</li>
<li><strong>A daily killer sudoku</strong> of our own, the same for everyone, with a streak and an archive of past dailies.</li>
<li><strong>Live mistake check</strong>: repeated numbers and overfull cages turn red; undo, restart and a hint that fixes your first wrong square.</li>
<li><strong>Fast on any phone</strong>: grids are built in the background, so the page never freezes.</li>
<li><strong>Share your result</strong> with your time – no part of the answer is shown.</li>
</ul>

<h2>Killer sudoku strategy: six tips</h2>
<h3>1. Learn the cages with only one combination</h3>
<p>Some totals can be made in only one way. With two squares: 3 = 1+2, 4 = 1+3, 16 = 7+9 and 17 = 8+9. With three squares: 6 = 1+2+3, 7 = 1+2+4, 23 = 6+8+9 and 24 = 7+8+9. With four squares: 10 = 1+2+3+4 and 30 = 6+7+8+9. Spot these first – they tell you exactly which numbers live in those squares.</p>
<h3>2. Use the 45 rule</h3>
<p>Every row, column and 3×3 box adds up to 45. If the cages inside a box cover all of it except one square, subtract their totals from 45 and that square is solved. If one cage sticks out of the box by one square, the difference works the other way: add up the cages, take away 45, and you have the square that sticks out.</p>
<h3>3. Think about pairs, not just single squares</h3>
<p>A two-square cage of 5 is 1+4 or 2+3. If the row already has a 2, it must be 1 and 4 – and then no other square in that row or box can hold a 1 or a 4.</p>
<h3>4. Count the odd and even numbers</h3>
<p>An odd total in a two-square cage needs one odd and one even number. An even total needs two odd or two even numbers. This often cuts the options in half.</p>
<h3>5. Use the size limits of large cages</h3>
<p>A five-square cage holds at least 1+2+3+4+5 = 15 and at most 5+6+7+8+9 = 35. A total near either end leaves very few choices, so check big cages for that early.</p>
<h3>6. Fall back on classic sudoku</h3>
<p>Once a few numbers are placed, ordinary sudoku scanning takes over. Switch between cage maths and normal row-and-box logic and the grid opens up quickly.</p>

<h2>Worked example</h2>
<p>Here is how Easy puzzle #1 (6×6, numbers 1 to 6, boxes of 2 rows × 3 columns) starts. Seven one-square cages give numbers straight away: 2 in row 1, column 1; 6 in row 1, column 4; 4 in row 2, column 5; 3 in row 3, column 3; 3 in row 4, column 4; 1 in row 4, column 6; and 2 in row 5, column 2. Next, the <strong>11</strong> cage in column 1 (rows 2–3) can only be 5 and 6. The <strong>7</strong> cage below it (rows 4–5) could be 1+6, 2+5 or 3+4 – but column 1 already has 2, 5 and 6, so it must be 3 and 4. That leaves only 1 for row 6, column 1. In row 1, the <strong>8</strong> cage in columns 5–6 could be 2+6 or 3+5; the row already has its 2 and 6, so it is 3 and 5. The same check turns the <strong>5</strong> cage in columns 2–3 into 1 and 4. Keep switching between cage totals and the normal sudoku rules like this and every square falls into place without guessing.</p>

<h2>Daily killer sudoku archive</h2>
<p>Past daily puzzles stay playable here. Archive puzzles count towards your stats; only today's puzzle extends your streak.</p>
{game_archive(datetime.date(2026, 12, 7), "/killer-sudoku-unlimited/")}

<h2>Frequently asked questions</h2>
{faq_html(ksfaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by any newspaper, magazine or puzzle publisher. Killer sudoku is a general puzzle type; every puzzle on this page is created by our own code.</p>
"""
    page("/killer-sudoku-unlimited/", "Killer Sudoku Unlimited – Play Free Killer Sudoku Online",
         "Play killer sudoku unlimited for free: sudoku with cage sums and no starting numbers. Easy 6×6 to Expert 9×9, a daily puzzle, hints, no sign-up.",
         body, f'<script src="/assets/killer-core.js?v={V}"></script>\n<script src="/assets/killer.js?v={V}"></script>', [ksgame_schema, faq_schema(ksfaqs)])

    # ---------- Killer Sudoku solver ----------
    kssfaqs = [
        ("How do I enter my killer sudoku?", "Choose the grid size. Tap the squares of one cage, type its total and press Add cage. Repeat until no grey squares are left, then press Solve. Tapping a square of a finished cage removes that cage so you can draw it again."),
        ("Which puzzles can it solve?", "Any killer sudoku with the usual rules – each number once per row, column and box, cages that add up to their total with no repeated number – on a 4×4, 6×6 or 9×9 grid."),
        ("My puzzle has a given number in a square. How do I enter it?", "Make that square a one-square cage and type the number as its total."),
        ("Why does it say the totals do not add up?", "All cage totals of a 9×9 killer sudoku always make 405 (a 6×6 grid makes 126, a 4×4 grid 40). If your totals give a different number, one of them was typed wrong, so the solver tells you before it starts."),
        ("What if the solver finds no answer or more than one?", "No answer means no grid fits all the cages – usually a mistyped total or a cage drawn one square too big. Published puzzles have one answer; if your cages allow several, the solver shows one and tells you."),
        ("Is my puzzle sent anywhere?", "No. The solver runs entirely in your browser, in the background so the page stays responsive. Nothing you enter is uploaded or stored."),
    ]
    body = """
<h1>Killer Sudoku Solver – Get the Answer to Any Killer Sudoku</h1>
<p class="lead">Draw the cages of your killer sudoku, type each total and get the finished grid in a second, with a check that the answer is unique.</p>
<form id="ksolver" class="card" autocomplete="off">
  <p><label>Grid size: <select name="size"><option value="4">4×4</option><option value="6" selected>6×6</option><option value="9">9×9</option></select></label></p>
  <div class="kgrid killer" aria-label="Your grid: tap squares to build a cage"></div>
  <p class="stats" data-left></p>
  <p><label>Cage total <input name="target" inputmode="numeric" maxlength="2" size="4"></label>
  <button class="btn" type="button" data-add>Add cage</button></p>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="ksolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on today's killer sudoku? Three steps to the answer</h2>
<ol>
<li><strong>Pick the grid size</strong> – most killer sudokus are 9×9.</li>
<li><strong>Draw each cage.</strong> Tap its squares (they turn blue), type the total and press <em>Add cage</em>. Squares that are not in a cage yet stay grey, and the counter below the grid shows how many are left.</li>
<li><strong>Press Solve.</strong> The numbers appear in the grid, and the message says whether this is the only answer.</li>
</ol>
<p>Only want a nudge? Copy one or two numbers into your own grid and carry on from there.</p>

<h2>How the solver works</h2>
<p>Before searching, the solver checks that your cage totals add up to the right grand total for the grid size – this catches most typing mistakes straight away. It then fills the grid square by square, always picking the square with the fewest possible numbers. A number is possible only if it is not already used in that row, column, box or cage, and if the rest of the cage can still reach its total with different numbers. For example, in a three-square cage of 7 the only digits allowed are 1, 2 and 4. Dead ends are dropped at once, so even hard 9×9 puzzles take a fraction of a second. After the first answer, the solver keeps looking for a second one; that is how it can tell you whether your puzzle is unique.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to fill a 6×6 killer sudoku (boxes are 2 rows by 3 columns, numbers 1 to 6). Its cage totals add up to 126, the right total for 6×6, so the check passes. The one-square cages give seven numbers at once. Next, the <strong>11</strong> cage in column 1, rows 2–3, can only be 5 and 6, and the <strong>3</strong> cage in column 4, rows 2–3, can only be 1 and 2. Row 1 has 2 and 6 already, so its <strong>8</strong> cage in columns 5–6 is 3 and 5, and its <strong>5</strong> cage in columns 2–3 is 1 and 4. Press Solve to see the rest; the solver confirms that this grid has exactly one answer.</p>

<h2>Common mistakes when entering a puzzle</h2>
<ul>
<li><strong>Joining two cages.</strong> Neighbouring cages often share a border that is easy to miss. If the solver says there is no answer, check the cages along thick box lines first.</li>
<li><strong>A missed one-square cage.</strong> A single square with a total is a given number – it still needs its own cage.</li>
<li><strong>Swapped digits</strong>, such as 21 typed as 12. The grand-total check usually catches these.</li>
</ul>

<h2>Practise without the solver</h2>
<p>The best way to need a solver less is to learn the common cage combinations by playing. <a href="/killer-sudoku-unlimited/">Killer Sudoku Unlimited</a> has endless grids with exactly one answer each, from 6×6 to Expert 9×9. If you like maths grids, the <a href="/calcudoku-solver/">calcudoku solver</a> handles KenKen-style puzzles with all four operations, and the <a href="/kakuro-solver/">kakuro solver</a> does number crosswords.</p>

<h2>FAQ</h2>
""" + faq_html(kssfaqs) + """
<p class="disclaimer">Unofficial tool. Not affiliated with any newspaper, magazine or puzzle publisher. Killer sudoku is a general puzzle type. The solver runs entirely in your browser; your puzzle is not sent anywhere.</p>
"""
    page("/killer-sudoku-solver/", "Killer Sudoku Solver – Free Answers, Any Grid",
         "Free killer sudoku solver: draw the cages of any 4×4, 6×6 or 9×9 killer sudoku, type the totals and get the answer with a uniqueness check.",
         body, f'<script src="/assets/killer-core.js?v={V}"></script>\n<script src="/assets/killer-solver.js?v={V}"></script>',
         [faq_schema(kssfaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Killer Sudoku Solver",
          "url": DOMAIN + "/killer-sudoku-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Kakuro unlimited ----------
    kkfaqs = [
        ("What is Kakuro Unlimited?", "Kakuro Unlimited is a free page where you can play as many kakuro puzzles as you like. Kakuro is a number crossword: instead of words you write digits, and instead of clues with meanings you get sums. Every grid here is made by our own generator, so you never run out."),
        ("How do you play kakuro?", "Fill every white square with a digit from 1 to 9. A run is a line of white squares going across or down. The number in the black square before a run is its clue: the digits in the run must add up to it, and no digit may be used twice in the same run."),
        ("What do the two numbers in a black square mean?", "A black square can start two runs. The number in its top-right corner is the clue for the run going across to the right; the number in its bottom-left corner is the clue for the run going down."),
        ("Does every kakuro here have exactly one answer?", "Yes. Before a grid is shown, our solver tries every possible filling and keeps the grid only if exactly one of them matches all the clues. You never have to guess."),
        ("What is the difference between the levels?", "Easy is a 6×6 grid (including the clue squares), Medium 7×7, Hard 8×8 and Expert 9×9 with longer runs, where a clue can be made in many more ways. The Daily kakuro is a 7×7 grid that is the same for everyone each day."),
        ("What does the Hint button do?", "If a square holds a wrong digit, the hint fixes it. Otherwise it fills one square in the shortest unfinished run and tells you where. Hints are counted in the result you share."),
        ("Is there a kakuro solver?", "Yes. In the <a href=\"/kakuro-solver/\">kakuro solver</a> you draw the black and white squares of any kakuro up to 10×10, type the clues and get the finished grid with a check that the answer is unique."),
        ("Is this connected to a newspaper or puzzle magazine?", "No. Unlimited Dailies is an independent website and is not affiliated with any newspaper, magazine or puzzle publisher. Kakuro (also called cross sums) is a general puzzle type; every grid, the design and the text on this page are our own."),
    ]
    kkgame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Kakuro Unlimited", "url": DOMAIN + "/kakuro-unlimited/",
        "description": "Free unlimited kakuro (cross sums): fill the white squares with 1 to 9 so every run adds up to its clue. Easy 6×6 to Expert 9×9 and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Logic puzzle", "Math puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    kkgame = """
<div id="kgame" data-default="easy">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="kgrid kakuro" aria-label="Kakuro grid"></div>
  <div class="kpad" role="group" aria-label="Number pad"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">✅ Kakuro solved!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/killer-sudoku-unlimited/">Killer Sudoku Unlimited</a> – sudoku with cage sums – <a href="/hashi-unlimited/">Hashi Unlimited</a>, <a href="/sumplete-unlimited/">Sumplete Unlimited</a> or <a href="/digits-unlimited/">Digits Unlimited</a> – reach a target with + − × ÷.</p>
  </div>
</div>
"""
    body = f"""
<h1>Kakuro Unlimited – Play Free Kakuro Puzzles Online</h1>
<p class="lead">The number crossword with sums for clues. Endless new grids from Easy to Expert, a daily kakuro, hints and undo – free, no sign-up.</p>
{kkgame}
<div class="ad-slot"></div>
<h2>How to play kakuro</h2>
<ol>
<li>Put a digit from <strong>1 to 9</strong> in every white square.</li>
<li>A <strong>run</strong> is an unbroken line of white squares, across or down. The clue in the black square before it is the total the run must add up to: the top-right number is for the run going across, the bottom-left number for the run going down.</li>
<li><strong>No digit twice in a run.</strong> A two-square run with clue 4 is 1 and 3 – never 2 and 2.</li>
<li>Squares that break a rule turn red, so you can spot a slip at once. The grid is solved when every run adds up.</li>
</ol>
<p>Got a kakuro from a book or app that will not come out? Draw it into the <a href="/kakuro-solver/">kakuro solver</a> to see the answer.</p>

<h2>Why play unlimited kakuro?</h2>
<p>Kakuro, also known as cross sums, looks like a crossword but needs only simple addition. What makes it hard is choosing which digits make up each total without repeating one. Puzzle books run out and many apps limit how many grids you get each day. Here every new grid is generated on the spot and checked by our solver, so you can play as long as you like. Start with the small Easy grids to learn the common sums, move on to Medium once you finish without hints, and keep Hard and Expert for long runs where a clue can be made in many ways. Each puzzle has its own number in the address bar, so you can send the same grid to a friend and race them.</p>
<ul>
<li><strong>Four levels</strong>: Easy 6×6, Medium 7×7, Hard 8×8 and Expert 9×9 (the size includes the clue squares).</li>
<li><strong>Exactly one answer</strong> for every grid, checked before you see it.</li>
<li><strong>A daily kakuro</strong> of our own, the same for everyone, with a streak and an archive of past dailies.</li>
<li><strong>Hints, undo and restart</strong>, plus live red marks for repeated digits and wrong totals.</li>
<li><strong>Fast on any phone</strong>: grids are built in the background, so the page never freezes.</li>
<li><strong>Share your result</strong> – the shared grid shows only the shape, never the digits.</li>
</ul>

<h2>Kakuro strategy: six tips</h2>
<h3>1. Learn the sums with only one combination</h3>
<p>Some clues can be made in just one way. Two squares: 3 = 1+2, 4 = 1+3, 16 = 7+9, 17 = 8+9. Three squares: 6 = 1+2+3, 7 = 1+2+4, 23 = 6+8+9, 24 = 7+8+9. Four squares: 10 = 1+2+3+4, 11 = 1+2+3+5, 29 = 5+7+8+9, 30 = 6+7+8+9. These are the doors into every grid.</p>
<h3>2. Cross two runs</h3>
<p>Each white square sits in one across run and one down run. Only digits allowed by both can go there. If an across run must be 1 and 3 and the down run through one of its squares must be 7, 8 or 9 plus something small, the overlap is often a single digit.</p>
<h3>3. Use the highest and lowest possible totals</h3>
<p>Three squares hold at least 1+2+3 = 6 and at most 7+8+9 = 24. A clue near either end leaves few choices: a three-square 22 must contain a 9 (5+8+9 or 6+7+9).</p>
<h3>4. Watch for digits that cannot appear</h3>
<p>In a two-square run of 10, the digit 5 is impossible because it would need a second 5. In a two-square run of 15 only 6, 7, 8 and 9 can appear. Ruling digits out is often faster than finding the right one.</p>
<h3>5. Close a run with simple subtraction</h3>
<p>Once all but one square of a run are filled, the last digit is the clue minus the others. Short runs finish first, so fill them and then use them to open longer runs.</p>
<h3>6. Look for open 2×2 blocks</h3>
<p>Where four white squares form a block, the digits on one diagonal can sometimes be swapped with the other without changing any total. Our grids never allow this, so the clues around such a block always contain the extra fact that settles it – usually a run with a single combination.</p>

<h2>Worked example</h2>
<p>Here is how Easy puzzle #1 starts. Row 2 has an across clue of <strong>16</strong> over two squares, so those squares hold 7 and 9. The last column has a down clue of <strong>3</strong> over two squares (rows 4 and 5), so they hold 1 and 2. Row 4 ends with an across clue of <strong>5</strong> over two squares: that is 1+4 or 2+3, and because its last square is 1 or 2, the square before it is 4 or 3. Column 4 has a down clue of <strong>12</strong> over two squares; its top square is 7 or 9 from row 2, so the square below it is 5 or 3. Row 3 has <strong>17</strong> over four squares, and its first two squares also belong to down runs of 15 and 19 – keep crossing across and down options like this and every square falls into place without guessing.</p>

<h2>Daily kakuro archive</h2>
<p>Past daily puzzles stay playable here. Archive puzzles count towards your stats; only today's puzzle extends your streak.</p>
{game_archive(datetime.date(2026, 12, 8), "/kakuro-unlimited/")}

<h2>Frequently asked questions</h2>
{faq_html(kkfaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by any newspaper, magazine or puzzle publisher. Kakuro (cross sums) is a general puzzle type; every puzzle on this page is created by our own code.</p>
"""
    page("/kakuro-unlimited/", "Kakuro Unlimited – Play Free Kakuro Puzzles Online",
         "Play kakuro unlimited for free: fill the white squares so every run adds up to its clue. Easy to Expert grids, a daily puzzle, hints, no sign-up.",
         body, f'<script src="/assets/kakuro-core.js?v={V}"></script>\n<script src="/assets/kakuro.js?v={V}"></script>', [kkgame_schema, faq_schema(kkfaqs)])

    # ---------- Kakuro solver ----------
    kksofaqs = [
        ("How do I enter my kakuro?", "Choose the grid size, counting the clue squares too. Tap a square and press <em>Make it black</em> or <em>Make it white</em> until the shape matches your puzzle. Then tap each black square that has clues, type its across and down totals and press <em>Set clues</em>. Press Solve when every run has a clue."),
        ("Which puzzles can it solve?", "Any kakuro (cross sums) with the usual rules – digits 1 to 9, no digit repeated in a run, every run adding up to its clue – on a grid up to 10×10 including clue squares."),
        ("What if it says a run has no clue?", "Every line of white squares needs a total in the black square just before it – to its left for an across run, above it for a down run. The solver selects the black square that is missing a total so you can type it."),
        ("Does it tell me if my puzzle has more than one answer?", "Yes. After it finds the first answer it keeps searching for a second one. If it finds one, it says so, which usually means a clue was typed wrong."),
        ("Is my puzzle sent anywhere?", "No. The solver runs entirely in your browser, in the background so the page stays responsive. Nothing you enter is uploaded or stored."),
    ]
    body = """
<h1>Kakuro Solver – Get the Answer to Any Kakuro Puzzle</h1>
<p class="lead">Draw your kakuro's black and white squares, type the clues and get the finished grid in a second, with a check that the answer is unique.</p>
<form id="kksolver" class="card" autocomplete="off">
  <p><label>Grid size (with clue squares): <select name="size"><option value="5">5×5</option><option value="6">6×6</option><option value="7" selected>7×7</option><option value="8">8×8</option><option value="9">9×9</option><option value="10">10×10</option></select></label></p>
  <div class="kgrid kakuro" aria-label="Your kakuro grid: tap a square to choose it"></div>
  <p class="stats" data-sel></p>
  <p><button class="btn" type="button" data-toggle>Make it black</button></p>
  <p><label>Across <input name="across" inputmode="numeric" maxlength="2" size="3"></label>
  <label>Down <input name="down" inputmode="numeric" maxlength="2" size="3"></label>
  <button class="btn" type="button" data-setclue>Set clues</button></p>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="kksolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on a kakuro? Three steps to the answer</h2>
<ol>
<li><strong>Match the shape.</strong> Pick the grid size, then tap squares and switch them between black and white until the grid looks like yours. The top row and left column start black, because they hold the first clues.</li>
<li><strong>Type the clues.</strong> Tap a black square, type the across total (the run to its right) and the down total (the run below it), and press <em>Set clues</em>. Leave a box empty if that direction has no run.</li>
<li><strong>Press Solve.</strong> The digits appear in the white squares, and the message says whether this is the only answer.</li>
</ol>
<p>Only want a nudge? Copy one or two digits into your own grid and carry on from there.</p>

<h2>How the solver works</h2>
<p>The solver first turns your grid into runs: each unbroken line of white squares, across or down, with the clue in the black square before it. It then fills the grid square by square, always choosing the square with the fewest possible digits. A digit is possible only if both runs through that square can still reach their totals with different digits – for example, every square of a two-square run of 17 must be 8 or 9. Dead ends are dropped at once, so most puzzles are solved in a fraction of a second. After the first answer it keeps looking for a second one, which is how it can tell you whether your puzzle is unique.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to fill a 6×6 kakuro. Its row 2 has an across clue of 16 over two squares, so the solver knows at once those squares are 7 and 9. The down clue of 3 in the last column covers two squares, which can only be 1 and 2. The down clue of 12 in column 4 links to row 2: its top square is 7 or 9, so the square under it must be 5 or 3. The solver keeps narrowing squares like this; press Solve to see the finished grid and the message that this puzzle has exactly one answer.</p>

<h2>Common mistakes when entering a puzzle</h2>
<ul>
<li><strong>Across and down swapped.</strong> In printed grids the across clue is usually above the diagonal line and the down clue below it. If the solver finds no answer, check these first.</li>
<li><strong>A white square left black</strong> (or the other way round). One wrong colour splits or joins runs and changes every total around it.</li>
<li><strong>Swapped digits</strong> in a clue, such as 21 typed as 12.</li>
</ul>

<h2>Practise without the solver</h2>
<p>The best way to need a solver less is to learn the common sums by playing. <a href="/kakuro-unlimited/">Kakuro Unlimited</a> has endless grids with exactly one answer each, from Easy to Expert. If you like sums in a sudoku grid, the <a href="/killer-sudoku-solver/">killer sudoku solver</a> handles cage-sum puzzles too.</p>

<h2>FAQ</h2>
""" + faq_html(kksofaqs) + """
<p class="disclaimer">Unofficial tool. Not affiliated with any newspaper, magazine or puzzle publisher. Kakuro (cross sums) is a general puzzle type. The solver runs entirely in your browser; your puzzle is not sent anywhere.</p>
"""
    page("/kakuro-solver/", "Kakuro Solver – Free Answers for Any Kakuro Grid",
         "Free kakuro solver: draw the black and white squares of any kakuro up to 10×10, type the clues and get the answer with a uniqueness check.",
         body, f'<script src="/assets/kakuro-core.js?v={V}"></script>\n<script src="/assets/kakuro-solver.js?v={V}"></script>',
         [faq_schema(kksofaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Kakuro Solver",
          "url": DOMAIN + "/kakuro-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Hashi unlimited ----------
    hsfaqs = [
        ("What is Hashi Unlimited?", "Hashi Unlimited is a free page where you can play as many hashi (bridges) puzzles as you like. Every board is made by our own generator the moment you ask for it, so you never run out and never see the same board twice unless you share its link."),
        ("How do you play hashi?", "Each circle is an island with a number. Join the islands with straight bridges across or down so that each island has exactly as many bridges as its number. Two islands can share one or two bridges, bridges may not cross each other or pass over an island, and at the end every island must be connected into one group."),
        ("What does hashi mean?", "Hashi is short for hashiwokakero, Japanese for \"build bridges\". In English the puzzle is often called Bridges or Bridge Puzzle. It is a general puzzle type with simple public rules, like sudoku or nonograms."),
        ("Does every puzzle have exactly one answer?", "Yes. Before a board is shown, our solver searches every way to lay the bridges and keeps the board only if exactly one of them follows all the rules – including the rule that all islands are joined. You can always solve it by logic."),
        ("What is the difference between the levels?", "Easy is a 7×7 board with 10 islands, Medium 9×9 with 16, Hard 11×11 with 24 and Expert 13×13 with 34 islands, where long chains of reasoning are needed. The Daily hashi is a 9×9 board that is the same for everyone each day."),
        ("How do I add and remove bridges?", "Tap an island, then tap a neighbouring island in the same row or column. The first tap adds one bridge, the second makes it a double bridge and the third removes it. On a keyboard, select an island and press an arrow key."),
        ("What does the Hint button do?", "If you have a wrong bridge, the hint fixes it first. Otherwise it lays one correct bridge and tells you which two islands it joins. Hints are counted in the result you share."),
        ("Is there a hashi solver?", "Yes. In the <a href=\"/hashi-solver/\">hashi solver</a> you type the islands of any bridges puzzle up to 15×15 and get every bridge drawn, with a check that the answer is unique."),
        ("Is this connected to Nikoli or a puzzle magazine?", "No. Unlimited Dailies is an independent website and is not affiliated with Nikoli, any newspaper, magazine or puzzle app. Hashi is a general puzzle type; every board, the design and the text on this page are our own."),
    ]
    hsgame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Hashi Unlimited", "url": DOMAIN + "/hashi-unlimited/",
        "description": "Free unlimited hashi (bridges) puzzles: join the numbered islands with straight bridges. Easy 7×7 to Expert 13×13 and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Logic puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    hsgame = """
<div id="hgame" data-default="easy">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="hgrid" aria-label="Hashi board"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">✅ Hashi solved!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/zip-unlimited/">Zip Unlimited</a> – one line through every square – <a href="/nonogram-unlimited/">Nonogram Unlimited</a> or <a href="/kakuro-unlimited/">Kakuro Unlimited</a>.</p>
  </div>
</div>
"""
    body = f"""
<h1>Hashi Unlimited – Play Free Bridges Puzzles Online</h1>
<p class="lead">Join the numbered islands with bridges. Endless new boards from Easy to Expert, a daily hashi, hints and undo – free, no sign-up.</p>
{hsgame}
<div class="ad-slot"></div>
<h2>How to play hashi</h2>
<ol>
<li>Every circle is an <strong>island</strong>. Its number says how many bridges must end at it.</li>
<li>Bridges run in <strong>straight lines</strong>, across or down, between two islands with nothing in between. Tap one island, then the other.</li>
<li>Two islands can be joined by <strong>one or two bridges</strong> – never three. Tap the pair again for a double bridge, a third time to remove it.</li>
<li>Bridges may <strong>not cross</strong> each other.</li>
<li>When you finish, <strong>all islands must be connected</strong> into one group, so you could walk from any island to any other.</li>
</ol>
<p>An island turns green when it has exactly its number of bridges and red when it has too many. Have a bridges puzzle from a book or app that will not come out? Type it into the <a href="/hashi-solver/">hashi solver</a>.</p>

<h2>Why play unlimited hashi?</h2>
<p>Hashi – also called Bridges or hashiwokakero – needs no maths beyond counting to eight, yet good boards take real thought because every bridge you draw limits the islands around it. Puzzle books run out and many apps give only one board a day. Here every board is generated on the spot and checked by our solver, so you can play as long as you like. Start with Easy to get used to the counting, move to Medium when you finish without hints, and keep Hard and Expert for long sessions where the last few bridges depend on the rule that everything must be joined. Each board has its own number in the address bar, so you can send the same puzzle to a friend and race.</p>
<ul>
<li><strong>Four levels</strong>: Easy 7×7 with 10 islands, Medium 9×9 with 16, Hard 11×11 with 24 and Expert 13×13 with 34.</li>
<li><strong>Exactly one answer</strong> for every board, checked before you see it.</li>
<li><strong>A daily hashi</strong> of our own, the same for everyone, with a streak and an archive of past dailies.</li>
<li><strong>Hints, undo and restart</strong>, plus green and red islands so you see your progress at a glance.</li>
<li><strong>Fast on any phone</strong>: boards are built in the background, so the page never freezes.</li>
<li><strong>Share your result</strong> without spoilers – just the level, island count and your time.</li>
</ul>

<h2>Hashi strategy: seven tips</h2>
<h3>1. Count the neighbours</h3>
<p>An island can connect to at most four neighbours – one in each direction – and at most two bridges to each. So a 4 with only two neighbours needs a double bridge to both. An 8 always has double bridges in all four directions, and a 6 with three neighbours needs doubles to all three.</p>
<h3>2. Odd numbers with few neighbours</h3>
<p>A 3 with two neighbours must have at least one bridge to each of them, because two bridges to one side still leave one to place. A 5 with three neighbours, or a 7 with four, works the same way: draw one bridge to every neighbour straight away.</p>
<h3>3. Corners and edges</h3>
<p>Islands at the edge of the board have fewer possible directions. A 4 in a corner and a 6 on an edge are always fully forced. Start every new board by scanning the border.</p>
<h3>4. Never shut a group away</h3>
<p>Two 1s next to each other can never be joined to each other: they would form a closed pair cut off from the rest. The same goes for two 2s joined by a double bridge. Use this to rule bridges out – it is often the only way into a Hard board.</p>
<h3>5. Use blocked lines</h3>
<p>Once a bridge is drawn, any bridge that would cross it is impossible. That can take a neighbour away from an island on the other side and suddenly force its remaining bridges.</p>
<h3>6. Finish an island, then look at its neighbours</h3>
<p>When an island is green, every direction without a bridge is closed. Its neighbours lose an option, and often one of them becomes forced. Work outwards in waves like this.</p>
<h3>7. Think about the last link</h3>
<p>Near the end, check which groups are still separate. If only one possible bridge can join two groups, it must be part of the answer – that is the connection rule doing its work.</p>

<h2>Worked example</h2>
<p>Here is a typical opening from one of our Medium boards. A <strong>4</strong> sits in the top-left corner with one neighbour to the right and one below, so it takes a double bridge each way – two moves for free. On the right edge a <strong>3</strong> has only two neighbours, so it gets at least one bridge to each. Lower down, two <strong>1</strong>s face each other across three empty squares; they cannot join each other, because that pair would be cut off from all other islands, so each 1 must link to some other neighbour. With those bridges drawn, a bridge from the top row now blocks a column, which leaves a <strong>2</strong> in the middle with only one neighbour – a double bridge. Keep going like this and the board falls into place without a single guess.</p>

<h2>Daily hashi archive</h2>
<p>Past daily puzzles stay playable here. Archive puzzles count towards your stats; only today's puzzle extends your streak.</p>
{game_archive(datetime.date(2026, 12, 9), "/hashi-unlimited/")}

<h2>Frequently asked questions</h2>
{faq_html(hsfaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by Nikoli or any newspaper, magazine or puzzle publisher. Hashi (Bridges) is a general puzzle type; every puzzle on this page is created by our own code.</p>
"""
    page("/hashi-unlimited/", "Hashi Unlimited – Play Free Bridges Puzzles Online",
         "Play hashi unlimited for free: join the numbered islands with bridges. Easy to Expert boards, a daily bridges puzzle, hints and undo, no sign-up.",
         body, f'<script src="/assets/hashi-core.js?v={V}"></script>\n<script src="/assets/hashi.js?v={V}"></script>', [hsgame_schema, faq_schema(hsfaqs)])

    # ---------- Hashi solver ----------
    hssofaqs = [
        ("How do I enter my hashi puzzle?", "Choose the board size, tap a square where your puzzle has an island and press its number on the pad (or type it on a keyboard). Use ⌫ to remove an island. When every island is in place, press Solve."),
        ("Which puzzles can it solve?", "Any hashi or bridges puzzle with the usual rules – straight bridges across or down, at most two between the same islands, no crossing, all islands connected – on a square board from 5×5 to 15×15."),
        ("Why does it say the numbers add up to an odd total?", "Every bridge ends at two islands, so it is counted twice. That means the island numbers of a real puzzle always add up to an even total. An odd total almost always means one number was typed wrong."),
        ("Does it tell me if my puzzle has more than one answer?", "Yes. After it finds an answer it keeps looking for a second one. If it finds one, it says so – usually a sign that an island is missing or a number is wrong."),
        ("Is my puzzle sent anywhere?", "No. The solver runs entirely in your browser, in the background so the page stays responsive. Nothing you enter is uploaded or stored."),
    ]
    body = """
<h1>Hashi Solver – Answer Any Bridges Puzzle Step by Step</h1>
<p class="lead">Place your puzzle's islands, press Solve and see every bridge drawn in a second, with a check that the answer is the only one.</p>
<form id="hssolver" class="card" autocomplete="off">
  <p><label>Board size: <select name="size"><option value="5">5×5</option><option value="7">7×7</option><option value="8">8×8</option><option value="9" selected>9×9</option><option value="10">10×10</option><option value="11">11×11</option><option value="12">12×12</option><option value="13">13×13</option><option value="15">15×15</option></select></label></p>
  <div class="hgrid" aria-label="Your hashi board: tap a square, then a number"></div>
  <div class="kpad" role="group" aria-label="Island number"></div>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="hssolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on a bridges puzzle? Three steps to the answer</h2>
<ol>
<li><strong>Pick the size.</strong> Count the rows of your puzzle and choose the same board size.</li>
<li><strong>Place the islands.</strong> Tap each square that holds a circle and press its number. Empty squares stay as dots.</li>
<li><strong>Press Solve.</strong> All bridges are drawn – double lines for double bridges – and the message says whether this is the only answer.</li>
</ol>
<p>Only want a nudge? Copy one or two bridges into your own puzzle and carry on from there.</p>

<h2>How the solver works</h2>
<p>First the solver finds every pair of islands that can see each other in a straight line with nothing in between – those are the only places a bridge can go. Each place can hold 0, 1 or 2 bridges. The solver then narrows these choices with the island numbers: if an island's other bridges cannot reach its number, a bridge is forced; if they already fill it, the rest must be empty. A drawn bridge closes every line it would cross. After each step it checks that all islands can still be joined into one group and drops any branch where they cannot. Only when no rule helps does it try a choice and follow it. Most puzzles are finished in a few milliseconds, and it then keeps searching for a second answer so it can tell you whether yours is unique.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to fill a 7×7 board from our Easy level. Look first at the islands on the edge: a number that equals twice its neighbour count, such as a 4 with two neighbours, is solved at once with double bridges. Islands with odd numbers and few neighbours get one bridge to each side. Then the connection rule removes bridges that would close off a pair of islands. Press Solve to compare your own reasoning with the finished board and the message that it has exactly one answer.</p>

<h2>Common mistakes when entering a puzzle</h2>
<ul>
<li><strong>Wrong board size.</strong> If your puzzle is 10×10 and you enter it on 9×9, islands shift and the lines between them change.</li>
<li><strong>A missing island.</strong> One forgotten circle changes which islands can see each other. The odd-total check catches many of these.</li>
<li><strong>Island in the wrong square.</strong> Two islands one square apart in different rows cannot be joined – check that rows and columns line up with your puzzle.</li>
</ul>

<h2>Practise without the solver</h2>
<p>The best way to need a solver less is to play. <a href="/hashi-unlimited/">Hashi Unlimited</a> has endless boards with exactly one answer each, from Easy 7×7 to Expert 13×13, plus a daily puzzle. If you like path puzzles, the <a href="/zip-solver/">Zip solver</a> works on one-line puzzles too, and <a href="/zip-unlimited/">Zip Unlimited</a> has endless numbered-path boards to play.</p>

<h2>FAQ</h2>
""" + faq_html(hssofaqs) + """
<p class="disclaimer">Unofficial tool. Not affiliated with Nikoli or any newspaper, magazine or puzzle app. Hashi (Bridges) is a general puzzle type. The solver runs entirely in your browser; your puzzle is not sent anywhere.</p>
"""
    page("/hashi-solver/", "Hashi Solver – Free Bridges Puzzle Answers",
         "Free hashi solver: place the islands of any bridges puzzle up to 15×15, press Solve and see every bridge drawn, with a check that the answer is unique.",
         body, f'<script src="/assets/hashi-core.js?v={V}"></script>\n<script src="/assets/hashi-solver.js?v={V}"></script>',
         [faq_schema(hssofaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Hashi Solver",
          "url": DOMAIN + "/hashi-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Futoshiki unlimited ----------
    ftfaqs = [
        ("What is Futoshiki Unlimited?", "Futoshiki Unlimited is a free page where you can play as many futoshiki puzzles as you like. Each grid is built by our own generator when you ask for it and checked by our solver, so you never run out of puzzles and every one can be solved by logic."),
        ("How do you play futoshiki?", "Fill every square with a number from 1 to the size of the grid – 1 to 5 on a 5×5 board – so that no number repeats in any row or column. Between some squares there is a sign: the number on the open side of &lt; or &gt; must be bigger than the number at the point. Vertical signs (∧ and ∨) work the same way between a square and the one below it."),
        ("What does futoshiki mean?", "Futoshiki is Japanese for \"not equal\" or \"inequality\". The puzzle is also known as an inequality puzzle or \"more or less\". It is a general puzzle type with simple public rules, like sudoku."),
        ("Does every puzzle have exactly one answer?", "Yes. Before a grid is shown, our solver searches all possible fillings and keeps the grid only if exactly one of them matches every sign and given number. That means you never need to guess."),
        ("What is the difference between the levels?", "Easy is a 4×4 grid, Medium 5×5, Hard 6×6 and Expert 7×7. Easier levels get a few extra signs; Expert has only the signs needed for a single answer, so you have to chain long runs of reasoning. The Daily futoshiki is a 5×5 grid that is the same for everyone each day."),
        ("Why are there almost no starting numbers?", "In futoshiki the signs do most of the work. Our generator removes every clue it can while keeping one answer, and it removes the starting numbers first, so most grids begin with only signs – a chain like 4 &gt; ? &gt; ? &gt; ? on a 4×4 grid is enough to fill a whole row."),
        ("What does the Hint button do?", "If a number you entered is wrong, the hint fixes it first. Otherwise it fills the next empty square with the right number and tells you where. Hints are counted in the result you share."),
        ("Is there a futoshiki solver?", "Yes. In the <a href=\"/futoshiki-solver/\">futoshiki solver</a> you type the numbers and signs of any puzzle from 3×3 to 9×9 and get the finished grid, with a check that the answer is unique."),
        ("Is this connected to a newspaper or puzzle app?", "No. Unlimited Dailies is an independent website and is not affiliated with any newspaper, magazine or puzzle app that publishes futoshiki. Every grid, the design and the text on this page are our own."),
    ]
    ftgame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Futoshiki Unlimited", "url": DOMAIN + "/futoshiki-unlimited/",
        "description": "Free unlimited futoshiki puzzles: fill the grid so no number repeats and every greater-than and less-than sign is true. 4×4 to 7×7 and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Logic puzzle", "Number puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    ftgame = """
<div id="fgame" data-default="easy">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="fgrid" aria-label="Futoshiki grid with inequality signs"></div>
  <div class="kpad" role="group" aria-label="Number pad"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">✅ Futoshiki solved!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/skyscrapers-unlimited/">Skyscrapers Unlimited</a> – the building-heights grid – <a href="/calcudoku-unlimited/">Calcudoku Unlimited</a> or <a href="/kakuro-unlimited/">Kakuro Unlimited</a>.</p>
  </div>
</div>
"""
    body = f"""
<h1>Futoshiki Unlimited – Free Futoshiki Puzzles Online</h1>
<p class="lead">Fill the grid so no number repeats and every &lt; and &gt; sign is true. Endless new puzzles from 4×4 to 7×7, a daily futoshiki, hints and undo – free, no sign-up.</p>
{ftgame}
<div class="ad-slot"></div>
<h2>How to play futoshiki</h2>
<ol>
<li><strong>Use each number once per line.</strong> On a 5×5 grid every row and every column holds 1, 2, 3, 4 and 5 exactly once.</li>
<li><strong>Obey the signs.</strong> A sign between two squares says which number is bigger: in 4 &gt; 2 the open side faces the bigger number. Signs between rows (∧ and ∨) point at the smaller number in the same way.</li>
<li><strong>Grey squares are given.</strong> Some grids start with a number or two; they cannot be changed.</li>
<li><strong>Tap a square, then a number</strong> on the pad, or use the arrow keys and digits on a keyboard. Repeats and broken signs turn red at once.</li>
</ol>
<p>Have a futoshiki from a newspaper or puzzle book that will not come out? Type it into the <a href="/futoshiki-solver/">futoshiki solver</a>.</p>

<h2>Why play unlimited futoshiki?</h2>
<p>Futoshiki looks like a small sudoku, but it plays very differently: instead of boxes you have signs, and a single chain of signs can decide a whole row. It needs no arithmetic at all – only comparing numbers – so it suits players of every age and is a favourite warm-up for logic fans. Newspapers usually print one grid a day, and many apps lock more behind a subscription. Here every grid is generated on the spot and checked by our solver, so you can play as many as you like. Start on Easy 4×4 grids to learn how chains of signs work, move to Medium 5×5 when you finish without hints, and keep Hard 6×6 and Expert 7×7 for longer sessions. Every grid has its own number in the address bar, so you can send the same puzzle to a friend and race.</p>
<ul>
<li><strong>Four levels</strong>: Easy 4×4, Medium 5×5, Hard 6×6 and Expert 7×7, plus a daily 5×5.</li>
<li><strong>Exactly one answer</strong> for every grid, checked before you see it.</li>
<li><strong>A daily futoshiki</strong> of our own, the same for everyone, with a streak and an archive of past dailies.</li>
<li><strong>Live mistake check</strong>, undo, restart and a hint that fixes your first wrong square.</li>
<li><strong>Fast on any phone</strong>: grids are built in the background, so the page never freezes.</li>
<li><strong>Share your result</strong> with your time and grid size – no spoilers.</li>
</ul>

<h2>Futoshiki strategy: six tips</h2>
<h3>1. Ends of a chain</h3>
<p>The smallest number can never sit on the open side of a sign, and the biggest number can never sit at the point. So on a 5×5 grid a square that is bigger than its neighbour cannot be 1, and a square that is smaller cannot be 5. Mark these at the start.</p>
<h3>2. Count the length of a chain</h3>
<p>A chain a &gt; b &gt; c of three squares means a is at least 3 and c is at most 3 on any grid. A chain of four on a 4×4 grid fixes the whole row as 4, 3, 2, 1. The longer the chain, the fewer numbers fit at its ends.</p>
<h3>3. Follow chains around corners</h3>
<p>Chains do not have to be straight. If a square is bigger than the square to its left and also bigger than the one below it, it has two smaller neighbours – on a 4×4 grid that alone rules out 1 and often 2.</p>
<h3>4. Look for the only place</h3>
<p>Pick a number, say 5 on a 5×5 grid, and look along one row: every square at the point of a sign is ruled out. If only one square is left for the 5, it goes there. This "only place" check, done row by row and column by column, cracks most Medium grids.</p>
<h3>5. Pairs and triples</h3>
<p>When two squares in a row can only hold the same two numbers, those numbers are used up for the rest of that row. The same works with three squares and three numbers on larger grids.</p>
<h3>6. Push information along the signs</h3>
<p>Each time you place a number, look at its signs again. A 2 with a &lt; sign next to it means the neighbour is 3 or more; that may be the last step needed to place a number in the next row.</p>

<h2>Worked example</h2>
<p>Easy puzzle #1 is a 4×4 grid with a single given number: a 2 in the bottom-right corner. Row 3 has the chain <strong>a &gt; b &gt; c</strong> across its first three squares, so its first square is at least 3. Above it, the sign in column 1 says row 2 is bigger than row 3 – and the only number bigger than 3 is 4, so row 2, column 1 is 4 and row 3, column 1 is 3. Row 3 then reads 3 &gt; 2 &gt; 1, with 4 in the last square. In column 1 only 1 and 2 are left; row 4 already has its 2, so row 4, column 1 is 1 and row 1, column 1 is 2. Row 4 needs 3 and 4 in the middle with a &lt; sign between them: 3 then 4. Column 2 now has only 1 and 4 left for rows 1 and 2, and the ∨ sign says row 1 is bigger, so row 1 gets the 4. The last few squares follow from the rows – and at no point did we need to guess.</p>

<h2>Daily futoshiki archive</h2>
<p>Past daily puzzles stay playable here. Archive puzzles count towards your stats; only today's puzzle extends your streak.</p>
{game_archive(datetime.date(2026, 12, 10), "/futoshiki-unlimited/")}

<h2>Frequently asked questions</h2>
{faq_html(ftfaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by any newspaper, magazine or puzzle publisher. Futoshiki is a general puzzle type; every puzzle on this page is created by our own code.</p>
"""
    page("/futoshiki-unlimited/", "Futoshiki Unlimited – Free Futoshiki Puzzles Online",
         "Play futoshiki unlimited for free: fill the grid so no number repeats and every greater-than sign is true. 4×4 to 7×7, a daily puzzle, hints, no sign-up.",
         body, f'<script src="/assets/futoshiki-core.js?v={V}"></script>\n<script src="/assets/futoshiki.js?v={V}"></script>', [ftgame_schema, faq_schema(ftfaqs)])

    # ---------- Futoshiki solver ----------
    ftsofaqs = [
        ("How do I enter my futoshiki puzzle?", "Choose the grid size. Tap a square and press its number on the pad (or type it) for every given number. Then tap the small dots between squares to set the signs: one tap gives &lt; (or ∧), a second tap &gt; (or ∨), a third tap removes the sign. Press Solve when everything matches your puzzle."),
        ("Which puzzles can it solve?", "Any futoshiki or inequality puzzle with the usual rules – numbers 1 to n once in every row and column, plus greater-than and less-than signs between neighbouring squares – from 3×3 to 9×9, with or without starting numbers."),
        ("Which way round do the signs go?", "The open side faces the bigger number and the point faces the smaller one, just like in maths: 4 &gt; 2. Between two rows, ∧ means the upper square is smaller and ∨ means the upper square is bigger."),
        ("What if it says there is no answer?", "Then no grid fits the numbers and signs you entered. Usually one sign points the wrong way or a number sits in the wrong square. Compare your grid with the puzzle line by line."),
        ("What if my puzzle has more than one answer?", "Published futoshiki have exactly one answer. If your entry allows several, the solver shows one of them and tells you, which usually means a sign or number is missing."),
        ("Is my puzzle sent anywhere?", "No. The solver runs entirely in your browser, in the background so the page stays responsive. Nothing you enter is uploaded or stored."),
    ]
    body = """
<h1>Futoshiki Solver – Answer Any Inequality Puzzle</h1>
<p class="lead">Type your puzzle's numbers and signs, press Solve and get the finished grid in a moment – with a check that the answer is the only one.</p>
<form id="fsolver" class="card" autocomplete="off">
  <p><label>Grid size: <select name="size"><option value="3">3×3</option><option value="4">4×4</option><option value="5" selected>5×5</option><option value="6">6×6</option><option value="7">7×7</option><option value="8">8×8</option><option value="9">9×9</option></select></label></p>
  <div class="fgrid" aria-label="Your futoshiki: tap a square for a number, tap a dot for a sign"></div>
  <div class="kpad" role="group" aria-label="Number pad"></div>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="fsolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on today's futoshiki? Three steps to the answer</h2>
<ol>
<li><strong>Pick the size</strong> of your grid.</li>
<li><strong>Copy the clues.</strong> Tap each square that has a number and press it on the pad. Tap the dots between squares to add the signs exactly as printed.</li>
<li><strong>Press Solve.</strong> The missing numbers appear in blue, and the message says whether this is the only answer.</li>
</ol>
<p>Only want a nudge? Copy one number into your own grid and carry on by yourself.</p>

<h2>How the solver works</h2>
<p>The solver keeps a list of possible numbers for every square. Each given number is removed from the rest of its row and column. Each sign trims both squares: the square at the point must be smaller than the biggest option of its neighbour, and the square on the open side must be bigger than the smallest. It also checks every row and column for a number that has only one possible place left. These rules repeat until nothing changes. Only then does it try a number in the square with the fewest options and follow it, undoing the choice if it leads to a contradiction. Most grids are solved in a few milliseconds. It then keeps looking for a second answer, which is how it can tell you whether your puzzle is unique.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to fill a 4×4 grid of our own that has no starting numbers at all. The top row is a chain of three signs: <strong>? &gt; ? &gt; ? &gt; ?</strong>. Four different numbers in falling order on a 4×4 grid can only be 4, 3, 2, 1, so the first row is solved at once. Under the 2 in column 3 there is a ∨ sign, so the square below must be smaller than 2 – it is 1. From there the &lt; signs in rows 2, 3 and 4 and the ∨ and ∧ signs in column 1 settle the other squares. Press Solve to compare your reasoning with the finished grid and the message that it is the only answer.</p>

<h2>Common mistakes when entering a puzzle</h2>
<ul>
<li><strong>A sign the wrong way round.</strong> Check that the open side of each sign faces the bigger number, exactly as in your puzzle.</li>
<li><strong>A sign between the wrong squares.</strong> The dots sit between neighbours; a sign placed one gap to the left changes the whole row.</li>
<li><strong>Wrong grid size.</strong> A 6×6 puzzle entered on 5×5 has no answer, because each row needs one more number.</li>
</ul>

<h2>Practise without the solver</h2>
<p>The quickest way to need a solver less is to play. <a href="/futoshiki-unlimited/">Futoshiki Unlimited</a> has endless grids with exactly one answer each, from Easy 4×4 to Expert 7×7, plus a daily puzzle. If you like number grids with arithmetic, the <a href="/calcudoku-solver/">calcudoku solver</a> handles KenKen-style cages.</p>

<h2>FAQ</h2>
""" + faq_html(ftsofaqs) + """
<p class="disclaimer">Unofficial tool. Not affiliated with any newspaper, magazine or puzzle app. Futoshiki is a general puzzle type. The solver runs entirely in your browser; your puzzle is not sent anywhere.</p>
"""
    page("/futoshiki-solver/", "Futoshiki Solver – Free Answers for Any Futoshiki",
         "Free futoshiki solver: type the numbers and greater-than or less-than signs of any puzzle from 3×3 to 9×9 and get the answer with a uniqueness check.",
         body, f'<script src="/assets/futoshiki-core.js?v={V}"></script>\n<script src="/assets/futoshiki-solver.js?v={V}"></script>',
         [faq_schema(ftsofaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Futoshiki Solver",
          "url": DOMAIN + "/futoshiki-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Skyscrapers unlimited ----------
    skfaqs = [
        ("What is Skyscrapers Unlimited?", "Skyscrapers Unlimited is a free page where you can play as many skyscrapers puzzles as you like. Every grid is made by our own generator when you ask for it and checked by our solver, so you never run out and every puzzle can be solved by logic alone."),
        ("How do you play the skyscrapers puzzle?", "Each square holds a building from 1 to the size of the grid – 1 to 5 on a 5×5 board – and every height appears once in each row and column. A number outside the grid says how many buildings you can see from that spot, looking along the row or column. Taller buildings hide every shorter building behind them."),
        ("What does a clue of 1 mean?", "Only one building is visible, so the tallest building must stand right next to the clue. A clue equal to the size of the grid is the opposite: every building is visible, so the row rises 1, 2, 3 … in order from that side."),
        ("Does every puzzle have exactly one answer?", "Yes. Before a grid is shown, our solver tries every possible city and keeps the grid only if exactly one of them matches all the clues. You never have to guess."),
        ("What is the difference between the levels?", "Easy is a 4×4 grid, Medium 5×5, Hard 6×6 and Expert 7×7. Easier levels get a few extra edge clues; Hard and Expert keep only the clues needed for a single answer and may start with a few given heights. The daily skyscrapers puzzle is a 5×5 grid that is the same for everyone each day."),
        ("Why does a clue turn green or red?", "As soon as a row or column is full, its clues are checked: green means the number of visible buildings matches, red means it does not. Repeated heights in a row or column are marked red straight away."),
        ("What does the Hint button do?", "If a height you entered is wrong, the hint fixes it first. Otherwise it fills the next empty square and tells you where. Hints are counted in the result you share."),
        ("Is there a skyscrapers solver?", "Yes. In the <a href=\"/skyscrapers-solver/\">skyscrapers solver</a> you type the edge clues and any given heights of a puzzle from 3×3 to 8×8 and get the finished grid, with a check that the answer is unique."),
        ("Is this connected to a newspaper or puzzle app?", "No. Unlimited Dailies is an independent website and is not affiliated with any newspaper, magazine or puzzle app that prints skyscrapers puzzles. Every grid, the design and the text on this page are our own."),
    ]
    skgame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Skyscrapers Unlimited", "url": DOMAIN + "/skyscrapers-unlimited/",
        "description": "Free unlimited skyscrapers puzzles: place buildings so every height appears once per row and column and the edge clues match. 4×4 to 7×7 and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Logic puzzle", "Number puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    skgame = """
<div id="sgame" data-default="easy">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="sgrid" aria-label="Skyscrapers grid with clues around the edge"></div>
  <div class="kpad" role="group" aria-label="Number pad"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">✅ City complete!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/futoshiki-unlimited/">Futoshiki Unlimited</a> – the greater-than grid – <a href="/calcudoku-unlimited/">Calcudoku Unlimited</a> or <a href="/light-up-unlimited/">Light Up Unlimited</a>.</p>
  </div>
</div>
"""
    body = f"""
<h1>Skyscrapers Unlimited – Free Skyscrapers Puzzle Online</h1>
<p class="lead">Build a city of towers: every height once in each row and column, and the clues around the edge tell you how many buildings you can see. Endless grids from 4×4 to 7×7, a daily puzzle, hints and undo – free, no sign-up.</p>
{skgame}
<div class="ad-slot"></div>
<h2>How to play skyscrapers</h2>
<ol>
<li><strong>One of each height per line.</strong> On a 5×5 grid every row and column holds the heights 1, 2, 3, 4 and 5 exactly once.</li>
<li><strong>Read the edge clues.</strong> A clue says how many buildings you would see standing at that spot and looking into the grid. A tall building blocks every shorter one behind it.</li>
<li><strong>Tap a square, then a height</strong> on the pad, or use the arrow keys and digits on a keyboard. Repeated heights turn red at once; a clue turns green or red when its line is full.</li>
<li><strong>Grey squares are given</strong> and cannot be changed. Harder grids sometimes start with a few.</li>
</ol>
<p>Have a skyscrapers puzzle from a book or app that will not come out? Type its clues into the <a href="/skyscrapers-solver/">skyscrapers solver</a>.</p>

<h2>Why play unlimited skyscrapers?</h2>
<p>Skyscrapers, sometimes called towers or building puzzles, is one of the most satisfying pure-logic grids: the rules fit in two sentences, yet a 6×6 city can keep you busy for a quarter of an hour. Unlike sudoku there are no boxes – all the information sits around the edge, and you have to picture the skyline from each side. Puzzle books and apps usually give you one grid a day or lock more behind a subscription. Here every grid is generated on the spot and checked by our solver, so you can play as many as you like. Start on Easy 4×4 to learn what each clue allows, move up to Medium 5×5 once you finish without hints, and keep Hard 6×6 and Expert 7×7 for a longer session. Every grid has its own number in the address bar, so you can send a friend the same city and compare times.</p>
<ul>
<li><strong>Four levels</strong>: Easy 4×4, Medium 5×5, Hard 6×6 and Expert 7×7, plus a daily 5×5.</li>
<li><strong>Exactly one answer</strong> for every grid, checked before you see it.</li>
<li><strong>A daily skyscrapers puzzle</strong> of our own, the same for everyone, with a streak and an archive.</li>
<li><strong>Live clue check</strong>: clues turn green or red as soon as their line is full.</li>
<li><strong>Undo, restart and hints</strong> that fix your first wrong square.</li>
<li><strong>Fast on any phone</strong>: grids are built in the background, so the page never freezes.</li>
</ul>

<h2>Skyscrapers strategy: six tips</h2>
<h3>1. Clue 1 and the full-size clue</h3>
<p>A 1 means the tallest building stands right next to the clue. A clue equal to the grid size means you see every building, so the line climbs 1, 2, 3 … from that side. These two clues fill squares straight away – start with them.</p>
<h3>2. Keep the tallest away from big clues</h3>
<p>The tallest building hides everything behind it. With a clue of 3, at least two shorter buildings must stand in front of the tallest one, so it cannot be in the first two squares. In general, the tallest building is at least clue − 1 squares away from the clue.</p>
<h3>3. What a 2 allows</h3>
<p>The building next to a clue of 2 can never be the tallest – then you would see only one. Every building between that first building and the tallest must be shorter than the first one, so a 2 often puts a fairly tall building, such as the second tallest, right beside the clue.</p>
<h3>4. Opposite clues add up</h3>
<p>Clues on opposite ends of the same line can never add up to more than the grid size plus one, because both views meet at the tallest building. A 3 and a 3 on a 5×5 row put the 5 in the middle square.</p>
<h3>5. Look for the only place</h3>
<p>Take one height, say 4 on a 5×5 grid, and look along a row: rule out every square where it would show too many or too few buildings. If only one square is left, it goes there. Do the same for each column.</p>
<h3>6. Count visible buildings as you go</h3>
<p>When a line is nearly full, count what you can already see. If a clue of 2 already sees two buildings, everything left in that line must be hidden behind them – that often decides the last two squares.</p>

<h2>Worked example</h2>
<p>Easy puzzle #1 is a 4×4 grid with no starting heights. Row 2 has a <strong>4</strong> on its left, so you can see all four buildings: the row reads 1, 2, 3, 4. Row 4 has a <strong>1</strong> on its left, so its first square is the 4. Column 3 has a 4 below it, so looking up from the bottom the heights climb 1, 2, 3, 4 – the column reads 4, 3, 2, 1 from the top. Row 4 now reads 4, ?, 1, ? with 2 and 3 left; its right-hand clue is 3, and only 4, 3, 1, 2 lets you see three buildings from the right. Column 4 still needs 1 and 3 in rows 1 and 3, and its bottom clue of 2 only works with the 1 in row 3. Row 1 is then ?, ?, 4, 3 with 1 and 2 left, and its left clue of 2 makes it 2, 1, 4, 3. The last two squares, 3 and 4 in row 3, follow from column 1 – no guessing at any step.</p>

<h2>Daily skyscrapers archive</h2>
<p>Past daily puzzles stay playable here. Archive puzzles count towards your stats; only today's puzzle extends your streak.</p>
{game_archive(datetime.date(2026, 12, 11), "/skyscrapers-unlimited/")}

<h2>Frequently asked questions</h2>
{faq_html(skfaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by any newspaper, magazine or puzzle publisher. Skyscrapers is a general puzzle type; every puzzle on this page is created by our own code.</p>
"""
    page("/skyscrapers-unlimited/", "Skyscrapers Unlimited – Free Skyscrapers Puzzle Online",
         "Play the skyscrapers puzzle free and unlimited: every height once per row and column, edge clues show what you see. 4×4 to 7×7, a daily grid, hints.",
         body, f'<script src="/assets/skyscrapers-core.js?v={V}"></script>\n<script src="/assets/skyscrapers.js?v={V}"></script>', [skgame_schema, faq_schema(skfaqs)])

    # ---------- Skyscrapers solver ----------
    sksofaqs = [
        ("How do I enter my skyscrapers puzzle?", "Choose the grid size. Tap a dotted square around the edge and press its clue on the pad (or type it); do this for every clue in your puzzle. If your puzzle starts with heights inside the grid, tap those squares and enter them too. Then press Solve."),
        ("Which puzzles can it solve?", "Any skyscrapers or towers puzzle with the usual rules – heights 1 to n once in every row and column, with visibility clues around the edge – from 3×3 to 8×8, with or without starting heights. Clues can be missing on any side."),
        ("What if it says there is no answer?", "Then no city fits the clues you entered. Usually a clue is on the wrong side of the grid or one square along. Compare each side with your puzzle; the top and bottom clues belong to columns, the left and right clues to rows."),
        ("What if my puzzle has more than one answer?", "Published skyscrapers puzzles have exactly one answer. If your entry allows several, the solver shows one and tells you, which usually means a clue is missing."),
        ("Can it give me just a hint?", "Yes – solve it here, then copy only one height into your own grid and carry on by yourself. The tips on this page explain why each clue forces the heights it does."),
        ("Is my puzzle sent anywhere?", "No. The solver runs entirely in your browser, in the background so the page stays responsive. Nothing you enter is uploaded or stored."),
    ]
    body = """
<h1>Skyscrapers Solver – Answer Any Skyscraper Puzzle</h1>
<p class="lead">Type the clues around the edge of your puzzle, press Solve and see every building's height in a moment – with a check that the answer is the only one.</p>
<form id="ssolver" class="card" autocomplete="off">
  <p><label>Grid size: <select name="size"><option value="3">3×3</option><option value="4">4×4</option><option value="5" selected>5×5</option><option value="6">6×6</option><option value="7">7×7</option><option value="8">8×8</option></select></label></p>
  <div class="sgrid" aria-label="Your skyscrapers puzzle: tap an edge square for a clue or an inner square for a given height"></div>
  <div class="kpad" role="group" aria-label="Number pad"></div>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="ssolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on a skyscrapers puzzle? Three steps to the answer</h2>
<ol>
<li><strong>Pick the size</strong> of your grid – the number of squares in one row.</li>
<li><strong>Copy the clues.</strong> Tap each dotted square around the edge and press its number. Leave a side square empty where your puzzle has no clue. Add any heights printed inside the grid.</li>
<li><strong>Press Solve.</strong> The heights appear in blue, and the message says whether this is the only answer.</li>
</ol>

<h2>How the solver works</h2>
<p>The solver keeps a list of possible heights for every square. For each row or column that has a clue, it looks at every order the heights could stand in, keeps only the orders that show the right number of buildings from both ends and still fit the squares' lists, and then trims each square to the heights that survive. Ordinary row and column rules – each height once, and a height with only one place left must go there – run in between. When nothing more can be trimmed, it tries a height in the square with the fewest options and follows it, undoing the choice if it leads to a contradiction. A 6×6 puzzle is usually solved in a few milliseconds. It then searches for a second answer, which is how it can tell you whether your puzzle is unique.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to fill a 4×4 puzzle of our own with seven clues and no starting heights. Column 2 has a <strong>4</strong> above it: all four buildings are visible, so from the top they stand 1, 2, 3, 4. The <strong>1</strong> below the same column agrees – from below only the 4 is seen. Column 3 has a 2 at both ends, so its 4 cannot stand at either end – it must be in one of the two middle squares. From here the 3 above column 4 and the 3 to the right of row 4 settle the rest. Press Solve to compare your reasoning with the finished grid.</p>

<h2>Common mistakes when entering a puzzle</h2>
<ul>
<li><strong>Clues on the wrong side.</strong> Top and bottom clues describe columns; left and right clues describe rows. A clue moved to the opposite side changes the whole line.</li>
<li><strong>Clue shifted by one.</strong> Check that each clue sits exactly in line with its row or column.</li>
<li><strong>Wrong grid size.</strong> A clue bigger than the grid size is impossible, so the pad only offers numbers up to the size you picked.</li>
</ul>

<h2>Practise without the solver</h2>
<p>The quickest way to need a solver less is to play. <a href="/skyscrapers-unlimited/">Skyscrapers Unlimited</a> has endless grids with exactly one answer each, from Easy 4×4 to Expert 7×7, plus a daily puzzle. If you like grids where every number appears once per line, the <a href="/futoshiki-solver/">futoshiki solver</a> handles greater-than and less-than puzzles.</p>

<h2>FAQ</h2>
""" + faq_html(sksofaqs) + """
<p class="disclaimer">Unofficial tool. Not affiliated with any newspaper, magazine or puzzle app. Skyscrapers is a general puzzle type. The solver runs entirely in your browser; your puzzle is not sent anywhere.</p>
"""
    page("/skyscrapers-solver/", "Skyscrapers Solver – Free Skyscraper Puzzle Answers",
         "Free skyscrapers solver: type the edge clues of any skyscraper puzzle from 3×3 to 8×8, press Solve and get every height with a check that it is unique.",
         body, f'<script src="/assets/skyscrapers-core.js?v={V}"></script>\n<script src="/assets/skyscrapers-solver.js?v={V}"></script>',
         [faq_schema(sksofaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Skyscrapers Solver",
          "url": DOMAIN + "/skyscrapers-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Light Up unlimited ----------
    lufaqs = [
        ("What is Light Up Unlimited?", "Light Up Unlimited is a free page where you can play as many Light Up puzzles as you like. Every grid is built by our own generator the moment you ask for it and checked by our solver, so you never run out and every puzzle has exactly one answer."),
        ("How do you play Light Up?", "Put bulbs in white squares so that every white square is lit. A bulb shines along its row and column until it hits a black square or the edge. Two bulbs may never shine on each other, and a number on a black square tells you exactly how many bulbs touch it from above, below, left and right."),
        ("Is Light Up the same as Akari?", "Yes. The puzzle is known in English as Light Up and in Japan as Akari; the rules are the same. Our version uses the standard rules with grids made by our own code."),
        ("Does every puzzle have exactly one answer?", "Yes. Before a grid is shown, our solver searches every possible set of bulbs and keeps the grid only if exactly one of them works. You can solve every puzzle by logic without guessing."),
        ("What is the difference between the levels?", "Easy is a 7×7 grid where every black square shows its number, Medium 8×8, Hard 9×9 and Expert 10×10. On harder levels most numbers are removed – only the ones needed for a single answer stay – so you need longer chains of reasoning. The daily Light Up puzzle is an 8×8 grid that is the same for everyone each day."),
        ("What are the dots for?", "Tap a square twice to put a dot in it. A dot means you have decided that no bulb goes there. Dots are only a note for you, but they make the next steps much easier to see – especially next to 0s."),
        ("Why do squares or numbers turn red?", "A white square turns red when its bulb shines on another bulb. A number turns red when it already touches too many bulbs or cannot reach its count any more, and green when it is exactly right."),
        ("Is there a Light Up solver?", "Yes. In the <a href=\"/light-up-solver/\">Light Up solver</a> you draw the black squares and numbers of any puzzle from 5×5 to 14×14 and see where every bulb goes, with a check that the answer is unique."),
        ("Is this connected to Nikoli or a puzzle app?", "No. Unlimited Dailies is an independent website and is not affiliated with Nikoli or with any newspaper, magazine or app that publishes Light Up or Akari puzzles. Every grid, the design and the text on this page are our own."),
    ]
    lugame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Light Up Unlimited", "url": DOMAIN + "/light-up-unlimited/",
        "description": "Free unlimited Light Up (Akari-style) puzzles: place bulbs so every white square is lit, no two bulbs see each other and every number is matched. 7×7 to 10×10 and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Logic puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    lugame = """
<div id="lgame" data-default="easy">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="lgrid" aria-label="Light Up grid: tap a white square to cycle bulb, dot and empty"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">✅ All lit up!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/slitherlink-unlimited/">Slitherlink Unlimited</a> – the loop puzzle – <a href="/hashi-unlimited/">Hashi Unlimited</a> or <a href="/tents-unlimited/">Tents Unlimited</a>.</p>
  </div>
</div>
"""
    body = f"""
<h1>Light Up Unlimited – Free Akari-Style Logic Puzzle</h1>
<p class="lead">Place bulbs until every white square glows – but no bulb may shine on another, and the numbers on the black squares say how many bulbs touch them. Endless grids from 7×7 to 10×10, a daily puzzle, hints and undo – free, no sign-up.</p>
{lugame}
<div class="ad-slot"></div>
<h2>How to play Light Up</h2>
<ol>
<li><strong>Light every white square.</strong> A bulb lights its own square and shines along its row and column until a black square or the edge stops it.</li>
<li><strong>Bulbs must not see each other.</strong> Two bulbs in the same row or column with no black square between them are not allowed – both turn red.</li>
<li><strong>Numbers count touching bulbs.</strong> A black square with a number has exactly that many bulbs directly above, below, left and right of it (not diagonally). Black squares without a number can have any number of bulbs around them.</li>
<li><strong>Tap to play.</strong> One tap places a bulb, a second tap swaps it for a dot (your note that no bulb goes there), a third tap clears the square. On a computer, right-click places a dot straight away.</li>
</ol>
<p>Have a Light Up or Akari puzzle from a book or app that will not come out? Draw it in the <a href="/light-up-solver/">Light Up solver</a>.</p>

<h2>Why play unlimited Light Up?</h2>
<p>Light Up, also called Akari, is one of the classic Japanese pencil puzzles and a favourite of people who like Queens-style placement puzzles: you decide where a few pieces go, and each one rules out whole lines of the grid. The rules fit in three sentences, yet a 10×10 grid with only a handful of numbers can keep you thinking for twenty minutes. Puzzle books and apps usually give you one grid a day or lock the rest behind a subscription. Here every grid is generated on the spot and checked by our solver, so you can play as many as you like. Start on Easy, where every black square shows its number, move up to Medium once you finish without hints, and save Hard and Expert for a longer session. Every grid has its own number in the address bar, so you can send a friend the same puzzle and compare times.</p>
<ul>
<li><strong>Four levels</strong>: Easy 7×7, Medium 8×8, Hard 9×9 and Expert 10×10, plus a daily 8×8.</li>
<li><strong>Exactly one answer</strong> for every grid, checked by our solver before you see it.</li>
<li><strong>A daily Light Up puzzle</strong> of our own, the same for everyone, with a streak and an archive.</li>
<li><strong>Live checking</strong>: lit squares glow yellow, clashing bulbs turn red, and numbers turn green when they are satisfied.</li>
<li><strong>Undo, restart and hints</strong> – a hint removes your first wrong bulb or places a correct one.</li>
<li><strong>Fast on any phone</strong>: grids are built in the background, so the page never freezes.</li>
</ul>

<h2>Light Up strategy: six tips</h2>
<h3>1. Start with 0s and 4s</h3>
<p>A 0 means none of its neighbours holds a bulb – put a dot on each of them. A 4 is the opposite: all four neighbours hold bulbs. A 3 in a corner or against a wall, and a 2 in a corner, work the same way: there are exactly as many free neighbours as the number asks for.</p>
<h3>2. Count free neighbours</h3>
<p>For every number, compare how many bulbs it still needs with how many of its neighbours could still take one. If they are equal, all of those squares get bulbs; if it already has enough bulbs, the rest get dots.</p>
<h3>3. Find squares with only one way to be lit</h3>
<p>Look at a dark square and list every square that could light it: itself plus the squares it can see along its row and column. If only one of them can still hold a bulb – the others are dots, or already see a bulb – that one must get a bulb. Corners boxed in by black squares are the best places to look.</p>
<h3>4. One bulb per straight run</h3>
<p>A run of white squares between two black squares can hold at most one bulb, because two bulbs in it would see each other. When a number needs a bulb in one of two squares that sit in the same run, you know the run's bulb is one of those two – every other square in the run gets a dot.</p>
<h3>5. Watch diagonal pairs around a number</h3>
<p>A 3 needs three of its four neighbours. Whichever one is left out, the squares diagonally next to the 3 are always lit by the bulbs around it, so they can never hold a bulb themselves – a quick source of dots. The same trick works for a 2 that sits against a wall.</p>
<h3>6. Use dots generously</h3>
<p>Most of the work in Light Up is deciding where bulbs cannot go. Dot every square you have ruled out; after a few dots, the squares with only one way to be lit (tip 3) start to appear on their own.</p>

<h2>Worked example</h2>
<p>Easy puzzle #1 is a 7×7 grid. In the top row there is a 1 with a <strong>0</strong> directly to its right, in column 6. The 0 forbids a bulb on its two white neighbours, so the top-right corner and the square below the 0 get dots. Now look at that corner again: it cannot hold a bulb and the black 0 blocks its row, so the only way to light it is a bulb somewhere lower down in column 7 – and because column 7 has no black squares, there will be exactly one bulb in it. The bottom-left corner tells the same story: the 0 beside it in the bottom row gives it a dot, so it must be lit from column 1. Next, the 1 in row 3, column 6 already has a dot above it and a black square below it, so its single bulb is either to its left or to its right. Every step is forced like this – keep dotting squares next to 0s and checking which dark squares have only one possible light, and the grid fills without a single guess.</p>

<h2>Daily Light Up archive</h2>
<p>Past daily puzzles stay playable here. Archive puzzles count towards your stats; only today's puzzle extends your streak.</p>
{game_archive(datetime.date(2026, 12, 12), "/light-up-unlimited/")}

<h2>Frequently asked questions</h2>
{faq_html(lufaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by Nikoli or any newspaper, magazine or puzzle publisher. Light Up (Akari) is a general puzzle type; every puzzle on this page is created by our own code.</p>
"""
    page("/light-up-unlimited/", "Light Up Unlimited – Free Akari-Style Logic Puzzle",
         "Play Light Up (Akari) free and unlimited: place bulbs so every square is lit and no two bulbs meet. 7×7 to 10×10 grids, a daily puzzle, hints, no sign-up.",
         body, f'<script src="/assets/lightup-core.js?v={V}"></script>\n<script src="/assets/lightup.js?v={V}"></script>', [lugame_schema, faq_schema(lufaqs)])

    # ---------- Light Up solver ----------
    lusofaqs = [
        ("How do I enter my Light Up puzzle?", "Choose the grid size. Tap a square to select it, then press ⬛ for a black square, a number 0–4 for a black square with a number, or ⬜ to make it white again. Tapping the selected square a second time switches it between white and black, which is the quickest way to draw the black squares. Then press Solve."),
        ("Which puzzles can it solve?", "Any Light Up or Akari puzzle with the standard rules – light every white square, no two bulbs in sight of each other, numbers count the bulbs next to them – from 5×5 to 14×14, with any mix of numbered and plain black squares."),
        ("What if it says there is no answer?", "Then no set of bulbs fits the board you entered. Usually a number is wrong, or a black square is one place off. Compare each row with your puzzle and look closely at the numbers next to the edge."),
        ("What if my puzzle has more than one answer?", "Published Light Up puzzles have exactly one answer. If your board allows several, the solver shows one and tells you, which usually means a number or a black square is missing."),
        ("Stuck on today's puzzle in an app? Can I use it for just a hint?", "Yes. Enter the board, solve it, and copy only one bulb into your own grid, then carry on by yourself. The tips on the <a href=\"/light-up-unlimited/\">Light Up Unlimited</a> page explain the logic behind each step."),
        ("Is my puzzle sent anywhere?", "No. The solver runs entirely in your browser, in the background so the page stays responsive. Nothing you enter is uploaded or stored."),
    ]
    body = """
<h1>Light Up Solver – Find Every Bulb in Any Akari Puzzle</h1>
<p class="lead">A free Akari puzzle solver: draw the black squares and numbers of your Light Up or Akari grid, press Solve and see where every bulb goes – with a check that the answer is the only one.</p>
<form id="lsolver" class="card" autocomplete="off">
  <p><label>Grid size: <select name="size"><option value="5">5×5</option><option value="6">6×6</option><option value="7" selected>7×7</option><option value="8">8×8</option><option value="9">9×9</option><option value="10">10×10</option><option value="12">12×12</option><option value="14">14×14</option></select></label></p>
  <div class="lgrid" aria-label="Your Light Up puzzle: tap a square, then choose white, black or a number"></div>
  <div class="kpad" role="group" aria-label="Square type"></div>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="lsolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on a Light Up puzzle? Three steps to the answer</h2>
<ol>
<li><strong>Pick the size</strong> of your grid – the number of squares in one row.</li>
<li><strong>Draw the black squares.</strong> Tap a square, then tap it again to turn it black, or press a number 0–4 on the pad for a numbered black square. On a keyboard, use the arrow keys, B for black, 0–4 for numbers and Backspace for white.</li>
<li><strong>Press Solve.</strong> The bulbs appear and every lit square turns yellow. The message tells you whether this is the only answer.</li>
</ol>

<h2>How the solver works</h2>
<p>The solver first works out, for every white square, which other squares it can see along its row and column. It then repeats three simple rules until nothing changes: a bulb puts every square it sees out of bounds for other bulbs; a number that already has enough bulbs rules out its other neighbours, and a number with exactly as many free neighbours as it still needs fills them all; and a dark square that can be lit from only one place forces a bulb there. When the rules stop, it picks the darkest square with the fewest ways to be lit, tries a bulb in one of those places and follows the consequences, stepping back if they lead to a contradiction. Even a 14×14 board usually takes a few milliseconds. Finally it looks for a second answer, which is how it can tell you whether your puzzle is unique.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to fill a 7×7 puzzle of our own with five numbers: a 1, two 3s, a 2 and a 0. The 0 in row 4 is the easiest start – its four neighbours get no bulb. The two 3s each need three of their four neighbours, so the squares diagonally next to them are lit by those bulbs and can never hold one themselves. The 2 in row 5 sits between the two 3s and shares neighbours with both, which pins down which side of each 3 stays empty. From there, the corners settle the rest. Press Solve to check: the answer has 11 bulbs, and the solver confirms it is the only one.</p>

<h2>Common mistakes when entering a puzzle</h2>
<ul>
<li><strong>A number on the wrong square.</strong> Numbers sit on black squares and count only the four squares next to them, not diagonals – check that each one is in the right place.</li>
<li><strong>A missing black square.</strong> One white square too many joins two runs and can make the board impossible. Count the black squares in each row.</li>
<li><strong>Wrong grid size.</strong> Pick the size before drawing; changing it clears the board.</li>
</ul>

<h2>Practise without the solver</h2>
<p>The quickest way to need a solver less is to play. <a href="/light-up-unlimited/">Light Up Unlimited</a> has endless grids with exactly one answer each, from Easy 7×7 to Expert 10×10, plus a daily puzzle. If you enjoy placing pieces so they never see each other, the <a href="/queens-solver/">Queens solver</a> handles one-queen-per-region boards.</p>

<h2>FAQ</h2>
""" + faq_html(lusofaqs) + """
<p class="disclaimer">Unofficial tool. Not affiliated with Nikoli or any newspaper, magazine or puzzle app. Light Up (Akari) is a general puzzle type. The solver runs entirely in your browser; your puzzle is not sent anywhere.</p>
"""
    page("/light-up-solver/", "Light Up Solver – Free Akari Puzzle Answers",
         "Free Light Up solver: draw the black squares and numbers of any Akari puzzle from 5×5 to 14×14, press Solve and see every bulb, with a uniqueness check.",
         body, f'<script src="/assets/lightup-core.js?v={V}"></script>\n<script src="/assets/lightup-solver.js?v={V}"></script>',
         [faq_schema(lusofaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Light Up Solver",
          "url": DOMAIN + "/light-up-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Slitherlink unlimited ----------
    slfaqs = [
        ("What is Slitherlink Unlimited?", "Slitherlink Unlimited is a free page where you can play as many Slitherlink puzzles as you like. Every grid is built by our own generator when you ask for it and checked by our solver, so you never run out and every puzzle has exactly one answer."),
        ("How do you play Slitherlink?", "Join the dots with horizontal and vertical lines to make one closed loop. The loop never crosses or touches itself and has no loose ends. A number in a square tells you how many of that square's four sides are part of the loop; squares without a number can have any number of sides used."),
        ("Is Slitherlink the same as Loop the Loop or Fences?", "Yes. The same puzzle is sold under several names, including Loop the Loop, Fences, Takegaki and Loopy. The rules are identical; our version uses those standard rules with grids made by our own code."),
        ("Does every puzzle have exactly one answer?", "Yes. Before a grid is shown, our solver searches for every loop that fits the numbers and keeps the grid only if exactly one does. You can solve every puzzle by logic without guessing."),
        ("What is the difference between the levels?", "Easy is a 5×5 grid with plenty of numbers, Medium 6×6, Hard 8×8 and Expert 10×10. On harder levels most numbers are removed – only the ones needed for a single answer stay – so you need longer chains of reasoning. The daily Slitherlink is a 7×7 grid that is the same for everyone each day."),
        ("What are the × marks for?", "Tap a gap twice to put a small × on it. An × is your note that the loop does not pass there. Marking every side around a 0 with an × is the usual first move, and crosses make the forced lines much easier to see."),
        ("Why do numbers turn green or red?", "A number turns green when exactly that many of its sides are lines, and red when it has too many lines or too many crosses to reach its count. The puzzle is solved when the lines form one closed loop and every number is green."),
        ("Is there a Slitherlink solver?", "Yes. In the <a href=\"/slitherlink-solver/\">Slitherlink solver</a> you type the numbers of any puzzle from 4×4 to 12×12 and see the whole loop, with a check that the answer is unique."),
        ("Is this connected to Nikoli or a puzzle app?", "No. Unlimited Dailies is an independent website and is not affiliated with Nikoli or with any newspaper, magazine or app that publishes Slitherlink puzzles. Every grid, the design and the text on this page are our own."),
    ]
    slgame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Slitherlink Unlimited", "url": DOMAIN + "/slitherlink-unlimited/",
        "description": "Free unlimited Slitherlink puzzles: draw one closed loop through the dots so every number counts its lines. 5×5 to 10×10 grids and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Logic puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    slgame = """
<div id="sgame" data-default="easy">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="slgrid"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">✅ Loop closed!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/light-up-unlimited/">Light Up Unlimited</a> – the bulb puzzle – <a href="/zip-unlimited/">Zip Unlimited</a> or <a href="/hashi-unlimited/">Hashi Unlimited</a>.</p>
  </div>
</div>
"""
    body = f"""
<h1>Slitherlink Unlimited – Free Loop Puzzle Online</h1>
<p class="lead">Join the dots into one closed loop so that every number shows how many of its sides the loop uses. Endless grids from 5×5 to 10×10, a daily puzzle, hints and undo – free, no sign-up.</p>
{slgame}
<div class="ad-slot"></div>
<h2>How to play Slitherlink</h2>
<ol>
<li><strong>Draw one loop.</strong> Connect neighbouring dots with horizontal or vertical lines until they form a single closed loop. The loop may not branch, cross itself or touch itself at a dot, and there may be no second loop.</li>
<li><strong>Numbers count sides.</strong> A number from 0 to 3 inside a square says exactly how many of that square's four sides belong to the loop. Squares without a number can have any number of sides used.</li>
<li><strong>Tap to play.</strong> Tap the gap between two dots to draw a line, tap again to swap it for an × (your note that the loop does not go there), and a third time to clear it. On a computer, right-click puts an × straight away.</li>
</ol>
<p>Have a Slitherlink puzzle from a book or app that will not come out? Type its numbers into the <a href="/slitherlink-solver/">Slitherlink solver</a>. Want a loop puzzle without numbers? Try <a href="/masyu-unlimited/">Masyu Unlimited</a>, where white and black pearls decide the path.</p>

<h2>Why play unlimited Slitherlink?</h2>
<p>Slitherlink is one of the best-loved Japanese pencil puzzles, and it rewards a different kind of thinking from number-placing games such as sudoku. You are not filling squares; you are deciding which gaps a single fence runs through, and every line you draw has consequences at both of its ends. A small grid can be solved in a minute, while a 10×10 grid with few numbers can keep you busy over a long coffee. Puzzle books and apps usually give you one grid a day or ask for a subscription for more. Here every grid is generated on the spot and checked by our solver, so you can keep playing for as long as you like. Start on Easy, where many numbers are shown, move to Medium once you can finish without hints, and keep Hard and Expert for a longer session. Every grid has its own number in the address bar, so you can send a friend the same puzzle and compare times.</p>
<ul>
<li><strong>Four levels</strong>: Easy 5×5, Medium 6×6, Hard 8×8 and Expert 10×10, plus a daily 7×7.</li>
<li><strong>Exactly one answer</strong> for every grid, checked by our solver before you see it.</li>
<li><strong>A daily Slitherlink puzzle</strong> of our own, the same for everyone, with a streak and an archive.</li>
<li><strong>Live checking</strong>: numbers turn green when they are satisfied and red when they can no longer be.</li>
<li><strong>Undo, restart and hints</strong> – a hint removes your first wrong line or draws a correct one.</li>
<li><strong>Fast on any phone</strong>: grids are built in the background, so the page never freezes.</li>
</ul>

<h2>Slitherlink strategy: six tips</h2>
<h3>1. Cross out around every 0</h3>
<p>A 0 means none of its four sides is used. Put an × on all of them first; they are the safest moves in the puzzle and often force lines next door.</p>
<h3>2. Use the dot rule all the time</h3>
<p>Every dot has either no line or exactly two lines. If a dot already has two lines, cross out its other gaps. If it has one line and only one open gap left, the loop must continue through that gap. If it has no line and only one open gap, that gap is an ×. Most of a Slitherlink is solved by applying this rule again and again.</p>
<h3>3. Corners are powerful</h3>
<p>A 3 in a corner of the grid always uses its two outside sides, because a line ending at the corner dot could not go anywhere else. A 1 in a corner is the opposite: both outside sides are ×. A 2 in a corner forces lines on the sides next to it along the edge.</p>
<h3>4. Look for 3s next to 0s and 3s next to 3s</h3>
<p>A 3 beside a 0 must use the three sides that do not touch the 0, so you can draw them immediately. Two 3s side by side always share their middle side and use the two outer sides parallel to it. Two 3s diagonally touching use the two outer corners away from each other.</p>
<h3>5. Never close a loop too early</h3>
<p>If one more line would join the two ends of the same path into a small loop while other lines are still elsewhere, that gap must be an ×. Checking this near the end of a puzzle often decides the last few lines.</p>
<h3>6. Think inside and outside</h3>
<p>The loop splits the grid into inside and outside squares. Two neighbouring squares are on different sides exactly when the line between them is drawn. When you get stuck on a hard grid, shading a few squares you know are outside – for example, squares cut off from the rest by crosses – can reveal the next line.</p>

<h2>Worked example</h2>
<p>Easy puzzle #1 is a 5×5 grid. Start with the 0s: there is one in row 2 and one just below it in row 3, plus four more on the right-hand side. Cross out every side around them. The top-right corner holds a 3, so its top and right sides are lines (tip 3). The bottom-left corner also has a 3; its left and bottom sides are lines for the same reason. Now look at the 1 in row 3, column 4: it sits between a 0 on its right and a 0 below it, so those two sides are already crossed and its single line must be its top or left side. Follow the dot rule from the ends of the lines you have, keep crossing out around the 0s, and the loop of 22 lines comes together without a single guess.</p>

<h2>Daily Slitherlink archive</h2>
<p>Past daily puzzles stay playable here. Archive puzzles count towards your stats; only today's puzzle extends your streak.</p>
{game_archive(datetime.date(2026, 12, 13), "/slitherlink-unlimited/")}

<h2>Frequently asked questions</h2>
{faq_html(slfaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by Nikoli or any newspaper, magazine or puzzle publisher. Slitherlink is a general puzzle type; every puzzle on this page is created by our own code.</p>
"""
    page("/slitherlink-unlimited/", "Slitherlink Unlimited – Free Loop Puzzle Online",
         "Play Slitherlink free, unlimited: draw one loop through the dots so every number counts its sides. 5×5 to 10×10 grids, a daily puzzle, hints, no sign-up.",
         body, f'<script src="/assets/slitherlink-core.js?v={V}"></script>\n<script src="/assets/slitherlink.js?v={V}"></script>', [slgame_schema, faq_schema(slfaqs)])

    # ---------- Slitherlink solver ----------
    slsofaqs = [
        ("How do I enter my Slitherlink puzzle?", "Choose the grid size, tap a square and press its number 0–3 on the pad. Use ⌫ to clear a square. On a keyboard, click the grid once, then use the arrow keys, the digits 0–3 and Backspace. Then press Solve."),
        ("Which puzzles can it solve?", "Any Slitherlink, Loop the Loop or Fences puzzle on a square grid with the standard rules – one closed loop, numbers count the sides used – from 4×4 to 12×12."),
        ("What if it says there is no answer?", "Then no single loop fits the numbers you entered. Usually one number is wrong or in the wrong square. Compare each row with your puzzle, especially the 3s and 0s, which constrain the loop the most."),
        ("What if my puzzle has more than one answer?", "Published Slitherlink puzzles have exactly one answer. If your numbers allow several loops, the solver shows one and tells you, which usually means a number is missing."),
        ("Stuck on today's Slitherlink in an app? Can I use it for just a hint?", "Yes. Enter the numbers, solve it, and copy only one or two lines into your own grid, then carry on by yourself. The strategy tips on the <a href=\"/slitherlink-unlimited/\">Slitherlink Unlimited</a> page explain the logic behind each step."),
        ("Is my puzzle sent anywhere?", "No. The solver runs entirely in your browser, in the background so the page stays responsive. Nothing you enter is uploaded or stored."),
    ]
    body = """
<h1>Slitherlink Solver – See the Loop for Any Puzzle</h1>
<p class="lead">Type the numbers of your Slitherlink puzzle, press Solve and see the whole loop drawn – with a check that it is the only answer.</p>
<form id="ssolver" class="card" autocomplete="off">
  <p><label>Grid size: <select name="size"><option value="4">4×4</option><option value="5" selected>5×5</option><option value="6">6×6</option><option value="7">7×7</option><option value="8">8×8</option><option value="10">10×10</option><option value="12">12×12</option></select></label></p>
  <div class="slgrid" tabindex="0"></div>
  <div class="kpad" role="group" aria-label="Clue number"></div>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="ssolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on a Slitherlink? Three steps to the answer</h2>
<ol>
<li><strong>Pick the size</strong> of your grid – the number of squares in one row, not the number of dots.</li>
<li><strong>Type the numbers.</strong> Tap a square and press 0, 1, 2 or 3 on the pad. Leave squares without a number empty. On a keyboard, use the arrow keys and the digits.</li>
<li><strong>Press Solve.</strong> The loop is drawn over your numbers, and the message tells you whether it is the only possible answer.</li>
</ol>

<h2>How the solver works</h2>
<p>The solver treats every gap between two neighbouring dots as unknown and repeats a few rules until nothing changes: a number that already has enough lines crosses out its other sides, and a number with exactly as many open sides as it still needs fills them all; a dot with two lines loses its other gaps, a dot with one line and one open gap must continue through it; a 1 or a 3 at a corner that the loop cannot leave decides both of that corner's sides; and a gap that would close a small loop while other lines exist elsewhere is crossed out. It also tries each open gap both ways and keeps whichever choice does not lead straight to a contradiction. When the rules stop, it follows the loop from one of its open ends, tries a direction and steps back if it fails. A 12×12 grid usually takes well under a second. Finally it looks for a second loop, which is how it can tell you whether your puzzle is unique.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to fill a 5×5 puzzle of our own. The top row ends in two 0s, and there is another 0 in row 2 and one in the bottom row, so a whole block of sides is crossed out before you start. The 3 in the bottom-left corner uses its left and bottom sides. The 3 in row 4, column 2 touches it diagonally, and as with any two diagonal 3s, the far corners of the pair are lines: the left and bottom sides of the corner 3, and the top and right sides of the other. The 1 directly below that second 3 can use only one side, which settles how the two 3s are joined. Press Solve to check: the loop has 20 lines, and the solver confirms it is the only one.</p>

<h2>Common mistakes when entering a puzzle</h2>
<ul>
<li><strong>Counting dots instead of squares.</strong> A 5×5 Slitherlink has 6 dots on each side. Choose the size by the number of squares.</li>
<li><strong>A number one square off.</strong> Slitherlink is very sensitive – a single misplaced 3 can make the puzzle impossible. Check each row against your puzzle.</li>
<li><strong>Changing the size after typing.</strong> Pick the size first; changing it clears the board.</li>
</ul>

<h2>Practise without the solver</h2>
<p>The quickest way to need a solver less is to play. <a href="/slitherlink-unlimited/">Slitherlink Unlimited</a> has endless grids with exactly one answer each, from Easy 5×5 to Expert 10×10, plus a daily puzzle. If you like path puzzles, the <a href="/zip-solver/">Zip solver</a> draws numbered paths through every cell, and <a href="/zip-unlimited/">Zip Unlimited</a> gives you new ones to solve yourself.</p>

<h2>FAQ</h2>
""" + faq_html(slsofaqs) + """
<p class="disclaimer">Unofficial tool. Not affiliated with Nikoli or any newspaper, magazine or puzzle app. Slitherlink is a general puzzle type. The solver runs entirely in your browser; your puzzle is not sent anywhere.</p>
"""
    page("/slitherlink-solver/", "Slitherlink Solver – Free Loop Puzzle Answers",
         "Free Slitherlink solver: type the numbers of any loop puzzle from 4×4 to 12×12, press Solve and see the whole loop drawn, with a check that it is unique.",
         body, f'<script src="/assets/slitherlink-core.js?v={V}"></script>\n<script src="/assets/slitherlink-solver.js?v={V}"></script>',
         [faq_schema(slsofaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Slitherlink Solver",
          "url": DOMAIN + "/slitherlink-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Tents unlimited ----------
    tefaqs = [
        ("What is Tents Unlimited?", "Tents Unlimited is a free page where you can play as many Tents puzzles as you like. Every grid is built by our own generator the moment you ask for it and checked by our solver, so you never run out and every puzzle has exactly one answer."),
        ("How do you play Tents?", "Put one tent next to every tree – directly above, below, left or right of it, never diagonally. Each tree gets its own tent. Tents may never touch each other, not even at a corner, and the numbers beside the grid tell you how many tents are in each row and column."),
        ("Is this the same as Tents and Trees?", "Yes. The puzzle is known as Tents, Tents and Trees, or Trees and Tents, and some books call it Campsite. The rules are the same everywhere; our version uses those standard rules with grids made by our own code."),
        ("Does every puzzle have exactly one answer?", "Yes. Before a grid is shown, our solver tries every possible way to place the tents and keeps the grid only if exactly one works. You can always reach the answer by logic, without guessing."),
        ("What is the difference between the levels?", "Easy is a 6×6 grid with about 7 trees, Medium 8×8 with about 12, Hard 10×10 with about 19 and Expert 12×12 with about 27. Bigger grids need longer chains of reasoning. The daily Tents puzzle is an 8×8 grid that is the same for everyone each day."),
        ("What is the grass for?", "Tap a square twice to mark it as grass. Grass means you have decided that no tent goes there. It is only a note for you, but marking grass around every tent and in every row that is already full makes the next step much easier to see."),
        ("Why do squares or numbers turn red?", "A tent turns red when it touches another tent, even diagonally. A row or column number turns red when it has too many tents or not enough free squares left, and green when its count is exactly right."),
        ("Is there a Tents solver?", "Yes. In the <a href=\"/tents-solver/\">Tents solver</a> you tap in the trees and type the row and column numbers of any puzzle from 5×5 to 15×15 and see where every tent goes, with a check that the answer is unique."),
        ("Is this connected to a puzzle app or publisher?", "No. Unlimited Dailies is an independent website and is not affiliated with any app, newspaper, magazine or publisher of Tents or Tents and Trees puzzles. Every grid, the design and the text on this page are our own."),
    ]
    tegame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Tents Unlimited", "url": DOMAIN + "/tents-unlimited/",
        "description": "Free unlimited Tents (tents and trees) puzzles: give every tree its own tent, keep tents apart and match the row and column counts. 6×6 to 12×12 and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Logic puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    tegame = """
<div id="tgame" data-default="easy">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="tgrid" aria-label="Tents grid: tap a square to cycle tent, grass and empty"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">⛺ Campsite complete!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/light-up-unlimited/">Light Up Unlimited</a> – the bulb puzzle – <a href="/queens-unlimited/">Queens Unlimited</a>, <a href="/nonogram-unlimited/">Nonogram Unlimited</a> or <a href="/patches-unlimited/">Patches Unlimited</a> – split the grid into rectangles.</p>
  </div>
</div>
"""
    body = f"""
<h1>Tents Unlimited – Free Tents and Trees Puzzle Online</h1>
<p class="lead">Pitch one tent next to every tree, keep the tents from touching and match the numbers beside each row and column. Endless grids from 6×6 to 12×12, a daily puzzle, hints and undo – free, no sign-up.</p>
{tegame}
<div class="ad-slot"></div>
<h2>How to play Tents</h2>
<ol>
<li><strong>One tent per tree.</strong> Every tree needs its own tent in a square directly above, below, left or right of it. A diagonal square does not count, and two trees can never share one tent.</li>
<li><strong>Tents never touch.</strong> No two tents may be next to each other – not side by side and not corner to corner. Touching tents turn red.</li>
<li><strong>Match the numbers.</strong> The number at the start of each row and on top of each column is exactly how many tents that line holds.</li>
<li><strong>Tap to play.</strong> One tap pitches a tent, a second tap swaps it for grass (your note that no tent goes there), a third tap clears the square. On a computer, right-click marks grass straight away.</li>
</ol>
<p>Got a Tents puzzle from a book or app that will not come out? Enter it in the <a href="/tents-solver/">Tents solver</a>.</p>

<h2>Why play unlimited Tents?</h2>
<p>Tents is a calm, satisfying logic puzzle: the rules take ten seconds to learn, every move is a small deduction, and the finished grid looks like a tidy little campsite. It is a favourite of people who enjoy Queens or Light Up, because it mixes the same "keep the pieces apart" idea with simple counting. Most apps hand out a few free grids and then ask you to wait, watch videos or pay. Here every grid is generated on the spot and checked by our solver, so you can play as many as you like, on any phone or computer. Start on Easy to learn the patterns, move up once you finish without hints, and keep Hard and Expert for a longer break. Each grid has its own number in the address bar, so you can send a friend the very same puzzle and compare times.</p>
<ul>
<li><strong>Four levels</strong>: Easy 6×6, Medium 8×8, Hard 10×10 and Expert 12×12, plus a daily 8×8.</li>
<li><strong>Exactly one answer</strong> for every grid, checked by our solver before you see it.</li>
<li><strong>A daily Tents puzzle</strong> of our own, the same for everyone, with a streak and an archive.</li>
<li><strong>Live checking</strong>: row and column numbers turn green when they are right and red when they cannot work, and touching tents are marked.</li>
<li><strong>Undo, restart and hints</strong> – a hint removes your first wrong tent or pitches a correct one.</li>
<li><strong>Fast on any phone</strong>: grids are built in the background, so the page never freezes.</li>
</ul>

<h2>Tents strategy: six tips</h2>
<h3>1. Fill the zeros with grass</h3>
<p>A row or column marked 0 holds no tents at all, so every empty square in it is grass. Do the same for every square that is not next to any tree – a tent there could never belong to a tree.</p>
<h3>2. Count the free squares in each line</h3>
<p>If a row needs three tents and has exactly three squares left where a tent could go, all three get tents. If it already has its three tents, everything else in it is grass.</p>
<h3>3. Grass all round every tent</h3>
<p>As soon as you pitch a tent, mark the eight squares around it as grass. This is the fastest way to open up the grid, because those squares often were a neighbour's only option.</p>
<h3>4. Find trees with one free side</h3>
<p>A tree squeezed against the edge, other trees or grass may have only one free neighbour left. Its tent must go there. Corners and clusters of trees are the best places to look.</p>
<h3>5. Remember that tents are not shared</h3>
<p>If two trees both have only the same single free square, the puzzle cannot work – so whenever a tent is already "taken" by a tree that has no other choice, the trees around it must find their tent somewhere else.</p>
<h3>6. Two tents in a row of two squares cannot happen</h3>
<p>When a row needs two tents and its only free squares sit side by side, only one of them can hold a tent. Look further along the row, or at the column numbers, to find the second.</p>

<h2>Worked example</h2>
<p>Easy puzzle #1 is a 6×6 grid with seven trees. Row 5 and column 5 both show a 0, so every empty square in them becomes grass. Now look at the tree in row 5, column 2: the square above it is another tree and the squares to its left and right are in the empty row 5, so its only free side is below – a tent goes in row 6, column 2. That tent turns its neighbours into grass and fills column 2, whose number is 1. Next, the tree in row 6, column 3 cannot use row 5, and the tent to its left already belongs to the tree that had no other choice, so its tent must go to its right, in row 6, column 4. Row 6 now has its two tents, so row 6, column 6 is grass, and the tree in row 5, column 6 has only one free side left: above it, in row 4. Every step is forced like this, and the rest of the grid falls the same way – no guessing needed.</p>

<h2>Daily Tents archive</h2>
<p>Past daily puzzles stay playable here. Archive puzzles count towards your stats; only today's puzzle extends your streak.</p>
{game_archive(datetime.date(2026, 12, 14), "/tents-unlimited/")}

<h2>Frequently asked questions</h2>
{faq_html(tefaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by any app, newspaper, magazine or puzzle publisher. Tents (also called Tents and Trees) is a general puzzle type; every puzzle on this page is created by our own code.</p>
"""
    page("/tents-unlimited/", "Tents Unlimited – Free Tents and Trees Puzzle Online",
         "Play Tents free and unlimited: give every tree its own tent, keep tents apart and match the row and column counts. 6×6 to 12×12, a daily, no sign-up.",
         body, f'<script src="/assets/tents-core.js?v={V}"></script>\n<script src="/assets/tents.js?v={V}"></script>', [tegame_schema, faq_schema(tefaqs)])

    # ---------- Tents solver ----------
    tesofaqs = [
        ("How do I enter my Tents puzzle?", "Choose the grid size, tap every square that holds a tree, then type the number of tents for each row in the boxes on the left and for each column in the boxes on top. Press Solve."),
        ("Which puzzles can it solve?", "Any Tents or Tents and Trees puzzle with the standard rules – one tent beside every tree, tents never touching, row and column counts – from 5×5 to 15×15, square grids only."),
        ("What if it says the counts do not add up?", "Every tree has exactly one tent, so the row numbers and the column numbers must each add up to the number of trees. If they do not, a tree is missing or a number was typed wrong."),
        ("What if it says there is no answer?", "Then no way of placing the tents fits the board you entered. Usually one tree is a square off or a count is wrong. Compare each row with your puzzle, especially near the edges."),
        ("What if my puzzle has more than one answer?", "Published Tents puzzles have exactly one answer. If your board allows several, the solver shows one and tells you, which usually means a tree or a number is missing."),
        ("Stuck on today's puzzle in an app? Can I use it for just a hint?", "Yes. Enter the board, solve it and copy only one tent into your own grid, then carry on by yourself. The tips on the <a href=\"/tents-unlimited/\">Tents Unlimited</a> page explain the logic behind each step."),
        ("Is my puzzle sent anywhere?", "No. The solver runs entirely in your browser, in the background so the page stays responsive. Nothing you enter is uploaded or stored."),
    ]
    body = """
<h1>Tents Solver – Place Every Tent in Any Tents and Trees Puzzle</h1>
<p class="lead">Tap in the trees, type the row and column numbers, press Solve and see where every tent goes – with a check that the answer is the only one.</p>
<form id="tsolver" class="card" autocomplete="off">
  <p><label>Grid size: <select name="size"><option value="5">5×5</option><option value="6" selected>6×6</option><option value="7">7×7</option><option value="8">8×8</option><option value="9">9×9</option><option value="10">10×10</option><option value="12">12×12</option><option value="15">15×15</option></select></label></p>
  <div class="tgrid" aria-label="Your Tents puzzle: tap squares to add trees, type the counts in the boxes"></div>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="tsolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on a Tents puzzle? Three steps to the answer</h2>
<ol>
<li><strong>Pick the size</strong> of your grid – the number of squares in one row.</li>
<li><strong>Add the trees and numbers.</strong> Tap each square that has a tree (tap again to remove it). Type the tent count for every row in the boxes down the left and for every column in the boxes along the top.</li>
<li><strong>Press Solve.</strong> The tents appear on the board, and the message tells you whether this is the only answer.</li>
</ol>

<h2>How the solver works</h2>
<p>The solver first rules out every square that is not beside a tree. It then repeats a few simple rules until nothing changes: a row or column that already has its tents is filled with grass, and one whose free squares exactly match its number is filled with tents; every tent turns the eight squares around it into grass; and a tree with a single free side gets its tent there. When the rules stop, it tries a tent in the first open square, follows the consequences and steps back if they lead to a contradiction. At the end it checks that every tree can be paired with its own neighbouring tent. Even a 15×15 board usually takes a few milliseconds. Finally it looks for a second answer, which is how it can tell you whether your puzzle is unique.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to fill a 6×6 puzzle of our own with seven trees. Row 3 and column 5 both show 0, so they hold no tents. The tree in row 1, column 5 cannot use the square below it, which is in column 5, so its tent goes to its left or right – and since row 1 needs only one tent, the rest of row 1 is grass. The tree in row 3, column 1 cannot use row 3, so its tent is directly above or below it. The three trees stacked in column 3 near the bottom each need their own tent, and because tents may not touch, they have to spread out to the left and right of the trees. Press Solve to check: there are seven tents, and the solver confirms the answer is the only one.</p>

<h2>Common mistakes when entering a puzzle</h2>
<ul>
<li><strong>Counts that do not add up.</strong> Row numbers and column numbers must each add up to the number of trees – the solver tells you if they do not.</li>
<li><strong>A tree one square off.</strong> One misplaced tree can make a board impossible. Check each row from left to right.</li>
<li><strong>Wrong grid size.</strong> Pick the size before entering anything; changing it clears the board.</li>
</ul>

<h2>Practise without the solver</h2>
<p>The quickest way to need a solver less is to play. <a href="/tents-unlimited/">Tents Unlimited</a> has endless grids with exactly one answer each, from Easy 6×6 to Expert 12×12, plus a daily puzzle. If you like placing pieces that must keep their distance, try the <a href="/light-up-solver/">Light Up solver</a> too.</p>

<h2>FAQ</h2>
""" + faq_html(tesofaqs) + """
<p class="disclaimer">Unofficial tool. Not affiliated with any app, newspaper, magazine or puzzle publisher. Tents (Tents and Trees) is a general puzzle type. The solver runs entirely in your browser; your puzzle is not sent anywhere.</p>
"""
    page("/tents-solver/", "Tents Solver – Free Tents and Trees Puzzle Answers",
         "Free Tents solver: tap in the trees and type the row and column counts of any tents and trees puzzle up to 15×15, press Solve and see every tent placed.",
         body, f'<script src="/assets/tents-core.js?v={V}"></script>\n<script src="/assets/tents-solver.js?v={V}"></script>',
         [faq_schema(tesofaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Tents Solver",
          "url": DOMAIN + "/tents-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Hitori unlimited ----------
    hifaqs = [
        ("What is Hitori Unlimited?", "Hitori Unlimited is a free page where you can play as many Hitori puzzles as you like. Every grid is made by our own generator when you ask for it and checked by our solver, so you never run out and every puzzle has exactly one answer."),
        ("How do you play Hitori?", "Shade squares until no number appears twice in any row or column among the white squares. Shaded squares may never touch side by side (corners are fine), and all the white squares must stay joined together in one piece."),
        ("What does Hitori mean?", "Hitori is Japanese for \"alone\" or \"one person\": when the puzzle is solved, every number stands alone in its row and column. The puzzle type is also called \"Hitori ni shite kure\" (leave me alone)."),
        ("Does every puzzle have exactly one answer?", "Yes. Before a grid is shown, our solver searches every possible shading and keeps the grid only if exactly one works, so you can always finish by logic without guessing."),
        ("What is the difference between the levels?", "Easy is a 5×5 grid, Medium 6×6, Hard 8×8 and Expert 9×9. Bigger grids have more repeats to clear and longer chains of reasoning. The daily Hitori puzzle is a 7×7 grid that is the same for everyone each day."),
        ("What are the circles for?", "Tap a square twice to circle it. A circle is your note that the square must stay white. Circling every number you have proved safe makes the next shade much easier to spot, and two circled copies of the same number in one line turn red."),
        ("Why do squares turn red?", "Two shaded squares that touch turn red, and so do two circled squares with the same number in one row or column. Both are against the rules, so the red tells you to undo something."),
        ("Is there a Hitori solver?", "Yes. In the <a href=\"/hitori-solver/\">Hitori solver</a> you type the numbers of any Hitori grid from 4×4 to 12×12 and see which squares to shade, with a check that the answer is unique."),
        ("Is this connected to a puzzle app or publisher?", "No. Unlimited Dailies is an independent website and is not affiliated with Nikoli or any app, newspaper or puzzle publisher. Every grid, the design and the text on this page are our own."),
    ]
    higame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Hitori Unlimited", "url": DOMAIN + "/hitori-unlimited/",
        "description": "Free unlimited Hitori puzzles: shade squares so no number repeats in a row or column, shaded squares never touch and the white squares stay connected. 5×5 to 9×9 and a daily.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Logic puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    higame = """
<div id="hgame" data-default="easy">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="tgrid" aria-label="Hitori grid: tap a square to cycle shaded, circled and open"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">⬛ Every number stands alone!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/sumplete-unlimited/">Sumplete Unlimited</a> – cross out numbers to hit the totals – <a href="/tents-unlimited/">Tents Unlimited</a> or <a href="/mini-sudoku-unlimited/">Mini Sudoku Unlimited</a>.</p>
  </div>
</div>
"""
    body = f"""
<h1>Hitori Unlimited – Free Hitori Puzzle Online</h1>
<p class="lead">Shade the repeated numbers until every row and column is unique – without letting shaded squares touch or cutting the white squares apart. Endless grids from 5×5 to 9×9, a daily puzzle, hints and undo – free, no sign-up.</p>
{higame}
<div class="ad-slot"></div>
<h2>How to play Hitori</h2>
<ol>
<li><strong>No repeats.</strong> Among the white squares, no number may appear twice in the same row or the same column. Shade squares to get rid of the repeats.</li>
<li><strong>Shaded squares never touch.</strong> Two shaded squares may not sit side by side or one above the other. Touching at a corner is allowed.</li>
<li><strong>White squares stay connected.</strong> All white squares must form one connected area, so you can walk from any white square to any other through white squares, moving up, down, left or right.</li>
<li><strong>Tap to play.</strong> One tap shades a square, a second tap circles it (your note that it stays white), a third tap clears it. On a computer, right-click circles a square straight away.</li>
</ol>
<p>Have a Hitori from a book or app that will not come out? Type it into the <a href="/hitori-solver/">Hitori solver</a>.</p>

<h2>Why play unlimited Hitori?</h2>
<p>Hitori is one of the quickest logic puzzles to learn and one of the most satisfying to finish: you start with a grid full of clashing numbers and end with a clean pattern where every number stands alone. It suits anyone who likes sudoku but wants something faster, or who enjoys the shading feel of nonograms and Light Up. Most Hitori apps give you a small free pack and then lock the rest. Here every grid is created on the spot and checked by our solver, so you can play as many as you like on any phone or computer. Start on Easy to learn the patterns, move up once you finish without hints, and save Expert for a longer break. Every grid has its own number in the address bar, so you can send a friend the same puzzle and compare times.</p>
<ul>
<li><strong>Four levels</strong>: Easy 5×5, Medium 6×6, Hard 8×8 and Expert 9×9, plus a daily 7×7.</li>
<li><strong>Exactly one answer</strong> for every grid, checked by our solver before you see it.</li>
<li><strong>A daily Hitori puzzle</strong> of our own, the same for everyone, with a streak and an archive.</li>
<li><strong>Live checking</strong>: touching shaded squares and clashing circled numbers turn red.</li>
<li><strong>Undo, restart and hints</strong> – a hint fixes your first wrong mark or shades a correct square.</li>
<li><strong>Fast on any phone</strong>: grids are built in the background, so the page never freezes.</li>
</ul>

<h2>Hitori strategy: six patterns to look for</h2>
<h3>1. The sandwich</h3>
<p>When the same number sits on both sides of another square in a line, like 3 – 5 – 3, the square in the middle must stay white. If it were shaded, both outer squares would have to stay white (shaded squares cannot touch), and the two 3s would clash.</p>
<h3>2. The pair next to each other</h3>
<p>Two equal numbers side by side, like 4 – 4, mean exactly one of them is shaded. So any other 4 in that same row or column must be shaded, because the pair always keeps one 4 white.</p>
<h3>3. Three in a row</h3>
<p>Three equal numbers in a line, like 2 – 2 – 2, always resolve the same way: the middle one stays white and both ends are shaded. Shading the middle would leave the two ends white and clashing.</p>
<h3>4. Circle around every shade</h3>
<p>As soon as you shade a square, circle its neighbours above, below, left and right – none of them can be shaded. Then shade every other copy of a circled number in its row and column.</p>
<h3>5. Do not cut the grid in two</h3>
<p>A square whose shading would wall off part of the grid – for example the last white link between a corner and the rest – must stay white. Check this near edges and next to diagonal lines of shaded squares.</p>
<h3>6. Numbers that appear once are safe</h3>
<p>A number that has no copy in its row or column never needs to be shaded. Circle it straight away; it often becomes the link that keeps the white area connected.</p>

<h2>Worked example</h2>
<p>Easy puzzle #1 starts with the row 4 – 3 – 3 – 3 – 1 in row 2. That is three 3s in a row, so the middle one stays white and the 3s in columns 2 and 4 are shaded. Their neighbours become safe, including the 3 just above in row 1, column 2. Row 1 reads 3 – 3 – 2 – 1 – 3, so with that 3 safe, the other two 3s in row 1, at both ends, must be shaded. Column 4 now has a shaded 3 in row 2, which leaves the 3 in row 5, column 4 as the only one, so it stays white – and row 5, which reads 3 – 4 – 5 – 3 – 1, then needs its first 3 shaded. Each new shade circles its neighbours and forces the next step, and the grid finishes with eight shaded squares and every number standing alone.</p>

<h2>Daily Hitori archive</h2>
<p>Past daily puzzles stay playable here. Archive puzzles count towards your stats; only today's puzzle extends your streak.</p>
{game_archive(datetime.date(2026, 12, 15), "/hitori-unlimited/")}

<h2>Frequently asked questions</h2>
{faq_html(hifaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by Nikoli or any app, newspaper, magazine or puzzle publisher. Hitori is a general puzzle type; every puzzle on this page is created by our own code.</p>
"""
    page("/hitori-unlimited/", "Hitori Unlimited – Free Hitori Puzzle Online",
         "Play Hitori free and unlimited: shade repeated numbers, keep shaded squares apart and the white squares connected. 5×5 to 9×9, a daily, no sign-up.",
         body, f'<script src="/assets/hitori-core.js?v={V}"></script>\n<script src="/assets/hitori.js?v={V}"></script>', [higame_schema, faq_schema(hifaqs)])

    # ---------- Hitori solver ----------
    hisofaqs = [
        ("How do I enter my Hitori puzzle?", "Choose the grid size, then type the numbers row by row – the cursor jumps to the next square after each number. Press Solve and the squares to shade turn dark."),
        ("Which puzzles can it solve?", "Any Hitori with the standard rules – no repeated number among white squares in a row or column, shaded squares never side by side, white squares connected – from 4×4 to 12×12. Numbers up to 99 are accepted."),
        ("What if it says there is no answer?", "Then no shading fits all three rules for the numbers you typed. Usually one number is mistyped. Compare each row with your puzzle from left to right."),
        ("What if my puzzle has more than one answer?", "Published Hitori puzzles have exactly one answer. If your grid allows several, the solver shows one and tells you, which usually means a number was typed wrong."),
        ("Can I use it for just one hint?", "Yes. Solve the grid, copy a single shaded square into your own puzzle and carry on by yourself. The patterns on the <a href=\"/hitori-unlimited/\">Hitori Unlimited</a> page explain why each square is shaded."),
        ("Is my puzzle sent anywhere?", "No. The solver runs entirely in your browser, in the background so the page stays responsive. Nothing you type is uploaded or stored."),
    ]
    body = """
<h1>Hitori Solver – Find Which Squares to Shade</h1>
<p class="lead">Type the numbers of any Hitori grid, press Solve and see every square to shade – with a check that the answer is the only one.</p>
<form id="hsolver" class="card" autocomplete="off">
  <p><label>Grid size: <select name="size"><option value="4">4×4</option><option value="5" selected>5×5</option><option value="6">6×6</option><option value="7">7×7</option><option value="8">8×8</option><option value="9">9×9</option><option value="10">10×10</option><option value="12">12×12</option></select></label></p>
  <div class="tgrid" aria-label="Your Hitori puzzle: type a number in every square"></div>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="hsolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on a Hitori? Three steps to the answer</h2>
<ol>
<li><strong>Pick the size</strong> of your grid – the number of squares in one row.</li>
<li><strong>Type the numbers</strong> row by row. The cursor moves on by itself, so you can type a 9×9 grid in under a minute.</li>
<li><strong>Press Solve.</strong> The squares to shade turn dark, and the message tells you whether this is the only answer.</li>
</ol>

<h2>How the solver works</h2>
<p>The solver starts by marking every number that has no copy in its row or column as white, because it can never cause a repeat. It then applies two rules over and over: every neighbour of a shaded square must be white, and every copy of a white number in the same row or column must be shaded. After each round it checks that the squares that are not shaded can still join into one area; if a shade would cut the grid in two, that branch is dropped. When the rules stop, it tries shading the first undecided square, follows the consequences and steps back on a contradiction. A 12×12 grid usually takes a few milliseconds. Finally it keeps looking for a second answer, which is how it can tell you whether your puzzle is unique.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to fill a 5×5 grid of our own. Row 2 reads 5 – 4 – 3 – 3 – 1 and column 3 reads 5 – 3 – 3 – 1 – 4, so the 3 in row 2, column 3 belongs to two side-by-side pairs at once. Row 1 reads 4 – 2 – 5 – 2 – 1: the two 2s have the 5 between them, so the 5 stays white while one 2 is shaded. Column 5 reads 1 – 1 – 5 – 5 – 2, two separate pairs in one line, each needing exactly one shade. Press Solve to see how it all fits: seven squares are shaded, no two of them touch, every white number is now alone in its row and column, and the solver confirms that this is the only answer.</p>

<h2>Common mistakes when entering a puzzle</h2>
<ul>
<li><strong>A mistyped number.</strong> One wrong digit can make a grid impossible or give it two answers. Check each row from left to right.</li>
<li><strong>Empty squares.</strong> Every square of a Hitori holds a number – the solver asks you to fill any square you skipped.</li>
<li><strong>Wrong grid size.</strong> Pick the size before typing; changing it clears the grid.</li>
</ul>

<h2>Practise without the solver</h2>
<p>The quickest way to need a solver less is to play. <a href="/hitori-unlimited/">Hitori Unlimited</a> has endless grids with exactly one answer each, from Easy 5×5 to Expert 9×9, plus a daily puzzle. If you like shading puzzles, try the <a href="/nonogram-solver/">nonogram solver</a> too.</p>

<h2>FAQ</h2>
""" + faq_html(hisofaqs) + """
<p class="disclaimer">Unofficial tool. Not affiliated with Nikoli or any app, newspaper, magazine or puzzle publisher. Hitori is a general puzzle type. The solver runs entirely in your browser; your puzzle is not sent anywhere.</p>
"""
    page("/hitori-solver/", "Hitori Solver – Free Hitori Puzzle Answers",
         "Free Hitori solver: type the numbers of any Hitori grid up to 12×12, press Solve and see exactly which squares to shade, with a uniqueness check.",
         body, f'<script src="/assets/hitori-core.js?v={V}"></script>\n<script src="/assets/hitori-solver.js?v={V}"></script>',
         [faq_schema(hisofaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Hitori Solver",
          "url": DOMAIN + "/hitori-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Nurikabe unlimited ----------
    nufaqs = [
        ("What is Nurikabe Unlimited?", "Nurikabe Unlimited is a free page where you can play as many Nurikabe puzzles as you like. Every grid is made by our own generator when you ask for it and checked by our solver, so you never run out and every puzzle has exactly one answer."),
        ("How do you play Nurikabe?", "Shade squares to form the sea. Every number must end up in its own island of unshaded squares whose size equals the number, and each island holds exactly one number. All sea squares must join into one connected area, and the sea may never fill a 2×2 block."),
        ("What does Nurikabe mean?", "Nurikabe is the name of a spirit from Japanese folklore, an invisible wall that blocks travellers on the road. In the puzzle you build walls of sea around each island, which is where the name comes from. In English the puzzle is also called Islands in the Stream or simply Islands."),
        ("Does every puzzle have exactly one answer?", "Yes. Before a grid is shown, our solver searches for a second answer and the grid is only kept when there is none, so you can always finish by logic without guessing."),
        ("What is the difference between the levels?", "Easy is a 5×5 grid, Medium 7×7, Hard 9×9 and Expert 10×10. Bigger grids have more islands and longer chains of reasoning. The daily Nurikabe puzzle is a 7×7 grid that is the same for everyone each day."),
        ("What are the dots for?", "Tap a square twice to put a dot in it. A dot is your note that the square belongs to an island. Dotting the squares you have proved makes it much easier to see how much room each island still needs."),
        ("Why do squares turn red?", "Four sea squares that form a 2×2 block turn red, and so does an island of numbers and dots that holds two numbers or more squares than its number. Both break the rules, so the red tells you to undo something."),
        ("Is there a Nurikabe solver?", "Yes. In the <a href=\"/nurikabe-solver/\">Nurikabe solver</a> you type the numbers of any Nurikabe grid from 5×5 to 12×12 and see the whole sea and every island, with a check that the answer is unique."),
        ("Is this connected to a puzzle app or publisher?", "No. Unlimited Dailies is an independent website and is not affiliated with Nikoli or any app, newspaper or puzzle publisher. Every grid, the design and the text on this page are our own."),
    ]
    nugame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Nurikabe Unlimited", "url": DOMAIN + "/nurikabe-unlimited/",
        "description": "Free unlimited Nurikabe puzzles: shade the sea so every number sits in an island of its size, the sea stays connected and never forms a 2×2 block. 5×5 to 10×10 and a daily.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Logic puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    nugame = """
<div id="ngame" data-default="easy">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="tgrid" aria-label="Nurikabe grid: tap a square to cycle sea, island dot and open"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">🏝️ Every island is mapped!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/hitori-unlimited/">Hitori Unlimited</a> – shade the repeated numbers – <a href="/light-up-unlimited/">Light Up Unlimited</a>, <a href="/nonogram-unlimited/">Nonogram Unlimited</a> or <a href="/patches-unlimited/">Patches Unlimited</a> – split the grid into rectangles.</p>
  </div>
</div>
"""
    body = f"""
<h1>Nurikabe Unlimited – Free Nurikabe Puzzle Online</h1>
<p class="lead">Shade the sea so every number sits in an island of exactly its size – one connected sea, no 2×2 pools. Endless grids from 5×5 to 10×10, a daily puzzle, hints and undo – free, no sign-up.</p>
{nugame}
<div class="ad-slot"></div>
<h2>How to play Nurikabe</h2>
<ol>
<li><strong>Every number is an island.</strong> Each number must end up inside a group of unshaded squares (an island) with exactly that many squares, counting the number itself. Islands join only up, down, left and right.</li>
<li><strong>One number per island.</strong> No island may hold two numbers, and every unshaded square must belong to a numbered island. So two islands may touch at a corner, but never along a side.</li>
<li><strong>The sea is one piece.</strong> All shaded squares together form the sea, and you must be able to swim from any sea square to any other, moving up, down, left or right.</li>
<li><strong>No pools.</strong> The sea may never fill a 2×2 block. Somewhere inside every 2×2 block there must be at least one island square.</li>
<li><strong>Tap to play.</strong> One tap shades a square as sea, a second tap puts a dot in it (your note that it is island), a third tap clears it. On a computer, right-click dots a square straight away.</li>
</ol>
<p>Have a Nurikabe from a book or app that will not come out? Type it into the <a href="/nurikabe-solver/">Nurikabe solver</a>.</p>

<h2>Why play unlimited Nurikabe?</h2>
<p>Nurikabe looks simple – a few numbers in an empty grid – but it mixes counting, space and connection in a way few puzzles do. You are building two things at once: islands that must reach an exact size, and a single winding sea that has to touch everything without pooling. That makes it a favourite of people who already enjoy Hitori, Light Up or nonograms and want something that feels like drawing a map. Puzzle books and apps usually give you a fixed set of grids. Here each one is created on the spot and checked by our solver, so you can keep playing on any phone or computer. Start on Easy to learn the basic patterns, move up when you can finish without hints, and keep Expert for a longer break. Every grid has its own number in the address bar, so you can send a friend the same puzzle and compare times.</p>
<ul>
<li><strong>Four levels</strong>: Easy 5×5, Medium 7×7, Hard 9×9 and Expert 10×10, plus a daily 7×7.</li>
<li><strong>Exactly one answer</strong> for every grid, checked by our solver before you see it.</li>
<li><strong>A daily Nurikabe puzzle</strong> of our own, the same for everyone, with a streak and an archive.</li>
<li><strong>Live checking</strong>: 2×2 pools and overfull islands turn red as soon as they appear.</li>
<li><strong>Undo, restart and hints</strong> – a hint fixes your first wrong mark or shades a correct sea square.</li>
<li><strong>Fast on any phone</strong>: grids are built in the background, so the page never freezes.</li>
</ul>

<h2>Nurikabe strategy: seven patterns to look for</h2>
<h3>1. Ones are finished islands</h3>
<p>A 1 is an island all by itself, so every square beside it is sea. Shade those first – they often give you a quarter of the sea on an easy grid.</p>
<h3>2. Squares between two numbers</h3>
<p>A square that touches two different numbered islands must be sea, because making it island would join two numbers into one island. Look for numbers two squares apart in a line or diagonally next to each other.</p>
<h3>3. Squares no island can reach</h3>
<p>Count how far each number can stretch. A 3 can reach at most two squares away from itself. Any square that no number can reach must be sea. On big grids this clears whole areas at once.</p>
<h3>4. Close a finished island</h3>
<p>As soon as an island has as many squares as its number, every open square around it is sea. Dot the island squares so you can see at a glance which islands are complete.</p>
<h3>5. Break up every pool</h3>
<p>When three squares of a 2×2 block are already sea, the fourth must be island. Then ask which number can reach that square – often only one can, and its shape is suddenly forced.</p>
<h3>6. Keep the sea flowing</h3>
<p>A sea area that is walled in by islands and the edge must have a way out. If only one open square leads out of it, that square is sea. This is the move most players miss in the corners.</p>
<h3>7. An island with one way out</h3>
<p>If an unfinished island has only one open square next to it, it has to grow into that square. Dot it and check the island again – one forced step often leads to the next.</p>

<h2>Worked example</h2>
<p>Easy puzzle #1 is a 5×5 grid with a 4 in the top-left corner, a 2 in the middle of row 3 and four 1s. The four 1s are finished islands, so the ten squares beside them are all sea at once. That already fences in the 2: of its four neighbours, the square below touches a 1 and is sea, so the 2 can only grow up, left or right, and the pool rule together with the need to keep the sea in one piece decides which. The 4 in the corner has to collect three more squares without touching the 2's island, and the only shape that leaves the sea connected is an L running across the top and down the left side. When every island is complete, 15 squares are sea, they form one connected path through the grid, and no 2×2 block is completely shaded.</p>

<h2>Daily Nurikabe archive</h2>
<p>Past daily puzzles stay playable here. Archive puzzles count towards your stats; only today's puzzle extends your streak.</p>
{game_archive(datetime.date(2026, 12, 17), "/nurikabe-unlimited/")}

<h2>Frequently asked questions</h2>
{faq_html(nufaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by Nikoli or any app, newspaper, magazine or puzzle publisher. Nurikabe is a general puzzle type; every puzzle on this page is created by our own code.</p>
"""
    page("/nurikabe-unlimited/", "Nurikabe Unlimited – Free Nurikabe Puzzle Online",
         "Play Nurikabe free and unlimited: shade the sea so every number gets an island of its size, no 2×2 pools. 5×5 to 10×10, a daily, no sign-up.",
         body, f'<script src="/assets/nurikabe-core.js?v={V}"></script>\n<script src="/assets/nurikabe.js?v={V}"></script>', [nugame_schema, faq_schema(nufaqs)])

    # ---------- Nurikabe solver ----------
    nusofaqs = [
        ("How do I enter my Nurikabe puzzle?", "Choose the grid size, then type each number into its square and leave the other squares empty. Press Solve and the sea squares turn dark while the islands stay light."),
        ("Which puzzles can it solve?", "Any Nurikabe with the standard rules – one number per island, island size equal to its number, one connected sea, no 2×2 block of sea – from 5×5 to 12×12. Numbers up to 99 are accepted."),
        ("What if it says there is no answer?", "Then no layout fits all the rules for the numbers you typed. Usually a number is mistyped or sits in the wrong square. Compare each row with your puzzle from left to right."),
        ("What if my puzzle has more than one answer?", "Published Nurikabe puzzles have exactly one answer. If your grid allows several, the solver shows one and tells you, which usually means a number is missing or in the wrong square."),
        ("Can I use it for just one hint?", "Yes. Solve the grid, copy one island or a few sea squares into your own puzzle and carry on by yourself. The patterns on the <a href=\"/nurikabe-unlimited/\">Nurikabe Unlimited</a> page explain why each square is sea or island."),
        ("Is my puzzle sent anywhere?", "No. The solver runs entirely in your browser, in the background so the page stays responsive. Nothing you type is uploaded or stored."),
    ]
    body = """
<h1>Nurikabe Solver – See Every Island and the Sea</h1>
<p class="lead">Type the numbers of any Nurikabe grid, press Solve and see the whole sea and every island – with a check that the answer is the only one.</p>
<form id="nsolver" class="card" autocomplete="off">
  <p><label>Grid size: <select name="size"><option value="5" selected>5×5</option><option value="6">6×6</option><option value="7">7×7</option><option value="8">8×8</option><option value="9">9×9</option><option value="10">10×10</option><option value="12">12×12</option></select></label></p>
  <div class="tgrid" aria-label="Your Nurikabe puzzle: type each number in its square, leave the rest empty"></div>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="nsolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on a Nurikabe? Three steps to the answer</h2>
<ol>
<li><strong>Pick the size</strong> of your grid – the number of squares in one row.</li>
<li><strong>Type the numbers</strong> into their squares. Leave every square without a number empty; tap or click a square to jump to it.</li>
<li><strong>Press Solve.</strong> The sea turns dark, the islands stay light, and the message tells you whether this is the only answer.</li>
</ol>

<h2>How the solver works</h2>
<p>The solver keeps three states for every square: sea, island or still unknown. It starts with the numbers as island squares and applies the rules over and over. A finished island is closed off with sea. A square that touches two different numbered islands becomes sea. For every number it measures how far its island could still grow, and any square that no island can reach becomes sea. Three sea squares in a 2×2 block force the fourth to be island, and an island with only one open neighbour must grow into it. After every round it checks that the sea can still join into one piece. When the rules stop, it tries the most promising unknown square both ways, follows the consequences and steps back on a contradiction. A 12×12 grid usually takes a few milliseconds. It then keeps looking for a second answer, which is how it can tell you whether your puzzle is unique.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to fill a 5×5 grid of our own with a 1 in the top row, two 4s in the first and last columns and a 3 in the bottom-left corner. The 1 is a finished island, so its three neighbours are sea. The 3 in the corner cannot go up, because the square above it touches the 4's island, so it has to run along the bottom row. The 4 in the bottom-right corner is boxed in from the left by the 3, so it climbs the right-hand side and turns inwards, while the other 4 forms a square block on the left. Press Solve to check: 12 squares are islands, the other 13 form one connected sea with no 2×2 pool, and the solver confirms that this is the only answer.</p>

<h2>Common mistakes when entering a puzzle</h2>
<ul>
<li><strong>A number in the wrong square.</strong> Moving a number by one square changes the whole answer. Count rows and columns carefully.</li>
<li><strong>Filling empty squares.</strong> Only the numbered squares get a value; leave every other square empty.</li>
<li><strong>Wrong grid size.</strong> Pick the size before typing; changing it clears the grid.</li>
</ul>

<h2>Practise without the solver</h2>
<p>The quickest way to need a solver less is to play. <a href="/nurikabe-unlimited/">Nurikabe Unlimited</a> has endless grids with exactly one answer each, from Easy 5×5 to Expert 10×10, plus a daily puzzle. If you like shading puzzles, try the <a href="/hitori-solver/">Hitori solver</a> too.</p>

<h2>FAQ</h2>
""" + faq_html(nusofaqs) + """
<p class="disclaimer">Unofficial tool. Not affiliated with Nikoli or any app, newspaper, magazine or puzzle publisher. Nurikabe is a general puzzle type. The solver runs entirely in your browser; your puzzle is not sent anywhere.</p>
"""
    page("/nurikabe-solver/", "Nurikabe Solver – Free Nurikabe Puzzle Answers",
         "Free Nurikabe solver: type the numbers of any grid up to 12×12, press Solve and see every island and the sea, with a check that the answer is unique.",
         body, f'<script src="/assets/nurikabe-core.js?v={V}"></script>\n<script src="/assets/nurikabe-solver.js?v={V}"></script>',
         [faq_schema(nusofaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Nurikabe Solver",
          "url": DOMAIN + "/nurikabe-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Masyu unlimited ----------
    myfaqs = [
        ("What is Masyu Unlimited?", "Masyu Unlimited is a free page where you can play as many Masyu puzzles as you like. Every grid is made by our own generator when you ask for it and checked by our solver, so you never run out and every puzzle has exactly one answer."),
        ("How do you play Masyu?", "Draw one closed loop that runs through the centres of the squares, moving only up, down, left and right. The loop may not cross or touch itself and must pass through every pearl. On a white pearl it goes straight and turns in the square just before or just after it; on a black pearl it turns and then goes straight for at least one more square on both sides."),
        ("Does the loop have to visit every square?", "No. The loop has to pass through every pearl, but empty squares can be left out. Part of the challenge is working out which empty squares the loop skips."),
        ("What does Masyu mean?", "Masyu is often explained as a play on a Japanese phrase about evil influence, and the puzzle is also known in English as Pearl or the white-and-black pearl puzzle. The rules are a general puzzle type that many books and apps print."),
        ("Does every puzzle have exactly one answer?", "Yes. Before a grid is shown, our solver searches for a second loop and the grid is only kept when there is none, so you can always finish by logic without guessing."),
        ("What is the difference between the levels?", "Easy is a 6×6 grid with extra pearls, Medium 7×7, Hard 8×8 and Expert 10×10 with as few pearls as the grid needs. The daily Masyu puzzle is a 7×7 grid that is the same for everyone each day."),
        ("How do I draw on a phone?", "Put your finger on a square and slide to the next square to draw a line between them. Starting a drag on an existing line erases instead. A short tap between two squares cycles that piece through line, × and clear, which is handy for marking places the loop cannot go."),
        ("Is there a Masyu solver?", "Yes. In the <a href=\"/masyu-solver/\">Masyu solver</a> you tap in the white and black pearls of any grid from 5×5 to 10×10 and see the whole loop, with a check that the answer is unique."),
        ("Is this connected to a puzzle app or publisher?", "No. Unlimited Dailies is an independent website and is not affiliated with Nikoli or any app, newspaper or puzzle publisher. Every grid, the design and the text on this page are our own."),
    ]
    mygame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Masyu Unlimited", "url": DOMAIN + "/masyu-unlimited/",
        "description": "Free unlimited Masyu puzzles: draw one loop through every white and black pearl. 6×6 to 10×10 grids, a daily puzzle, hints and undo.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Logic puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    mygame = """
<div id="mgame" data-default="easy">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="slgrid mygrid"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">⚪ Loop closed!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/slitherlink-unlimited/">Slitherlink Unlimited</a> – another loop puzzle – <a href="/zip-unlimited/">Zip Unlimited</a> or <a href="/nurikabe-unlimited/">Nurikabe Unlimited</a>.</p>
  </div>
</div>
"""
    body = f"""
<h1>Masyu Unlimited – Free Masyu Puzzle Online</h1>
<p class="lead">Draw one closed loop through every pearl: go straight through white pearls, turn on black ones. Endless grids from 6×6 to 10×10, a daily puzzle, hints and undo – free, no sign-up.</p>
{mygame}
<div class="ad-slot"></div>
<h2>How to play Masyu</h2>
<ol>
<li><strong>Draw one loop.</strong> The line runs from the centre of one square to the centre of the next, only up, down, left or right. In the end it must be a single closed loop that never crosses, branches or touches itself.</li>
<li><strong>Visit every pearl.</strong> The loop must pass through every white and black circle. Empty squares may be used or left out.</li>
<li><strong>White pearls: straight, then a turn.</strong> The loop goes straight through a white pearl, and it must turn in at least one of the two squares right before or right after it.</li>
<li><strong>Black pearls: turn, then straight.</strong> The loop makes a 90° turn on a black pearl, and on both sides it goes straight for at least one more square before it may turn again.</li>
<li><strong>Drag or tap.</strong> Slide from square to square to draw; start on a line to erase. Tap between two squares to cycle that piece through line, × (no line) and clear.</li>
</ol>
<p>Have a Masyu from a book or app that will not come out? Tap its pearls into the <a href="/masyu-solver/">Masyu solver</a>.</p>

<h2>Why play unlimited Masyu?</h2>
<p>Masyu has the shortest rule list of almost any logic puzzle – two kinds of circles and one loop – yet the deductions run surprisingly deep. Every pearl tells you something about its neighbours, and the single-loop rule ties distant parts of the grid together, so a move in one corner can settle a question on the other side. If you enjoy <a href="/slitherlink-unlimited/">Slitherlink</a> or the path drawing of <a href="/zip-unlimited/">Zip</a>, Masyu feels familiar but asks you to think about straight runs and turns rather than numbers. Puzzle books and apps give you a fixed set of grids; here each one is created on the spot and proved unique by our solver, so you can keep playing on any phone or computer. Start on Easy, where extra pearls make the loop easier to see, and move up as the patterns become second nature. Every grid has its own number in the address bar, so you can send a friend the same puzzle and compare times.</p>
<ul>
<li><strong>Four levels</strong>: Easy 6×6, Medium 7×7, Hard 8×8 and Expert 10×10, plus a daily 7×7.</li>
<li><strong>Exactly one answer</strong> for every grid, checked by our solver before you see it.</li>
<li><strong>A daily Masyu puzzle</strong> of our own, the same for everyone, with a streak and an archive.</li>
<li><strong>Live checking</strong>: a pearl gets a red ring as soon as the loop breaks its rule, and so does any square with a branch.</li>
<li><strong>Undo, restart and hints</strong> – a hint removes your first wrong line or draws a correct new piece of the loop.</li>
<li><strong>Fast on any phone</strong>: grids are built in the background, so the page never freezes.</li>
</ul>

<h2>Masyu strategy: patterns that solve most grids</h2>
<h3>1. Pearls on the edge</h3>
<p>A white pearl on the outer edge cannot run across the edge, so it must run along it. A black pearl next to the edge cannot send a leg towards the edge, because the leg needs two squares of room – it has to point away from it. These are the easiest first moves on any grid.</p>
<h3>2. Black pearls need room</h3>
<p>Each leg of a black pearl covers two squares in a straight line. If there is only one square between a black pearl and the edge, or another pearl that cannot be passed straight, that direction is closed, so the leg must go the other way. Once you know one leg of a black pearl, you know two lines at once.</p>
<h3>3. Two black pearls side by side</h3>
<p>Two black pearls next to each other can never be joined directly, because the line between them would be a leg of only one square for each. Both pearls therefore send their legs away from each other along that row or column.</p>
<h3>4. Three white pearls in a row</h3>
<p>When three or more white pearls sit in a straight line, the loop cannot run straight through all of them, because the middle one would have no turn next to it. So each of them is crossed the other way, giving you a set of parallel lines.</p>
<h3>5. White pearls next to a turn</h3>
<p>If the loop already runs straight through a white pearl and continues straight on one side, it has to turn on the other side. Look for long straight lines through white pearls – the end of the run is forced.</p>
<h3>6. Avoid small loops</h3>
<p>The answer is one loop, so never close a smaller ring while pearls remain outside it. When two loose ends sit side by side, joining them is usually wrong; mark the gap with × and the line is forced elsewhere.</p>
<h3>7. Use the × marks</h3>
<p>Every square the loop enters has exactly two lines. When a square already has two, cross out its other sides; when a corner square has one line and only one free way out, the loop must take it. Marking × early keeps big grids under control.</p>

<h2>Worked example</h2>
<p>Picture a 6×6 grid with a black pearl in the bottom-right corner. It has to turn, and there is only one way to turn in a corner: up and left. Each leg is two squares long, so four pieces of the loop are drawn at once – along the bottom row and up the right-hand side. Now suppose a white pearl sits on the left edge. It cannot run sideways off the board, so it runs up and down along the edge. A black pearl in the top row cannot go up, so it goes down two squares and then left or right two squares; the white pearls nearby decide which. With these opening moves the remaining gaps are small, and the rule against small loops joins the pieces into one closed line. The same chain – corners, edges, then black-pearl legs – opens almost every grid on this page.</p>

<h2>Daily Masyu archive</h2>
<p>Past daily puzzles stay playable here. Archive puzzles count towards your stats; only today's puzzle extends your streak.</p>
{game_archive(datetime.date(2026, 12, 18), "/masyu-unlimited/")}

<h2>Frequently asked questions</h2>
{faq_html(myfaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by Nikoli or any app, newspaper, magazine or puzzle publisher. Masyu is a general puzzle type; every puzzle on this page is created by our own code.</p>
"""
    page("/masyu-unlimited/", "Masyu Unlimited – Free Masyu Puzzle Online",
         "Play Masyu free and unlimited: draw one loop through every white and black pearl. 6×6 to 10×10 grids, a daily puzzle, hints and undo, no sign-up.",
         body, f'<script src="/assets/masyu-core.js?v={V}"></script>\n<script src="/assets/masyu.js?v={V}"></script>', [mygame_schema, faq_schema(myfaqs)])

    # ---------- Masyu solver ----------
    mysofaqs = [
        ("How do I enter my Masyu puzzle?", "Choose the grid size, then tap each square that holds a pearl: one tap makes a white pearl, a second tap a black pearl, a third tap clears it. Press Solve and the loop is drawn."),
        ("Which puzzles can it solve?", "Any Masyu with the standard rules – one closed loop through square centres, straight through white pearls with a turn next to them, a turn on black pearls with straight legs of two squares – from 5×5 to 10×10."),
        ("What if it says there is no answer?", "Then no single loop fits all the pearls you entered. Usually a pearl has the wrong colour or sits one square off. Compare each row with your puzzle from left to right."),
        ("What if my puzzle has more than one answer?", "Published Masyu puzzles have exactly one answer. If your grid allows several, the solver shows one and tells you, which usually means a pearl is missing."),
        ("Stuck on today's Masyu in an app? Can I use it for just a hint?", "Yes. Enter the pearls and press Show one piece instead of Solve: each press reveals a single piece of the loop, so you can copy one or two of the loop into your own grid, then carry on by yourself. The strategy patterns on the <a href=\"/masyu-unlimited/\">Masyu Unlimited</a> page explain why each piece is forced."),
        ("Is my puzzle sent anywhere?", "No. The solver runs entirely in your browser, in the background so the page stays responsive. Nothing you enter is uploaded or stored."),
    ]
    body = """
<h1>Masyu Solver – Draw the Loop Through Every Pearl</h1>
<p class="lead">Tap in the white and black pearls of any Masyu grid, press Solve and see the whole loop – with a check that the answer is the only one.</p>
<form id="msolver" class="card" autocomplete="off">
  <p><label>Grid size: <select name="size"><option value="5">5×5</option><option value="6" selected>6×6</option><option value="7">7×7</option><option value="8">8×8</option><option value="9">9×9</option><option value="10">10×10</option></select></label></p>
  <div class="slgrid" aria-label="Your Masyu puzzle: tap a square once for a white pearl, twice for a black pearl, three times to clear"></div>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-step>Show one piece</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="msolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>Stuck on a Masyu? Three steps to the answer</h2>
<ol>
<li><strong>Pick the size</strong> of your grid – the number of squares in one row.</li>
<li><strong>Tap in the pearls.</strong> One tap gives a white pearl, two taps a black pearl, three taps clear the square.</li>
<li><strong>Press Solve</strong> to see the whole loop in blue, or <strong>Show one piece</strong> to reveal the loop one line at a time, starting next to a pearl, so you can keep solving the rest yourself.</li>
</ol>

<h2>How the solver works</h2>
<p>The solver treats every connection between two neighbouring squares as a piece that is either in the loop, out of it or still unknown. It applies the rules again and again: a square in the loop has exactly two pieces, a pearl must be visited, a black pearl takes one piece across and one up or down and extends each leg by a second piece, and a white pearl takes two pieces in a straight line with a turn waiting on one side. It also refuses any piece that would close a small ring while other pearls are still outside. When the rules stop giving new pieces, it tries the most constrained piece both ways and backs out of contradictions. Grids up to 10×10 usually solve in well under a second, and the solver keeps searching for a second loop so it can tell you whether your puzzle is unique.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to fill a 6×6 grid of our own with seven white pearls and four black ones. The black pearl in the bottom-right corner can only turn up and left, so the loop runs two squares along the bottom row and two squares up the right edge. That bottom leg passes straight into the black pearl two squares to the left, which then turns upwards. The black pearl in the top row cannot go up, so it drops two squares and runs two squares to the right, and the white pearl on the left edge has to run straight up and down. Press Solve to check: the finished loop visits all eleven pearls, skips a few empty squares, and the solver confirms that this is the only answer.</p>

<h2>Common mistakes when entering a puzzle</h2>
<ul>
<li><strong>Wrong colour.</strong> A white pearl entered as black changes the whole answer. Tap again to switch.</li>
<li><strong>A pearl one square off.</strong> Count rows and columns carefully, especially on 9×9 and 10×10 grids.</li>
<li><strong>Wrong grid size.</strong> Pick the size before tapping; changing it clears the grid.</li>
</ul>

<h2>Practise without the solver</h2>
<p>The quickest way to need a solver less is to play. <a href="/masyu-unlimited/">Masyu Unlimited</a> has endless grids with exactly one answer each, from Easy 6×6 to Expert 10×10, plus a daily puzzle. If you like loop puzzles, the <a href="/slitherlink-solver/">Slitherlink solver</a> draws loops from number clues; for a path that does not close, try <a href="/zip-unlimited/">Zip Unlimited</a>.</p>

<h2>FAQ</h2>
""" + faq_html(mysofaqs) + """
<p class="disclaimer">Unofficial tool. Not affiliated with Nikoli or any app, newspaper, magazine or puzzle publisher. Masyu is a general puzzle type. The solver runs entirely in your browser; your puzzle is not sent anywhere.</p>
"""
    page("/masyu-solver/", "Masyu Solver – Free, Tap In Pearls, Get the Loop",
         "Free Masyu solver: tap in the white and black pearls of any grid up to 10×10, press Solve and see the whole loop, with a check that it is unique.",
         body, f'<script src="/assets/masyu-core.js?v={V}"></script>\n<script src="/assets/masyu-solver.js?v={V}"></script>',
         [faq_schema(mysofaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Masyu Solver",
          "url": DOMAIN + "/masyu-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Suguru unlimited ----------
    sgfaqs = [
        ("What is Suguru Unlimited?", "Suguru Unlimited is a free page where you can play as many Suguru puzzles as you like. Suguru – also sold as Tectonic or Number Blocks – is a logic grid split into outlined regions: a region of five squares holds the numbers 1 to 5, a region of three holds 1 to 3, and equal numbers may never touch, not even diagonally. Every grid here is made by our own generator."),
        ("How do you play Suguru?", "Fill every empty square with a number. A region with n squares must contain each number from 1 to n exactly once. Two squares that touch – side by side or corner to corner – may never hold the same number. Some numbers are given at the start; the rest you work out by logic."),
        ("Does every Suguru here have exactly one answer?", "Yes. Before a grid is shown, our solver removes numbers one at a time and checks that the puzzle still has exactly one answer. If a number is needed for uniqueness, it stays. So you can always finish without guessing."),
        ("What is the difference between the levels?", "Easy is a 5×5 grid with extra given numbers, Medium is 6×6, Hard is 7×7 and Expert is 8×8 with only the numbers the puzzle really needs. The Daily Suguru is a 6×6 grid that is the same for everyone each day."),
        ("Is Suguru the same as Tectonic?", "Yes. Suguru is the Japanese name; in the Netherlands and Belgium the same puzzle is usually called Tectonic, and some books call it Number Blocks. The rules are the same everywhere: each region holds 1 to its size and equal numbers never touch."),
        ("What does the Hint button do?", "If a square holds a wrong number, the hint fixes it. Otherwise it fills one empty square in the smallest unfinished region and tells you where. Hints are counted in the result you share."),
        ("Is there a Suguru solver?", "Yes. In the <a href=\"/suguru-solver/\">Suguru solver</a> you draw the regions of any grid from 4×4 to 10×10, type the given numbers and see the full answer, or ask for a single square as a hint."),
        ("Can I play with a keyboard or on my phone?", "Both work. On a phone, tap a square and then a number on the pad below the grid. On a computer, move with the arrow keys and type a number; Backspace clears a square. Your stats and daily streak stay on your own device."),
    ]
    sggame_schema = {
        "@context": "https://schema.org", "@type": ["VideoGame", "WebApplication"],
        "name": "Suguru Unlimited", "url": DOMAIN + "/suguru-unlimited/",
        "description": "Free unlimited Suguru (Tectonic) puzzles: fill every region with 1 to its size so equal numbers never touch. 5×5 to 8×8 and a daily puzzle.",
        "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
        "genre": ["Puzzle", "Number puzzle", "Logic puzzle"], "gamePlatform": "Web browser", "playMode": "SinglePlayer",
        "isAccessibleForFree": True, "inLanguage": "en",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": SITE, "url": DOMAIN}
    }
    sggame = """
<div id="kgame" data-default="easy">
  <div class="levels" role="group" aria-label="Choose difficulty">
    <button type="button" data-level-btn="daily">Daily</button>
    <button type="button" data-level-btn="easy">Easy</button>
    <button type="button" data-level-btn="medium">Medium</button>
    <button type="button" data-level-btn="hard">Hard</button>
    <button type="button" data-level-btn="expert">Expert</button>
  </div>
  <div class="meta"><span data-puzzle-title>Loading…</span><span>⏱ <span data-timer>0:00</span></span></div>
  <div class="kgrid suguru" aria-label="Suguru grid with regions"></div>
  <div class="kpad" role="group" aria-label="Number pad"></div>
  <p class="game-msg" aria-live="polite"></p>
  <div class="ctrl">
    <button type="button" data-action="undo">↶ Undo</button>
    <button type="button" data-action="restart">Restart</button>
    <button type="button" data-action="hint">💡 Hint</button>
    <button type="button" data-action="new">New puzzle →</button>
  </div>
  <p class="stats" data-stats></p>
</div>
<div class="modal" id="win-modal" hidden role="dialog" aria-modal="true" aria-labelledby="win-title">
  <div class="card">
    <h2 id="win-title" style="margin-top:0">✅ Suguru solved!</h2>
    <p data-win-text></p>
    <a class="btn primary" data-next href="#" style="text-decoration:none;display:inline-block">Next puzzle</a>
    <button type="button" class="btn" data-share>Share result</button>
    <button type="button" class="btn" data-close>Close</button>
    <p class="more-games">Try another game: <a href="/killer-sudoku-unlimited/">Killer Sudoku Unlimited</a> – sudoku with cage sums – <a href="/hitori-unlimited/">Hitori Unlimited</a>, <a href="/mini-sudoku-unlimited/">Mini Sudoku Unlimited</a> or <a href="/patches-unlimited/">Patches Unlimited</a> – split the grid into rectangles.</p>
  </div>
</div>
"""
    body = f"""
<h1>Suguru Unlimited – Play Free Suguru Puzzles Online</h1>
<p class="lead">Free, unlimited, no sign-up. Fill each region with 1 to its size so equal numbers never touch – endless new grids from 5×5 to 8×8, a daily Suguru, hints and undo.</p>
{sggame}
<div class="ad-slot"></div>

<h2>How to play Suguru</h2>
<ol>
<li><strong>Look at the regions.</strong> Thick lines split the grid into regions of one to five squares.</li>
<li><strong>Fill each region with 1 to its size.</strong> A region of four squares holds 1, 2, 3 and 4 once each; a region of one square always holds a 1.</li>
<li><strong>Equal numbers never touch.</strong> Two squares that share a side or a corner may not hold the same number – even when they are in different regions.</li>
<li><strong>Finish the grid.</strong> Numbers that break a rule turn red. When every square is filled correctly, you win.</li>
</ol>
<p>Stuck on a Suguru or Tectonic puzzle from a magazine or app? Draw it into the <a href="/suguru-solver/">Suguru solver</a> and get one square as a hint or the whole answer.</p>

<h2>Why play unlimited Suguru?</h2>
<p>Suguru is one of the friendliest logic puzzles to learn: there is no arithmetic and only two rules, yet the "no touching" rule makes every number influence the eight squares around it. That gives the puzzle a different feel from sudoku, where a number only affects its row, column and box. Puzzle books and apps usually give you a handful of grids, and newspaper versions appear once a day at most. Here the supply never ends. Start with Easy 5×5 grids, which keep a few extra numbers to get you going, move to 6×6 and 7×7 once you can solve them without the hint button, and try Expert 8×8 when you want a long, quiet think. Each grid has its own number in the address bar, so you can send the exact same puzzle to a friend and compare times.</p>

<h2>Features</h2>
<ul>
<li><strong>Unlimited grids</strong> on four levels – Easy 5×5, Medium 6×6, Hard 7×7 and Expert 8×8.</li>
<li><strong>Exactly one answer per grid</strong>, checked by our own solver before you see it.</li>
<li><strong>A daily Suguru</strong> of our own, the same for everyone, with a streak and an archive of past dailies.</li>
<li><strong>Live mistake check</strong>: repeated numbers in a region and equal numbers that touch turn red; undo, restart and a hint that fixes your first wrong square.</li>
<li><strong>Number pad and keyboard</strong> – tap on a phone, or use arrow keys and digits on a computer.</li>
<li><strong>Share your result</strong> with your time and grid size; nothing is given away.</li>
</ul>

<h2>Suguru strategy: five tips that solve most grids</h2>
<h3>1. Single squares are always 1</h3>
<p>A region of one square can only hold a 1. That also means none of its eight neighbours can be a 1, which often decides where the 1 goes in the regions next to it.</p>
<h3>2. Count what is missing in each region</h3>
<p>When a five-square region already shows 2, 3, 4 and 5, its last square is the 1. Check the nearly-full regions first after every move – they are the quickest wins.</p>
<h3>3. Use the "no touching" rule as a shadow</h3>
<p>Every number casts a shadow on the squares around it: none of them can hold that number. If a region needs a 4 and every square but one sits in the shadow of a 4, the remaining square must be the 4.</p>
<h3>4. Two squares, two numbers</h3>
<p>If two squares of a region must hold 2 and 3 between them, and both touch the same square of a neighbouring region, that neighbour can be neither 2 nor 3. This pair trick unlocks most Hard and Expert grids.</p>
<h3>5. Big numbers live in big regions</h3>
<p>A 5 can only go in a five-square region. On grids with few large regions the 5s and 4s have very few places to go, so place them early.</p>

<h2>Worked example</h2>
<p>Easy puzzle #1 is a 5×5 grid. The bottom-right corner is a region of one square, so it is <strong>1</strong>. The five-square region in the bottom-left (row 4, columns 1–2 and row 5, columns 1–3) already shows 5, 3, 4 and 2, so its last square, row 4, column 1, is the missing <strong>1</strong>. The four-square region on the left (row 2, column 1 and row 3, columns 1–3) shows a 4 and needs 1, 2 and 3. Row 3, column 3 touches the 1 below it and the 3 in row 2, column 4, so it must be <strong>2</strong>. Row 3, column 1 touches the 1 we just placed in row 4, column 1, so it is <strong>3</strong>, and row 2, column 1 is <strong>1</strong>. The remaining regions fall the same way, one square at a time, with no guessing.</p>

<h2>Daily Suguru archive</h2>
<p>Past daily puzzles stay playable here. Archive puzzles count towards your stats; only today's puzzle extends your streak.</p>
{game_archive(datetime.date(2026, 12, 23), "/suguru-unlimited/")}

<h2>Frequently asked questions</h2>
{faq_html(sgfaqs)}
<p class="disclaimer">Unlimited Dailies is an independent website. It is not affiliated with, sponsored by or endorsed by any Suguru or Tectonic app, magazine or puzzle publisher. Suguru is a general puzzle type; every puzzle, the design and the text on this page are our own.</p>
"""
    page("/suguru-unlimited/", "Suguru Unlimited – Free Suguru (Tectonic) Puzzles",
         "Play Suguru unlimited for free: fill every region with 1 to its size so equal numbers never touch. 5×5 to 8×8, a daily puzzle, hints, no sign-up.",
         body, f'<script src="/assets/suguru-core.js?v={V}"></script>\n<script src="/assets/suguru.js?v={V}"></script>', [sggame_schema, faq_schema(sgfaqs)])

    # ---------- Suguru solver ----------
    sgsfaqs = [
        ("How do I enter my Suguru?", "Choose the width and height. In Regions mode, tap the squares of one region and press Add region; repeat until no grey squares are left. Then switch to Numbers, tap each square that has a given number and type it. Press Solve for the whole answer or Hint for a single square."),
        ("Can it solve Tectonic and Number Blocks puzzles?", "Yes. Tectonic, Number Blocks and Suguru use the same rules – each region holds 1 to its size and equal numbers never touch – so any of them can be entered, from 4×4 up to 10×10, including grids that are not square."),
        ("Stuck on today's Suguru – can it give just a hint?", "Yes. Enter your board as it is now and press Hint. The solver works out the full answer in the background but shows only one square, in the smallest region that is still open, so the rest stays yours to solve."),
        ("What if the solver says there is no answer?", "Then no filling fits the regions and numbers you entered. Usually a number was typed into the wrong square, or two regions were joined by mistake. Squares that already clash are shown in red."),
        ("What if a puzzle has more than one answer?", "Published Suguru puzzles have exactly one answer, and the solver confirms it. If your board allows several, it shows one of them and tells you so."),
        ("Is my puzzle sent anywhere?", "No. The solver runs completely in your browser; nothing you enter is uploaded or stored."),
    ]
    body = """
<h1>Suguru Solver – Free Answers for Suguru &amp; Tectonic</h1>
<p class="lead">Stuck on today's Suguru? Draw the regions, type the given numbers and get the answer in a second – or just one square as a hint. Free, no sign-up.</p>
<form id="sgsolver" class="card" autocomplete="off">
  <p><label>Width: <select name="w"><option>4</option><option selected>5</option><option>6</option><option>7</option><option>8</option><option>9</option><option>10</option></select></label>
  <label>Height: <select name="h"><option>4</option><option selected>5</option><option>6</option><option>7</option><option>8</option><option>9</option><option>10</option></select></label></p>
  <div class="levels" role="group" aria-label="What to enter"><button type="button" data-mode="reg">1. Regions</button><button type="button" data-mode="num">2. Numbers</button></div>
  <div class="kgrid suguru" aria-label="Your grid"></div>
  <p class="stats" data-left></p>
  <p><button class="btn" type="button" data-add>Add region</button></p>
  <div class="kpad" role="group" aria-label="Number pad" hidden></div>
  <button class="btn primary" type="submit">Solve</button>
  <button class="btn" type="button" data-hint>Hint: one square</button>
  <button class="btn" type="button" data-example>Load example</button>
  <button class="btn" type="button" data-clear>Clear</button>
</form>
<div id="sgsolver-out" aria-live="polite"></div>
<div class="ad-slot"></div>

<h2>How to use the Suguru solver</h2>
<ol>
<li><strong>Pick the size</strong> of your grid. Width and height can differ – many Tectonic puzzles are 5×6 or 6×8.</li>
<li><strong>Draw the regions.</strong> In <em>Regions</em> mode, tap the squares of one region (they turn blue) and press <em>Add region</em>. A single square can be its own region. Tap a finished region to remove it.</li>
<li><strong>Type the givens.</strong> Switch to <em>Numbers</em>, tap a square and type its number with the pad or your keyboard.</li>
<li><strong>Press Solve</strong> to see every number, or <em>Hint</em> to see only one square.</li>
</ol>

<h2>How the solver works</h2>
<p>For each empty square the solver keeps a list of numbers that are still possible: from 1 up to the size of its region, minus every number already used in that region and minus every number in the eight squares around it. It always fills the square with the fewest options first. It also looks for "hidden singles" – a number a region still needs that fits in only one of its squares. If a square runs out of options, that branch is dropped at once. This makes even 10×10 grids solve in a moment, and the search runs in the background so the page never freezes. It does not stop at the first answer: it looks for a second one, which is how it can tell you whether your puzzle is unique.</p>

<h2>Worked example</h2>
<p>Press <em>Load example</em> to fill a 5×5 board with only five given numbers: a 4 in the top-left corner, a 3 in row 2, column 4, a 4 in row 3, column 2 and 4 and 2 in row 5, columns 2 and 3. The single-square region in the bottom-right corner must be 1. The top row is one five-square region, so it holds 1 to 5 once each; with the 4 already in its first square, the solver works out the order of the other four from the no-touching rule. Press Solve and you get this grid, confirmed as the only answer:</p>
<p><code>4 3 2 5 1 · 1 5 1 3 2 · 3 4 2 5 4 · 1 5 1 3 2 · 3 4 2 4 1</code> (rows 1 to 5).</p>
<p>Check any square: every region holds 1 up to its size, and no two touching squares share a number.</p>

<h2>Practise without the solver</h2>
<p>The best way to need a solver less is to play. <a href="/suguru-unlimited/">Suguru Unlimited</a> has endless grids with exactly one answer each, from Easy 5×5 to Expert 8×8, plus a daily puzzle. If you like region puzzles, the <a href="/killer-sudoku-solver/">killer sudoku solver</a> and the <a href="/hitori-solver/">Hitori solver</a> work the same way.</p>

<h2>FAQ</h2>
""" + faq_html(sgsfaqs) + """
<p class="disclaimer">Unofficial tool. Not affiliated with any Suguru or Tectonic app, magazine or puzzle publisher. Suguru is a general puzzle type. The solver runs entirely in your browser; your puzzle is not sent anywhere.</p>
"""
    page("/suguru-solver/", "Suguru Solver – Free Suguru & Tectonic Answers",
         "Free Suguru solver: draw the regions of any Suguru or Tectonic grid up to 10×10, type the givens and get the answer or a one-square hint in a second.",
         body, f'<script src="/assets/suguru-core.js?v={V}"></script>\n<script src="/assets/suguru-solver.js?v={V}"></script>',
         [faq_schema(sgsfaqs), {"@context": "https://schema.org", "@type": "WebApplication", "name": "Suguru Solver",
          "url": DOMAIN + "/suguru-solver/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}])

    # ---------- Home ----------
    launch = datetime.date(2026, 11, 21)
    today_n = (datetime.date.today() - launch).days + 1
    archive_html = "".join(
        f'<li><a href="{"/" if n == today_n else "/?daily=%d" % n}">#{n} · {(launch + datetime.timedelta(days=n - 1)).isoformat()}{" (today)" if n == today_n else ""}</a></li>'
        for n in range(today_n, 0, -1))
    dfaqs = [
        ("What is the difference between the daily puzzle and the practice boards?", "The daily puzzle on this page is one 4×4 board with one wildcard tile that everyone gets on the same day, with a streak and an archive. The <a href=\"/sumbreak-unlimited/\">Sumbreak Unlimited</a> page is for practice: you pick a board from 3×3 to 6×6 and get a fresh one every time, as often as you like."),
        ("When does the daily puzzle change?", "A new daily puzzle appears every day at midnight UTC. Everyone who visits on the same day gets the same 4×4 board with one wildcard tile, so you can compare times with friends."),
        ("Is the daily puzzle the same as the official LinkedIn one?", "No. Our daily board is created by our own generator, so it is a different puzzle from the one on LinkedIn. It is a free extra puzzle to warm up with or to play after you have finished the official one."),
        ("Can I play yesterday's daily puzzle?", "Yes. Use the daily puzzle archive above: every past daily is listed by number and date, and you can replay any of them as often as you like."),
        ("How does the daily streak work?", "Solve today's puzzle to add one day to your streak. Miss a day and the streak starts again from one. Your streak is stored only in this browser, so it does not follow you to another device."),
    ]
    body = f"""
<h1>Unlimited Dailies – Free Daily Puzzle Games and Solvers</h1>
<p class="lead">Love daily puzzle games but hate waiting until tomorrow? Play today's free puzzle below, then pick any game for endless practice boards in your browser – no login, no download.</p>
<p class="popular"><strong>Popular puzzles:</strong> <a href="/nerdle-solver/">Nerdle Solver</a> · <a href="/mathler-solver/">Mathler Solver</a> · <a href="/sumbreak-unlimited/">Sumbreak Unlimited</a> · <a href="/sumbreak-solver/">Sumbreak Solver</a> · <a href="/sumplete-unlimited/">Sumplete Unlimited</a></p>
<div class="grid-links">
  <a class="card" href="/sumbreak-unlimited/"><strong>Sumbreak Unlimited <span class="tag">New</span></strong><small>Merge numbers until one tile is left. 3×3 to 6×6 boards, wildcards & a daily puzzle.</small></a>
  <a class="card" href="/sumbreak-solver/"><strong>Sumbreak Solver</strong><small>Stuck on today's board? Enter it (wildcards too) and get the answer one hint at a time.</small></a>
  <a class="card" href="/queens-unlimited/"><strong>Queens Unlimited <span class="tag">New</span></strong><small>One queen per row, column and colour. 6×6 to 10×10 boards & a daily puzzle.</small></a>
  <a class="card" href="/queens-solver/"><strong>Queens Solver</strong><small>Paint your board's regions and reveal the answer one queen at a time.</small></a>
  <a class="card" href="/tango-unlimited/"><strong>Tango Unlimited <span class="tag">New</span></strong><small>Fill the grid with suns and moons: equal counts, never three in a row, follow the = and × signs.</small></a>
  <a class="card" href="/tango-solver/"><strong>Tango Solver</strong><small>Enter your suns, moons and signs and get the answer square by square, with the reason.</small></a>
  <a class="card" href="/zip-unlimited/"><strong>Zip Unlimited <span class="tag">New</span></strong><small>Draw one path from 1 through every number in order and fill every square. 5×5 to 8×8 & a daily.</small></a>
  <a class="card" href="/zip-solver/"><strong>Zip Solver</strong><small>Tap in your numbers and walls and reveal the path five squares at a time.</small></a>
  <a class="card" href="/mini-sudoku-unlimited/"><strong>Mini Sudoku Unlimited <span class="tag">New</span></strong><small>6×6 sudoku: 1–6 once in every row, column and box. Notes, hints, a daily & a 9×9 Expert level.</small></a>
  <a class="card" href="/mini-sudoku-solver/"><strong>Mini Sudoku Solver</strong><small>Type in your 6×6 or 9×9 board and reveal the answer square by square, with the reason.</small></a>
  <a class="card" href="/patches-unlimited/"><strong>Patches Unlimited <span class="tag">New</span></strong><small>Split the grid into rectangles that match each clue's number and shape. 5×5 to 8×8 & a daily.</small></a>
  <a class="card" href="/patches-solver/"><strong>Patches Solver</strong><small>Tap in your clues and reveal the answer one rectangle at a time.</small></a>
  <a class="card" href="/pips-unlimited/"><strong>Pips Unlimited <span class="tag">New</span></strong><small>Lay every domino so each region meets its total, &lt;, &gt;, = or ≠ condition. 5 to 12 dominoes & a daily.</small></a>
  <a class="card" href="/pips-solver/"><strong>Pips Solver</strong><small>Tap in your board, regions and dominoes and reveal the answer one domino at a time.</small></a>
  <a class="card" href="/nerdle-unlimited/"><strong>Nerdle Unlimited <span class="tag">New</span></strong><small>Guess the hidden equation in six tries with colour clues. 6 to 10 squares & a daily.</small></a>
  <a class="card" href="/nerdle-solver/"><strong>Nerdle Solver</strong><small>Enter your guesses and colours to see every equation that still fits.</small></a>
  <a class="card" href="/mathler-unlimited/"><strong>Mathler Unlimited <span class="tag">New</span></strong><small>Find the calculation that equals the target in six tries. 5 to 8 squares & a daily.</small></a>
  <a class="card" href="/mathler-solver/"><strong>Mathler Solver</strong><small>Enter the target, your guesses and colours to see every answer that still fits.</small></a>
  <a class="card" href="/digits-unlimited/"><strong>Digits Unlimited <span class="tag">New</span></strong><small>Combine six numbers with + − × ÷ to hit the target. 4 levels & a daily.</small></a>
  <a class="card" href="/digits-solver/"><strong>Digits Solver</strong><small>Enter your numbers and target to get the shortest step-by-step answer.</small></a>
  <a class="card" href="/sumplete-unlimited/"><strong>Sumplete Unlimited <span class="tag">New</span></strong><small>Cross out numbers until every row and column hits its total. 4×4 to 7×7 & a daily.</small></a>
  <a class="card" href="/sumplete-solver/"><strong>Sumplete Solver</strong><small>Type your grid and totals to see which numbers to cross out.</small></a>
  <a class="card" href="/nonogram-unlimited/"><strong>Nonogram Unlimited <span class="tag">New</span></strong><small>Fill squares to match the row and column clues. 5×5 to 15×15 grids & a daily nonogram.</small></a>
  <a class="card" href="/nonogram-solver/"><strong>Nonogram Solver</strong><small>Type your clues and see the picture at once or one row at a time.</small></a>
  <a class="card" href="/killer-sudoku-unlimited/"><strong>Killer Sudoku Unlimited</strong><small>Sudoku with cage sums and no starting numbers. Easy 6×6 to Expert 9×9 & a daily.</small></a>
  <a class="card" href="/killer-sudoku-solver/"><strong>Killer Sudoku Solver</strong><small>Draw your cages and totals to see the finished grid.</small></a>
  <a class="card" href="/kakuro-unlimited/"><strong>Kakuro Unlimited</strong><small>The number crossword: every run adds up to its clue. Easy to Expert & a daily.</small></a>
  <a class="card" href="/kakuro-solver/"><strong>Kakuro Solver</strong><small>Draw your grid and clues to see the finished kakuro.</small></a>
  <a class="card" href="/hashi-unlimited/"><strong>Hashi Unlimited</strong><small>Bridges puzzle: join the numbered islands with straight bridges. Easy to Expert & a daily.</small></a>
  <a class="card" href="/hashi-solver/"><strong>Hashi Solver</strong><small>Place your islands and see every bridge drawn.</small></a>
  <a class="card" href="/slitherlink-unlimited/"><strong>Slitherlink Unlimited</strong><small>Join the dots into one closed loop so every number counts its sides. 5×5 to 10×10 & a daily.</small></a>
  <a class="card" href="/slitherlink-solver/"><strong>Slitherlink Solver</strong><small>Type your numbers to see the whole loop drawn.</small></a>
  <a class="card" href="/suguru-unlimited/"><strong>Suguru Unlimited <span class="tag">New</span></strong><small>Fill each region with 1 to its size – equal numbers never touch, not even diagonally. 5×5 to 8×8 & a daily.</small></a>
  <a class="card" href="/suguru-solver/"><strong>Suguru Solver</strong><small>Draw your regions and givens to see the answer or one hint.</small></a>
  <a class="card" href="/masyu-unlimited/"><strong>Masyu Unlimited</strong><small>Draw one loop through every pearl – straight through white, turn on black. 6×6 to 10×10 & a daily.</small></a>
  <a class="card" href="/masyu-solver/"><strong>Masyu Solver</strong><small>Tap in your pearls to see the whole loop drawn.</small></a>
  <a class="card" href="/nurikabe-unlimited/"><strong>Nurikabe Unlimited</strong><small>Shade the sea so every number sits in an island of its size – one connected sea, no 2×2 pools. 5×5 to 10×10 & a daily.</small></a>
  <a class="card" href="/nurikabe-solver/"><strong>Nurikabe Solver</strong><small>Type your numbers to see every island and the sea.</small></a>
  <a class="card" href="/hitori-unlimited/"><strong>Hitori Unlimited</strong><small>Shade the repeated numbers – shaded squares never touch, whites stay connected. 5×5 to 9×9 & a daily.</small></a>
  <a class="card" href="/hitori-solver/"><strong>Hitori Solver</strong><small>Type your grid to see which squares to shade.</small></a>
  <a class="card" href="/tents-unlimited/"><strong>Tents Unlimited</strong><small>Give every tree its own tent, keep tents apart and match the row and column counts. 6×6 to 12×12 & a daily.</small></a>
  <a class="card" href="/tents-solver/"><strong>Tents Solver</strong><small>Tap in your trees and counts to see every tent.</small></a>
  <a class="card" href="/light-up-unlimited/"><strong>Light Up Unlimited</strong><small>Place bulbs so every white square is lit, no two bulbs see each other and every number fits. 7×7 to 10×10 & a daily.</small></a>
  <a class="card" href="/light-up-solver/"><strong>Light Up Solver</strong><small>Draw your black squares and numbers to see every bulb.</small></a>
  <a class="card" href="/skyscrapers-unlimited/"><strong>Skyscrapers Unlimited</strong><small>Place buildings so each row and column has every height once and the edge clues show how many you see. 4×4 to 7×7 & a daily.</small></a>
  <a class="card" href="/skyscrapers-solver/"><strong>Skyscrapers Solver</strong><small>Type your edge clues to see the finished city.</small></a>
  <a class="card" href="/futoshiki-unlimited/"><strong>Futoshiki Unlimited</strong><small>Fill the grid so no number repeats and every &lt; and &gt; sign is true. 4×4 to 7×7 & a daily.</small></a>
  <a class="card" href="/futoshiki-solver/"><strong>Futoshiki Solver</strong><small>Type your numbers and signs to see the finished grid.</small></a>
  <a class="card" href="/calcudoku-unlimited/"><strong>Calcudoku Unlimited</strong><small>KenKen-style maths grid: no repeats, every cage hits its target. 4×4 to 7×7 & a daily.</small></a>
  <a class="card" href="/calcudoku-solver/"><strong>Calcudoku Solver</strong><small>Draw your cages and targets to see the finished grid.</small></a>
  <a class="card" href="/how-to-play-sumbreak/"><strong>How to Play Sumbreak</strong><small>Rules, dead spots and strategy tips.</small></a>
</div>
<h2>Today's free puzzle</h2>
{GAME.format(default="daily")}
<div class="ad-slot"></div>
<h2>What is Unlimited Dailies?</h2>
<p>Daily puzzle games are a great five-minute habit, but one puzzle a day is rarely enough – especially when you are learning a new game. Unlimited Dailies builds free practice versions of popular daily puzzle styles, with our own puzzle generator, so you can play as many rounds as you want and get better before tomorrow's official puzzle.</p>
<ul>
<li><strong>Unlimited rounds</strong> at different difficulty levels.</li>
<li><strong>Always solvable</strong> puzzles, with hints and undo.</li>
<li><strong>Fast and private</strong> – everything runs in your browser.</li>
</ul>
<p>Right now you can play <a href="/sumbreak-unlimited/">Sumbreak Unlimited</a>, the newest daily number-merge puzzle, <a href="/queens-unlimited/">Queens Unlimited</a>, the colour-region logic puzzle with one queen per row, column and region, <a href="/tango-unlimited/">Tango Unlimited</a>, the sun-and-moon balance grid, <a href="/zip-unlimited/">Zip Unlimited</a>, the one-line path puzzle, <a href="/mini-sudoku-unlimited/">Mini Sudoku Unlimited</a>, the 6×6 number grid, <a href="/patches-unlimited/">Patches Unlimited</a>, the rectangle-splitting puzzle, <a href="/pips-unlimited/">Pips Unlimited</a>, the domino logic puzzle, <a href="/nerdle-unlimited/">Nerdle Unlimited</a>, the equation-guessing maths game, <a href="/mathler-unlimited/">Mathler Unlimited</a>, the target-number maths puzzle, <a href="/digits-unlimited/">Digits Unlimited</a>, the reach-the-target numbers game, <a href="/sumplete-unlimited/">Sumplete Unlimited</a>, the cross-out-to-match-the-totals grid, <a href="/nonogram-unlimited/">Nonogram Unlimited</a>, the classic fill-the-squares picture logic puzzle, <a href="/calcudoku-unlimited/">Calcudoku Unlimited</a>, the KenKen-style maths grid, <a href="/killer-sudoku-unlimited/">Killer Sudoku Unlimited</a>, sudoku with cage sums, <a href="/kakuro-unlimited/">Kakuro Unlimited</a>, the number crossword, <a href="/hashi-unlimited/">Hashi Unlimited</a>, the bridges puzzle, <a href="/futoshiki-unlimited/">Futoshiki Unlimited</a>, the greater-than/less-than grid, <a href="/skyscrapers-unlimited/">Skyscrapers Unlimited</a>, the building-heights logic grid, <a href="/light-up-unlimited/">Light Up Unlimited</a>, the Akari-style bulb puzzle, <a href="/slitherlink-unlimited/">Slitherlink Unlimited</a>, the draw-one-loop puzzle, <a href="/tents-unlimited/">Tents Unlimited</a>, the tents-and-trees campsite puzzle, <a href="/hitori-unlimited/">Hitori Unlimited</a>, the shade-the-repeats number grid, <a href="/nurikabe-unlimited/">Nurikabe Unlimited</a>, the islands-and-sea shading puzzle, <a href="/masyu-unlimited/">Masyu Unlimited</a>, the pearl loop puzzle, and <a href="/suguru-unlimited/">Suguru Unlimited</a>, the Tectonic-style region number grid – each with its own solver. More puzzle styles are on the way.</p>
<h2 id="archive">Daily puzzle archive</h2>
<p>Missed a day? Every daily puzzle we have published stays here. Pick a number to replay it – the ones you have solved on this device are ticked. Only today's puzzle counts towards your streak.</p>
<ul class="archive" data-archive>{archive_html}</ul>
<h2>About today's daily puzzle</h2>
<p>The daily puzzle above is a 4×4 number-merge board made by our own generator. It is the same for everyone today and changes at midnight UTC, so you can compare times with friends and build a streak by coming back each day.</p>
<p>Finished it and want more? Every game in the list above has endless practice boards and its own solver. If you liked the merging, the <a href="/sumbreak-unlimited/">Sumbreak Unlimited</a> page has its full rules, board sizes and tips.</p>
<h2>Daily puzzle FAQ</h2>
{faq_html(dfaqs)}
<p class="disclaimer">Unlimited Dailies is independent and not affiliated with LinkedIn, Microsoft, The New York Times or any other puzzle publisher.</p>
"""
    page("/", "Unlimited Dailies – Free Daily Puzzle Games & Solvers",
         "Play a free daily puzzle, then endless boards of 25 puzzle styles like Queens, Tango, Zip and Nerdle, each with its own solver. No login, no download.",
         body, GAME_JS, [faq_schema(dfaqs), {"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": DOMAIN + "/"},
                         {"@context": "https://schema.org", "@type": "Organization", "name": SITE, "url": DOMAIN + "/", "logo": DOMAIN + "/favicon.svg", "email": EMAIL}])

    # ---------- Free printable puzzles ----------
    pfaqs = [("Are these puzzles really free to print?", "Yes. Print them at home as many times as you like for personal use."),
             ("Are the puzzles large print?", "Yes. Big bold numbers and letters on one puzzle per page, so they are easy on the eyes."),
             ("Where are the answers?", "All answers are on the last page.")]
    page("/free-printable-puzzles/", "Free Printable Large Print Puzzles – Sudoku, Word & Number Search",
         "6 free printable large print puzzles: 2 sudoku, 2 word searches, a number search and a cryptogram, one big puzzle per page with answers. Print at home.",
         printables.CSS + """
<div class="pz-intro">
<h1>Free Printable Large Print Puzzles</h1>
<p>Six free puzzles with big, bold print: two sudoku, two word searches, one cryptogram and one number search. Each puzzle prints on its own page and the answers are at the end.</p>
<p><button onclick="window.print()" class="btn">Print all puzzles</button></p>
</div>
""" + printables.body() + """
<div class="noprint"><h2>Questions</h2>""" + faq_html(pfaqs) + """
<p>Like puzzles on screen too? Try <a href="/mini-sudoku-unlimited/">Mini Sudoku Unlimited</a> or <a href="/killer-sudoku-unlimited/">Killer Sudoku Unlimited</a>.</p></div>
""", schema=[faq_schema(pfaqs)])

    # ---------- About / Contact / Privacy / Terms ----------
    page("/about/", "About Unlimited Dailies", "About Unlimited Dailies: free unlimited practice versions of popular daily puzzle games.", f"""
<h1>About Unlimited Dailies</h1>
<p>Unlimited Dailies is a small independent website that makes free, unlimited practice versions of popular daily puzzle styles. Our games are <a href="/sumbreak-unlimited/">Sumbreak Unlimited</a>, a number-merge logic puzzle with a <a href="/sumbreak-solver/">solver</a> and a <a href="/how-to-play-sumbreak/">strategy guide</a>, <a href="/queens-unlimited/">Queens Unlimited</a>, a colour-region queen-placement puzzle with its own <a href="/queens-solver/">Queens solver</a>, <a href="/tango-unlimited/">Tango Unlimited</a>, a sun-and-moon binary grid with a <a href="/tango-solver/">Tango solver</a>, <a href="/zip-unlimited/">Zip Unlimited</a>, a numbered path puzzle with a <a href="/zip-solver/">Zip solver</a>, <a href="/mini-sudoku-unlimited/">Mini Sudoku Unlimited</a>, a 6×6 sudoku with a <a href="/mini-sudoku-solver/">Mini Sudoku solver</a>, <a href="/patches-unlimited/">Patches Unlimited</a>, a rectangle-splitting puzzle with a <a href="/patches-solver/">Patches solver</a>, <a href="/pips-unlimited/">Pips Unlimited</a>, a domino logic puzzle with a <a href="/pips-solver/">Pips solver</a>, <a href="/nerdle-unlimited/">Nerdle Unlimited</a>, an equation-guessing maths game with a <a href="/nerdle-solver/">Nerdle solver</a>, <a href="/mathler-unlimited/">Mathler Unlimited</a>, a target-number maths puzzle with a <a href="/mathler-solver/">Mathler solver</a>, <a href="/digits-unlimited/">Digits Unlimited</a>, a reach-the-target numbers game with a <a href="/digits-solver/">Digits solver</a>, <a href="/sumplete-unlimited/">Sumplete Unlimited</a>, a sum-grid puzzle with a <a href="/sumplete-solver/">Sumplete solver</a>, <a href="/nonogram-unlimited/">Nonogram Unlimited</a>, the classic picture logic puzzle with a <a href="/nonogram-solver/">nonogram solver</a>, <a href="/calcudoku-unlimited/">Calcudoku Unlimited</a>, a KenKen-style maths grid with a <a href="/calcudoku-solver/">calcudoku solver</a>, <a href="/killer-sudoku-unlimited/">Killer Sudoku Unlimited</a>, sudoku with cage sums, with a <a href="/killer-sudoku-solver/">killer sudoku solver</a>, <a href="/kakuro-unlimited/">Kakuro Unlimited</a>, the number crossword, with a <a href="/kakuro-solver/">kakuro solver</a>, <a href="/hashi-unlimited/">Hashi Unlimited</a>, the bridges puzzle, with a <a href="/hashi-solver/">hashi solver</a>, <a href="/futoshiki-unlimited/">Futoshiki Unlimited</a>, the inequality grid, with a <a href="/futoshiki-solver/">futoshiki solver</a>, <a href="/skyscrapers-unlimited/">Skyscrapers Unlimited</a>, the building-heights puzzle, with a <a href="/skyscrapers-solver/">skyscrapers solver</a>, <a href="/light-up-unlimited/">Light Up Unlimited</a>, the Akari-style bulb puzzle, with a <a href="/light-up-solver/">Light Up solver</a>, <a href="/slitherlink-unlimited/">Slitherlink Unlimited</a>, the loop puzzle, with a <a href="/slitherlink-solver/">Slitherlink solver</a>, <a href="/tents-unlimited/">Tents Unlimited</a>, the tents-and-trees puzzle, with a <a href="/tents-solver/">Tents solver</a>, <a href="/hitori-unlimited/">Hitori Unlimited</a>, the shade-the-repeats puzzle, with a <a href="/hitori-solver/">Hitori solver</a>, <a href="/nurikabe-unlimited/">Nurikabe Unlimited</a>, the islands-and-sea puzzle, with a <a href="/nurikabe-solver/">Nurikabe solver</a>, <a href="/masyu-unlimited/">Masyu Unlimited</a>, the pearl loop puzzle, with a <a href="/masyu-solver/">Masyu solver</a>, and <a href="/suguru-unlimited/">Suguru Unlimited</a>, the Tectonic-style region number puzzle, with a <a href="/suguru-solver/">Suguru solver</a>.</p>
<p>All puzzles are created by our own generator, and every board is checked to be solvable. The site is free to use and is supported by advertising.</p>
<p>We are not affiliated with LinkedIn, Microsoft, The New York Times or any other game publisher. Game names are used only to describe the style of puzzle.</p>
<p>Questions or ideas for the next game? <a href="/contact/">Contact us</a>.</p>
""")
    page("/contact/", "Contact – Unlimited Dailies", "Contact Unlimited Dailies with feedback, bug reports or game suggestions.", f"""
<h1>Contact us</h1>
<p>Found a bug, have a puzzle idea, or want to suggest the next game to add? We read every message.</p>
<p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p>Please include your device and browser if you are reporting a problem with a puzzle.</p>
""")
    page("/privacy-policy/", "Privacy Policy – Unlimited Dailies", "Privacy policy for Unlimited Dailies.", f"""
<h1>Privacy Policy</h1>
<p>Last updated: {TODAY}</p>
<h2>What we store</h2>
<p>Unlimited Dailies does not require an account. Your game progress, best times and streaks are stored only in your own browser (local storage) and are never sent to us. Numbers you type into the solver are processed in your browser and are not uploaded.</p>
<h2>Analytics and hosting</h2>
<p>The site is hosted by Cloudflare, which may process technical data such as IP addresses to deliver and protect the site. We use Google Analytics to understand how visitors use the site (for example which pages are visited and roughly from which country). Google Analytics uses cookies and similar technologies; you can learn more in <a href="https://policies.google.com/technologies/partner-sites" rel="nofollow">How Google uses information from sites that use its services</a> and opt out with the <a href="https://tools.google.com/dlpage/gaoptout" rel="nofollow">Google Analytics opt-out add-on</a>.</p>
<h2>Advertising and cookies</h2>
<p>This site may show ads from third-party advertising partners, such as Google AdSense or Monetag. These partners may use cookies or similar technologies to show ads based on your visits to this and other websites. Google's use of advertising cookies enables it and its partners to serve ads based on your visits to this and other sites. You can opt out of personalised advertising at <a href="https://adssettings.google.com" rel="nofollow">Google Ads Settings</a> or <a href="https://www.aboutads.info" rel="nofollow">aboutads.info</a>.</p>
<h2>Children</h2>
<p>The site is intended for a general audience and does not knowingly collect personal information from children.</p>
<h2>Contact</h2>
<p>Questions about this policy: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
""")
    page("/terms/", "Terms of Use – Unlimited Dailies", "Terms of use for Unlimited Dailies.", f"""
<h1>Terms of Use</h1>
<p>Last updated: {TODAY}</p>
<p>Unlimited Dailies provides free puzzle games and tools "as is", without warranties of any kind. You may use the site for personal, non-commercial entertainment.</p>
<p>All puzzles are generated by our own code. Game names such as "Sumbreak", "Queens", "Tango", "Zip", "Mini Sudoku", "Patches" and "Pips" are trademarks of their respective owners and are used here only to describe a puzzle style. Unlimited Dailies is not affiliated with or endorsed by those owners.</p>
<p>We may change or remove games at any time. Questions: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
""")

    # ---------- 404, robots, sitemap ----------
    html404 = head("Page not found – Unlimited Dailies", "Page not found.", "/404", noindex=True) + """
<h1>Page not found</h1>
<p>That page doesn't exist. Try <a href="/sumbreak-unlimited/">Sumbreak Unlimited</a> or go to the <a href="/">home page</a>.</p>
""" + FOOT + "</body></html>"
    open(os.path.join(OUT, "404.html"), "w").write(html404)
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    urls = [("/", "1.0"), ("/sumbreak-unlimited/", "1.0"), ("/sumbreak-solver/", "0.9"), ("/how-to-play-sumbreak/", "0.8"),
            ("/queens-unlimited/", "1.0"), ("/queens-solver/", "0.9"),
            ("/tango-unlimited/", "1.0"), ("/tango-solver/", "0.9"),
            ("/zip-unlimited/", "1.0"), ("/zip-solver/", "0.9"),
            ("/mini-sudoku-unlimited/", "1.0"), ("/mini-sudoku-solver/", "0.9"),
            ("/patches-unlimited/", "1.0"), ("/patches-solver/", "0.9"),
            ("/pips-unlimited/", "1.0"), ("/pips-solver/", "0.9"),
            ("/nerdle-unlimited/", "1.0"), ("/nerdle-solver/", "0.9"),
            ("/mathler-unlimited/", "1.0"), ("/mathler-solver/", "0.9"),
            ("/digits-unlimited/", "1.0"), ("/digits-solver/", "0.9"),
            ("/sumplete-unlimited/", "1.0"), ("/sumplete-solver/", "0.9"), ("/nonogram-unlimited/", "1.0"), ("/nonogram-solver/", "0.9"),
            ("/calcudoku-unlimited/", "1.0"), ("/calcudoku-solver/", "0.9"),
            ("/killer-sudoku-unlimited/", "1.0"), ("/killer-sudoku-solver/", "0.9"),
            ("/kakuro-unlimited/", "1.0"), ("/kakuro-solver/", "0.9"),
            ("/hashi-unlimited/", "1.0"), ("/hashi-solver/", "0.9"),
            ("/futoshiki-unlimited/", "1.0"), ("/futoshiki-solver/", "0.9"),
            ("/skyscrapers-unlimited/", "1.0"), ("/skyscrapers-solver/", "0.9"),
            ("/light-up-unlimited/", "1.0"), ("/light-up-solver/", "0.9"),
            ("/slitherlink-unlimited/", "1.0"), ("/slitherlink-solver/", "0.9"), ("/tents-unlimited/", "1.0"), ("/tents-solver/", "0.9"),
            ("/hitori-unlimited/", "1.0"), ("/hitori-solver/", "0.9"),
            ("/nurikabe-unlimited/", "1.0"), ("/nurikabe-solver/", "0.9"), ("/masyu-unlimited/", "1.0"), ("/masyu-solver/", "0.9"), ("/suguru-unlimited/", "1.0"), ("/suguru-solver/", "0.9"),
            ("/free-printable-puzzles/", "0.8"), ("/about/", "0.3"), ("/contact/", "0.3"), ("/privacy-policy/", "0.2"), ("/terms/", "0.2")]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f"  <url><loc>{DOMAIN}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n" for u, p in urls)
    sm += "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    print("built", OUT)

if __name__ == "__main__":
    build()
