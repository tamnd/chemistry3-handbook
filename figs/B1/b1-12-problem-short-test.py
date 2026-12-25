"""B1, Chapter 12, fig:dna-short-test. Three computed melting curves for the strands of a problem, named only 1 to 3."""

import numpy as np
from _b1 import DNA, page
from _b1_12 import GREY, Frame, heading, melts, paired
from chb.figlib import FULL, figure

H, STRANDS = 2.8, ("ATACGTAT", "CGATATCG", "GGCCGGCC")


@figure("b1-12-problem-short-test", size=(FULL, H), kind="graph",
        alt="Three falling curves of the share of strands in a helix against the temperature from 0 to 80 degrees Celsius. Curve 1 crosses one half at about 20 degrees, curve 2 at about 29 degrees and curve 3 at about 53 degrees.")
def f(c):
    page(c, FULL, H)
    f = Frame(c, (1.3, 1.25, 13.0, 6.25), (0, 80), (0, 1), range(0, 81, 10), (0, 0.5, 1), "temperature in °C", "part of the strands in a helix")
    for t in range(5, 81, 5):
        c.segment(f(t, 0), f(t, 1), color="light", width=0.4)
    c.segment(f(0, 0.5), f(80, 0.5), color=GREY, width=0.8, dash="dashed")
    for k, s in enumerate(STRANDS):
        f.curve(c, np.linspace(0, 80, 161), lambda t, s=s: paired(s, t), DNA, 1.9)
        p = f(melts(s), 0.5)
        c.circle(p, 0.08, color="white", width=0.5, fill=DNA)
        heading(c, p[0] + 0.4, p[1] + 0.32, str(k + 1), DNA)
