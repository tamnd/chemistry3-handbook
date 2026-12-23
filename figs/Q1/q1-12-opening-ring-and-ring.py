"""Q1, Chapter 12, fig:huc-opening. A ring of six carbon atoms and a ring of four in a frozen gas."""

from _q1_12 import BACK, CARBON, FULL, MARK, corners, lines, math, np, page, ring, sticks, tint

from chb.figlib import figure

CAGE = "#94A3B8"


def molecule(c, n, at, r, start):
    p, out = corners(n, r, at, start), corners(n, r + 0.85, at, start)
    for a, b in zip(p, out, strict=True):
        c.segment(a, b, width=2.2)
    sticks(c, p, ring(n), [b for i, b in enumerate(ring(n)) if i % 2 == 0], width=2.2, gap=0.16)
    for a, b in zip(p, out, strict=True):
        c.circle(a, 0.31, width=0.9, fill=tint(CARBON, 0.35), layer=MARK)
        c.circle(b, 0.2, width=0.9, fill="white", layer=MARK)
    return p + out


@figure("q1-12-opening-ring-and-ring", size=(FULL, 2.65), kind="drawing",
        alt="Left, a ring of six carbon atoms, each with one hydrogen atom, and the words: ring of six, keeps for years in a bottle. Right, a ring of four "
            "carbon atoms, each with one hydrogen atom, in the middle of a block of pale balls, and the words: ring of four, seen only below about 35 K.")
def opening(c):
    page(c, FULL, 2.65)
    molecule(c, 6, (3.4, 3.95), 1.35, -90)
    body = molecule(c, 4, (10.0, 3.95), 0.98, -45)
    r = 0.33
    for j in range(8):
        for i in range(10):
            p = (6.95 + 0.68 * (i + 0.5 * (j % 2)), 1.62 + 0.6 * j)
            if p[0] < 13.2 and p[1] < 6.5 and min(math.dist(p, q) for q in body) > 0.62 and math.dist(p, (10.0, 3.95)) > 1.5:
                c.circle(p, r, color=CAGE, width=0.6, fill=tint(CAGE, 0.8), layer=BACK)
    lines(c, 3.4, 0.95, "ring of six", "keeps for years in a bottle", step=0.5)
    lines(c, 10.0, 0.95, "ring of four", "seen only below about 35 K", step=0.5)
    assert len(np.unique(np.round(np.array(body), 3), axis=0)) == 8
