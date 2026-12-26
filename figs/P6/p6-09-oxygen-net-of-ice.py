"""P6, Chapter 9, fig:lef-net. The still picture of the moving figure: the oxygen atoms of a piece of ice, from two sides."""

from _p6_09 import (
    FULL,
    GREY,
    MANY,
    MARK,
    NET,
    SMALL,
    STORE,
    WAY,
    around,
    elements,
    page,
    seen,
    words,
)
from chb.figlib import figure

RING = (0, 1, 11, 18, 13, 2)


@figure("p6-09-oxygen-net-of-ice", size=(FULL, 2.9), kind="crystal",
        alt="A piece of ice with 27 oxygen atoms and grey lines between neighbours. Left from the side: a blue atom in the middle has four "
            "brown lines to its four neighbours, one straight up and three down and outward. Right from above: the atoms make a net of "
            "hexagons, and one ring of six is brown.")
def f(c):
    page(c, FULL, 2.9)
    lines, near = around()
    assert len(near[0]) == 4 and all(b in near[a] for a, b in zip(RING, RING[1:] + RING[:1]))
    circle = {frozenset(p) for p in zip(RING, RING[1:] + RING[:1])}
    for cx, turn, tilt, s, hot in ((3.3, -6, 12, "from the side", {frozenset((0, k)) for k in near[0]}), (10.1, 0, 90, "from above", circle)):
        at = [seen(p, turn, tilt, (cx, 3.95), 0.52) for p in NET]
        pieces = []
        for i, j in lines:
            p, q = at[i], at[j]
            on = frozenset((i, j)) in hot
            pieces.append(((p[2] + q[2]) / 2 - 0.4, "line", p, q, on))
        for i, p in enumerate(at):
            pieces.append((p[2], "atom", p, i, False))
        for _, kind, p, q, on in sorted(pieces, key=lambda v: v[0]):
            if kind == "line":
                c.segment(p[:2], q[:2], color=MANY if on else GREY, width=2.4 if on else 0.8, layer=MARK)
            elif q == 0:
                c.circle(p[:2], 0.24, color="ink", fill=WAY, width=0.9, layer=MARK)
            else:
                elements.atom(c, p[:2], "O", r=0.17, show="none", width=0.7, layer=MARK)
        words(c, cx, 0.35, s, color=STORE)
    words(c, 6.73, 6.95, "blue: one oxygen atom that has all its four neighbours", size=SMALL, color=WAY)
