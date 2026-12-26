"""F6, Chapter 13, fig:nmt-changed. Every piece is changed: the clump must fall apart, and the chain must not."""

from _f6_13 import FULL, GREY, MARK, PIECE, bold, chain, figure, math, page, ring, say

CROWD = [(0.66 * (k % 4) + 0.33 * (k // 4 % 2), 0.6 * (k // 4)) for k in range(12)]
LOOSE = [(1.12 * (k % 4) + 0.4 * (k // 4 % 2), 0.95 * (k // 4) + 0.1 * (-1) ** k) for k in range(12)]
WAVE = [(0.2 * k, 0.55 + 0.45 * math.sin(0.62 * k) + 0.18 * math.sin(0.23 * k)) for k in range(25)]


@figure("f6-13-changed-and-still-long", size=(FULL, 2.55), aspect="auto", kind="story",
        alt="Two rows with an arrow in the middle: change every piece. Above, twelve small brown rings in a crowd with dashed lines between them; after the arrow twelve violet rings that lie far apart. Below, one brown chain with twenty-five beads; "
            "after the arrow the same chain, with violet beads and just as long.")
def changed(c):
    page(c, FULL, 2.55)
    for i, a in enumerate(CROWD):
        for b in CROWD[:i]:
            if math.dist(a, b) < 0.75:
                c.segment((1.9 + a[0], 4.0 + a[1]), (1.9 + b[0], 4.0 + b[1]), color=GREY, width=1.1, dash="dashed")
    for k, a in enumerate(CROWD):
        c.circle((1.9 + a[0], 4.0 + a[1]), 0.24, color=None, fill="white")
        ring(c, 1.9 + a[0], 4.0 + a[1], 0.2, PIECE, 0.8 * k, bead=0.07)
    for k, a in enumerate(LOOSE):
        ring(c, 8.95 + a[0], 3.65 + a[1], 0.2, MARK, 0.8 * k, bead=0.07)
    chain(c, [(1.2 + 0.8 * x, 0.95 + y) for x, y in WAVE], PIECE, bead=0.085)
    chain(c, [(8.4 + x * 0.98, 0.95 + y) for x, y in WAVE], MARK, bead=0.085)
    for y in (4.6, 1.5):
        c.arrow((5.9, y), (7.8, y), color=GREY, width=2.0)
        say(c, 6.85, y + 0.62, ["change", "every piece"], color=GREY, lead=0.38)
    c.segment((0.1, 3.0), (13.36, 3.0), color=GREY, width=0.6, dash="dashed")
    say(c, 0.05, 6.15, bold("clump:") + " without its force the crowd goes apart", pos="right")
    say(c, 0.05, 2.65, bold("chain:") + " the pieces are new, and it is as long as before", pos="right")
    say(c, 13.4, 0.3, "This is what Staudinger and Fritschi saw in 1922.", pos="left", color=GREY)
