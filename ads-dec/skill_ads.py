"""Wick Off · kryptis „įgūdis šalia darbo“ (3 statiniai 4:5 vizualai)."""
from brand import *
import os
OUT = "/home/claude/ads_skill/out"; os.makedirs(OUT, exist_ok=True)
GRID = (36, 44, 58)

def title(d, y, text, size=76, color=TEXT, lead=None):
    return draw_wrapped(d, (MARGIN, y), text, xb(size), color, W - 2 * MARGIN, lead or int(size * 1.12))

def risk_line(d, y):
    return draw_wrapped(d, (MARGIN, y), "Pajamų negarantuojame. Prekyba susijusi su rizika.", md(26), MUTED, W - 2 * MARGIN, 34)

# ---------- S1e · vakaras šalia darbo ----------
def s1e():
    im, d = canvas()
    y = eyebrow(d, "ŠALIA DARBO") + 44
    y = title(d, y, "Darbas iki 17:00. Grafikas vakare.") + 34
    rows = [
        ("08–17", "Tavo darbas", "Prekyba nereikalauja sėdėti prie ekrano visą dieną.", True),
        ("20:30", "D1 ir H4 grafikas", "Perskaitai kryptį ir pasižymi zonas.", False),
        ("20:40", "5 klausimai", "Kryptis, zona, įėjimas, stopas, tikslas.", False),
        ("20:50", "Sandoris arba ne", "Jei bent vienas atsakymas „nežinau“, šiandien ne.", False),
    ]
    x0, x1 = MARGIN, W - MARGIN
    for t, h, sub, dim in rows:
        top = y
        d.rounded_rectangle([x0, top, x1, top + 150], radius=22, fill=PANEL)
        d.text((x0 + 32, top + 30), t, font=xb(40), fill=(MUTED if dim else LIME))
        tx = x0 + 230
        d.text((tx, top + 28), h, font=bd(36), fill=(MUTED if dim else TEXT))
        draw_wrapped(d, (tx, top + 78), sub, md(26), MUTED, x1 - tx - 30, 34)
        y = top + 150 + 16
    y += 18
    y = draw_wrapped(d, (MARGIN, y), "Įgūdis, kurio mokaisi savo tempu.", bd(34), TEXT, W - 2 * MARGIN, 42) + 6
    risk_line(d, y)
    footer(im, d)
    im.save(f"{OUT}/S1e-po-darbo.png")

# ---------- S1f · ko kursas nežada ----------
def s1f():
    im, d = canvas()
    y = eyebrow(d, "SĄŽININGAI") + 44
    y = title(d, y, "Ko Wick Off kursas nežada") + 36
    def block(y, head, items, good):
        x0, x1 = MARGIN, W - MARGIN
        h = 86 + len(items) * 70
        d.rounded_rectangle([x0, y, x1, y + h], radius=22, fill=PANEL)
        d.text((x0 + 32, y + 26), head, font=bd(32), fill=(LIME if good else RED))
        yy = y + 86
        for it in items:
            cx, cy = x0 + 48, yy + 20
            if good:
                d.line([(cx - 14, cy), (cx - 4, cy + 11), (cx + 15, cy - 12)], fill=LIME, width=6)
            else:
                d.line([(cx - 12, cy - 12), (cx + 12, cy + 12)], fill=RED, width=6)
                d.line([(cx - 12, cy + 12), (cx + 12, cy - 12)], fill=RED, width=6)
            d.text((x0 + 88, yy), it, font=md(32), fill=TEXT)
            yy += 70
        return y + h + 22
    y = block(y, "Nežada", ["Garantuotų pajamų", "Pinigų be darbo ir laiko", "Signalų, kuriuos tik kopijuoji"], False)
    y = block(y, "Moko", ["Perskaityti grafiko kryptį", "Rasti zoną, stopą ir tikslą", "Vesti prekybos žurnalą"], True)
    y += 6
    y = draw_wrapped(d, (MARGIN, y), "Ar tai taps papildomų pajamų šaltiniu, priklauso nuo tavo praktikos.", md(28), MUTED, W - 2 * MARGIN, 38)
    footer(im, d)
    im.save(f"{OUT}/S1f-ko-nezada.png")

# ---------- S1g · pirma įgūdis ----------
def s1g():
    im, d = canvas()
    y = eyebrow(d, "PRIEŠ GALVOJANT APIE PAJAMAS") + 44
    y = title(d, y, "Pirma išmok atsakyti į 5 klausimus", size=72) + 34
    steps = [("Kryptis", "Kylanti, krentanti ar jokios?"), ("Zona", "Kur kaina reagavo anksčiau?"),
             ("Įėjimas", "Koks signalas H1 grafike?"), ("Stopas", "Kur klydau, jei kaina ten nueis?"),
             ("Tikslas", "Ar galimas pelnas didesnis už riziką?")]
    x0, x1 = MARGIN, W - MARGIN
    for i, (h, q) in enumerate(steps, 1):
        top = y
        d.rounded_rectangle([x0, top, x1, top + 104], radius=20, fill=PANEL)
        d.ellipse([x0 + 26, top + 24, x0 + 82, top + 80], fill=LIME)
        n = str(i); d.text((x0 + 54 - d.textlength(n, font=xb(32)) / 2, top + 31), n, font=xb(32), fill=BG)
        d.text((x0 + 110, top + 18), h, font=bd(34), fill=TEXT)
        d.text((x0 + 110, top + 60), q, font=md(26), fill=MUTED)
        y = top + 104 + 14
    y += 18
    y = draw_wrapped(d, (MARGIN, y), "Kursas 19 € vietoj 39 € iki gruodžio 31 d.", bd(32), LIME, W - 2 * MARGIN, 40) + 6
    risk_line(d, y)
    footer(im, d)
    im.save(f"{OUT}/S1g-5-klausimai.png")

s1e(); s1f(); s1g()
print("ok")
