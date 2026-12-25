"""T2, Chapter 1, fig:stw-free-path-in-gas-and-liquid. The way of one molecule in a gas and in a liquid, each with its own bar of length."""

from _t2 import GREY, MOLECULES, WATER, tint, words
from _t2_01 import BACK, FILL, MARK, page, random, rect

from chb.figlib import FULL, figure


@figure("t2-01-free-path-in-gas-and-liquid", size=(FULL, 2.9), kind="particles",
        alt="On the left a long crooked line of straight flights in empty space, with a bar of 0.1 micrometres. On the right a "
            "molecule in a dense crowd that touches its neighbours, with a bar of 0.3 nanometres.")
def views(c):
    page(c, FULL, 2.9)
    rect(c, 0.7, 1.7, 6.2, 6.4, colour=GREY, fill=WATER, k=0.97, width=0.9, layer=BACK)
    rect(c, 7.3, 1.7, 12.8, 6.4, colour=GREY, fill=WATER, k=0.9, width=0.9, layer=BACK)
    words(c, 3.45, 6.85, "in a gas: long flights")
    words(c, 10.05, 6.85, "in a liquid: a cage")
    way = [(1.2, 5.5), (3.4, 5.9), (3.9, 4.3), (1.9, 3.5), (2.6, 2.3), (5.5, 2.9), (4.9, 5.0), (5.75, 5.75)]
    c.path(way, color=MOLECULES, width=1.5)
    for p in way[1:-1]:
        c.circle(p, 0.05, fill=GREY, color=GREY, width=0.4, layer=MARK)
    c.circle(way[-1], 0.07, fill=MOLECULES, color=MOLECULES, width=0.5, layer=MARK)
    c.segment((2.6, 1.15), (4.3, 1.15), color="ink", width=2.0)
    words(c, 3.45, 0.7, "0.1 µm")
    rng = random.Random(3)
    r = 0.44
    for j in range(6):
        for i in range(6):
            x, y = 7.85 + 0.9 * i + (0.42 if j % 2 else 0), 2.2 + 0.78 * j
            x, y = x + rng.uniform(-0.05, 0.05), y + rng.uniform(-0.04, 0.04)
            if x > 12.75 - r + 0.1:
                continue
            me = i == 2 and j == 3
            c.circle((x, y), r * 0.86, fill=tint(MOLECULES if me else WATER, 0.0 if me else 0.62), color=MOLECULES if me else WATER, width=0.8, layer=FILL)
            if me:
                seat = (x, y)
    jig = [(0, 0), (0.17, 0.1), (-0.12, 0.16), (0.06, -0.17), (0.2, -0.05), (-0.18, -0.08), (0.02, 0.12)]
    c.path([(seat[0] + a, seat[1] + b) for a, b in jig], color="#FFFFFF", width=1.1, layer=MARK)
    c.segment((9.6, 1.15), (10.5, 1.15), color="ink", width=2.0)
    words(c, 10.05, 0.7, "0.3 nm")
