"""Video: „22:40. Rytoj darbas 8:00.“ – nuo indikatorių chaoso iki vieno metodo (9:16, ~15,5 s)."""
import math
from PIL import Image, ImageDraw
from common import *
from brand import xb, bd, md, sb, wrap

W, H, FPS = 1080, 1920, 30
rows = load("/home/claude/ads_skill/seg_quiz.csv")  # BTC D1 2026-03-27 … 05-06
ch = Chart(rows, (90, 600, 990, 1180))
OUT = "/home/claude/ads_skill/out/S1k-po-darbo-chaosas.mp4"
T = lambda s: int(s * FPS)
closes = [r[4] for r in rows]

def sma(n):
    out = []
    for i in range(len(closes)):
        w = closes[max(0, i - n + 1): i + 1]
        out.append(sum(w) / len(w))
    return out

def frame():
    im = Image.new("RGB", (W, H), BG); return im, ImageDraw.Draw(im)

def caption(d, l1, l2=None, c2=LIME, size=64):
    y = 250
    for line in wrap(d, l1, xb(size), W - 160):
        center_text(d, y, line, xb(size), TEXT, W); y += int(size * 1.15)
    if l2:
        for line in wrap(d, l2, md(int(size * .62)), W - 160):
            center_text(d, y + 8, line, md(int(size * .62)), c2, W); y += int(size * .8)

MAS = [(sma(5), (255, 170, 60)), (sma(10), (120, 170, 255)), (sma(20), (220, 120, 255))]
mid = sma(14)
def std(i, n=14):
    w = closes[max(0, i - n + 1): i + 1]; m = sum(w) / len(w)
    return math.sqrt(sum((x - m) ** 2 for x in w) / len(w))
BB = [(mid[i] + 2 * std(i), mid[i] - 2 * std(i)) for i in range(len(rows))]

def indicators(d, k):
    n = max(2, int(len(rows) * k))
    for line, col in MAS:
        d.line([(ch.x(i), ch.y(line[i])) for i in range(n)], fill=col, width=4)
    d.line([(ch.x(i), ch.y(BB[i][0])) for i in range(n)], fill=(90, 200, 220), width=3)
    d.line([(ch.x(i), ch.y(BB[i][1])) for i in range(n)], fill=(90, 200, 220), width=3)
    # „RSI“ juosta apačioje
    y0, y1 = 1200, 1330
    d.rectangle([90, y0, 990, y1], outline=(50, 60, 78), width=2)
    d.line([(90, y0 + 30), (990, y0 + 30)], fill=(90, 60, 70), width=2)
    d.line([(90, y1 - 30), (990, y1 - 30)], fill=(60, 90, 70), width=2)
    pts = []
    for i in range(n):
        ch_ = closes[i] - closes[i - 1] if i else 0
        v = 0.5 + 0.45 * math.tanh(ch_ / 1500)
        pts.append((ch.x(i), y1 - v * (y1 - y0)))
    if len(pts) > 1:
        d.line(pts, fill=(255, 210, 90), width=3)
    d.text((100, y0 + 6), "RSI 14", font=md(22), fill=MUTED)

POPS = [("RSI perpirkta: PARDUOK", RED, 140, 640), ("MACD kirtimas: PIRK", GREEN, 470, 720),
        ("Fibo 61,8 %", TEXT, 160, 900), ("Grupėje signalas: PIRK!", GREEN, 380, 1010),
        ("Divergencija?", RED, 600, 860), ("Bollinger proveržis", TEXT, 230, 1090)]

def popups(d, k):
    n = int(k * len(POPS) + 0.999)
    for txt, col, x, y in POPS[:n]:
        f = bd(32); tw = d.textlength(txt, font=f)
        x = min(x, W - tw - 90)
        d.rounded_rectangle([x, y, x + tw + 48, y + 66], radius=16, fill=(30, 36, 48), outline=col, width=3)
        d.text((x + 24, y + 14), txt, font=f, fill=col)

ZZ = [(2, "L", "L"), (21, "H", "H"), (24, "L", "HL"), (26, "H", "HH"), (33, "L", "HL"), (40, "H", "HH")]
def zigzag(d, k):
    n = 1 + int(k * (len(ZZ) - 1) + 1e-6)
    pts = [(ch.x(i), ch.y(rows[i][2] if t == "H" else rows[i][3])) for i, t, _ in ZZ[:n]]
    if len(pts) > 1:
        d.line(pts, fill=LIME, width=6)
    for (i, t, lab), (x, y) in zip(ZZ[:n], pts):
        f = xb(30); tw = d.textlength(lab, font=f)
        yy = y - 62 if t == "H" else y + 18
        d.rounded_rectangle([x - tw / 2 - 12, yy, x + tw / 2 + 12, yy + 44], radius=10, fill=LIME)
        d.text((x - tw / 2, yy + 5), lab, font=f, fill=BG)

