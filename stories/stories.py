"""Wick Off Facebook stories 1080x1920 (12-01–12-10, 2 per dieną)."""
import os
from PIL import Image, ImageDraw
from brand import xb, bd, sb, md, rg, wrap, logo_mark, BG, PANEL, LIME, TEXT, MUTED

W, H, M = 1080, 1920, 90
TOP, BOT = 260, 1640          # saugi zona (viršuje profilio juosta, apačioje atsakymo laukas)
OUT = "/home/claude/social/stories"
os.makedirs(OUT, exist_ok=True)
SUB = (170, 180, 195)

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im); return im, d

def chip(d, text, y):
    f = xb(30); tw = d.textlength(text, font=f)
    d.rounded_rectangle([M, y, M + tw + 48, y + 62], radius=31, fill=LIME)
    d.text((M + 24, y + 13), text, font=f, fill=BG); return y + 62

def para(d, y, text, font, fill, lead, maxw=W - 2 * M):
    for ln in wrap(d, text, font, maxw):
        d.text((M, y), ln, font=font, fill=fill); y += lead
    return y

def brandbar(d):
    y = BOT - 10
    r = logo_mark(d, M, y, 54)
    d.text((r + 22, y + 4), "Wick Off", font=bd(36), fill=TEXT)
    t = "wickoff.lt"; f = md(32)
    d.text((W - M - d.textlength(t, font=f), y + 10), t, font=f, fill=MUTED)

def pill(d, y, text, fill=LIME, fg=BG, f=None):
    f = f or xb(40)
    d.rounded_rectangle([M, y, W - M, y + 110], radius=55, fill=fill)
    d.text(((W - d.textlength(text, font=f)) / 2, y + 30), text, font=f, fill=fg)

