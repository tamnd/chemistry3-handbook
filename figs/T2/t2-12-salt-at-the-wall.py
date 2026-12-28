"""T2, Chapter 12, fig:mbr-salt-at-the-wall. The profile of salt in the still film in front of a membrane, for three flows."""

import math

from _t2 import BACK, MARK, MOLECULES, STILL, WATER, hatch, page, says, words
from _t2_01 import graph, rect
from _t2_05 import stream
from _t2_12 import FILM_UM, K_FILM, SALT, SALT_SEA

from chb.figlib import FULL, figure


@figure("t2-12-salt-at-the-wall", size=(FULL, 2.8), kind="graph",
        alt="Three curves of the salt against the distance to the membrane. In the stream all have 35 grams in a litre. Inside the "
            "film of 62 micrometres they climb toward the membrane, to 42, 50 and 70 grams for the flows 15, 30 and 60.")
def views(c):
    page(c, FULL, 2.8)
    x0, x1 = 1.4, 9.4
    g = graph(c, (x0, 1.5, x1, 6.0), (0, 100), (0, 80), [], [0, 20, 35, 60, 80], "distance to the membrane in µm", "salt in g/L")
    for d in (100, 80, 62, 40, 20, 0):
        words(c, g(100 - d, 0)[0], 1.2, str(d))
    rect(c, *g(100 - FILM_UM, 0), *g(100, 80), colour=None, fill=STILL, k=0.9, width=0, layer=BACK)
    hatch(c, x1, 1.5, x1 + 0.3, 6.0)
    for flux_, ink, w in ((15, WATER, 1.6), (30, MOLECULES, 1.8), (60, SALT, 2.0)):
        top = SALT_SEA * math.exp(flux_ / K_FILM)
        c.path([g(0, 35), g(100 - FILM_UM, 35), *[g(100 - FILM_UM * (1 - i / 50), 35 * math.exp(flux_ / K_FILM * i / 50)) for i in range(51)]], color=ink, width=w)
        c.circle(g(100, top), 0.09, fill=ink, color=ink, layer=MARK)
        words(c, x1 + 0.5, g(0, top)[1], f"{flux_} L/(m² h): {top:.0f} g/L", pos="right", colour=ink)
    words(c, g(19, 0)[0], g(0, 24)[1], "the stream")
    words(c, g(69, 0)[0], g(0, 24)[1], "the still film", colour=STILL)
    words(c, x1 + 0.5, g(0, 12)[1], "the membrane", pos="right", colour=STILL)
    says(c, 13.2, 0.35, "computed")
