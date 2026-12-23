"""P3, Chapter 12, fig:ext-misconception-uphill-is-never. The two ends, and the road between them."""

from _p3_12 import BAD, GIBBS, LEFT, RIGHT, bottom, cross, dot, page, ph, valley, words

from chb.figlib import FULL, figure

COLOURS = "real"
X = bottom(5)
assert round(X, 3) == 0.117


@figure("p3-12-misconception-uphill-is-never", size=(FULL, 2.6), kind="graph",
        alt="On the left two levels, A at 0 and B at plus 5 kJ, with an arrow up and a cross: the judgement never. On the right the road from A to B "
            "with a small dip that is lowest at 12 percent of B. From A the first step goes down.")
def uphill(c):
    page(c, FULL, 2.6)
    y0, y1 = 1.85, 5.0
    c.segment((0.8, y0), (2.5, y0), color=LEFT, width=2.2)
    c.segment((3.1, y1), (4.8, y1), color=RIGHT, width=2.2)
    words(c, (1.65, y0), "A", pos="below", color=LEFT, gap=4)
    words(c, (3.95, y1), "B", pos="above", color=RIGHT, gap=4)
    c.arrow((2.8, y0), (2.8, y1), color=GIBBS, width=1.3)
    words(c, (2.95, 3.3), "+5 kJ", pos="right", color=GIBBS, gap=1)
    words(c, (2.8, 6.25), "two ends: “never”", color=BAD)
    cross(c, (0.95, 6.2), r=0.2)
    c.segment((5.7, 0.5), (5.7, 6.4), color="light", width=0.9)
    f = ph.Frame(c, (0, 1), (-1, 5), box=(7.2, 1.0, 12.3, 5.7))
    f.axes("x", "G_\\mathrm{sys}", "", "kJ", xticks=(0, 0.5, 1), yticks=range(-1, 6), yticklabels=("−1", "0", "", "", "", "", "5"))
    c.segment(f(0, 0), f(1, 0), width=0.7)
    f.curve(lambda x: valley(x, 5), 0, 1, color=GIBBS, width=1.9, n=300)
    dot(c, f(X, valley(X, 5)), r=0.11)
    words(c, f(X, valley(X, 5)), "12 \\% of B", pos="below right", gap=4)
    words(c, f(0.42, 4.2), "the road", color=GIBBS)
