"""M2, Chapter 13: rhenium trioxide, the perovskite in two cells, the two diagonals and the lean. Records 1010031 and 9006864."""

import itertools
import math

from _m2_13 import *  # noqa: F403
from _m2_13 import AMBER, FULL, GREY, LARGE, NIGHT, ONE, PALE, RED, W, WRONG, Solid, big, even, floor, legend, lines, np, octas, oxide, page, panel, panels, shade, small, tint, words
from chb.figlib import figure

EDGES = [p for p in itertools.product((0, 0.5, 1), repeat=3) if sorted(p).count(0.5) == 1]
FACES = [p for p in itertools.product((0, 0.5, 1), repeat=3) if sorted(p).count(0.5) == 2]
CORNERS = list(itertools.product((0, 1), repeat=3))


@figure("m2-13-corners-only", size=(FULL, 2.9), kind="structure",
        alt="Two drawings of rhenium trioxide. Left: eight octahedra at the corners of a cube, each touches its neighbours at corners only. Right: the front four are gone, and one sees an empty room in the middle, marked with a dashed ring, with red oxide ions on its walls.")
def corners(c):
    page(c, FULL, 2.9)
    x = panels(c, even(2), 0.1, 6.6, ("eight octahedra", "a look into the room"))
    for i, m in enumerate(x):
        s = Solid(c, (m, 3.35), 2.35, 20, 16)
        octas(s, (0, 1), (0, 1) if i == 0 else (1,), (0, 1), opacity=0.72 if i == 0 else 0.6)
        if i:
            for p in EDGES:
                oxide(s, p, 0.075, up=0.3)
            s.hole((0.5, 0.5, 0.5), NIGHT, 0.33, up=5)
            s.box(colour=GREY, width=0.5, dash="dotted")
        s.paint()


@figure("m2-13-twelve-around-one", size=(FULL, 2.9), kind="structure",
        alt="Left: a strontium ion in the middle of a cube with twelve oxide ions on the middles of the twelve edges, joined by lines. Four are above, four at the same height and four below. Right: the same twelve as a body with triangles and squares.")
def twelve(c):
    page(c, FULL, 2.9)
    x = panels(c, even(2), 0.65, 6.6, ("twelve ions", "the body that they make"))
    for i, m in enumerate(x):
        s = Solid(c, (m, 3.6), 3.3, 22, 16)
        s.box(colour=GREY, width=0.5, dash="dotted")
        if i:
            s.body(EDGES, AMBER, opacity=0.55)
        for p in EDGES:
            if not i:
                s.line((0.5, 0.5, 0.5), p, AMBER, 1.0)
            oxide(s, p, 0.085, up=0.02)
        big(s, (0.5, 0.5, 0.5), 0.13, "Sr" if not i else "", up=0.0 if not i else -3)
        s.paint()
    words(c, W / 2, 0.28, "from strontium to each of the twelve: 276.1 pm")


def cell_b(s, balls=True):
    """The cell with B at the corners."""
    s.box(width=0.8)
    for p in CORNERS:
        small(s, p, 0.075)
    for p in EDGES:
        oxide(s, p, 0.095)
    big(s, (0.5, 0.5, 0.5), 0.17)


def cell_a(s):
    s.box(width=0.8)
    for p in CORNERS:
        big(s, p, 0.15)
    for p in FACES:
        oxide(s, p, 0.095)
    small(s, (0.5, 0.5, 0.5), 0.075)
    s.octa((0.5, 0.5, 0.5), 0.5, LARGE, opacity=0.22, width=0.5)


@figure("m2-13-two-ways-to-draw-it", size=(FULL, 2.95), kind="crystal",
        alt="Two cubes of one crystal. Left: small B ions at the corners, red X ions in the middle of the edges, the large A ion in the middle of the cube. Right: large A ions at the corners, red X ions in the middle of the faces, and the small B ion in the middle, inside an octahedron.")
def two_ways(c):
    page(c, FULL, 2.95)
    x = panels(c, even(2), 0.75, 6.75, ("B at the corners", "A at the corners"))
    for i, m in enumerate(x):
        s = Solid(c, (m, 3.7), 3.2, 20, 16)
        (cell_a if i else cell_b)(s)
        s.paint()
    legend(c, 0.32, ((AMBER, "A, large"), (PALE, "B, small"), (RED, "X, oxide")), step=3.0)


@figure("m2-13-check-count-the-cell", size=(3.2, 2.7), kind="crystal",
        alt="A cube with three kinds of ions. Place 1: violet balls at the eight corners. Place 2: green balls in the middle of the six faces. Place 3: a small yellow ball in the middle of the cube.")
def count(c):
    page(c, 3.2, 2.7)
    s = Solid(c, (3.0, 3.4), 3.5, 22, 17)
    s.box(width=0.8)
    v, g, y = "#C4B5FD", "#86EFAC", "#FDE68A"
    for p in CORNERS:
        s.disc(p, v, 0.13, "1" if p == (1, 0, 1) else "")
    for p in FACES:
        s.disc(p, g, 0.12, "2" if p in ((0.5, 0.5, 1), (1, 0.5, 0.5)) else "")
    s.disc((0.5, 0.5, 0.5), y, 0.1, "3")
    s.paint()
    for k, (col, t) in enumerate(((v, "place 1"), (g, "place 2"), (y, "place 3"))):
        c.circle((6.3, 4.4 - 0.7 * k), 0.16, fill=col, color=NIGHT, width=0.6)
        words(c, 6.6, 4.4 - 0.7 * k, t, pos="right")


