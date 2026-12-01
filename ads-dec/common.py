"""Bendri piešimo įrankiai vizualams ir video."""
import csv, subprocess
from PIL import Image, ImageDraw
from brand import xb, bd, sb, md, rg, BG, PANEL, LIME, TEXT, MUTED, RED, logo_mark

GREEN = (52, 211, 153)
GRIDC = (32, 40, 54)

def load(path):
    rows = []
    with open(path) as fh:
        for r in csv.DictReader(fh):
            rows.append((r["t"], float(r["open"]), float(r["high"]), float(r["low"]), float(r["close"])))
    return rows

class Chart:
    def __init__(self, rows, box, lo=None, hi=None, pad=0.06):
        self.rows, self.box = rows, box
        lo = lo if lo is not None else min(r[3] for r in rows)
        hi = hi if hi is not None else max(r[2] for r in rows)
        span = hi - lo
        self.lo, self.hi = lo - span * pad, hi + span * pad
        x0, y0, x1, y1 = box
        self.step = (x1 - x0) / len(rows)

    def x(self, i):
        return self.box[0] + self.step * (i + 0.5)

    def y(self, p):
        x0, y0, x1, y1 = self.box
        return y1 - (p - self.lo) / (self.hi - self.lo) * (y1 - y0)

    def grid(self, d, n=5):
        x0, y0, x1, y1 = self.box
        for k in range(n + 1):
            yy = y0 + (y1 - y0) * k / n
            d.line([(x0, yy), (x1, yy)], fill=GRIDC, width=2)

    def candles(self, d, upto=None, grow=1.0, dim=False):
        n = len(self.rows) if upto is None else upto
        w = max(4, int(self.step * 0.62))
        for i in range(min(n, len(self.rows))):
            t, o, h, l, c = self.rows[i]
            if i == n - 1 and grow < 1.0:  # paskutinė žvakė „auga“
                c = o + (c - o) * grow
                h = max(o, c) + (h - max(o, self.rows[i][4])) * grow
                l = min(o, c) - (min(o, self.rows[i][4]) - l) * grow
            col = GREEN if c >= o else RED
            if dim:
                col = tuple(int(v * 0.35 + 20) for v in col)
            cx = self.x(i)
            d.line([(cx, self.y(h)), (cx, self.y(l))], fill=col, width=3)
            top, bot = self.y(max(o, c)), self.y(min(o, c))
            if bot - top < 3:
                bot = top + 3
            d.rectangle([cx - w / 2, top, cx + w / 2, bot], fill=col)

def pill(d, xy, text, font, fg, bg, padx=28, pady=14, r=None):
    x, y = xy
    tw = d.textlength(text, font=font)
    bb = font.getbbox("ĄŽ")
    h = bb[3] - bb[1] + pady * 2
    r = r if r is not None else h // 2
    d.rounded_rectangle([x, y, x + tw + padx * 2, y + h], radius=r, fill=bg)
    d.text((x + padx, y + pady - bb[1]), text, font=font, fill=fg)
    return x + tw + padx * 2, y + h

def center_text(d, y, text, font, fill, W):
    d.text(((W - d.textlength(text, font=font)) / 2, y), text, font=font, fill=fill)

def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3

class Video:
    def __init__(self, path, W=1080, H=1920, fps=30):
        self.W, self.H, self.fps = W, H, fps
        self.p = subprocess.Popen(
            ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
             "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
             "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", path],
            stdin=subprocess.PIPE)

    def add(self, im):
        self.p.stdin.write(im.tobytes())

    def close(self):
        self.p.stdin.close(); self.p.wait()

def brand_bar(d, W, y):
    r = logo_mark(d, (W - 200) // 2, y, 40)
    d.text((r + 16, y + 2), "Wick Off", font=bd(30), fill=TEXT)
