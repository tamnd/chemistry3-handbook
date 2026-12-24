"""B1, Chapter 12, fig:dna-first-to-melt. Three computed melting curves, named only P, Q and R."""

import numpy as np
from _b1 import DNA, page
from _b1_12 import GREY, Frame, heading, melts, paired
from chb.figlib import FULL, figure

H = 2.9
CURVES = (("Q", "AAAATTTT"), ("P", "ACGTACGT"), ("R", "CGCGAATTCGCG"))


@figure("b1-12-check-first-to-melt", size=(FULL, H), kind="graph",
        alt="Three falling curves of the share of strands in a helix against the temperature from 0 to 90 degrees Celsius. Curve Q crosses one half at about 14 degrees, curve P at about 36 degrees and curve R at about 63 degrees.")
def f(c):
    page(c, FULL, H)
    f = Frame(c, (1.3, 1.25, 13.0, 6.5), (0, 90), (0, 1), range(0, 91, 10), (0, 0.5, 1), "temperature in °C", "part of the strands in a helix")
    for t in range(10, 91, 10):
        c.segment(f(t, 0), f(t, 1), color="light", width=0.4)
    c.segment(f(0, 0.5), f(90, 0.5), color=GREY, width=0.8, dash="dashed")
    for name, s in CURVES:
        f.curve(c, np.linspace(0, 90, 181), lambda t, s=s: paired(s, t), DNA, 1.9)
        t = melts(s)
        p = f(t, 0.5)
        c.circle(p, 0.08, color="white", width=0.5, fill=DNA)
        heading(c, p[0] + 0.42, p[1] + 0.32, name, DNA)