@figure("m2-13-two-diagonals", size=(FULL, 2.95), kind="structure",
        alt="Two square floors of the same size. Left: small B ions at the four corners and red X ions in the middle of the four edges, so that B, X and B touch along an edge of the length a. Right: large A ions at the corners and one X ion in the middle, so that A, X and A touch along the diagonal of the length root 2 times a.")
def diagonals(c):
    page(c, FULL, 2.95)
    x = panels(c, even(2), 0.95, 6.75, ("the floor of B", "the floor of A"))
    a = 3.0
    rx, rb, ra = 140 / 390.5 * a, 60.5 / 390.5 * a, 136 / 390.5 * a
    for i, m in enumerate(x):
        o = np.array([m - a / 2, 4.0 - a / 2])
        c.polygon([o, o + (a, 0), o + (a, a), o + (0, a)], fill="white", color=GREY, width=0.7)
        at = [(0.5, 0), (0.5, 1), (0, 0.5), (1, 0.5)] if i == 0 else [(0.5, 0.5)]
        for p in at:
            c.circle(o + a * np.array(p), rx, fill=tint(RED, 0.45), color=RED, width=0.9)
        for p in ((0, 0), (1, 0), (0, 1), (1, 1)):
            c.circle(o + a * np.array(p), rb if i == 0 else ra, fill=PALE if i == 0 else tint(AMBER, 0.25), color=NIGHT if i == 0 else shade(AMBER, -0.45), width=0.9)
        p, q = (o, o + (a, 0)) if i == 0 else (o, o + (a, a))
        c.segment(p, q, color=NIGHT, width=1.8)
        for t in (p, q):
            c.point(t, color=NIGHT, r=2.4)
        for t, name in (((o, "B" if i == 0 else "A"), (o + (a / 2, 0) if i == 0 else o + (a / 2, a / 2), "X"))[j] for j in (0, 1)):
            words(c, t[0] + (0 if i == 0 else -0.28), t[1] + 0.3, name)
    words(c, x[0], 0.45, r"$a = 2\,(r_{\rm B}+r_{\rm X})$")
    words(c, x[1], 0.45, r"$\sqrt2\,a = 2\,(r_{\rm A}+r_{\rm X})$")


D = 195.5


def lean_for(r):
    """The lean about one axis, in degrees, that brings four oxide ions to the distance r + 140 pm from the big ion."""
    return math.degrees(math.asin(max(0.0, 2 - ((r + 140) / D) ** 2))) / 2


@figure("m2-13-lean-until-it-fits", size=(FULL, 2.8), kind="structure",
        alt="Three floors of nine octahedra from above with four large ions in the holes. Left: a large ion, the squares stand straight. Middle: a smaller ion, each square has turned by 8 degrees, its neighbours the other way. Right: a still smaller ion and a turn of 14 degrees; the holes are narrow in one direction, and the whole floor is smaller.")
def lean(c):
    page(c, FULL, 2.8)
    x = panels(c, even(3), 0.9, 6.35, ("fits", "a little too small", "too small"))
    for m, r in zip(x, (136.5, 116.7, 101.9), strict=True):
        t = lean_for(r)
        floor(c, (m, 3.62), 1.33, t, 3, a_ion=r / (2 * D) * 0.72)
        words(c, m, 0.45, f"radius {r:.0f} pm, lean {t:.0f}°".replace("°", r"$^\circ$"))
    assert [round(lean_for(r)) for r in (136.5, 116.7, 101.9)] == [0, 8, 14]


@figure("m2-13-check-which-leans", size=(FULL, 1.75), kind="drawing",
        alt="A table with three solids. Strontium zirconate: A 144 picometres, B 72. Calcium stannate: A 134, B 69. Barium zirconate: A 161, B 72. The columns for the factor and for the lean are empty.")
def which(c):
    page(c, FULL, 1.75)
    xs = (1.7, 4.7, 7.3, 9.8, 12.0)
    panel(c, 0.1, 0.1, W - 0.1, 4.3, k=0.96)
    for x, t in zip(xs, ("solid", r"$r_{\rm A}$, pm", r"$r_{\rm B}$, pm", "factor", "lean?"), strict=True):
        words(c, x, 3.8, t if t.startswith("$") else r"\textbf{" + t + "}")
    c.segment((0.3, 3.4), (W - 0.3, 3.4), color=GREY, width=0.8)
    for i, (n, a, b) in enumerate((("SrZrO$_3$", 144, 72), ("CaSnO$_3$", 134, 69), ("BaZrO$_3$", 161, 72))):
        y = 2.8 - 1.0 * i
        words(c, xs[0], y, n)
        words(c, xs[1], y, str(a))
        words(c, xs[2], y, str(b))
        for x in xs[3:]:
            c.rounded_rect(x - 0.75, y - 0.3, x + 0.75, y + 0.3, 0.06, color=GREY, width=0.7, fill="white", dash="dashed")


_ = (ONE, WRONG, lines)
