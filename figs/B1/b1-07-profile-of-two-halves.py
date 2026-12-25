"""B1, Chapter 7, fig:enz-two-halves. The profile of the four acts of a catalytic triad. Drawn, not measured."""

from _b1 import MINUS, RIGHT, STRUT, page
from _b1_07 import frame, way
from chb.figlib import FULL, figure

# way in cm, height as drawn
STATIONS = [(0.7, 0), (2.2, 54), (2.95, 40), (3.7, 50), (5.7, -28), (7.7, 48), (8.45, 38), (9.2, 46), (11.0, -30)]


@figure("b1-07-profile-of-two-halves", size=(FULL, 2.95), kind="graph",
        alt="An energy profile with two hills and a deep valley between them. Each hill has a small valley at its top, so that it has two tops: act 1 and "
            "act 2 on the first hill, act 3 and act 4 on the second. The small valleys carry an oxygen with a minus. In the deep valley a piece of the "
            "substrate hangs on the serine.")
def draw(c):
    page(c, FULL, 2.95)
    def at(x, e):
        return 1.0 + x, 3.1 + 0.05 * e
    frame(c, 0.5, 0.75, 12.6, 6.4)
    c.path(way(STATIONS, at), color=RIGHT, width=2.3)
    for x, e in ((0.4, 0), (11.35, -30)):
        c.segment(at(x - 0.35, e), at(x + 0.35, e), color=RIGHT, width=2.3)
    for (x, e), act, dx in zip((STATIONS[1], STATIONS[3], STATIONS[5], STATIONS[7]), (1, 2, 3, 4), (-0.35, 0.35, -0.35, 0.35)):
        c.text(at(x + dx, e), STRUT + f"act {act}", pos="above", gap=4)
    for x, e in (STATIONS[2], STATIONS[6]):
        p = at(x, e)
        c.segment((p[0], p[1] - 0.12), (p[0], p[1] - 0.75), color=MINUS, width=0.8)
        c.text((p[0], p[1] - 0.75), STRUT + "O with a minus", pos="below", color=MINUS, gap=1)
    c.text(at(0.4, 0), STRUT + "chain in", pos="below", gap=4)
    c.text(at(0.4, -9), STRUT + "the pocket", pos="below", gap=4)
    c.text(at(5.7, -28), STRUT + "the piece on the serine", pos="below", gap=5)
    c.text(at(11.35, -30), STRUT + "link open", pos="below", gap=4)