def teaser(s, off=None, measure=False):
    if off is None:
        end = teaser(s, 0, True); off = max(0, (BOT - 260 - end) // 2)
    im, d = base(); chip(d, s["chip"], TOP); y = TOP + 62 + 70 + off
    y = para(d, y, s["big"], xb(92), TEXT, 104) + 30
    if s.get("sub"): y = para(d, y, s["sub"], md(44), SUB, 60) + 40
    for L, t in s.get("opts", []):
        d.rounded_rectangle([M, y, W - M, y + 130], radius=28, fill=PANEL)
        d.rounded_rectangle([M + 30, y + 30, M + 100, y + 100], radius=18, fill=LIME)
        d.text((M + 65 - d.textlength(L, font=xb(40)) / 2, y + 41), L, font=xb(40), fill=BG)
        d.text((M + 130, y + 38), t, font=sb(46), fill=TEXT); y += 152
    if measure: return y
    pill(d, BOT - 210, s["cta"], fill=PANEL, fg=LIME, f=xb(38))
    brandbar(d)
    return im

def dienos(n):
    if n % 10 == 1 and n % 100 != 11: return f"{n} diena"
    if n % 10 == 0 or 11 <= n % 100 <= 19: return f"{n} dienų"
    return f"{n} dienos"

def promo(s):
    im, d = base(); y = chip(d, "METŲ PABAIGOS KAINA", TOP) + 70
    y = para(d, y, s["big"], xb(80), TEXT, 92) + 50
    fw = md(84); was = "39 €"; ww = d.textlength(was, font=fw)
    d.text((M, y + 95), was, font=fw, fill=MUTED)
    d.line([(M - 6, y + 150), (M + ww + 6, y + 150)], fill=MUTED, width=8)
    d.text((M + ww + 50, y - 20), "19 €", font=xb(250), fill=LIME); y += 320
    n = 32 - s["day"]
    d.rounded_rectangle([M, y, W - M, y + 190], radius=32, fill=PANEL)
    d.text((M + 40, y + 30), f"Iki gruodžio 31 d. liko", font=md(40), fill=SUB)
    d.text((M + 40, y + 88), dienos(n), font=xb(70), fill=TEXT); y += 230
    d.text((M, y), "9 PDF moduliai · Excel žurnalas", font=sb(40), fill=TEXT)
    pill(d, BOT - 260, "wickoff.lt/kursas")
    rk = "Prekyba susijusi su rizika. Kursas yra mokomasis ir nėra investicinė rekomendacija."
    para(d, BOT - 128, rk, rg(26), MUTED, 34)
    brandbar(d); return im

def atmintine(s):
    im, d = base(); y = chip(d, "NEMOKAMA ATMINTINĖ", TOP) + 70
    y = para(d, y, s["big"], xb(84), TEXT, 96) + 50
    for i, (k, t) in enumerate([("Kryptis", "D1"), ("Zona", "H4"), ("Įėjimas", "H1"), ("Stop", "pagal struktūrą"), ("Tikslas", "bent 2R")], 1):
        d.rounded_rectangle([M, y, W - M, y + 108], radius=24, fill=PANEL)
        d.text((M + 36, y + 26), str(i), font=xb(48), fill=LIME)
        d.text((M + 100, y + 28), k, font=bd(48), fill=TEXT)
        d.text((W - M - 36 - d.textlength(t, font=md(38)), y + 36), t, font=md(38), fill=SUB); y += 124
    d.text((M, y + 20), s["sub"], font=md(40), fill=SUB)
    pill(d, BOT - 210, "wickoff.lt/atmintine")
    brandbar(d); return im

ANS = "Atsakymas šiandienos įraše"
STORIES = [
 ("12-01", "12", teaser, dict(chip="PRATIMAS", big="Kiek R iki pirmos kliūties?",
   sub="BTC/USD pardavimas: įėjimas 64 411, stopas 66 250.",
   opts=[("A", "~0,7R"), ("B", "~1,3R"), ("C", "~2,0R")], cta=ANS)),
 ("12-01", "20", promo, dict(day=1, big="Visas Wick Off kursas")),
 ("12-02", "12", teaser, dict(chip="KLAIDA → TAISYKLĖ", big="„Nukrito 24 %. Čia jau dugnas.“",
   sub="Dažna mintis po didelio kritimo. Ką sako metodo taisyklė?", cta=ANS)),
 ("12-02", "20", atmintine, dict(big="5 klausimai prieš kiekvieną sandorį", sub="8 puslapių PDF el. paštu.")),
 ("12-03", "12", teaser, dict(chip="USD/JPY", big="Ar 7 savaičių ruožas virs kryptimi?",
   sub="Lapkričio 12 d. kursas užsidarė virš ruožo. Kas toliau?", cta="Atsakymas šiandien 18:00 įraše")),
 ("12-03", "20", promo, dict(day=3, big="Išmok vieną metodą. Bet kuriai rinkai.")),
 ("12-04", "12", teaser, dict(chip="WYCKOFF", big="Ar atpažintum spring?",
   sub="5 Wyckoff fazės ant tikro BTC grafiko, nuo 59 100 iki 79 461.", cta=ANS)),
 ("12-04", "20", promo, dict(day=4, big="Planas prieš kiekvieną sandorį")),
 ("12-05", "12", teaser, dict(chip="1/5 KRYPTIS", big="Šešėlis virš ruožo ar uždarymas?",
   sub="Kuris iš jų patvirtina proveržį?", opts=[("A", "Šešėlis"), ("B", "D1 uždarymas")], cta=ANS)),
 ("12-05", "20", promo, dict(day=5, big="Kalėdų dovana sau")),
 ("12-06", "12", teaser, dict(chip="SAVAITĖS PLANAS", big="20 minučių sekmadienį",
   sub="Kryptis, zonos, pirmoji kliūtis, žurnalas. Po 5 minutes kiekvienam.", cta="Visas planas šiandienos įraše")),
 ("12-06", "20", atmintine, dict(big="Prieš sandorį užduok 5 klausimus", sub="Nemokamas PDF. Pradėkite nuo jo.")),
 ("12-07", "12", teaser, dict(chip="1/5 KRYPTIS", big="Kada geriausia nieko nedaryti?",
   sub="BTC/USD daugiau nei 10 savaičių neturėjo D1 krypties. 4 ženklai, kaip tai atpažinti.", cta=ANS)),
 ("12-07", "20", promo, dict(day=7, big="Mažiau indikatorių. Daugiau struktūros.")),
 ("12-08", "12", teaser, dict(chip="LIKVIDUMAS", big="79 500 ir 79 490",
   sub="Dvi viršūnės su 10 dolerių skirtumu. Ką tai reiškia tavo planui?", cta=ANS)),
 ("12-08", "20", promo, dict(day=8, big="Nuo pirmo grafiko iki plano")),
 ("12-09", "12", teaser, dict(chip="KLAIDA → TAISYKLĖ", big="Praleidai tris judesius",
   sub="Ar verta mažinti tikslą iki 1R?", opts=[("A", "Taip"), ("B", "Ne")], cta=ANS)),
 ("12-09", "20", atmintine, dict(big="Nežinai, nuo ko pradėti?", sub="5 klausimų atmintinė, nemokamai.")),
 ("12-10", "12", teaser, dict(chip="4/5 STOP", big="Kiek pirkti? 30 sekundžių",
   sub="Pozicijos dydis = rizika pinigais / atstumas iki stopo.", cta="Pavyzdys Wick Off įrašuose")),
 ("12-10", "20", promo, dict(day=10, big="169 puslapiai, vienas metodas")),
]

if __name__ == "__main__":
    for day, hh, fn, s in STORIES:
        fn(s).save(f"{OUT}/st-{day}-{hh}.png", optimize=True)
    print(len(STORIES))
