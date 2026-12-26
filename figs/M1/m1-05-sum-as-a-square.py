"""M1, Chapter 5, fig:flr-sum-as-a-square. A square with sides 1 + p + p^2 and so on, cut into fields."""

from _m1_05 import page, tint, words

from chb.figlib import FULL, figure

W = FULL * 0.9
INKS = ["series1", "series2", "series3", "series4", "series5"]


@figure("m1-05-sum-as-a-square", size=(W, 3.35), kind="drawing",
        alt="A square whose sides are cut into pieces of the lengths 1, p, p squared, p cubed and so on, each shorter than the one before. The field in the corner has the area 1. Two fields next to it have the area p, three the area p squared and four the area p cubed. The fields with the same area lie on a slanting row and have the same colour. To the right stands the list of the sum.")
def square(c):
    page(c, W, 3.35)
    p, x0, y0, side = 0.7, 1.1, 0.5, 6.7
    cuts = [0.0]
    for k in range(14):
        cuts.append(cuts[-1] + p ** k * (1 - p))
    for i in range(14):
        for j in range(14):
            a, b, u, v = x0 + side * cuts[i], x0 + side * cuts[i + 1], y0 + side * cuts[j], y0 + side * cuts[j + 1]
            n = i + j
            c.polygon([(a, u), (b, u), (b, v), (a, v)], fill=tint(INKS[n], 0.55) if n < 5 else tint("muted", 0.85), color="white", width=0.7)
            if n < 4:
                words(c, (a + b) / 2, (u + v) / 2, ["$1$", "$p$", "$p^2$", "$p^3$"][n])
    c.polygon([(x0, y0), (x0 + side, y0), (x0 + side, y0 + side), (x0, y0 + side)], color="ink", width=1.2)
    for k in range(4):
        m = side * (cuts[k] + cuts[k + 1]) / 2
        words(c, x0 - 0.35, y0 + m, ["$1$", "$p$", "$p^2$", "$p^3$"][k])
        words(c, x0 + m, y0 + side + 0.35, ["$1$", "$p$", "$p^2$", "$p^3$"][k])
    for k, t in enumerate(("one field of $1$", "two fields of $p$", "three fields of $p^2$", "four fields of $p^3$", "and so on")):
        y = 6.2 - 0.75 * k
        c.polygon([(8.2, y - 0.17), (8.54, y - 0.17), (8.54, y + 0.17), (8.2, y + 0.17)], fill=tint(INKS[k], 0.55), color="ink", width=0.6)
        words(c, 8.75, y, t, pos="right")
    words(c, 8.2, 1.9, "side: $S$", pos="right")
    words(c, 8.2, 1.2, "area: $S^2$", pos="right")
