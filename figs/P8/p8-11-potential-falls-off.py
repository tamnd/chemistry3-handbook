"""P8, Chapter 11, fig:dlv-potential-falls-off. The potential before a surface with 30 mV in four salt waters"""

import math

from _p8_11 import BLUE, ORANGE, RED, TEAL, Paper, debye, dot, page, words

from chb.figlib import figure


@figure("p8-11-potential-falls-off", size=(5.3, 2.9), kind="graph", aspect="auto",
     alt="A graph of the electric potential against the distance from the surface up to 20 nanometres. All four curves start at 30 millivolts. In 1 millimole per litre the curve falls slowly, in 10 faster, in 100 within a few nanometres, and in 700 within one nanometre.")
def potential_falls_off(c):
    page(c, 5.3, 2.9)
    p = Paper(c, (1.5, 12.9), (1.25, 6.6), (0, 20), (0, 30))
    p.bottom([0, 5, 10, 15, 20], "distance from the surface in nm", grid=True)
    p.left([0, 10, 20, 30], "potential in mV", grid=True)
    for i, k, d, n, x in ((0.001, BLUE, "solid", "1 mmol/L", 11.0), (0.01, TEAL, "dashed", "10 mmol/L", 5.4), (0.1, ORANGE, "dash dot", "100 mmol/L", 2.0), (0.7, RED, "densely dashed", "700 mmol/L", 0.9)):
        p.curve(lambda u: 30 * math.exp(-u / debye(i)), 0, 20, 200, color=k, width=2.0, dash=d)
    words(c, 9.0, 4.35, "1 mmol/L", colour=BLUE, size="small")
    words(c, 5.85, 2.9, "10 mmol/L", colour=TEAL, size="small")
    words(c, 3.55, 2.1, "100", colour=ORANGE, size="small")
    q = p.at(0.55, 6.5)
    words(c, 2.75, 5.9, "700 mmol/L", colour=RED, size="small", pos="right")
    c.segment((2.7, 5.85), p.at(0.2, 30 * math.exp(-0.2 / debye(0.7))), color=RED, width=0.6)
