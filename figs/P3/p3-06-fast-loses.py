"""P3, Chapter 6, fig:gib-fast-loses. A model cell: the share of the best work and the power against the current."""

from _p3_06 import GREY, WORK, dot, page, ph, say

from chb.figlib import FULL, figure

H = 2.7
E0, RI = 1.23, 0.2                                                   # volt, and volt for one ampere
END = E0 / RI
TOP = END / 2
POWER = lambda i: (E0 - RI * i) * i
assert round(END, 2) == 6.15 and round(POWER(TOP), 2) == 1.89 and abs((E0 - RI * TOP) / E0 - 0.5) < 1e-12


@figure("p3-06-fast-loses", size=(FULL, H), kind="graph",
        alt="(a) The share of the best work against the current: a straight line from 100 percent at zero to 0 at 6.15 amperes, with 50 percent at 3.1 amperes. (b) The power against the current: an arch from zero to a "
            "top of 1.89 watts at 3.1 amperes and down to zero.")
def haste(c):
    page(c, FULL, H)
    a = ph.Frame(c, (0, 6.5), (0, 105), box=(1.15, 0.85, 5.6, 5.8))
    a.axes("I", r"\mathrm{work}", "A", r"\%\ \mathrm{of\ the\ best}", xticks=(0, 1, 2, 3, 4, 5, 6), yticks=(0, 50, 100), over=0.2, grid=False)
    a.curve(lambda i: 100 * (E0 - RI * i) / E0, 0, END, color=WORK)
    c.path([a(TOP, 0), a(TOP, 50), a(0, 50)], color=GREY, width=0.7, dash="dashed")
    dot(c, a(TOP, 50), WORK)
    say(c, *a(0.35, 98), "slow: nearly all", pos="right", gap=4)
    b = ph.Frame(c, (0, 6.5), (0, 2.1), box=(8.0, 0.85, 12.45, 5.8))
    b.axes("I", r"\mathrm{power}", "A", "W", xticks=(0, 1, 2, 3, 4, 5, 6), yticks=(0, 1, 2), over=0.2, grid=False)
    b.curve(POWER, 0, END, color=WORK)
    c.path([b(TOP, 0.95), b(TOP, POWER(TOP))], color=GREY, width=0.7, dash="dashed")
    c.path([b(TOP, 0), b(TOP, 0.55)], color=GREY, width=0.7, dash="dashed")
    dot(c, b(TOP, POWER(TOP)), WORK)
    say(c, *b(TOP, 0.75), "fast: half is lost", pos="center")
    say(c, 0.0, 6.55, "(a)", pos="right", gap=0)
    say(c, 6.95, 6.55, "(b)", pos="right", gap=0)
