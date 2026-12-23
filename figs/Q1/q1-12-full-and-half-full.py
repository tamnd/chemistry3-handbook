"""Q1, Chapter 12, fig:huc-full-and-half-full. Six electrons in the ring of six, four in the ring of four."""

from _q1_12 import FULL, cloud, corners, levels, lines, num, page, radius, ring, solve, sticks

from chb.figlib import figure


@figure("q1-12-full-and-half-full", size=(FULL, 2.75), kind="energy-profile",
        alt="Left, a hexagon and its levels: two electrons at x is 2 and four electrons in the pair at x is 1, so the pair is full. Right, a square and its levels: "
            "two electrons at x is 2 and one electron each in the two levels at x is 0, so the pair is half full.")
def full(c):
    page(c, FULL, 2.75)
    y0, s = 3.95, 1.25
    for x0, n, words, total in ((0.7, 6, "the pair is full", 8), (7.4, 4, "the pair is half full", 4)):
        assert abs(cloud(n, ring(n), n)[3] - total) < 1e-9
        c.segment((x0 - 0.1, y0), (x0 + 5.3, y0), color="muted", width=0.7, dash="dashed")
        c.label((x0 + 5.3, y0), r"\alpha", pos="right", gap=2)
        sticks(c, corners(n, 0.95 * radius(n), (x0 + 0.95, 5.55), -90 if n == 6 else -45), ring(n), width=1.8)
        levels(c, x0 + 3.2, y0, s, solve(n, ring(n))[0], n, w=0.85, gap=0.2, h=0.56, names=lambda v: num(v))
        lines(c, x0 + 2.75, 0.65, words)
    c.segment((6.75, 0.5), (6.75, 6.7), color="light", width=0.6)
