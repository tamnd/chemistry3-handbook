"""P4, Chapter 2, fig:fad-full-surface. A surface with eight places under a thin, a dense and a very dense gas."""

import random

from _p4_02 import FULL, GREY, USED, page, tint

from chb.figlib import figure

R = 0.17


def panel(c, x, taken, gas, seed):
    w, y = 3.7, 1.35
    c.rounded_rect(x, y - 0.45, x + w, 5.0, 0.1, color="muted", width=0.6)
    c.path([(x + 0.05, y - 0.4), (x + w - 0.05, y - 0.4), (x + w - 0.05, y), (x + 0.05, y)], closed=True, color=None, fill=tint(GREY, 0.55))
    step = w / 8
    for i in range(8):
        m = (x + step * (i + 0.5), y + 0.19)
        if i in taken:
            c.circle(m, R, n=32, color=USED, width=0.9, fill=USED)
        else:
            c.circle(m, R, n=32, color=GREY, width=0.7, dash="dashed")
    rnd, cells = random.Random(seed), [(i, j) for i in range(7) for j in range(5)]
    rnd.shuffle(cells)
    for i, j in cells[:gas]:
        c.circle((x + 0.42 + 0.48 * i + rnd.uniform(-0.05, 0.05), y + 0.95 + 0.6 * j + rnd.uniform(-0.09, 0.09)), R, n=32, color=USED, width=0.9,
                 fill=tint(USED, 0.55))


@figure("p4-02-full-surface", size=(FULL, 2.05), kind="particles",
        alt="Three boxes with a metal surface at the foot and eight places on it. In the first box three molecules are in the gas and two "
            "places are taken. In the second box twelve molecules are in the gas and all eight places are taken. In the third box "
            "twenty-four molecules are in the gas, and still eight places are taken.")
def surface(c):
    page(c, FULL, 2.05)
    for x, taken, gas, seed, words in ((0.15, (2, 5), 3, 4, "2 of 8 are busy"), (4.88, range(8), 12, 7, "8 of 8 are busy"),
                                       (9.6, range(8), 24, 9, "8 of 8 are busy")):
        panel(c, x, taken, gas, seed)
        c.text((x + 1.85, 0.42), words, pos="center")
