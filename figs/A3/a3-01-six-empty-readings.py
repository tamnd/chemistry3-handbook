"""A3, Chapter 1, fig:ins-six-empty. Six instruments without the substance, each as a small sketch of its record."""

import math
import random

from _a3 import ANALYTE, GREY, STRUT, model, page
from _a3_01 import grey
from chb.figlib import FULL, figure

random.seed(5)
CARDS = (("spectrophotometer", "dark, then water: nearly all"), ("flame", "it glows by itself"), ("electrode in pure water", "its voltage wanders"),
         ("mass spectrometer", "ions of the air and of grease"), ("balance", "the bowl, the dust, the wind"), ("phone", "black ink is not zero"))


@figure("a3-01-six-empty-readings", size=(FULL, 2.9), kind="drawing",
        alt="Six small sketches of a record. Spectrophotometer: a low trembling line, then a high one. Flame: a trembling line at half height. Electrode in pure "
            "water: a line that wanders up and down. Mass spectrometer: some sticks at 18, 28 and 32 and small ones above. Balance: a line a little above zero. "
            "Phone: a dark grey square with the value 56.")
def six(c):
    page(c, FULL, 2.9)
    w, h, gap = 4.32, 3.2, 0.15
    for k, (name, words) in enumerate(CARDS):
        a, b = 0.1 + (k % 3) * (w + gap), 4.0 - (k // 3) * (h + 0.3)
        c.path([(a, b), (a + w, b), (a + w, b + h), (a, b + h)], color="light", width=0.6, closed=True, layer=0)
        c.text((a + w / 2, b + h - 0.35), STRUT + name)
        c.text((a + w / 2, b + 0.35), STRUT + words, color="mutedtext")
        x0, x1, y0, y1 = a + 0.35, a + w - 0.35, b + 0.85, b + h - 0.85
        if k != 5:
            c.segment((x0, y0), (x1, y0), color="ink", width=0.6)
            c.text((x0 - 0.05, y0), "0", pos="left", gap=0, color="mutedtext")
        n, pts = 80, []
        if k == 3:
            for m, s in ((18, 1.0), (28, 0.8), (32, 0.25), (41, 0.16), (43, 0.2), (55, 0.13), (57, 0.15)):
                x = x0 + (x1 - x0) * (m - 12) / 50
                c.segment((x, y0), (x, y0 + s * (y1 - y0)), color=ANALYTE, width=1.6)
            continue
        if k == 5:
            c.polygon([(a + 1.2, y0 - 0.05), (a + 2.5, y0 - 0.05), (a + 2.5, y1 + 0.1), (a + 1.2, y1 + 0.1)], fill=grey(56), color=grey(56), width=0.4)
            c.text((a + 2.7, (y0 + y1) / 2), "56", pos="right", gap=0, color=ANALYTE)
            continue
        for i in range(n + 1):
            t = i / n
            if k == 0:
                y = (0.09 if t < 0.45 else 0.93) + random.gauss(0, 0.012)
            elif k == 1:
                y = 0.5 + random.gauss(0, 0.05)
            elif k == 2:
                y = 0.55 + 0.27 * math.sin(5.2 * t + 0.5) + 0.15 * math.sin(13 * t) + random.gauss(0, 0.02)
            else:
                y = 0.12 + 0.05 * math.sin(9 * t) + random.gauss(0, 0.015)
            pts.append((x0 + t * (x1 - x0), y0 + y * (y1 - y0)))
        c.path(pts, color=ANALYTE if k else GREY, width=1.1)
    model(c, 13.3, 0.1)
