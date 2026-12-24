"""B1, Chapter 12, fig:dna-slide. The still picture of interactive/slide-the-sequence: the six melting curves at one micromole per litre."""

import numpy as np
from _b1 import DNA, page, tint
from _b1_12 import GREY, HOT, Frame, melts, paired, say
from chb.figlib import FULL, figure

H = 3.2
STRANDS = ("ATATATAT", "AAAATTTT", "ATACGTAT", "ACGTACGT", "GGGGCCCC", "CGCGCGCG")


@figure("b1-12-slide-the-sequence", size=(FULL, H), kind="graph",
        alt="Six falling curves of the share of strands in a helix against the temperature, all at one micromole per litre. Each crosses one half at its melting temperature: ATATATAT at 2.3, AAAATTTT at 14.2, ATACGTAT at 19.9, ACGTACGT at 35.6, GGGGCCCC at 50.2 and CGCGCGCG at 57.9 degrees Celsius. The curve of ACGTACGT is drawn strongly.")
def f(c):
    page(c, FULL, H)
    f = Frame(c, (1.3, 1.25, 8.9, 7.2), (0, 80), (0, 1), range(0, 81, 20), (0, 0.5, 1), "temperature in °C", "part of the strands in a helix")
    chosen = "ACGTACGT"
    for s in STRANDS:
        ink = HOT if s == chosen else tint(DNA, 0.35)
        f.curve(c, np.linspace(0, 80, 161), lambda t, s=s: paired(s, t), ink, 2.2 if s == chosen else 1.2)
        c.circle(f(melts(s), 0.5), 0.08, color="white", width=0.5, fill=ink)
    c.segment(f(0, 0.5), f(80, 0.5), color=GREY, width=0.7, dash="dashed")
    say(c, 9.2, 7.35, "invented strands, melting", GREY, "right")
    for k, s in enumerate(STRANDS):
        y, ink = 6.55 - 0.72 * k, HOT if s == chosen else DNA
        say(c, 9.2, y, s, ink, "right")
        say(c, 13.15, y, f"{melts(s):.1f} °C", ink, "left")
    say(c, 9.2, 1.95, "amount: 1 µmol/L", GREY, "right")
