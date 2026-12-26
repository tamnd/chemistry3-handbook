"""M1, Chapter 7: problem mayo line."""

from _m1_07 import ONE, dot, graph, page

from chb.figlib import FULL, figure


H = 2.2


@figure("m1-07-problem-mayo-line", size=(FULL, H), aspect="auto", kind="graph",
        alt="A straight line of one over the mean length against the ratio of T to monomer. It starts at 0.0025 and comes to 0.0085 at the ratio 0.010. Five points lie on it.")
def mayo_line(c):
    page(c, FULL, H)
    f = graph(c, (0, 0.0105), (0, 0.0095), (1.8, 1.15, 12.8, 4.75), (0, 0.002, 0.004, 0.006, 0.008, 0.01), (0, 0.002, 0.004, 0.006, 0.008), r"$[\mathrm{T}]/[\mathrm{M}]$", r"$1/X_\mathrm{n}$")
    c.path([f(0, 0.0025), f(0.0105, 0.0025 + 0.6 * 0.0105)], color=ONE, width=1.7)
    for x in (0, 0.0025, 0.005, 0.0075, 0.01):
        dot(c, f(x, 0.0025 + 0.6 * x), "circle", ONE)
