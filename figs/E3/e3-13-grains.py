"""E3, Chapter 13, Section 4 and the first lab: one grain in ten thousand, ten samples, the sheet with 1000 squares."""

from _e3_13 import (
    COLD,
    COMPUTED,
    FULL,
    GREY,
    GUARD,
    HEAT,
    INK,
    ORANGE,
    SMALL,
    dot,
    figure,
    graph,
    lines,
    page,
    tint,
    words,
)

# the rows 1 to 3 of the table of the lab
ROWS = ((448, 855, 227, 314, 456, 774, 828, 180, 354, 741, 93, 517, 977, 293, 819, 655, 107, 677, 398, 884),
        (46, 867, 33, 957, 479, 382, 605, 514, 660, 939, 824, 258, 416, 606, 22, 18, 49, 558, 422, 183),
        (628, 526, 194, 282, 28, 873, 116, 666, 407, 503, 980, 233, 386, 404, 568, 906, 232, 133, 538, 145))
BAD = {214, 376, 432, 626, 632, 683, 898, 902, 966, 984}
assert not BAD & {n for r in ROWS for n in r}


@figure("e3-13-one-bad-grain", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A field of ten thousand small pale points, 80 rows of 125. One of them, right of the middle and a little up, is red. Beside the field "
            "stands: 10 000 grains, one of them holds all of the poison, and a ring with the words a handful of 100.")
def bad(c):
    page(c, FULL, 2.7)
    step = 2 * 2.54 / 72.27                    # a dotted line has one dot for every two points of the printer
    x0, y0, row, place = 0.4, 0.65, 48, 81
    for j in range(80):
        y = y0 + step * j
        for a, b in (((0, place), (place + 1, 125)) if j == row else ((0, 125),)):
            c.segment((x0 + step * a, y), (x0 + step * (b - 0.72), y), color=ORANGE, width=0.75, dash="dotted")
    c.circle((x0 + step * (place + 0.12), y0 + step * row), 0.02, fill=HEAT, color=HEAT, width=0.5)
    c.circle((x0 + 30 * step, y0 + 20 * step), 5.64 * step, fill=None, color=INK, width=1.0)
    lines(c, 11.35, 4.9, ["10 000 grains.", "One of them holds", "all of the poison."])
    lines(c, 11.35, 2.4, ["The ring is a", "sample of 100."], color=GREY)


@figure("e3-13-ten-samples", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Ten samples of 20 grains. Eight of them lie at 0, and the samples 6 and 10 lie at 100 microgram for each kilogram. A dashed line at 20 is the mean "
            "of the sack, and a dotted line at 4 is the limit. No sample lies near the dashed line.")
def ten(c):
    page(c, FULL, 2.9)
    f = graph(c, (0.4, 10.6), (0, 120), (1.4, 1.4, 10.3, 6.4), list(range(1, 11)), [0, 20, 40, 60, 80, 100, 120], "sample", "aflatoxins, µg/kg")
    values = (0, 0, 0, 0, 0, 100, 0, 0, 0, 100)
    assert sum(values) / 10 == 20
    c.segment(f.P((0.4, 20)), f.P((10.6, 20)), color=COMPUTED, width=1.8, dash="dashed")
    c.segment(f.P((0.4, 4)), f.P((10.6, 4)), color=GUARD, width=1.8, dash="dotted")
    for k, v in enumerate(values):
        if v:
            c.segment(f.P((k + 1, 0)), f.P((k + 1, v)), color=tint(HEAT, 0.5), width=1.6)
        dot(c, f.P((k + 1, v)), kind="open", color=HEAT if v else INK, r=0.12)
    words(c, 10.5, f.P((0, 20))[1] + 0.12, "mean of the sack, 20", pos="right", color=COMPUTED, size=SMALL)
    words(c, 10.5, f.P((0, 4))[1], "limit, 4", pos="right", color=GUARD, size=SMALL)
    words(c, 11.8, 0.4, "open rings: invented", color=GREY, size=SMALL)


@figure("e3-13-lab-one-bad-grain", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A sheet of 1000 squares in 20 rows of 50. The 60 grains of the first three samples are marked in three colours and with the numbers of the samples in "
            "the legend. Nearly all squares stay empty. The bad grains are not marked.")
def sheet(c):
    page(c, FULL, 2.9)
    s, x0, y1 = 0.243, 1.0, 6.75
    for n in range(51):
        c.segment((x0 + s * n, y1), (x0 + s * n, y1 - 20 * s), color=tint(GREY, 0.6 if n % 10 else 0.1), width=0.4 if n % 10 else 0.8)
    for n in range(21):
        c.segment((x0, y1 - s * n), (x0 + 50 * s, y1 - s * n), color=tint(GREY, 0.6 if n % 2 else 0.1), width=0.4 if n % 2 else 0.8)
        if n < 20 and n % 2 == 0:
            words(c, x0 - 0.12, y1 - s * (n + 0.5), f"{50 * n:03d}", pos="left", size=SMALL, color=GREY)
    colors = (HEAT, COLD, GUARD)
    for r, color in zip(ROWS, colors, strict=True):
        for n in r:
            u, v = x0 + s * (n % 50), y1 - s * (n // 50)
            c.polygon([(u, v), (u + s, v), (u + s, v - s), (u, v - s)], fill=color, color=color, width=0.3)
    for k, color in enumerate(colors):
        x = 1.1 + 2.9 * k
        c.polygon([(x, 1.05), (x + s, 1.05), (x + s, 1.05 - s), (x, 1.05 - s)], fill=color, color=color, width=0.3)
        words(c, x + 0.4, 0.93, f"sample {k + 1}", pos="right", color=color)
    words(c, 13.15, 0.93, "the bad grains are not shown", pos="left", color=GREY, size=SMALL)
    words(c, 1.0, 0.35, "50 squares in a row. The number at the left is that of the first square.", pos="right", color=GREY, size=SMALL)


