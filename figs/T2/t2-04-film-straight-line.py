"""T2, Chapter 4, fig:mfx-film-straight-line. The steady profile of the vapour in a glass, and the flux at three heights."""

from _t2 import MOLECULES, WATER, flux, page, says, words
from _t2_04 import D_AIR, ROOM, filled, graph, measure

from chb.figlib import FULL, figure


@figure("t2-04-film-straight-line", size=(FULL, 2.8), kind="graph",
        alt="On the left a glass with water and 5 centimetres of air, with three arrows of equal length at three heights. On the "
            "right the concentration of the vapour falls on a straight line from 0.96 at the water to 0.48 at the rim.")
def views(c):
    page(c, FULL, 2.8)
    assert round(D_AIR * 0.48 / 0.05 * 1e4, 2) == 2.30
    filled(c, 1.5, 0.9, 2.8, 5.5, 1.1)
    for h in (0.45, 1.75, 3.05):
        flux(c, (2.9, 2.0 + h), (2.9, 2.0 + h + 1.1), "molecules", width=1.4)
    measure(c, (4.6, 2.0), (4.6, 6.4), "5 cm")
    words(c, 2.9, 1.4, "water", colour=WATER)
    words(c, 2.9, 6.75, "the room", colour=ROOM)
    g = graph(c, (8.0, 2.0, 12.6, 6.4), (0, 1), (0, 5), [0, 0.5, 1], [0, 1, 2, 3, 4, 5], "vapour in mol/m³", "height in cm")
    c.path([g(0.96, 0), g(0.48, 5)], color=MOLECULES, width=2.0)
    c.circle(g(0.96, 0), 0.08, fill=MOLECULES, color=MOLECULES)
    c.circle(g(0.48, 5), 0.08, fill=MOLECULES, color=MOLECULES)
    words(c, *g(0.44, 4.55), "0.48", pos="left", colour=MOLECULES)
    words(c, *g(0.80, 0.45), "0.96", pos="left", colour=MOLECULES)
    says(c, 13.2, 0.45, "computed")
