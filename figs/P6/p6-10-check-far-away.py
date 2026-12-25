"""P6, Chapter 10, fig:vir-check-far. Four curves that claim to be the factor of a place."""

from _p6_10 import FACTOR, GREY, NARROW, exp, graph, page, pi, sin, words

from chb.figlib import figure


@figure("p6-10-check-far-away", size=(NARROW, 2.2), kind="graph",
        alt="Four small graphs of what a place counts against the distance. A rises, has a hill and ends at zero. B ends at "
            "two. C jumps from zero to one and stays there. D rises from zero over a hill and goes down to one.")
def fig(c):
    page(c, NARROW, 2.2)
    def hill(r, end):
        return 0 if r < 0.9 else end + (1.6 - end) * exp(-((r - 1.25) / 0.33) ** 2) if r > 1.25 else 1.6 * sin(pi / 2 * (r - 0.9) / 0.35)

    for i, fn in enumerate((lambda r: hill(r, 0), lambda r: 2 / (1 + exp(-(r - 1.1) / 0.09)), lambda r: 0 if r < 1 else 1, lambda r: hill(r, 1))):
        f = graph(c, (0.75 + 2.9 * i, 1.2, 2.95 + 2.9 * i, 4.2), (0, 2.9), (0, 2.4), (), (0, 1, 2) if i == 0 else (), "", "")
        c.segment(f(0, 1), f(2.9, 1), color=GREY, width=0.7, dash="dashed")
        f.curve(fn, 0, 2.9, color=FACTOR, width=2.0, n=580)
        words(c, 1.85 + 2.9 * i, 4.9, "ABCD"[i])
    words(c, 6.05, 0.6, "distance of the two atoms")
