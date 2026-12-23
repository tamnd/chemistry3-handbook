"""Q1, Chapter 3, fig:ope-clock-hands-along-a-line. A wave that travels, at one moment, as a row of equal hands, and its two parts."""

from _q1_03 import FULL, GREY, IMAG, INK, REAL, graph, hand, line, math, page, text

from chb.figlib import figure

H = 2.05
N = 12                                                          # hands for one wavelength
STEP = 0.79


@figure("q1-03-clock-hands-along-a-line", size=(FULL, H), kind="drawing",
        alt="A row of sixteen small clocks along a line. The first hand points to the right, and each next hand is turned by 30 degrees against the clock, so that the thirteenth points to the right again. Under the row "
            "run two waves: the horizontal part and the upright part of the hands.")
def hands(c):
    page(c, FULL, H)
    x0 = 0.75
    for k in range(16):
        hand(c, x0 + STEP * k, 4.2, 0.36, 360 * k / N)
    y = 4.86
    c.arrow((x0, y), (x0 + STEP * N, y), color=GREY, width=0.8, both=True)
    text(c, x0 + STEP * N / 2, y + 0.24, r"one wavelength $\lambda$: one turn", INK)
    x1, base = x0 + STEP * 15, 1.9
    line(c, x0, x1 + 0.4, base)
    turns = 15 / N
    c.path(graph(lambda u: math.cos(2 * math.pi * turns * u), x0, x1, base, 0.95), color=REAL, width=1.7)
    c.path(graph(lambda u: math.sin(2 * math.pi * turns * u), x0, x1, base, 0.95), color=IMAG, width=1.5, dash="dashed")
    for k in range(16):
        c.segment((x0 + STEP * k, base - 0.05), (x0 + STEP * k, base + 0.05), color=GREY, width=0.6)
    text(c, 3.2, 0.42, r"full: to the right, $\cos kx$", REAL)
    text(c, 9.2, 0.42, r"dashed: upward, $\sin kx$", IMAG)
    c.label((x1 + 0.4, base), "x", pos="right", gap=3)
