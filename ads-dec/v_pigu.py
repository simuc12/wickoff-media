"""Video: „Pigu. Pirktum?“ – interaktyvus BTC grafiko žaidimas (9:16, ~16 s)."""
from PIL import Image, ImageDraw
from common import *
from brand import xb, bd, md, sb

W, H, FPS = 1080, 1920, 30
rows = load("/home/claude/ads_skill/seg_down.csv")  # 2026-05-01 … 2026-06-10, BTC D1
N1 = 31  # iki 05-31 imtinai
ch = Chart(rows, (90, 600, 990, 1230))
OUT = "/home/claude/ads_skill/out/S1j-pigu-pirktum.mp4"
BTN = ["PIRKTI", "PARDUOTI", "LAUKTI"]

def frame():
    im = Image.new("RGB", (W, H), BG)
    return im, ImageDraw.Draw(im)

def caption(d, l1, l2=None, c2=LIME, size=66):
    y = 250
    for line in wrap_lines(d, l1, xb(size), W - 160):
        center_text(d, y, line, xb(size), TEXT, W); y += int(size * 1.15)
    if l2:
        for line in wrap_lines(d, l2, xb(size), W - 160):
            center_text(d, y, line, xb(size), c2, W); y += int(size * 1.15)

def wrap_lines(d, text, font, mw):
    from brand import wrap
    return wrap(d, text, font, mw)

def buttons(d, t_in, hl=None, dim_others=False):
    bw, bh, gap = 290, 110, 25
    x = (W - (bw * 3 + gap * 2)) / 2
    for i, b in enumerate(BTN):
        k = ease(t_in * 3 - i * 0.6)
        if k <= 0:
            continue
        y = 1290 + (1 - k) * 80
        sel = hl == b
        bg = LIME if sel else PANEL
        fg = BG if sel else (MUTED if (dim_others and not sel) else TEXT)
        d.rounded_rectangle([x, y, x + bw, y + bh], radius=26, fill=bg,
                            outline=(LIME if sel else (60, 70, 88)), width=3)
        f = xb(40)
        d.text((x + (bw - d.textlength(b, font=f)) / 2, y + 32), b, font=f, fill=fg)
        x += bw + gap

def level_line(d, price, label):
    y = ch.y(price)
    x = ch.box[0]
    while x < ch.box[2]:
        d.line([(x, y), (min(x + 18, ch.box[2]), y)], fill=(150, 160, 175), width=3); x += 30
    pill(d, (ch.box[0] + 10, y - 66), label, sb(28), BG, TEXT, padx=18, pady=10)

def zigzag(d, k):
    pts = [(5, rows[5][2], "H"), (17, rows[17][3], "L"), (25, rows[25][2], "LH"), (28, rows[28][3], "LL"),
           (35, rows[35][3], "LL")]
    n = 1 + int(k * (len(pts) - 1) + 1e-6)
    xy = [(ch.x(i), ch.y(p)) for i, p, _ in pts[:n]]
    if len(xy) > 1:
        d.line(xy, fill=LIME, width=6, joint="curve")
    for i, p, lab in pts[:n]:
        up = lab in ("H", "LH")
        f = xb(30)
        tw = d.textlength(lab, font=f)
        yy = ch.y(p) - 62 if up else ch.y(p) + 18
        d.rounded_rectangle([ch.x(i) - tw / 2 - 12, yy, ch.x(i) + tw / 2 + 12, yy + 44], radius=10, fill=LIME)
        d.text((ch.x(i) - tw / 2, yy + 5), lab, font=f, fill=BG)

def base(d, upto, grow=1.0):
    ch.grid(d)
    ch.candles(d, upto, grow)
    d.text((ch.box[0], ch.box[3] + 14), "BTC · D1 · 2026 m. gegužė–birželis", font=md(26), fill=MUTED)

