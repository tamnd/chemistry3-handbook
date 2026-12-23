"""P4, Chapter 9, fig:alo-way-back-is-the-same. The film forwards and backwards, and the opening and the joining of N2O5 in nitrogen at 300 K, each divided by its limit."""

from _p4_09 import CURVE, FORMED, FULL, HOT, INK, KBAR, SMALL, NA, R, blob, card, frame, halves, limits, math, page, partner, powers, real, text, tint

from chb.figlib import figure

H = 2.8
T = 300.0
OPENING = limits(T)                                        # L/(mol s) and 1/s
JOINING = 3.6e-30, 1.9e-12                                 # cm^6/s and cm^3/s at 300 K, atkinson2004, pages 1588 and 1589


def back(p):
    """The joining at the pressure p, divided by its limit."""
    return real(JOINING[0] * p / R / T * NA * 1e-6 / JOINING[1])


def forth(p):
    """The opening at the pressure p, divided by its limit."""
    return real(OPENING[0] * p / R / T / 1000 / OPENING[1])


assert all(abs(math.log10(back(10**q) / forth(10**q))) < 0.033 for q in range(1, 7))


@figure("p4-09-way-back-is-the-same", size=(FULL, H), kind="graph",
        alt="Left, the film: a hot molecule in the middle, with an arrow to two pieces and an arrow back. Right, the share of the limit against the pressure from 10 to a million pascals, both on powers of ten. "
            "The line of the opening and the dots of the joining lie on one curve.")
def way(c):
    page(c, FULL, H)
    card(c, 0.3, 0.45, 4.75, 6.75, color=HOT, fill=tint(HOT, 0.96))
    blob(c, 1.15, 5.2, 0.23)
    partner(c, 1.95, 5.2, 0.22)
    halves(c, 1.75, 1.6, 0.21, 0.45, 0)
    blob(c, 3.7, 3.45, 0.27, hot=True)
    for a, b in (((2.4, 5.0), (3.2, 4.25)), ((3.0, 4.05), (2.2, 4.8))):
        c.arrow(a, b, color=INK, width=1.1)
    c.arrow((3.25, 2.65), (2.5, 2.1), color=CURVE, width=1.3)
    c.arrow((2.3, 2.35), (3.05, 2.9), color=FORMED, width=1.3)
    text(c, 3.15, 2.1, "opening", CURVE, "right", gap=0, size=SMALL)
    text(c, 2.2, 2.75, "joining", FORMED, "left", gap=0, size=SMALL)
    text(c, 2.5, 0.85, "one hot molecule in both", HOT, size=SMALL)
    text(c, 2.5, 6.25, "hits give, hits take", INK, size=SMALL)
    f = frame(c, (1, 6), (-3, 0), (6.6, 0.95, 12.1, 6.2))
    xt, xl = powers(1, 6)
    yt, yl = powers(-3, 0)
    f.axes("p", KBAR, r"\mathrm{Pa}", "", xticks=xt, xticklabels=xl, yticks=yt, yticklabels=yl, over=0.3)
    f.curve(lambda q: math.log10(forth(10**q)), 1, 6, color=CURVE, width=2.0)
    for i in range(11):
        q = 1 + 0.5 * i
        c.circle(f(q, math.log10(back(10**q))), 0.085, n=30, color=FORMED, fill=tint(FORMED, 0.3), width=0.9)
    text(c, *f(3.0, -2.25), "line: the opening", CURVE, "right", gap=0, size=SMALL)
    text(c, *f(3.0, -2.5), "dots: the joining,", FORMED, "right", gap=0, size=SMALL)
    text(c, *f(3.0, -2.72), "computed as well", FORMED, "right", gap=0, size=SMALL)
