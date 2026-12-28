"""M2, Chapter 7, fig:rtb-check-gap. Three chains with one electron from each atom: which one has a gap?"""

from _m2_bands import COPPER, FULL, figure, page, say, tint


@figure("m2-07-check-which-has-a-gap", size=(FULL, 2.3), kind="drawing",
        alt="Three chains of eight atoms. Chain a is straight with equal links. Chain b is straight with thick short links and thin long links in turn. Chain c goes up and down in "
            "a zigzag, and all its links are equal.")
def check(c):
    page(c, FULL, 2.3)
    a = [(2.8 + i * 1.1, 4.9) for i in range(8)]
    b = [(2.8 + i * 1.1 + (0.13 if i % 2 == 0 else -0.13), 3.2) for i in range(8)]
    z = [(3.1 + i * 1.01, 1.0 + 0.44 * (i % 2)) for i in range(8)]
    assert abs((z[1][0] - z[0][0]) ** 2 + 0.44**2 - 1.1**2) < 0.01
    for name, pts, pair in (("a", a, False), ("b", b, True), ("c", z, False)):
        for i in range(7):
            c.segment(pts[i], pts[i + 1], color="ink", width=(3.4 if i % 2 == 0 else 0.9) if pair else 2.0)
        for p in pts:
            c.circle(p, 0.25, color=COPPER, width=0.8, fill=tint(COPPER, 0.55))
        say(c, 1.6, {"a": 4.9, "b": 3.2, "c": 1.2}[name], name)
