"""P8, Chapter 11, fig:dlv-second-hole. The second hole for three sizes of grain in 100 mmol/L"""

from _p8_11 import BLUE, ORANGE, TEAL, Paper, dot, page, total, words

from chb.figlib import figure


@figure("p8-11-second-hole", size=(5.3, 2.8), kind="graph", aspect="auto",
     alt="Three curves of energy against the gap from 2 to 15 nanometres. The grain with a radius of 100 nanometres has a second hole of 3.7 kT, the one with 300 nanometres a hole of 11 kT, and the one with 1000 nanometres a hole of 37 kT. All holes lie at a gap of 4.3 nanometres.")
def second_hole(c):
    page(c, 5.3, 2.8)
    p = Paper(c, (1.4, 13.0), (1.25, 6.4), (2, 15), (-40, 5))
    p.bottom([2, 4, 6, 8, 10, 12, 14], "gap in nm", grid=True)
    p.left([-40, -30, -20, -10, 0], "energy in $kT$", grid=True)
    c.segment(p.at(2, 0), p.at(15, 0), width=0.8)
    for r, k, d, t, u, v in ((1e-7, TEAL, "dashed", "$r$ = 100 nm", 11.6, 2.2), (3e-7, ORANGE, "dash dot", "$r$ = 300 nm", 7.3, -15.5), (1e-6, BLUE, "solid", "$r$ = 1000 nm", 9.0, -32)):
        p.curve(lambda h, r=r: total(h, 0.1, r), 2, 15, 500, color=k, width=2.2, dash=d)
        words(c, *p.at(u, v), t, colour=k)
    c.segment(p.at(4.27, -40), p.at(4.27, 5), color="mutedtext", width=0.6, dash="dashed")
