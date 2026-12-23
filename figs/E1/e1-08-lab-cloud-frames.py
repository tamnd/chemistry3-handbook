"""E1, Chapter 8, fig:lau-lab-frames. The home lab in four pictures: share the hard water, dose, wait, test."""

import random

from _e1 import page
from _e1_08 import STRUT, cup, frame

from chb.figlib import FULL, figure

CUPS = ((5, 15), (10, 10), (15, 5), (20, 0))               # mL of soda solution and of plain water, with 25 mL of hard water
assert len({25 + a + b for a, b in CUPS}) == 1
LEFT = [max(0.0, 1 - a / 10.7) for a, _ in CUPS]


def syringe(c, x, y):
    c.path([(x - 0.13, y + 0.25), (x + 0.13, y + 0.25), (x + 0.13, y + 1.05), (x - 0.13, y + 1.05)], closed=True, width=0.9, fill="white")
    c.segment((x, y + 0.25), (x, y), width=1.4)
    c.segment((x, y + 0.8), (x, y + 1.35), width=1.1)
    c.segment((x - 0.15, y + 1.35), (x + 0.15, y + 1.35), width=1.1)


def grains(c, x, y, w, h, n, seed):
    dice = random.Random(seed)
    for _ in range(n):
        c.circle((dice.uniform(x + 0.07, x + w - 0.07), dice.uniform(y + 0.06, y + h - 0.06)), 0.032, color="#64748B", fill="white", width=0.45)


@figure("e1-08-lab-cloud-frames", size=(FULL, 2.85), kind="drawing",
        alt="Four pictures. One: hard water from one cup is shared to four cups, 25 mL each, and filled up with plain water. Two: the cups get 5, 10, 15 and 20 mL of soda "
            "solution, and white clouds form. Three: after one hour a white layer lies at the bottom of each. Four: five more drops make a new cloud in cup 5 and a "
            "faint one in cup 10.")
def frames(c):
    page(c, FULL, 2.85)
    w, h, low = 0.95, 1.3, 0.55
    for k, t in enumerate(("share the hard water", "add the soda solution and stir", "wait one hour", "test the clear water, five drops")):
        x0, y0 = 0.05 + 6.75 * (k % 2), 3.75 - 3.7 * (k // 2)
        frame(c, x0, y0, x0 + 6.6, y0 + 2.95, t, k + 1)
        for i, (soda, _) in enumerate(CUPS):
            x = x0 + 0.45 + 1.55 * i
            y = y0 + low
            full = 0.45 if k == 0 else 0.62
            cup(c, x, y, w, h, full, lean=0.08)
            c.text((x + w / 2, y0 + 0.27), STRUT + str(soda))
            if k == 1:
                grains(c, x, y, w, h * full, 26 + 9 * min(i, 2), 3 + i)
                c.arrow((x + w / 2, y + 2.1), (x + w / 2, y + 1.45), color="#1D4ED8", width=1.0)
            if k >= 2:
                part = 0.09 + 0.06 * min(i, 2)
                grains(c, x, y, w, part + 0.09, 24 + 16 * min(i, 2), 30 + i)
            if k == 3:
                n = round(40 * LEFT[i])
                grains(c, x, y + 0.4, w, h * full - 0.38, n, 50 + i)
        if k == 0:
            for i in range(4):
                c.text((x0 + 0.45 + 1.55 * i + w / 2, y0 + 1.4), STRUT + "25 mL", size="footnotesize", halo=True)
            syringe(c, x0 + 0.45 + 1.55 + w / 2 + 0.78, y0 + 1.55)
        if k == 3:
            syringe(c, x0 + 0.45 + w / 2, y0 + 1.6)
            for i, t2 in enumerate(("cloud", "faint", "no", "no")):
                c.text((x0 + 0.45 + 1.55 * i + w / 2 + (0.65 if i == 0 else 0), y0 + 2.2), STRUT + t2, pos="center", color="mutedtext")
