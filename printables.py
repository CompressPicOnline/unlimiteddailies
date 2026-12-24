"""Free printable large-print puzzles (seeded, so every build gives the same puzzles)."""
import random

# ---------- Sudoku ----------
def _ok(g, i, v):
    r, c = divmod(i, 9)
    if any(g[r*9+k] == v for k in range(9)) or any(g[k*9+c] == v for k in range(9)):
        return False
    br, bc = r//3*3, c//3*3
    return all(g[(br+a)*9+bc+b] != v for a in range(3) for b in range(3))

def _count(g, limit=2):
    try:
        i = g.index(0)
    except ValueError:
        return 1
    n = 0
    for v in range(1, 10):
        if _ok(g, i, v):
            g[i] = v
            n += _count(g, limit)
            g[i] = 0
            if n >= limit:
                break
    return n

def _full(rng):
    g = [0]*81
    def fill(i=0):
        if i == 81:
            return True
        for v in rng.sample(range(1, 10), 9):
            if _ok(g, i, v):
                g[i] = v
                if fill(i+1):
                    return True
                g[i] = 0
        return False
    fill()
    return g

def sudoku(seed, clues):
    rng = random.Random(seed)
    sol = _full(rng)
    g = sol[:]
    for i in rng.sample(range(81), 81):
        if sum(1 for x in g if x) <= clues:
            break
        v, g[i] = g[i], 0
        if _count(g[:]) != 1:
            g[i] = v
    assert _count(g[:]) == 1
    return g, sol

def sudoku_html(g):
    rows = "".join("<tr>" + "".join(f"<td>{v or ''}</td>" for v in g[r*9:r*9+9]) + "</tr>" for r in range(9))
    return f'<table class="pz-sudoku">{rows}</table>'

# ---------- Word search (easy: across and down only) ----------
def wordsearch(seed, words, n=12, fill="ABCDEFGHIJKLMNOPRSTUVWY"):
    rng = random.Random(seed)
    while True:
        g = [[""]*n for _ in range(n)]
        ok = True
        for w in sorted(words, key=len, reverse=True):
            for _ in range(300):
                dr, dc = rng.choice([(0, 1), (1, 0)])
                r = rng.randrange(n - dr*(len(w)-1)); c = rng.randrange(n - dc*(len(w)-1))
                cells = [(r+dr*k, c+dc*k) for k in range(len(w))]
                if all(g[a][b] in ("", w[k]) for k, (a, b) in enumerate(cells)):
                    for k, (a, b) in enumerate(cells):
                        g[a][b] = w[k]
                    break
            else:
                ok = False
                break
        if ok:
            break
    filled = [[x or rng.choice(fill) for x in row] for row in g]
    # make sure each word appears exactly once (across, down, and reversed)
    lines = ["".join(r) for r in filled] + ["".join(filled[r][c] for r in range(n)) for c in range(n)]
    for w in words:
        assert sum(l.count(w) + l[::-1].count(w) for l in lines) == 1, w
    return filled, g

def ws_html(grid, words, key=None):
    rows = "".join("<tr>" + "".join(
        f'<td{" class=hit" if key and key[r][c] else ""}>{grid[r][c] if not key or key[r][c] else ""}</td>'
        for c in range(len(grid))) + "</tr>" for r in range(len(grid)))
    lst = "" if key else '<ul class="pz-words">' + "".join(f"<li>☐ {w}</li>" for w in words) + "</ul>"
    return f'<table class="pz-ws">{rows}</table>{lst}'

# ---------- Cryptogram ----------
def cryptogram(seed, text, hints):
    rng = random.Random(seed)
    A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    while True:
        b = list(A); rng.shuffle(b)
        if all(x != y for x, y in zip(A, b)):
            break
    enc = dict(zip(A, b))
    words = []
    for w in text.upper().split():
        cells = "".join(
            f'<span class="ch"><b>{(ch if ch in hints else "&nbsp;")}</b><i>{enc[ch]}</i></span>' if ch in enc
            else f'<span class="pn">{ch}</span>' for ch in w)
        words.append(f'<span class="wd">{cells}</span>')
    return '<div class="pz-crypto">' + " ".join(words) + "</div>"

SUDOKU_BOOK = "https://www.amazon.com/dp/B0HW1Z4273"
WS_BOOK = "https://www.amazon.com/dp/B0HWFKGWFR"
CRYPTO_BOOK = "https://www.amazon.com/dp/B0HW3FQSN4"
NUMBER_BOOK = "https://www.amazon.com/dp/B0HX1R5ZPX"

