"""P2, Chapter 8, fig:pro-lab-hue. The hue as an angle, and the simulated calibration of the twelve cups."""

import math

from _p2_08_lab import CUPS, HUE_X, HUES, PAPER, shade

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as pl

COLOURS = "real"   # dark mode of the site keeps them

O, RI, RO = (0.0, 0.0), 1.05, 1.45                     # the wheel
WHEEL = ("#D7332E", "#D9BF3C", "#4F9560", "#3FA3A3", "#3C62A8", "#B0508F")           # 0, 60, 120, 180, 240, 300


def on(angle, r):
    a = math.radians(90 - angle)                       # 0 is at the top, and the hue grows clockwise
    return r * math.cos(a), r * math.sin(a)


def mix(p, q, t):
    a, b = ([int(s[i:i + 2], 16) for i in (1, 3, 5)] for s in (p, q))
    return "#" + "".join(f"{round(x + t * (y - x)):02X}" for x, y in zip(a, b, strict=True))


k = max(i for i in range(12) if HUES[i] >= HUE_X)      # the neighbours of the unknown cup in the row of the hues
READ = PAPER[k] + (PAPER[k + 1] - PAPER[k]) * (HUES[k] - HUE_X) / (HUES[k] - HUES[k + 1])
assert (HUE_X, k, HUES[k], HUES[k + 1], PAPER[k], PAPER[k + 1]) == (161, 8, 196, 126, 8.5, 9.5) and READ == 9.0


@figure("p2-08-lab-hue", size=(FULL, 3.1), kind="graph",
        alt="Left: a ring of colours with the hue in degrees, red at 0, yellow at 60, green at 120, blue at 240, and an arrow "
            "from red at 350 back over purple and blue to yellow at 50, the way of the juice from acid to base. Right: a "
            "graph with twelve simulated cups. The hue stays near 355 up to pH 3 and then falls to 51 at pH 12.5. An "
            "unknown cup with the hue 161 is read at pH 9.0.")
def lab_hue(c):
    n = 72
    for i in range(n):
        a, b = 360 * i / n, 360 * (i + 1.15) / n
        s = (a + 2.5) / 60
        fill = mix(WHEEL[int(s) % 6], WHEEL[(int(s) + 1) % 6], s % 1)
        c.path([on(a, RI), on(b, RI), on(b, RO), on(a, RO)], closed=True, color=None, fill=fill)
    for a in range(0, 360, 60):
        c.segment(on(a, RO), on(a, RO + 0.08), width=0.7)
        c.label(on(a, RO + 0.26), str(a), pos="center", size="footnotesize")
    c.path([on(350 - 5 * i, 0.86) for i in range(61)], color="ink", width=1.1, arrow="->")
    c.text((0, 0.12), "acid to", pos="center")
    c.text((0, -0.12), "base", pos="center")
    f = pl.Frame(c, (1.5, 13), (0, 400), box=(2.75, -1.6, 7.6, 1.55))
    f.axes("\\mathrm{pH\\ from\\ paper}", "\\mathrm{hue\\ in\\ degrees}", xticks=range(2, 14, 2), yticks=range(0, 401, 100), over=0.12)
    c.path(f.pts(PAPER, HUES), color="muted", width=0.8)
    pl.errorbars(c, *f.pts(PAPER, HUES).T, yerr=0.0, xerr=0.25 * f.kx, r=0.1)
    for p, h, (_, q) in zip(PAPER, HUES, CUPS, strict=True):
        c.point(f(p, h), color=shade(q), r=2.9)
    x, y = f(READ, HUE_X)
    c.path([f(1.5, HUE_X), (x, y), f(READ, 0)], color="accent", width=1.0, dash="dashed", layer=BACK)
    c.text(f(1.7, HUE_X), "unknown cup", pos="above right", color="accent", gap=2, tick=True)
    c.text(f(READ, 28), "9.0", pos="right", color="accent", gap=3, tick=True)
