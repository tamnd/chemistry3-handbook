"""P6, Chapter 10, fig:vir-pairs-only. Near atoms in a thin and in a dense gas (simulated)."""

from _p6_10 import FACTOR, FULL, WAY, disc, hypot, page, places, rect, words

from chb.figlib import figure


@figure("p6-10-pairs-only", size=(FULL, 2.9), kind="particles",
        alt="Two square boxes with simulated atoms. In the left one 12 atoms are far apart, and lines join two pairs. In the "
            "right one 110 atoms are close together, and lines join most of them into nets.")
def fig(c):
    page(c, FULL, 2.9)
    r, side, links = 0.15, 4.7, []
    for x, n, seed in ((1.0, 12, 21), (7.7, 110, 9)):
        rect(c, x, 1.2, x + side, 1.2 + side, width=1.2)
        pts = places(seed, n, x + r, 1.2 + r, x + side - r, 1.2 + side - r, 2 * r)
        near = [(i, j) for i in range(n) for j in range(i) if hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]) < 1.7 * 2 * r]
        links.append(near)
        for i, j in near:
            c.segment(pts[i], pts[j], color=FACTOR, width=1.8)
        for p in pts:
            disc(c, *p, r=r, color=WAY, light=True)
        words(c, x + side / 2, 6.3, f"{'thin' if n == 12 else 'dense'} gas, {n} atoms, simulated")
        words(c, x + side / 2, 0.7, f"{len(near)} pairs, no atom in two" if n == 12 else f"{len(near)} pairs, most atoms in several")
    seen = [k for link in links[0] for k in link]
    assert len(seen) == len(set(seen)) == 4
    often = [sum(k in link for link in links[1]) for k in range(110)]
    assert sum(v > 1 for v in often) > 80
