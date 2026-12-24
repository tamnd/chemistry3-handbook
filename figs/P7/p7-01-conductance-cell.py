"""P7, Chapter 1, fig:mob-conductance-cell. Two plates in a liquid with a source that changes its sign."""

import math

from _p7 import METAL, STRUT, page, tint

from chb.figlib import BACK, FULL, MARK, figure
from chb.figlib import physics as ph


@figure("p7-01-conductance-cell", size=(FULL, 2.5), kind="apparatus",
        alt="Two flat plates of platinum face each other in a liquid. Each has the area A, and the distance between them is l. "
            "Straight lines go from plate to plate through the liquid. A wire joins the plates to a source with a wave in it "
            "and to an ammeter.")
def conductance_cell(c):
    page(c, FULL, 2.5)
    # the liquid, as a block seen a little from above
    dx, dy = 0.85, 0.6
    x0, x1, y0, y1 = 2.6, 9.4, 1.0, 3.3
    c.path([(x0, y0), (x1, y0), (x1 + dx, y0 + dy), (x1 + dx, y1 + dy), (x0 + dx, y1 + dy), (x0, y1)], closed=True, color=None,
           fill=tint("#1F6FB8", 0.9), layer=BACK)
    for x in (x0, x1):
        c.path([(x, y0), (x + dx, y0 + dy), (x + dx, y1 + dy), (x, y1)], closed=True, width=0.9, fill=tint(METAL, 0.45))
    for a, b in ((0.25, 0.3), (0.5, 0.3), (0.75, 0.3), (0.25, 0.7), (0.5, 0.7), (0.75, 0.7)):
        px, py = b * dx, b * dy + a * (y1 - y0)
        c.segment((x0 + px, y0 + py), (x1 + px, y0 + py), color="muted", width=0.6, dash="dashed", layer=BACK)
    c.label((x0 + dx / 2, y0 + dy / 2 + (y1 - y0) / 2), "A", pos="center")
    c.label((x1 + dx / 2, y0 + dy / 2 + (y1 - y0) / 2), "A", pos="center")
    ph.dimension(c, (x0, y0), (x1, y0), "l", offset=-0.42)
    c.text((x1 + dx + 0.2, 2.2), STRUT + "plate of", pos="right", gap=0)
    c.text((x1 + dx + 0.2, 1.75), STRUT + "platinum", pos="right", gap=0)
    c.text(((x0 + x1) / 2, y0 + 0.35), STRUT + "liquid")
    # the circuit
    top = 5.3
    c.path([(x0 + dx / 2, y1 + dy / 2), (x0 + dx / 2, top), (x1 + dx / 2, top), (x1 + dx / 2, y1 + dy / 2)], width=1.0)
    c.circle((4.8, top), 0.45, width=1.0, fill="white", layer=MARK)
    c.path([(4.52 + 0.56 * k / 40, top + 0.17 * math.sin(2 * math.pi * k / 40)) for k in range(41)], width=1.0, layer=MARK)
    c.circle((7.6, top), 0.45, width=1.0, fill="white", layer=MARK)
    c.text((7.6, top), "A")
    c.text((4.8, top - 0.5), STRUT + "source", pos="below", gap=0)
    c.text((7.6, top - 0.5), STRUT + "ammeter", pos="below", gap=0)
