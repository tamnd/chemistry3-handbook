"""P8, Chapter 11, fig:dlv-hill-and-hole. The curve of energy at 100 mmol/L with the names of its parts"""

from _p8_11 import BACK, BLUE, ORANGE, VIOLET, Paper, arrow, dot, hill, hole, page, pull, push, tint, total, words

from chb.figlib import figure


@figure("p8-11-hill-and-hole", size=(5.3, 2.9), kind="graph", aspect="auto",
     alt="A curve of energy against the gap from 0 to 10 nanometres. At the left it comes up steeply from a deep first hole, reaches a hill of 14.7 kT at a gap of 0.65 nanometres, falls through zero, reaches a flat second hole of minus 3.7 kT at 4.3 nanometres and comes back to zero.")
def hill_and_hole(c):
    page(c, 5.3, 2.9)
    p = Paper(c, (1.4, 13.0), (1.25, 6.7), (0, 10), (-15, 20))
    c.polygon([p.at(0, -15), p.at(10, -15), p.at(10, 0), p.at(0, 0)], fill=tint(BLUE, 0.95), color=None, width=0, layer=BACK)
    p.bottom([0, 2, 4, 6, 8, 10], "gap in nm")
    p.left([-10, 0, 10, 20], "energy in $kT$")
    c.segment(p.at(0, 0), p.at(10, 0), width=0.8, color="mutedtext")
    p.curve(lambda h: total(h, 0.1), 0.15, 10, 600, color="ink", width=2.4)
    (v1, h1), (v2, h2) = hill(0.1), hole(0.1)
    dot(c, p.at(h1, v1), "dot", ORANGE, 0.11)
    dot(c, p.at(h2, v2), "dot", BLUE, 0.11)
    words(c, p.at(h1, v1)[0] + 0.3, p.at(h1, v1)[1] + 0.12, "the hill: 14.7 $kT$ at 0.65 nm", pos="right", colour=ORANGE)
    words(c, p.at(h2, 0)[0], p.at(0, -7.2)[1], ["the second hole:", "$-3.7\\,kT$ at 4.3 nm"], colour=BLUE, line=0.45)
    words(c, 2.35, p.at(0, -12.3)[1], "to the first hole", pos="right", colour=VIOLET, size="small")
    arrow(c, (2.2, p.at(0, -9)[1]), (2.2, p.at(0, -14.2)[1]), VIOLET)
    words(c, p.at(8.4, 0)[0], p.at(0, 1.6)[1], "push wins above, pull below", size="small", colour="mutedtext")
