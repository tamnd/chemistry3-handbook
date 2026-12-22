"""P1, Chapter 1, fig:ato-room-of-an-atom. A cubic centimetre of copper, cut into cubes until each has one atom."""

from _p1_01 import COPPER, MARK, edge

from chb.figlib import FULL, figure, tint

assert round(1e10 / edge("Cu") / 1e6) == 44 and round(edge("Cu")) == 228
DX, DY = 0.42, 0.26                                        # how far one unit of depth goes to the right and up


def cube(c, x, y, a, parts=1, fill=(0.55, 0.7, 0.4), front=True):
    """A cube with the edge a, its lower front corner at (x, y), seen a little from above and from the right."""
    def P(u, v, w):
        return (x + a * (u + DX * w), y + a * (v + DY * w))

    if fill:
        for q, t in ((((0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)), fill[0]),
                     (((0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)), fill[1]),
                     (((1, 0, 0), (1, 0, 1), (1, 1, 1), (1, 1, 0)), fill[2])):
            c.path([P(*p) for p in q], closed=True, fill=tint(COPPER, t), color=None)
    for k in range(parts + 1):
        s = k / parts
        for p, q in (((s, 0, 0), (s, 1, 0)), ((0, s, 0), (1, s, 0)), ((s, 1, 0), (s, 1, 1)), ((0, 1, s), (1, 1, s)),
                     ((1, s, 0), (1, s, 1)), ((1, 0, s), (1, 1, s))):
            c.segment(P(*p), P(*q), width=0.9 if k in (0, parts) else 0.6)
    return P


@figure("p1-01-room-of-an-atom", size=(FULL, 2.3), kind="crystal",
        alt="Three cubes from left to right. The first is a cubic centimetre of copper, 8.96 grams. The second is a tiny "
            "piece of it, cut into 4 by 4 by 4 small cubes. The third is one of these, with an edge of 0.228 nanometres "
            "and one round atom in it.")
def room_of_an_atom(c):
    a = 2.6
    cube(c, 0, 0, a)
    c.text((1.3, -0.4), "1 cm")
    c.text((1.3, 1.45), "8.96 g")
    c.text((1.3, 0.95), "of copper")
    cube(c, 5.0, 0, a, parts=4)
    c.text((6.3, -0.4), "4 rooms: 0.91 nm")
    P = cube(c, 10.0, 0, a, fill=None)
    for p, q in (((0, 0, 0), (0, 0, 1)), ((0, 0, 1), (1, 0, 1)), ((0, 0, 1), (0, 1, 1))):
        c.segment(P(*p), P(*q), dash="dashed", color="muted", width=0.7)
    c.circle(P(0.5, 0.5, 0.5), 0.5 * a, fill=tint(COPPER, 0.35), color=COPPER, width=0.8)
    cube(c, 10.0, 0, a, fill=None)
    c.text((11.3, -0.4), "one room: 0.228 nm")
    for x in (3.85, 8.85):
        c.arrow((x, 1.75), (x + 0.95, 1.75), color=MARK, width=1.4)
