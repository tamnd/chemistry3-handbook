"""F3, Chapter 8, fig:two-free-distances. Two groups of five results, their distances from the mean, and which are free."""

from _f3_08 import AIR, MADE, _rod, tint

from chb.figlib import WIDE, figure

# data/F3/youden-sp672, Table 6: bar 3, first round, spots 1 to 5 and 6 to 10, in units of 0.001 percent.
V = [round(1000 * float(x["first_percent"])) for x in _rod[20:30]]
ONE, TWO = V[:5], V[5:]
assert ONE == [73, 69, 68, 69, 70] and TWO == [70, 65, 67, 67, 64]
D1, D2 = ([x - sum(g) / 5 for x in g] for g in (ONE, TWO))
assert abs(sum(D1)) < 1e-9 and abs(sum(D2)) < 1e-9


@figure("f3-08-free-distances", size=(WIDE, 1.75), kind="drawing",
        alt="Two rows of five results with their distances from the mean below. In each row four boxes are filled and the fifth is "
            "open. At the right end stands four free, and four free, and below them eight together.")
def free_distances(c):
    w, h = 1.25, 0.8
    for y0, g, d, colour in ((3.0, ONE, D1, AIR), (0.0, TWO, D2, MADE)):
        c.text((-0.2, y0 + 1.45), "result", pos="left", size="footnotesize")
        c.text((-0.2, y0 + 0.4), "distance", pos="left", size="footnotesize")
        for k in range(5):
            x = k * w
            c.text((x + 0.5, y0 + 1.45), f"{g[k]}", pos="center", color=colour)
            free = k < 4
            c.path([(x, y0), (x + 1.05, y0), (x + 1.05, y0 + h), (x, y0 + h)], closed=True, fill=tint(colour, 0.75) if free else "white",
                   color=colour, width=0.6 if free else 1.3, dash="solid" if free else "dashed")
            c.text((x + 0.525, y0 + h / 2), f"{d[k]:+.1f}".replace("-", "\u2212").replace("+0.0", "0.0"), pos="center", size="footnotesize")
        c.text((5 * w + 0.15, y0 + 0.4), "4 free", pos="right", color=colour)
    c.text((5 * w + 2.0, 1.95), "8 free", pos="right")
