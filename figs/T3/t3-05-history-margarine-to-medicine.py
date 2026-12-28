"""T3, Chapter 5, fig:cbr-history. Three catalysts that came into a factory: nickel for fat, rhodium for a medicine, an enzyme."""

from _t3 import GREY, MASS, ROUND, STRUT, box, page
from _t3_05 import dot

from chb.figlib import figure


@figure("t3-05-history-margarine-to-medicine", size=(5.3, 2.7), kind="story",
     alt="A line of time from 1900 to 2020 with three marks. 1901 to 1913: a solid, nickel hardens oil. 1968: a dissolved complex of rhodium makes one of two mirror forms. 2010: an enzyme takes the place of a rhodium catalyst.")
def history(c):
    page(c, 5.3, 2.7)
    at = lambda y: 1.0 + (y - 1900) * 11.4 / 120
    c.arrow((0.6, 2.2), (13.0, 2.2), color="ink", width=1.2)
    for y in range(1900, 2021, 20):
        c.segment((at(y), 2.2), (at(y), 2.08), color="ink", width=0.8)
        c.text((at(y), 2.03), STRUT + str(y), pos="below", gap=0, size="small")
    c.segment((at(1901), 2.2), (at(1913), 2.2), color=GREY, width=4.0)
    for y, x, t, col in ((1901, 2.4, ["1901", "a solid", "nickel hardens oil"], GREY), (1968, 6.9, ["1968", "a dissolved one", "rhodium for one hand"], ROUND), (2010, 11.15, ["2010", "an enzyme", "it replaces rhodium"], MASS)):
        b = box(c, x, 5.2, 3.9, 1.9, t, col, line=0.52)
        c.segment((at(y), 2.2), (max(min(at(y), x + 1.8), x - 1.8), 4.25), color=col, width=1.0)
        dot(c, (at(y), 2.2), "dot", col, 0.11)
