"""S14, Chapter 11, fig:gia-cell-of-diamond. The box of diamond with its 18 balls, and the count of the shares."""

from _s14_11 import EDGE, LONE, MARK, STRUT, View, diamond, edges, near, page, paint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

PALE = "#7D8894"


@figure("s14-11-cell-of-diamond", size=(FULL, 2.5), kind="crystal",
        alt="A cube with an edge of 356.7 pm. Eight pale balls stand on its corners, six pale balls on the middles of its faces, and four dark balls inside. Each dark ball has four lines to pale ones. "
            "Beside it the count: 8 corners times one eighth is 1, 6 faces times one half is 3, 4 inside is 4, together 8 atoms.")
def cell_of_diamond(c):
    page(c, FULL, 2.5)
    p = diamond(1)
    inner = [i for i, q in enumerate(p) if all(0.1 < x < EDGE - 0.1 for x in q)]
    b = near(p, EDGE * 3 ** 0.5 / 4)
    assert (len(p), len(inner), len(b)) == (18, 4, 16)
    v = View(1.5, 1.05, 1.17, az=32, el=12)
    edges(c, v, (0, 0, 0), EDGE)
    paint(c, v, p, b, r=0.2, colour=PALE, colours={i: MARK for i in inner}, line=MARK, most=0.45)
    ph.dimension(c, v((0, 0, 0)), v((EDGE, 0, 0)), None, offset=-0.45)
    c.text((v((EDGE / 2, 0, 0))[0], v((EDGE / 2, 0, 0))[1] - 0.95), STRUT + "356.7 pm")
    for y, words, sum_, colour in ((4.9, "8 corners", r"8\times\tfrac18=1", PALE), (3.9, "6 faces", r"6\times\tfrac12=3", PALE), (2.9, "4 inside", r"4\times 1=4", MARK)):
        c.circle((7.75, y), 0.2, fill=colour, color="white", width=0.6)
        c.text((8.1, y), STRUT + words, pos="right")
        c.label((10.4, y), sum_, pos="right")
    c.segment((7.5, 2.35), (12.9, 2.35), color="muted", width=0.8)
    c.text((8.1, 1.85), STRUT + "in the box", pos="right")
    c.text((10.4, 1.85), STRUT + "8 atoms", pos="right", color=LONE)
