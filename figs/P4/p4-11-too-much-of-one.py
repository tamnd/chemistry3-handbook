"""P4, Chapter 11, fig:hel-too-much-of-one. The rate of two guests against A, for three amounts of B."""

from _p4_11 import BACK, FORWARD, FULL, HIDDEN, both, dots, frame, page

from chb.figlib import figure

CURVES = ((0.3, HIDDEN), (1, FORWARD), (3, BACK))
for _b, _ in CURVES:
    assert both(1 + _b, _b) > max(both(0.9 * (1 + _b), _b), both(1.1 * (1 + _b), _b))


@figure("p4-11-too-much-of-one", size=(FULL, 2.7), kind="graph",
        alt="The rate against the pressure of A. Three curves rise, have a top and fall. With little B the top is low and at 1.3, with more B at 2, "
            "and with much B it is highest and at 4.")
def tops(c):
    page(c, FULL, 2.7)
    f = frame(c, (0, 12), (0, 0.2), (1.3, 1.05, 10.6, 5.8))
    f.axes("K_\\mathrm{A}p_\\mathrm{A}", "r/k", "", "", xticks=range(0, 13, 2), yticks=(0, 0.1, 0.2), over=0.3)
    for b, colour in CURVES:
        f.curve(lambda a, b=b: both(a, b), 0, 12, color=colour, n=400)
        dots(c, f, [1 + b], [both(1 + b, b)], "ink", 2.0)
        c.label(f(12, both(12, b)), f"K_\\mathrm{{B}}p_\\mathrm{{B}} = {b:g}", pos="right", gap=5, color=colour)
    c.text(f(4, both(4, 3)), "the top", pos="above", gap=6)
