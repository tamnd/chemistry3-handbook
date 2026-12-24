"""P7, Chapter 5, fig:nst-five-values. Five values of one standard potential."""

from _p7 import STRUT, measured, page
from _p7_05 import AGCL, say

from chb.figlib import FULL, MARK, figure

SAME, OTHER = (222.30, 222.46, 222.54), 222.39
assert round(max(SAME) - min(SAME), 2) == 0.24


@figure("p7-05-five-values", size=(FULL, 1.75), kind="graph",
        alt="A scale from 222.2 to 222.6 millivolts with three rows. Three open squares, from the same readings: 222.30, 222.46 and 222.54. An open circle from other readings: 222.39. "
            "A full dot for the paper of 1954: 222.34, with a bar of 0.18 below it.")
def values(c):
    page(c, FULL, 1.75)

    def at(v):
        return 4.9 + 8.0 * (v - 222.2) / 0.4
    c.segment((at(222.2), 1.0), (at(222.6), 1.0), width=0.9)
    for v in (222.2, 222.3, 222.4, 222.5, 222.6):
        c.segment((at(v), 0.92), (at(v), 1.08), width=0.7)
        c.segment((at(v), 1.0), (at(v), 4.1), width=0.4, color="light")
        c.text((at(v), 0.65), STRUT + f"{v:.1f}")
    c.text((at(222.4), 0.2), STRUT + "standard potential, mV")
    for y, words in ((3.75, "same readings, three groups"), (2.95, "other readings"), (2.15, "the paper of 1954")):
        say(c, (0.1, y), words, gap=0)
    for v in SAME:
        x = at(v)
        c.path([(x - 0.1, 3.65), (x + 0.1, 3.65), (x + 0.1, 3.85), (x - 0.1, 3.85)], closed=True, width=1.1, fill="white", layer=MARK)
    c.circle((at(OTHER), 2.95), 0.1, width=1.1, fill="white", layer=MARK)
    measured(c, [(at(AGCL), 2.15)], colour="accent", r=0.1)
    c.segment((at(AGCL - 0.09), 1.55), (at(AGCL + 0.09), 1.55), width=1.2, arrow="<->")
    say(c, (at(AGCL + 0.09), 1.55), "0.18 mV: one cell, measured twice", gap=3)