def zone(d, a):
    y0, y1 = ch.y(75300), ch.y(73700)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rectangle([ch.x(24) - 20, y0, ch.box[2], y1], fill=(198, 255, 74, int(45 * a)), outline=(198, 255, 74, int(200 * a)), width=3)
    return ov

QS = ["Kryptis", "Zona", "Įėjimas", "Stopas", "Tikslas"]
def checklist(d, k):
    y = 640
    for i, q in enumerate(QS):
        a = ease(k * 5 - i)
        if a <= 0: break
        d.rounded_rectangle([170, y, W - 170, y + 96], radius=22, fill=PANEL)
        cx, cy = 230, y + 48
        d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=LIME)
        d.line([(cx - 12, cy), (cx - 3, cy + 10), (cx + 13, cy - 10)], fill=BG, width=6)
        d.text((290, y + 24), f"{i + 1}. {q}", font=bd(42), fill=TEXT)
        y += 116

def end_card():
    im, d = frame()
    y = 300
    pill(d, ((W - 360) // 2, y), "ŠALIA DARBO", xb(32), BG, LIME)
    y += 130
    for line in wrap(d, "Vienas metodas vietoj dešimties indikatorių.", xb(72), W - 160):
        center_text(d, y, line, xb(72), TEXT, W); y += 84
    y += 24
    for line in wrap(d, "Mokaisi savo tempu: 9 PDF moduliai ir Excel prekybos žurnalas.", md(36), W - 200):
        center_text(d, y, line, md(36), MUTED, W); y += 48
    y += 50
    d.rounded_rectangle([140, y, W - 140, y + 300], radius=30, fill=PANEL)
    old, new = "39 €", "19 €"; fo, fn = bd(56), xb(150)
    ow = d.textlength(old, font=fo); nw = d.textlength(new, font=fn)
    tx = (W - (ow + 40 + nw)) / 2
    d.text((tx, y + 100), old, font=fo, fill=MUTED)
    d.line([(tx - 4, y + 135), (tx + ow + 4, y + 135)], fill=RED, width=6)
    d.text((tx + ow + 40, y + 30), new, font=fn, fill=LIME)
    center_text(d, y + 225, "Metų pabaigos kaina iki gruodžio 31 d.", md(30), TEXT, W)
    y += 350
    center_text(d, y, "Pajamų negarantuojame. Prekyba susijusi su rizika.", md(28), MUTED, W)
    brand_bar(d, W, 1360)
    return im

v = Video(OUT)
# 1) chaosas
for f in range(T(2.6)):
    im, d = frame(); ch.grid(d); ch.candles(d); indicators(d, ease(f / T(2.0)))
    caption(d, "22:40. Rytoj darbas 8:00.", "Trečias vakaras su prekybos video.", c2=MUTED)
    v.add(im)
for f in range(T(2.6)):
    im, d = frame(); ch.grid(d); ch.candles(d); indicators(d, 1); popups(d, (f + 1) / T(2.1))
    caption(d, "Ir kiekvienas indikatorius", "sako ką kita.", c2=RED)
    v.add(im)
# 2) STOP
for f in range(T(0.6)):
    im, d = frame(); ch.grid(d); ch.candles(d, dim=True)
    center_text(d, 820, "STOP.", xb(200), LIME, W)
    v.add(im)
# 3) tas pats grafikas, švarus
for f in range(T(3.6)):
    im, d = frame(); ch.grid(d); ch.candles(d)
    k = ease(f / T(1.8))
    if f > T(2.0):
        im.paste(Image.alpha_composite(im.convert("RGBA"), zone(d, ease((f - T(2.0)) / T(0.8)))).convert("RGB"))
        d = ImageDraw.Draw(im)
        pill(d, (ch.box[2] - 150, ch.y(73700) + 14), "Zona", sb(28), BG, LIME, padx=18, pady=10)
    zigzag(d, k)
    caption(d, "Tas pats grafikas.", "Tik viršūnės, dugnai ir viena zona.")
    d.text((ch.box[0], ch.box[3] + 80), "BTC · D1 · 2026 m. balandis", font=md(26), fill=MUTED)
    v.add(im)
# 4) 5 klausimai
for f in range(T(2.8)):
    im, d = frame(); checklist(d, (f + 1) / T(1.8))
    caption(d, "Ir 5 klausimai", "prieš kiekvieną sandorį.")
    v.add(im)
# 5) pabaiga
ec = end_card()
for f in range(T(4.0)):
    v.add(ec)
v.close(); print("ok", OUT)
