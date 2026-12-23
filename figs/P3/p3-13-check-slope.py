"""P3, Chapter 13, fig:sqz-check-slope. Three invented reactions for a check question."""

from _p3_13 import LEAF, ROSE, SKY, dot, page, ph, words

from chb.figlib import WIDE, figure

COLOURS = "real"


@figure("p3-13-check-slope", size=(WIDE, 3.0), kind="graph",
        alt="Three straight lines of the logarithm of K against 1000 over T. Line A climbs to the right and passes the points "
            "1.6, minus 1.0 and 2.1, 2.0. Line B falls to the right. Line C climbs a little.")
def check_slope(c):
    page(c, WIDE, 3.0)
    f = ph.Frame(c, (1.4, 2.4), (-4, 5), box=(1.5, 1.05, 9.4, 6.7))
    f.axes("1000/T", "\\ln K", "K^{-1}", "", xticks=(1.4, 1.6, 1.8, 2.0, 2.2, 2.4), yticks=range(-4, 6), yticklabels=("−4", "", "−2", "", "0", "", "2", "", "4", ""))
    c.segment(f(1.4, 0), f(2.4, 0), width=0.7)
    for name, (u, y, s), colour in (("A", (1.6, -1.0, 6), LEAF), ("B", (1.9, 0.5, -8), ROSE), ("C", (1.9, 2.6, 1.2), SKY)):
        pts = [(1.4 + k / 100, y + s * (1.4 + k / 100 - u)) for k in range(101)]
        pts = [q for q in pts if -4 <= q[1] <= 5]
        c.path([f(*q) for q in pts], color=colour, width=1.9)
        words(c, f(*pts[-1]), name, pos="right", color=colour, gap=5)
    for q in ((1.6, -1.0), (2.1, 2.0)):
        dot(c, f(*q), LEAF)