def end_card(k):
    im, d = frame()
    a = ease(k * 2)
    y = 300
    pill(d, ((W - 420) // 2, y), "ŠITO MOKOMĖS KURSE", xb(30), BG, LIME)
    y += 120
    for line in wrap_lines(d, "Ne „pigu ar brangu“, o kryptis.", xb(76), W - 160):
        center_text(d, y, line, xb(76), TEXT, W); y += 88
    y += 30
    for line in wrap_lines(d, "5 klausimai prieš kiekvieną sandorį: kryptis, zona, įėjimas, stopas, tikslas.", md(36), W - 200):
        center_text(d, y, line, md(36), MUTED, W); y += 48
    y += 60
    # kainos blokas
    d.rounded_rectangle([140, y, W - 140, y + 330], radius=30, fill=PANEL)
    old, new = "39 €", "19 €"
    fo, fn = bd(56), xb(150)
    ow = d.textlength(old, font=fo); nw = d.textlength(new, font=fn)
    tx = (W - (ow + 40 + nw)) / 2
    d.text((tx, y + 110), old, font=fo, fill=MUTED)
    d.line([(tx - 4, y + 145), (tx + ow + 4, y + 145)], fill=RED, width=6)
    d.text((tx + ow + 40, y + 40), new, font=fn, fill=LIME)
    center_text(d, y + 240, "iki gruodžio 31 d. · 9 moduliai + Excel žurnalas", md(30), TEXT, W)
    y += 380
    center_text(d, y, "Pajamų negarantuojame. Prekyba susijusi su rizika.", md(28), MUTED, W)
    brand_bar(d, W, 1360)
    return im

v = Video(OUT)
T = lambda s: int(s * FPS)
# 1) grafikas piešiasi
for f in range(T(2.4)):
    im, d = frame()
    p = (f + 1) / T(2.4) * N1
    base(d, int(p) + 1 if p < N1 else N1, (p % 1) if p < N1 else 1.0)
    caption(d, "BTC per mėnesį nukrito 11 %.", "Pigu. Pirktum?")
    v.add(im)
# 2) pasirinkimas su atgaline atskaita
for f in range(T(3.0)):
    im, d = frame()
    base(d, N1); level_line(d, rows[N1 - 1][4], "Tu esi čia")
    caption(d, "Ką darytum?", "Pasirink per 3 s")
    buttons(d, f / T(1.0))
    sec = 3 - int(f / FPS)
    cx, cy = W - 150, 1170
    d.ellipse([cx - 52, cy - 52, cx + 52, cy + 52], outline=LIME, width=6)
    s = str(max(sec, 1)); d.text((cx - d.textlength(s, font=xb(56)) / 2, cy - 36), s, font=xb(56), fill=LIME)
    v.add(im)
# 3) atskleidimas
NR = len(rows) - N1
for f in range(T(3.0)):
    im, d = frame()
    p = min(NR, (f + 1) / T(2.0) * NR)
    upto = N1 + (int(p) + 1 if p < NR else NR)
    base(d, upto, (p % 1) if p < NR else 1.0); level_line(d, rows[N1 - 1][4], "„Pigu“")
    caption(d, "Po 5 dienų kaina buvo", "dar ~20 % žemiau.", c2=RED)
    buttons(d, 1.0)
    v.add(im)
# 4) kodėl: struktūra
for f in range(T(3.8)):
    im, d = frame()
    base(d, len(rows)); level_line(d, rows[N1 - 1][4], "„Pigu“")
    zigzag(d, ease(f / T(1.6)))
    if f < T(1.9):
        caption(d, "Viršūnės ir dugnai vis žemesni.", "Kryptis buvo žemyn.", size=60)
        buttons(d, 1.0)
    else:
        caption(d, "Metodas sakė:", "LAUKTI.", size=72)
        buttons(d, 1.0, hl="LAUKTI", dim_others=True)
    v.add(im)
# 5) pabaigos kortelė
for f in range(T(4.2)):
    v.add(end_card(f / T(4.2)))
v.close()
print("ok", OUT)
