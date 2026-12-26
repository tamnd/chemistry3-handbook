"""P6, Chapter 10, fig:vir-throw. Discs at random places, a few and many (simulated)."""

from _p6_10 import ENERGY, FULL, MARK, WAY, hypot, page, random, rect, tint, words

from chb.figlib import figure


@figure("p6-10-throw-balls-into-a-box", size=(FULL, 2.9), kind="drawing",
        alt="Two square boxes with discs at random places. The left box has 8 discs and no overlap, so the throw counts. The "
            "right box has 30 discs. The fifteen that overlap another one are red and crossed, and this throw does not count.")
def fig(c):
    page(c, FULL, 2.9)
    r, side = 0.26, 4.6
    for x, n, seed in ((1.0, 8, 14), (7.8, 30, 11)):
        rect(c, x, 1.3, x + side, 1.3 + side, width=1.2)
        rnd = random.Random(seed)
        pts = [(rnd.uniform(x + r, x + side - r), rnd.uniform(1.3 + r, 1.3 + side - r)) for _ in range(n)]
        bad = [any(q != p and hypot(p[0] - q[0], p[1] - q[1]) < 2 * r for q in pts) for p in pts]
        assert sum(bad) == (0 if n == 8 else 15)
        for p, b in zip(pts, bad):
            c.circle(p, r, color=ENERGY if b else WAY, width=1.0, fill=tint(ENERGY if b else WAY, 0.75), layer=MARK, opacity=0.8)
            if b:
                for s in (-1, 1):
                    c.segment((p[0] - 0.1, p[1] - 0.1 * s), (p[0] + 0.1, p[1] + 0.1 * s), color=ENERGY, width=1.0, layer=MARK)
        words(c, x + side / 2, 6.3, f"{n} balls, simulated")
        words(c, x + side / 2, 0.75, "no overlap: this throw counts" if n == 8 else f"{sum(bad)} overlap: this throw does not count", color=WAY if n == 8 else ENERGY)
