"""B1, Chapter 1, fig:cel-cube: the still picture of interactive/inside-in-space. A cube of 30 nm with its 90 proteins as balls, to
scale, seen from far away, so that all balls have one size. Places at random with a fixed seed."""

from _b1 import PROTEIN, page, tint
from _b1_01 import ACROSS, bar, cube_30, turned

from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK, MAIN, MARK

W, H = 0.8 * FULL, 2.85
S, X, Y = 0.142, 5.3, 3.75                            # cm for 1 nm, and where the centre of the cube stands
TURN, TILT = 25, 20


def at(p):
    x, y, z = turned(p, TURN, TILT)
    return (X + S * x, Y + S * y), z


@figure("b1-01-inside-in-space", size=(W, H), kind="particles",
        alt="A cube with thin edges, 30 nm wide, seen a little from above. It holds 90 round proteins of 4.2 nm. The near ones are dark and the far ones pale. Many cover others, and between them you can look through the cube in only a few places.")
def f(c):
    page(c, W, H)
    corners = [(a, b, d) for a in (-15, 15) for b in (-15, 15) for d in (-15, 15)]
    far = min(corners, key=lambda p: at(p)[1])
    for i, p in enumerate(corners):
        for q in corners[i + 1:]:
            if sum(u != v for u, v in zip(p, q)) == 1:
                behind = far in (p, q)
                c.segment(at(p)[0], at(q)[0], color="muted" if behind else "ink", width=0.6 if behind else 0.9, layer=BACK if behind else MARK)
    for place, z in sorted((at(p) for p in cube_30()), key=lambda v: v[1]):
        c.circle(place, ACROSS / 2 * S, n=40, fill=tint(PROTEIN, 0.55 - 0.02 * z), color=PROTEIN, width=0.6, layer=MAIN)
    bar(c, 0.3, 0.4, 10 * S, "10 nm")
