"""A2, Chapter 5, fig:ifr-how-light-is-lost. Light of three notes, a layer, and the curve. Invented."""

import math

from _a2_05 import FULL, GREY, INFRARED, WIDTH, Curve, invented, page, shade, text

from chb.figlib import figure

H = 3.5
ROWS = ((3000, 0.34, 1.0), (1715, 0.62, 0.14), (1100, 0.95, 1.0))                 # wavenumber, length of a drawn wave in cm, share that passes


@figure("a2-05-how-light-is-lost", size=(FULL, H), kind="graph",
        alt="Three waves come from the left to a grey layer. The upper and the lower one leave it as they came, the middle one leaves it nearly flat. Below, a curve at 100 per cent with one deep valley at the note of the middle wave.")
def lost(c):
    page(c, FULL, H)
    x0, a, b, x1 = 2.6, 6.4, 7.5, 11.4
    shade(c, a, b, 5.0, 8.7, 0.75)
    text(c, (a + b) / 2, 4.75, "layer", size="small")
    for k, (v, length, left) in enumerate(ROWS):
        y = 8.15 - 1.25 * k
        n = 500
        pts = []
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            s = 1.0 if x < a else left if x > b else 1 + (left - 1) * (x - a) / (b - a)
            pts.append((x, y + 0.3 * math.sqrt(s) * math.sin(2 * math.pi * (x - x0) / length)))
        c.path(pts, color=INFRARED, width=1.3)
        text(c, x0 - 0.25, y, f"{v}", pos="left")
        text(c, x1 + 0.25, y, "all of it" if left == 1 else "a little", pos="right")
    f = Curve(c, (1.5, WIDTH - 0.4, 1.15, 4.2), invented([(1715, 0.86, 120)], 4000, 600), 4000, 600, (4000, 3000, 2000, 1000), "wavenumber in cm$^{-1}$", scale=(0.0, 1.0))
    text(c, 1.4, f.light(1.0), "100 \\%", pos="left")
    text(c, 1.4, f.light(0.0), "0", pos="left")
    for v, _, _ in ROWS:
        c.segment((f.x(v), f.y(0)), f.at(v), color=GREY, width=0.6, dash="dotted")
    text(c, f.x(2750), f.light(0.35), "the light that is missing")
    c.arrow((f.x(2750) + 1.85, f.light(0.35)), (f.x(1715) - 0.15, f.light(0.35)), width=0.7)
