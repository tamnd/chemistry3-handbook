"""T2, Chapter 12, fig:mbr-brine-gives-back. One pump, one membrane and one exchanger of pressure, with the parts for half of the sea water taken."""

from _t2 import GREY, MOLECULES, STILL, WATER, box, page, words
from _t2_12 import SALT

from chb.figlib import FULL, figure


@figure("t2-12-brine-gives-back", size=(FULL, 2.7), kind="drawing",
        alt="A plan with arrows. Of two parts of sea water one goes through a pump and one through an exchanger. Both reach the "
            "membrane with 52 bar. One part leaves as fresh water, one part goes as brine through the exchanger and back to the "
            "sea.")
def views(c):
    page(c, FULL, 2.7)
    s = box(c, 1.5, 3.6, 1.9, 1.3, ["sea water", "2 parts"], colour=WATER)
    p = box(c, 5.0, 5.3, 1.9, 1.0, "pump", colour=GREY, strong=True)
    e = box(c, 5.0, 1.8, 2.3, 1.0, ["exchanger"], colour=STILL, strong=True)
    m = box(c, 8.9, 4.1, 2.1, 1.3, ["membrane", "52 bar"], colour=STILL, strong=True)
    f = box(c, 12.2, 5.3, 1.9, 1.1, ["fresh water", "1 part"], colour=MOLECULES)
    c.arrow((2.1, 4.28), (4.0, 5.3), color=WATER, width=1.3)
    c.arrow((2.1, 2.92), (3.82, 2.0), color=WATER, width=1.3)
    c.arrow((5.98, 5.3), (7.82, 4.45), color=WATER, width=1.8)
    c.arrow((5.6, 2.33), (7.82, 3.85), color=WATER, width=1.8)
    c.arrow((9.98, 4.45), (11.22, 5.1), color=MOLECULES, width=1.3)
    c.path([(9.4, 3.42), (9.4, 1.65), (6.18, 1.65)], color=SALT, width=1.8, arrow="->")
    c.path([(5.0, 1.28), (5.0, 0.55), (2.6, 0.55)], color=SALT, width=1.1, arrow="->")
    words(c, 9.6, 2.5, ["brine, 1 part,", "still at 52 bar"], pos="right", colour=SALT)
    words(c, 2.45, 0.55, "to the sea", pos="left", colour=SALT)
    words(c, 3.0, 5.35, "1 part", pos="left", colour=WATER)
    words(c, 3.25, 1.95, "1 part", pos="left", colour=WATER)
    words(c, 6.75, 6.35, "work goes in at the pump only", colour="mutedtext")
