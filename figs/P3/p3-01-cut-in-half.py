"""P3, Chapter 1, fig:zer-cut-in-half. 1 mol of helium in 20 L, and the same gas after a wall is put into the middle."""

import random

from _p3 import GREY, HEAT, STRUT, WORK, page, tint
from _p3_01 import GAS_R, bar

from chb.figlib import FULL, figure

W, H = FULL, 2.45
U = 1.5 * GAS_R * 300 / 1000
assert round(U, 2) == 3.74 and round(U / 2, 2) == 1.87 and round(bar(10, 150), 2) == round(bar(20, 300), 2) == 1.25


def atoms(c, x, y, w, h, n, seed):
    rng, done, apart = random.Random(seed), [], 0.2
    while len(done) < n:
        apart *= 0.999
        p = (x + rng.uniform(0.2, w - 0.2), y + rng.uniform(0.2, h - 0.2))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > apart for q in done):
            done.append(p)
            c.circle(p, 0.1, fill=tint(GREY, 0.3), color=GREY, width=0.6, n=18)


@figure("p3-01-cut-in-half", size=(W, H), kind="drawing",
        alt="Left: one vessel with 1 mole of helium, 20 litres and 3.74 kilojoules, at 300 kelvin and 1.25 bar. An arrow leads to two vessels of half the width. Each has 0.5 mole, 10 litres and "
            "1.87 kilojoules, and still 300 kelvin and 1.25 bar.")
def cut(c):
    page(c, W, H)
    y, h = 3.9, 1.9
    c.rounded_rect(0.2, y, 4.8, y + h, 0.08, color="ink", width=1.3, fill="white")
    atoms(c, 0.2, y, 2.3, h, 9, 3)
    atoms(c, 2.5, y, 2.3, h, 9, 5)
    c.arrow((5.4, y + h / 2), (7.4, y + h / 2), color="ink", width=1.4)
    c.text((6.4, y + h / 2 + 0.12), STRUT + "a wall", pos="above", gap=0)
    for x, seed in ((8.0, 3), (10.9, 5)):
        c.rounded_rect(x, y, x + 2.3, y + h, 0.08, color="ink", width=1.3, fill="white")
        atoms(c, x, y, 2.3, h, 9, seed)
    left, right = ("1 mol", "20 L", "3.74 kJ"), ("0.5 mol", "10 L", "1.87 kJ")
    for (a, b), top, colour, words, n in ((("", ""), 3.35, WORK, ("halved",), 3), (("300 K", "1.25 bar"), 1.25, HEAT, ("the same",), 2)):
        rows = list(zip(left, right, strict=True)) if n == 3 else [(a, a), (b, b)]
        c.rounded_rect(0.2, top - 0.6 * n + 0.18, 13.2, top + 0.24, 0.08, color=None, fill=tint(colour, 0.9))
        for k, (p, q) in enumerate(rows):
            z = top - 0.12 - 0.58 * k
            c.text((2.5, z), STRUT + p, color=colour)
            c.text((9.15, z), STRUT + q, color=colour)
            c.text((12.05, z), STRUT + q, color=colour)
        c.text((6.4, top - 0.12 - 0.29 * (n - 1)), STRUT + words[0], color=colour)
