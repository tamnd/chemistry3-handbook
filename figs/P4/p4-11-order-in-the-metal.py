"""P4, Chapter 11, fig:hel-order-in-the-metal. The rate against the metal for three circles, with invented constants."""

from _p4_11 import BACK, FORWARD, HIDDEN, WIDE, frame, math, page

from chb.figlib import figure

LG = math.log10
free = lambda m, k=2.0: (math.sqrt(1 + 8 * k * m) - 1) / (4 * k)          # metal that is not in pairs, 2 k m^2 + m = m0
pairs = lambda x: LG(free(10 ** x))
slope = lambda f, x: (f(x + 0.01) - f(x - 0.01)) / 0.02
assert abs(slope(pairs, -4) - 1) < 0.01 and abs(slope(pairs, 4) - 0.5) < 0.01


@figure("p4-11-order-in-the-metal", size=(WIDE, 2.75), kind="graph",
        alt="The rate against the amount of the metal, both in powers of ten. A line with the slope one. A steeper line with the slope two. A third "
            "curve starts with the slope one and bends to the slope one half.")
def slopes(c):
    page(c, WIDE, 2.75)
    f = frame(c, (-2, 2), (-3, 3), (1.0, 1.0, 7.9, 6.2))
    f.axes("[\\mathrm{M}]_0", "r", "", "", xticks=(-2, -1, 0, 1, 2), yticks=(-2, 0, 2), over=0.3, xticklabels=["0.01", "0.1", "1", "10", "100"],
           yticklabels=["0.01", "1", "100"])
    f.curve(lambda x: x, -2, 2, color=FORWARD)
    f.curve(lambda x: 2 * x, -1.5, 1.5, color=BACK)
    f.curve(pairs, -2, 2, color=HIDDEN)
    c.text(f(1.5, 2.8), "two ions meet", pos="right", gap=6, color=BACK)
    c.text(f(2, 2.0), "one ion", pos="right", gap=5, color=FORWARD)
    c.text(f(2, pairs(2)), "hides in pairs", pos="right", gap=5, color=HIDDEN)
    c.text(f(-0.45, -1.4), "slope 2", pos="right", gap=0, color=BACK)
