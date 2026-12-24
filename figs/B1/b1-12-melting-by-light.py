"""B1, Chapter 12, fig:dna-melting. The absorbance of CGCGCGCG at 260 nm against the temperature, computed for one micromole per litre."""

import numpy as np
from _b1 import DNA, page
from _b1_12 import GREY, HOT, Frame, melts, paired, say
from chb.figlib import FULL, figure

H, STRAND, RISE = 2.75, "CGCGCGCG", 0.37


@figure("b1-12-melting-by-light", size=(FULL, H), kind="graph",
        alt="A graph of the absorbance at 260 nanometres against the temperature from 20 to 90 degrees Celsius. The cold solution has the value 1. The curve stays near 1 up to about 40 degrees, rises in an S and ends near 1.37. A dashed line marks half of the rise, 1.185, at 57.9 degrees, the melting temperature.")
def f(c):
    page(c, FULL, H)
    f = Frame(c, (1.4, 1.25, 10.3, 6.1), (20, 90), (0.95, 1.45), range(20, 91, 10), (1.0, 1.1, 1.2, 1.3, 1.4), "temperature in °C", "absorbance at 260 nm, all helices closed = 1")
    light = lambda t: 1 + RISE * (1 - paired(STRAND, t))
    f.curve(c, np.linspace(20, 90, 141), light, DNA, 2.0)
    t = melts(STRAND)
    p = f(t, light(t))
    c.path([f(20, light(t)), p, f(t, 0.95)], color=HOT, width=0.9, dash="dashed")
    c.circle(p, 0.09, color="white", width=0.6, fill=HOT)
    say(c, p[0] + 0.25, p[1] - 0.1, "half of the rise", HOT, "right")
    say(c, p[0] + 0.15, 1.6, f"{t:.1f} °C", HOT, "right")
    c.path([f(20, 1.37), f(90, 1.37)], color=GREY, width=0.7, dash="dotted")
    say(c, 10.5, f(90, 1.37)[1], "all open:", GREY, "right")
    say(c, 10.5, f(90, 1.37)[1] - 0.5, "37 \\% more", GREY, "right")
    say(c, 10.5, f(90, 1.0)[1], "all closed", GREY, "right")
