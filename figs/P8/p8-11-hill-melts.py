"""P8, Chapter 11, fig:dlv-hill-melts. The energy of two model grains in six salt waters"""

from _p8_11 import BLUE, ORANGE, RED, TEAL, VIOLET, Paper, dot, hill, page, total, words

from chb.figlib import figure


@figure("p8-11-hill-melts", size=(5.3, 3.2), kind="graph", aspect="auto",
     alt="Six curves of energy against the gap. From 1 to 300 millimoles per litre the hill goes down from 64 to 45, 25, 15 and 4 kT, and in 300 its top lies under zero.")
def hill_melts(c):
    page(c, 5.3, 3.2)
    p = Paper(c, (1.4, 9.7), (1.25, 7.4), (0, 8), (-20, 70))
    p.bottom([0, 2, 4, 6, 8], "gap in nm", grid=True)
    p.left([-20, 0, 20, 40, 60], "energy in $kT$", grid=True)
    c.segment(p.at(0, 0), p.at(8, 0), width=0.8)
    words(c, 11.75, 7.05, "salt, and the top of the hill", size="small", colour="mutedtext")
    for j, (i, k, d) in enumerate(((0.001, BLUE, "solid"), (0.01, TEAL, "dashed"), (0.05, VIOLET, "dash dot"), (0.1, ORANGE, "solid"), (0.2, RED, "densely dashed"), (0.3, "ink", "solid"))):
        p.curve(lambda h, i=i: total(h, i), 0.15, 8, 700, color=k, width=2.0, dash=d)
        y = 6.4 - 0.62 * j
        c.segment((10.0, y), (10.8, y), color=k, width=2.0, dash=d)
        v = hill(i)[0]
        words(c, 11.0, y, f"{i * 1000:.0f} mmol/L", pos="right", size="small", colour=k)
        words(c, 13.3, y, f"{v:.0f}".replace("-", "\N{MINUS SIGN}"), pos="left", size="small", colour=k)
