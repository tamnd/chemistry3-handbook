"""P6, Chapter 11, fig:rdf-chance-ring. Points at random and three rings of one width."""

from _p6_11 import BACK, FACTOR, GREY, MARK, NARROW, dist, page, pi, random, rect, tint, words

from chb.figlib import figure


@figure("p6-11-chance-in-a-ring", size=(NARROW, 2.6), kind="drawing",
        alt="A sheet with 360 points at random places. Three rings of the same width around one centre are shaded. The inner "
            "one holds 17 points, the middle one 55 and the outer one 95, because the outer ones have more room.")
def fig(c):
    page(c, NARROW, 2.6)
    rnd = random.Random(31)
    x0, y0, x, y, w = 0.5, 0.3, 3.45, 3.3, 0.55
    rect(c, x0, y0, x0 + 5.9, y0 + 5.95, color=GREY, width=1.0)
    p = [(rnd.uniform(x0, x0 + 5.9), rnd.uniform(y0, y0 + 5.95)) for _ in range(360)]
    got = []
    for r, name in ((2.15, "outer"), (1.25, "middle"), (0.35, "inner")):
        c.circle((x, y), r + w, color=FACTOR, width=0.9, fill=tint(FACTOR, 0.78), layer=BACK)
        c.circle((x, y), r, color=FACTOR, width=0.9, fill="white", layer=BACK)
        n = sum(r <= dist(q, (x, y)) < r + w for q in p)
        got.append((name, n, pi * ((r + w) ** 2 - r * r)))
    for q in p:
        c.circle(q, 0.045, color=None, fill="ink", layer=MARK)
    print(got)
    words(c, 7.1, 5.3, "points in the ring", pos="right")
    for i, (name, n, a) in enumerate(got[::-1]):
        words(c, 7.1, 4.5 - 0.65 * i, f"{name}: {n}", pos="right", color=FACTOR)
    words(c, 7.1, 1.9, "points for each cm²", pos="right")
    words(c, 7.1, 1.25, ", ".join(f"{n / a:.0f}" for _, n, a in got[::-1]) + ": all near 10", pos="right")
