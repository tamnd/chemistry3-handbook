"""T6, Chapter 2, fig:rfd-arrhenius-two-points. Two constants 10 K apart with an error of 5 percent each, and the steepest and the flattest line that pass through both bars."""

import math

from _t6 import A, GREY, curve, page, plot, ring, says, words
from _t6_02 import GAS, band, whisker

from chb.figlib import FULL, figure


@figure("t6-02-arrhenius-two-points", size=(FULL, 3.6), kind="graph",
        alt="The logarithm of k against 1000 over T, with the temperatures on top from 340 to 300 K. Two rings at 325 and 315 K "
            "have small error bars. Between the steepest and the flattest line through both bars lies a fan that opens wide on both "
            "sides.")
def views(c):
    page(c, FULL, 3.6)
    E0 = 60
    k = lambda T: math.log(0.0100) - E0 / GAS * (1 / T - 1 / 315)
    at = plot(c, (1.6, 1.5, 12.6, 7.4), (2.88, 3.36), (-6.0, -2.4), (2.9, 3.0, 3.1, 3.2, 3.3), (-6, -5, -4, -3), "1000/T, with T in kelvins", "", tick=lambda u: f"{u:.1f}", ytick=lambda v: str(v).replace("-", "−"))
    a, b = 1000 / 325, 1000 / 315
    def through(sa, sb):
        va, vb = k(325) + sa * 0.05, k(315) + sb * 0.05
        return lambda u: va + (vb - va) * (u - a) / (b - a)
    steep, flat = through(1, -1), through(-1, 1)
    band(c, at, 2.9, a, lambda u: flat(u), lambda u: steep(u), colour=A, share=0.85)
    band(c, at, b, 3.34, lambda u: steep(u), lambda u: flat(u), colour=A, share=0.85)
    curve(c, at, steep, 2.9, 3.34, colour=A, width=1.1)
    curve(c, at, flat, 2.9, 3.34, colour=A, width=1.1)
    curve(c, at, through(0, 0), 2.9, 3.34, colour=A, width=1.3, dash="dashed")
    for u, T in ((a, 325), (b, 315)):
        whisker(c, at(u, k(T) - 0.05), at(u, k(T) + 0.05), r=0.13)
        ring(c, *at(u, k(T)), r=0.07)
        c.segment(at(u, k(T) + 0.25), at(u, -2.4), color=GREY, width=0.7, dash="dotted")
    y = at(0, -2.4)[1]
    c.segment((1.6, y), (12.6, y), color="ink", width=0.8)
    for T in (300, 305, 315, 325, 335, 340):
        p = at(1000 / T, -2.4)
        c.segment(p, (p[0], p[1] + 0.1), width=0.8)
        words(c, p[0], p[1] + 0.32, f"{T} K")
    words(c, *at(2.89, -5.7), "ln k, with k in 1/min", pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "invented constants, error 5 percent")
