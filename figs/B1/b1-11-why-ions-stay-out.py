"""B1, Chapter 11, fig:lip-ion-out. An ion at the edge of the sheet, and an ion in the middle with heads and water that came with it."""

import math

import numpy as np
from _b1 import page
from _b1_11 import GREY, ION, SEA, TAIL, WATER, arrow, lipid, polar, say, tint, wave
from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 3.0
Y, HALF = 3.6, 1.4


def drop(c, p, r=0.13):
    c.circle(p, r, color="#2F6FA8", width=0.8, fill=tint(WATER, 0.25))


def ion(c, p):
    c.circle(p, 0.24, color=ION, width=1.2, fill=tint(ION, 0.7))
    c.segment((p[0] - 0.12, p[1]), (p[0] + 0.12, p[1]), color=ION, width=1.5)
    c.segment((p[0], p[1] - 0.12), (p[0], p[1] + 0.12), color=ION, width=1.5)


@figure("b1-11-why-ions-stay-out", size=(FULL, H), kind="drawing",
        alt="Two pieces of a sheet. Left: an ion with a plus stands in the water above the heads with six water molecules around it, and beside it an ochre molecule without water slips between the tails. Right: an ion in the middle of the sheet. Four heads of the upper layer have moved down to it, a funnel of water reaches it, and the sheet has a dent.")
def f(c):
    page(c, FULL, H)
    for x0, name in ((0.1, "at the edge"), (6.85, "in the middle, with company")):
        mid = x0 + 3.25
        dent = (lambda x, m=mid: 1.18 * math.exp(-((x - m) / 0.62) ** 2)) if x0 > 1 else (lambda x: 0.0)
        c.polygon([(x0, 0.95), (x0 + 6.5, 0.95), (x0 + 6.5, 6.6), (x0, 6.6)], color=None, fill=SEA, layer=FILL)
        xs = np.linspace(x0, x0 + 6.5, 80)
        top = [(x, Y + HALF - dent(x)) for x in xs]
        c.polygon([*top, (x0 + 6.5, Y - HALF), (x0, Y - HALF)], color=None, fill=tint(TAIL, 0.86))
        for k in range(14):
            x = x0 + 0.33 + 5.84 * k / 13
            if x0 > 1:
                x += 0.12 * math.copysign(1, mid - x) * math.exp(-((x - mid) / 0.8) ** 2)
            d = dent(x)
            if x0 < 1 and k in (9,):
                continue
            tilt = 26 * (x - mid) / 0.6 * math.exp(-((x - mid) / 0.7) ** 2) if d > 0.05 else 0
            lipid(c, (x, Y + HALF - d), -90 + tilt, length=HALF - 0.08 - 0.72 * d, r=0.17, seed=k + 2, soft=0.05)
            lipid(c, (x0 + 0.33 + 5.84 * k / 13, Y - HALF), 90, length=HALF - 0.08 - 0.22 * d, r=0.17, seed=k + 30, soft=0.05)
        say(c, mid, 7.1, name)
        say(c, x0 + 0.9, 6.25, "water", GREY)
        say(c, x0 + 0.9, 1.3, "water", GREY)
    p = np.array((2.35, 5.95))
    ion(c, p)
    for k in range(6):
        drop(c, p + polar(60 * k + 10, 0.42))
    x = 0.1 + 0.33 + 5.84 * 9 / 13
    c.path(wave((x, 5.55), -90, 1.45, 0, 4, 0.05), color="#7C4A03", width=4)
    arrow(c, (x + 0.45, 6.15), (x + 0.45, 5.4), GREY)
    say(c, x + 0.6, 6.2, "oily", "#7C4A03", "right")
    m = 6.85 + 3.25
    ion(c, (m, 3.72))
    for q in ((m - 0.3, 4.12), (m + 0.28, 4.15), (m, 4.32), (m - 0.4, 3.62), (m + 0.4, 3.62), (m + 0.12, 3.3), (m - 0.18, 4.72), (m + 0.22, 4.78), (m - 0.02, 5.1)):
        drop(c, q)
    say(c, 0.1 + 3.25, 0.5, "the water would have to stay behind", GREY)
    say(c, m, 0.5, "a dent, with heads and water", GREY)