def body():
    s1, a1 = sudoku(1701, 38)
    s2, a2 = sudoku(1702, 32)
    w1 = ["ROSE", "TULIP", "DAISY", "SEEDS", "SOIL", "RAKE", "HOSE", "BENCH", "LILY", "FENCE", "SHED", "POND"]
    w2 = ["ROBIN", "OWL", "CROW", "DOVE", "WREN", "HAWK", "SWAN", "DUCK", "EAGLE", "FINCH", "GOOSE", "PARROT"]
    g1, k1 = wordsearch(1703, w1)
    g2, k2 = wordsearch(1704, w2)
    w3 = ["48213", "70596", "31874", "92640", "15367", "60928", "27451", "83709", "54182", "39065", "76234", "18590"]
    g3, k3 = wordsearch(1706, w3, fill="0123456789")
    quote = "Slow and steady wins the race."
    cg = cryptogram(1705, quote, "SE")
    link = lambda url, t: f'<a href="{url}" rel="nofollow noopener" target="_blank">{t}</a>'
    def sheet(n, title, how, pz, book):
        return f"""<section class="pz-page">
<h2>Puzzle {n}: {title}</h2>
<p class="pz-how">{how}</p>
{pz}
<p class="pz-more noprint">Want 100 more like this? See {book}.</p>
<p class="pz-foot">Free printable from unlimiteddailies.com · Answers at the end</p>
</section>"""
    pages = [
        sheet(1, "Large Print Sudoku (Easy)", "Fill every row, column and 3×3 box with the numbers 1 to 9. Each number appears once in each.", sudoku_html(s1), link(SUDOKU_BOOK, "Large Print Sudoku for Seniors")),
        sheet(2, "Large Print Sudoku (Medium)", "Same rules, a few less starting numbers. Every puzzle here has exactly one solution.", sudoku_html(s2), link(SUDOKU_BOOK, "Large Print Sudoku for Seniors")),
        sheet(3, "Word Search: In the Garden", "Find the 12 words. They go across (left to right) or down. Tick each word when you find it.", ws_html(g1, w1), link(WS_BOOK, "Large Print Word Search for Seniors")),
        sheet(4, "Word Search: Birds", "Find the 12 bird names. They go across (left to right) or down.", ws_html(g2, w2), link(WS_BOOK, "Large Print Word Search for Seniors")),
        sheet(5, "Cryptogram: A Classic Saying", "Each letter stands for a different letter. Write the real letter above each code letter. S and E are filled in to help you start.", cg, link(CRYPTO_BOOK, "Large Print Cryptograms for Seniors")),
        sheet(6, "Large Print Number Search (Easy)", "Find the 12 numbers. They go across (left to right) or down. Tick each number when you find it.", ws_html(g3, w3), link(NUMBER_BOOK, "Large Print Number Search for Seniors")),
    ]
    answers = f"""<section class="pz-page pz-answers">
<h2>Answers</h2>
<div class="pz-ans-grid">
<div><h3>Puzzle 1</h3>{sudoku_html(a1)}</div>
<div><h3>Puzzle 2</h3>{sudoku_html(a2)}</div>
<div><h3>Puzzle 3</h3>{ws_html(g1, w1, k1)}</div>
<div><h3>Puzzle 4</h3>{ws_html(g2, w2, k2)}</div>
<div><h3>Puzzle 6</h3>{ws_html(g3, w3, k3)}</div>
</div>
<h3>Puzzle 5</h3><p>{quote}</p>
</section>"""
    return "\n".join(pages) + answers

CSS = """<style>
.pz-page{border:1px solid #ddd;border-radius:10px;padding:18px;margin:22px 0;background:#fff;color:#000}
.pz-page h2{margin-top:0}.pz-how{font-size:1.15rem}
.pz-sudoku,.pz-ws{border-collapse:collapse;margin:12px auto}
.pz-sudoku td{width:44px;height:44px;border:1px solid #000;text-align:center;font:700 26px/1 Arial,sans-serif}
.pz-sudoku tr:nth-child(3n) td{border-bottom:3px solid #000}.pz-sudoku tr:first-child td{border-top:3px solid #000}
.pz-sudoku td:nth-child(3n){border-right:3px solid #000}.pz-sudoku td:first-child{border-left:3px solid #000}
.pz-ws td{width:36px;height:36px;text-align:center;font:700 24px/1 Arial,sans-serif;border:1px solid #bbb}
.pz-ws td.hit{background:#ffe680}
.pz-words{columns:3;list-style:none;padding:0;font:700 20px Arial,sans-serif;max-width:560px;margin:8px auto}
.pz-crypto{font:700 24px Arial,sans-serif;line-height:1;margin:16px 0;display:flex;flex-wrap:wrap;gap:22px 26px}
.pz-crypto .wd{display:inline-flex;gap:4px}.pz-crypto .ch{display:inline-flex;flex-direction:column;align-items:center;width:34px}
.pz-crypto .ch b{border-bottom:2px solid #000;width:30px;height:34px;text-align:center}.pz-crypto .ch i{font-style:normal;padding-top:6px}
.pz-crypto .pn{align-self:flex-start;padding-top:8px}
.pz-ans-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.pz-answers .pz-sudoku td{width:26px;height:26px;font-size:15px}.pz-answers .pz-ws td{width:22px;height:22px;font-size:13px}
.pz-foot{font-size:.9rem;color:#444;text-align:center}
@media print{header.site,footer.site,nav,.noprint,.pz-intro{display:none!important}
.pz-page{border:0;margin:0;page-break-after:always;break-after:page}
.pz-page:not(.pz-answers) .pz-sudoku td{width:.72in;height:.72in;font-size:32px}.pz-page:not(.pz-answers) .pz-ws td{width:.5in;height:.5in;font-size:28px}}
</style>"""
