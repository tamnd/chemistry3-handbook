"""T4, Chapter 9, fig:crk-thin-gas-breaks-better. Twelve molecules of ethane at 850 °C in a small box, in a box four times as large, and
in the large box filled up with steam. The number that has broken is the equilibrium at constant volume, rounded to whole molecules."""

import random

from _t4_09 import FULL, GOOD, GREY, R, constant, figure, math, page, says, small, words

H = 3.0
START, T = 4.4, 850                                                     # bar of ethane in the small box before any of it breaks


def broken(start):
    """The share that breaks at constant volume and temperature: K = x^2 start / (1 - x)."""
    k = constant("ethene", T) / start
    return (-k + math.sqrt(k * k + 4 * k)) / 2


N = [round(12 * broken(p)) for p in (START, START / 4)]
assert N == [7, 10] and R > 8


def spread(n, w, h, seed):
    """n places in a box of w times h, one in each cell of a grid and moved a little."""
    cols = max(1, round(math.sqrt(n * w / h)))
    rows = math.ceil(n / cols)
    cells = [((i + 0.5) * w / cols, (j + 0.5) * h / rows) for j in range(rows) for i in range(cols)]
    order = list(range(len(cells)))
    random.Random(seed).shuffle(order)
    a = 0.07 * min(w / cols, h / rows)
    return [(cells[k][0] + a * math.sin(9.1 * k + seed), cells[k][1] + a * math.cos(5.3 * k + seed)) for k in order[:n]]


@figure("t4-09-thin-gas-breaks-better", size=(FULL, H), kind="drawing",
        alt="Three boxes. In the small box 7 of 12 ethane molecules have become ethene and hydrogen. In a box four times as large 10 of 12 have. In the "
            "same large box with many steam molecules between them it is 10 of 12 again.")
def views(c):
    page(c, FULL, H)
    side = 4.6
    for k, (x, w, n, steam, name) in enumerate(((0.35, side / 2, N[0], 0, ["thick gas"]), (3.3, side, N[1], 0, ["thin gas"]), (8.55, side, N[1], 26, ["thin with steam"]))):
        y = 1.45
        c.rounded_rect(x, y, x + w, y + w, 0.08, color="ink", width=1.1)
        what = ["ethene"] * n + ["ethane"] * (12 - n) + ["hydrogen"] * n + ["steam"] * steam
        for j, (px, py) in enumerate(spread(len(what), w - 0.2, w - 0.2, 5 + k)):
            small(c, x + 0.1 + px, y + 0.1 + py, what[j], r=0.09 if k == 0 else 0.12, turn=(67 * j) % 180)
        words(c, x + w / 2, y + w + 0.35, name)
        words(c, x + w / 2, 1.05, f"{n} of 12 broken", colour=GOOD)
    small(c, 0.65, 6.5, "ethane")
    words(c, 0.95, 6.5, "ethane", pos="right")
    small(c, 0.65, 5.95, "ethene")
    words(c, 0.95, 5.95, "ethene", pos="right")
    small(c, 0.65, 5.4, "hydrogen", 0.15)
    words(c, 0.95, 5.4, "hydrogen", pos="right")
    small(c, 0.65, 4.85, "steam", 0.15)
    words(c, 0.95, 4.85, "steam", pos="right")
    c.segment((0.35, 4.5), (2.65, 4.5), color=GREY, width=0.6)
    says(c, 13.2, 0.35, "computed for 850 °C and rounded")
