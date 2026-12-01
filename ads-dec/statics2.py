"""Statiniai 4:5: S1h „Ką matai tu / ką mato išmokęs“ ir S1i „Kvitas“."""
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from common import *
from brand import xb, bd, md, sb, wrap, footer, W, H, MARGIN

OUT = "/home/claude/ads_skill/out"
rows = load("/home/claude/ads_skill/seg_quiz.csv")
closes = [r[4] for r in rows]

def sma(n):
    return [sum(closes[max(0, i - n + 1): i + 1]) / len(closes[max(0, i - n + 1): i + 1]) for i in range(len(closes))]

def s1h():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.text((MARGIN, 64), "Tas pats grafikas.", font=xb(64), fill=TEXT)
    d.text((MARGIN, 140), "Du skirtingi žmonės.", font=xb(64), fill=LIME)
    # viršus: chaosas
    top = (MARGIN, 250, W - MARGIN, 700)
    d.rounded_rectangle(top, radius=26, fill=PANEL)
    pill(d, (MARGIN + 24, 270), "Ką matai tu", bd(30), TEXT, (52, 30, 36), padx=20, pady=10)
    c1 = Chart(rows, (MARGIN + 30, 340, W - MARGIN - 30, 680))
    c1.candles(d)
    for line, col in [(sma(5), (255, 170, 60)), (sma(10), (120, 170, 255)), (sma(20), (220, 120, 255))]:
        d.line([(c1.x(i), c1.y(v)) for i, v in enumerate(line)], fill=col, width=4)
    for txt, col, x, y in [("PIRK?", GREEN, 600, 380), ("PARDUOK?", RED, 300, 560), ("RSI 74", TEXT, 760, 520), ("Fibo?", TEXT, 180, 400)]:
        pill(d, (x, y), txt, bd(28), col, (30, 36, 48), padx=16, pady=8)
    # apačia: struktūra
    bot = (MARGIN, 730, W - MARGIN, 1130)
    d.rounded_rectangle(bot, radius=26, fill=PANEL, outline=LIME, width=3)
    pill(d, (MARGIN + 24, 750), "Ką mato išmokęs metodą", bd(30), BG, LIME, padx=20, pady=10)
    c2 = Chart(rows, (MARGIN + 30, 830, W - MARGIN - 30, 1070))
    y0, y1 = c2.y(75300), c2.y(73700)
    d.rectangle([c2.x(24) - 16, y0, c2.box[2], y1], fill=(46, 58, 30), outline=LIME, width=2)
    c2.candles(d)
    ZZ = [(2, "L", "L"), (21, "H", "H"), (24, "L", "HL"), (26, "H", "HH"), (33, "L", "HL"), (40, "H", "HH")]
    pts = [(c2.x(i), c2.y(rows[i][2] if t == "H" else rows[i][3])) for i, t, _ in ZZ]
    d.line(pts, fill=LIME, width=5)
    for (i, t, lab), (x, y) in zip(ZZ, pts):
        f = xb(24); tw = d.textlength(lab, font=f)
        yy = y - 46 if t == "H" else y + 12
        d.rounded_rectangle([x - tw / 2 - 9, yy, x + tw / 2 + 9, yy + 34], radius=8, fill=LIME)
        d.text((x - tw / 2, yy + 4), lab, font=f, fill=BG)
    d.text((MARGIN, 1146), "Kryptis · zona · stopas. Planas prieš sandorį.", font=sb(30), fill=TEXT)
    footer(im, d, "19 € iki 12-31 · wickoff.lt")
    im.save(f"{OUT}/S1h-ka-matai-tu.png")

def s1i():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    for line_i, line in enumerate(wrap(d, "Kiek kainavo tavo paskutinis sandoris „iš nuojautos“?", xb(60), W - 2 * MARGIN)):
        d.text((MARGIN, 70 + line_i * 70), line, font=xb(60), fill=TEXT)
    # kvitas
    RW, RH = 700, 860
    rc = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); r = ImageDraw.Draw(rc)
    paper = (246, 244, 236, 255); ink = (30, 32, 36)
    # dantyta apačia
    r.rectangle([0, 0, RW, RH - 24], fill=paper)
    for x in range(0, RW, 32):
        r.polygon([(x, RH - 24), (x + 16, RH), (x + 32, RH - 24)], fill=paper)
    mono = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 28)
    monob = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 30)
    big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 46)
    def row(y, a, b, font=mono, col=ink):
        r.text((44, y), a, font=font, fill=col)
        r.text((RW - 44 - r.textlength(b, font=font), y), b, font=font, fill=col)
    def dash(y):
        x = 44
        while x < RW - 44:
            r.line([(x, y), (x + 12, y)], fill=(150, 150, 150), width=2); x += 20
    def ctr(y, t, font):
        r.text(((RW - r.textlength(t, font=font)) / 2, y), t, font=font, fill=ink)
    ctr(40, "WICK OFF", big); ctr(100, "PREKYBOS KURSAS", mono)
    dash(160)
    y = 186
    for a, b in [("9 PDF moduliai", "169 psl."), ("Excel prekybos žurnalas", "1"), ("5 klausimų planas", "1"),
                 ("Mokaisi savo tempu", "taip")]:
        row(y, a, b); y += 50
    dash(y + 8); y += 34
    for a, b in [("Signalai", "0"), ("Pajamų pažadai", "0")]:
        row(y, a, b, col=(190, 40, 40)); y += 50
    dash(y + 8); y += 34
    row(y, "Kaina", "39,00 €"); y += 50
    row(y, "Metų pabaigos nuolaida", "-20,00 €"); y += 58
    row(y, "MOKĖTI", "19,00 €", font=big); y += 76
    dash(y); y += 26
    ctr(y, "Galioja iki 2026-12-31", mono)
    rc = rc.rotate(-3, resample=Image.BICUBIC, expand=True)
    sh = Image.new("RGBA", rc.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 150), mask=rc.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    px, py = (W - rc.width) // 2, 245
    base = im.convert("RGBA"); base.alpha_composite(sh, (px + 10, py + 22)); base.alpha_composite(rc, (px, py))
    im = base.convert("RGB"); d = ImageDraw.Draw(im)
    footer(im, d, "Prekyba susijusi su rizika")
    im.save(f"{OUT}/S1i-kvitas.png")

s1h(); s1i(); print("ok")
