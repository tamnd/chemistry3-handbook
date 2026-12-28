"""P8, Chapter 11, fig:dlv-half-time. The number of pieces against the time for four stability ratios"""

from _p8_11 import BLUE, FAST, ORANGE, RED, TEAL, Paper, dot, page, words

from chb.figlib import figure


@figure("p8-11-half-time", size=(5.3, 3.0), kind="graph", aspect="auto",
     alt="A graph of the share of pieces that are left against the time, which goes in steps of ten from 1 second to 1 million seconds. Four curves of the same shape fall from 100 to 0 percent. They pass 50 percent at 16 seconds, 2.7 minutes, 27 minutes and 4.5 hours for the ratios 1, 10, 100 and 1000.")
def half_time(c):
    page(c, 5.3, 3.0)
    N0 = 1e16
    HALF = 2 / (FAST * N0)
    p = Paper(c, (1.4, 13.0), (1.55, 6.8), (1, 1e6), (0, 1), True)
    c.segment((1.4, 1.55), (13.0, 1.55), width=0.8)
    p.bottom([1, 60, 3600, 86400], "time (steps of ten)", ["1 s", "1 min", "1 h", "1 day"], grid=True)
    p.left([0, 0.5, 1], "pieces that are left", ["0", "50\\%", "100\\%"], grid=True)
    for w, k, d, t in ((1, RED, "solid", "$W$ = 1"), (10, ORANGE, "dashed", "10"), (100, TEAL, "dash dot", "100"), (1000, BLUE, "densely dashed", "1000")):
        p.curve(lambda s, w=w: 1 / (1 + s / (w * HALF)), 1, 1e6, 200, color=k, width=2.1, dash=d)
        q = p.at(w * HALF, 0.5)
        dot(c, q, "dot", k, 0.09)
        words(c, q[0] + 0.25, q[1] + 0.32, t, colour=k, pos="right")
