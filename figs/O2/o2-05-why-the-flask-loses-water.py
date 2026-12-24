"""O2, Chapter 5, fig:acy-water-leaves. Two mixtures from the same start, with K = 4: all stays together, or the water goes out."""

import math

from _o2_05 import page, panel, words

from chb.figlib import FULL, figure

H = 2.9
INK = {"acid": "#1D4ED8", "alcohol": "#6B7280", "ester": "#0F6868", "water": "#B45309"}


def rest(water, k=4.0):
    """The share of ester from one part of acid and one of alcohol, when only the part `water` of the water that forms stays."""
    # x * water * x = k * (1 - x) ** 2
    r = math.sqrt(k / water)
    return r / (1 + r)


def blocks(c, x, y, share, water, high=2.6):
    for j, (name, v) in enumerate((("acid", 1 - share), ("alcohol", 1 - share), ("ester", share), ("water", water))):
        u = x + 0.98 * j
        c.segment((u - 0.4, y), (u + 0.4, y), color="ink", width=0.6)
        c.polygon([(u - 0.29, y), (u + 0.29, y), (u + 0.29, y + max(v, 0.012) * high), (u - 0.29, y + max(v, 0.012) * high)], fill=INK[name], color=INK[name], width=0.4)
        words(c, u, y - 0.32, name, INK[name])
        words(c, u, y + max(v, 0.012) * high + 0.26, f"{v:.2f}")


@figure("o2-05-why-the-flask-loses-water", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three groups of blocks for acid, alcohol, ester and water. In the middle the start: one part of acid and one part of alcohol. Left, all stays together: 0.33, 0.33, "
            "0.67 and 0.67. Right, the water goes out: 0.05 of acid, 0.05 of alcohol, 0.95 of ester and 0.01 of water in the mixture.")
def two_ways(c):
    page(c, FULL, H)
    left = rest(1.0)
    stay = 0.01 / rest(0.0111)
    right = rest(stay)
    assert abs(left - 2 / 3) < 1e-9 and round(right, 2) == 0.95
    for x0, x1, t in ((0.1, 4.35, "all stays together"), (9.1, 13.36, "the water goes out")):
        panel(c, x0, 0.75, x1, 6.7, "muted", 0.95)
        words(c, (x0 + x1) / 2, 6.25, t, "accent")
    blocks(c, 0.76, 1.6, left, left)
    blocks(c, 9.76, 1.6, right, stay * right)
    words(c, 6.72, 6.25, "the start")
    blocks(c, 5.25, 1.6, 0.0, 0.0)
    c.path([(5.6, 5.55), (4.55, 5.55)], width=0.9, arrow="->")
    c.path([(7.85, 5.55), (8.9, 5.55)], width=0.9, arrow="->")
    words(c, 2.2, 5.35, "rest at two thirds")
    words(c, 11.2, 5.35, "nearly all is ester")
    c.path([(12.7, 2.2), (12.7, 3.6)], color=INK["water"], width=1.4, arrow="->")
    words(c, 12.7, 3.9, "water", INK["water"])
    words(c, 6.72, 0.3, "parts of each, computed with the constant 4", "muted")
