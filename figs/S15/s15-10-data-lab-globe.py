"""S15, Chapter 10, fig:lit-data-lab-globe. The seven fillings and their mean."""

from _s15 import MARK, STRUT, page
from _s15_10 import words

from chb.figlib import FULL, figure

from chb.figlib import physics as ph

RUNS = ((0, 2.37686), (2, 2.37651), (6, 2.37653), (11, 2.37646), (14, 2.37668), (16, 2.37679), (18, 2.37647))      # days after 27 September, g
mean = sum(m for _, m in RUNS) / 7
assert round(mean, 5) == 2.37661


@figure("s15-10-data-lab-globe", size=(0.95 * FULL, 2.35), kind="graph",
        alt="Seven points for the mass of the air in the globe, from 27 September to 15 October 1892, between 2.37646 g and 2.37686 g. A line shows the mean, 2.37661 g. The axis goes from 2.3761 g to 2.3770 g.")
def draw(c):
    page(c, 0.95 * FULL, 2.35)
    f = ph.Frame(c, (-1, 20), (0, 0.9), box=(2.3, 1.2, 12.2, 5.4))
    f.axes("", r"\text{Mass (g)}", "", "", xticks=(), yticks=())
    for i in (1, 3, 5, 7, 9):
        c.text((2.15, f(0, 0.1 * i)[1]), STRUT + f"{2.3761 + 0.0001 * i:.4f}", pos="left", gap=0, size="footnotesize")
        c.segment((2.22, f(0, 0.1 * i)[1]), (2.3, f(0, 0.1 * i)[1]), width=0.7)
    y = lambda m: (m - 2.3761) * 1000
    c.path([f(-1, y(mean)), f(20, y(mean))], color=MARK, width=1.1, dash="dashed")
    c.text(f(8.2, y(mean) + 0.02), STRUT + "mean 2.37661 g", pos="above", color=MARK)
    for d, m in RUNS:
        c.circle(f(d, y(m)), 0.09, color="ink", fill="ink", width=0.5)
    for d, t in ((0, "27 Sep"), (6, "3 Oct"), (11, "8 Oct"), (18, "15 Oct")):
        c.segment((f(d, 0)[0], 1.2), (f(d, 0)[0], 1.1), width=0.7)
        words(c, f(d, 0)[0], 0.8, t)
    words(c, 7.25, 0.3, "Day in 1892")
