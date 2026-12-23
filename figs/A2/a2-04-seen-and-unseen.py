"""A2, Chapter 4, fig:frg-unseen. The ion goes to the detector, and the neutral piece goes to the pump."""

import numpy as np
from _a2_04 import FULL, GREY, ION, LOST, balls, figure, page, plus, words

from chb.figlib import elements

COLOURS = "real"


@figure("a2-04-seen-and-unseen", size=(FULL, 2.8), aspect="auto", kind="particles",
        alt="A long empty box. At the left an ion of bromoethane breaks. The ethyl ion with its plus flies along a straight line to the "
            "detector at the right. The bromine atom without a charge flies about on a dashed path, meets two walls and leaves through "
            "an opening in the floor to the pump.")
def unseen(c):
    page(c, FULL, 2.8)
    c.path([(6.0, 1.3), (0.3, 1.3), (0.3, 6.3), (11.7, 6.3), (11.7, 1.3), (7.4, 1.3)], color="#64748B", width=2.0)
    for x in (6.0, 7.4):
        c.segment((x, 1.3), (x, 0.55), color="#64748B", width=2.0)
    c.arrow((6.7, 1.05), (6.7, 0.3), color=GREY, width=1.4)
    words(c, 8.35, 0.55, "to the pump")
    c.rounded_rect(11.45, 3.3, 11.75, 5.4, 0.05, color="ink", width=0.9, fill="#475569")
    words(c, 12.6, 4.6, "detector")
    balls(c, "bromoethane", 1.6, 4.3, 0.42, turn=15, tilt=20)
    plus(c, 1.6, 5.3, 0.18)
    words(c, 1.6, 2.9, "before")
    c.arrow((2.95, 4.35), (3.65, 4.35), color=GREY, width=1.3)
    balls(c, "bromoethane", 4.75, 4.6, 0.42, turn=15, tilt=20, only=(0, 1))
    plus(c, 4.75, 5.5, 0.18, ION)
    c.arrow((5.75, 4.6), (11.3, 4.6), color=ION, width=1.8)
    words(c, 8.6, 5.0, "the field pulls the ion", colour=ION)
    elements.atom(c, (4.75, 3.05), "Br", 0.36, "none")
    way = [(5.25, 2.95), (9.6, 1.42), (11.58, 2.75), (6.95, 1.55)]
    c.path(np.array(way), color=LOST, width=1.3, dash="densely dashed", arrow="->")
    words(c, 8.6, 3.5, "the neutral atom feels nothing", colour=LOST)
