"""T6, Chapter 12, Problems. Six runs with and without a partner."""

from _t6 import REAL, page, plot, ring, says, words
from _t6_12 import REACT

from chb.figlib import FULL, figure

H = 2.75


@figure("t6-12-problem-ha-line", size=(FULL, H), kind="graph",
        alt="The flux against the transfer coefficient for six invented runs. Without a partner three rings rise on a straight line through zero: 5.2, 10.4 and 20.8. With a partner three rings lie nearly level at 52, 52 and 53.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.35, 12.4, 5.7), (0, 10), (0, 60), (0, 2, 4, 6, 8, 10), (0, 20, 40, 60), xlabel=r"$k_\mathrm{m}$, $10^{-5}$ m/s", ylabel="flux, µmol/(m² s)", grid=True)
    c.path([at(0, 0), at(9.6, 24.96)], color=REAL, width=1.6, dash="dashed")
    for k, a, b in ((2, 5.2, 52), (4, 10.4, 52), (8, 20.8, 53)):
        ring(c, *at(k, a), colour=REAL)
        ring(c, *at(k, b), colour=REACT)
    words(c, *at(5.6, 9.0), "without a partner", pos="right", colour=REAL)
    words(c, *at(5.6, 45.5), "with a partner", pos="right", colour=REACT)
    says(c, 13.35, 0.2, "invented, the line is a model through zero")
