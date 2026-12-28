"""P8, Chapter 11, fig:dlv-three-parts. Push, pull and their sum for the model grain in 50 mmol/L"""

from _p8_11 import BLUE, ORANGE, Paper, dot, page, pull, push, total, words

from chb.figlib import figure


@figure("p8-11-three-parts-of-dlvo", size=(5.3, 3.1), kind="graph", aspect="auto",
     alt="Three curves against the gap from 0 to 15 nanometres. The push starts at about 90 kT and falls to zero. The pull comes from far below and rises to zero. The sum has a hill of 25 kT at a gap of 0.72 nanometres and a shallow second hole near 7 nanometres.")
def three_parts_of_dlvo(c):
    page(c, 5.3, 3.1)
    p = Paper(c, (1.4, 13.0), (1.25, 7.2), (0, 15), (-60, 80))
    p.bottom([0, 5, 10, 15], "gap in nm", grid=True)
    p.left([-60, -40, -20, 0, 20, 40, 60, 80], "energy in $kT$", grid=True)
    c.segment(p.at(0, 0), p.at(15, 0), width=0.8)
    p.curve(lambda h: push(h, 0.05), 0, 15, 300, color=ORANGE, width=1.8, dash="dashed")
    p.curve(pull, 0.2, 15, 500, color=BLUE, width=1.8, dash="dash dot")
    p.curve(lambda h: total(h, 0.05), 0.15, 15, 500, color="ink", width=2.5)
    words(c, 2.65, p.at(0, 50)[1], "push of the clouds", colour=ORANGE, pos="right")
    words(c, 3.0, p.at(0, -25)[1], "pull of the bodies", colour=BLUE, pos="right")
    c.segment(p.at(3.9, 25), p.at(1.75, total(1.75, 0.05) + 1), color="mutedtext", width=0.7)
    words(c, *p.at(4.0, 25), "sum of both", pos="right")
