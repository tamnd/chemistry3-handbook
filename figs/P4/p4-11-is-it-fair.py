"""P4, Chapter 11, fig:hel-is-it-fair. How far the start lies under the law, from the exact count of the pairs."""

from _p4_11 import BACK, FORWARD, HIDDEN, WIDE, frame, math, page

from chb.figlib import figure


def error(e, s):
    """The fraction by which the law is too high. e and s are the amounts over the constant."""
    b = e + s + 1
    pair = 2 * e * s / (b + math.sqrt(b * b - 4 * e * s))          # the smaller root, without a loss of digits
    return 1 - pair * (1 + s) / (e * s)


assert [float(f"{100 * error(e, 1):.2g}") for e in (0.001, 0.01, 0.1, 1)] == [0.025, 0.25, 2.5, 24]
assert round(100 * error(1, 10), 1) in (0.8, 0.9)


@figure("p4-11-is-it-fair", size=(WIDE, 2.75), kind="graph",
        alt="The error of the law in percent against the amount of enzyme, both in powers of ten. Three curves rise. The curve for S ten times the "
            "constant is the lowest. A dashed line stands at one percent: the first two curves cross it at a few hundredths, the last at 1.")
def fair(c):
    page(c, WIDE, 2.75)
    f = frame(c, (-3, 1), (-3, 2), (1.3, 1.05, 7.7, 6.2))
    f.axes("[\\mathrm{E}]_0/K_\\mathrm{M}", "\\text{error}", "", "\\%", xticks=(-3, -2, -1, 0, 1), yticks=(-2, 0, 2), over=0.3,
           xticklabels=["0.001", "0.01", "0.1", "1", "10"], yticklabels=["0.01", "1", "100"])
    c.segment(f(-3, 0), f(1, 0), color="ink", width=1.0, dash="dashed")
    for s, colour in ((0.1, HIDDEN), (1, FORWARD), (10, BACK)):
        lo = next(x / 100 for x in range(-300, 100) if math.log10(100 * error(10 ** (x / 100), s)) > -3)
        f.curve(lambda x, s=s: math.log10(100 * error(10 ** x, s)), lo, 1, color=colour)
    c.label(f(1, 1.95), "[\\mathrm{S}]_0 = 0.1\\,K_\\mathrm{M}", pos="right", gap=5, color=HIDDEN)
    c.label(f(1, 1.45), "[\\mathrm{S}]_0 = K_\\mathrm{M}", pos="right", gap=5, color=FORWARD)
    c.label(f(1, 0.93), "[\\mathrm{S}]_0 = 10\\,K_\\mathrm{M}", pos="right", gap=5, color=BACK)
    c.text(f(1, -0.6), "fair", pos="right", gap=5)
