"""B1, Chapter 8, fig:mmk-two-ends. The curve between the line of its start and the line of its end."""

from _b1 import PROTEIN, page
from _b1_03 import graph
from _b1_08 import dot, law, line
from chb.figlib import FULL, figure


@figure("b1-08-straight-start-flat-end", size=(FULL, 2.9), kind="graph",
        alt="Rate against substrate. A slanted dashed line from zero and a level dashed line at the top cross above K M. The curve stays below both and passes K M at half of the height.")
def draw(c):
    page(c, FULL, 2.9)
    at = graph(c, 1.5, 1.35, 11.3, 5.2, (0, 6), (0, 1.2), (), (), r"substrate", "rate", grid=False)
    c.polygon([at(0, 0), at(1, 1), at(6, 1)] + [at(6 - 0.05 * k, law(6 - 0.05 * k)) for k in range(121)], fill="#EEF4F4", color=None)
    c.segment(at(0, 0), at(1.2, 1.2), width=1.2, dash="dashed")
    c.segment(at(0, 1), at(6, 1), width=1.2, dash="dashed")
    line(c, at, law, 0, 6, PROTEIN, 2.4, power=1.6)
    assert abs(law(1) - 0.5) < 1e-12
    c.path([at(0, 0.5), at(1, 0.5)], color="muted", width=0.9, dash="dotted")
    c.path([at(1, 0), at(1, 1)], color="muted", width=0.9, dash="dotted")
    dot(c, at(1, 0.5), "ink", 0.11)
    dot(c, at(1, 1), "ink", 0.1, fill="white")
    c.text(at(1, 0), r"$K_\mathrm{M}$", pos="below", gap=4)
    c.text(at(0, 1), r"$r_\mathrm{max}$", pos="left", gap=4)
    c.text(at(0, 0.5), r"$\frac{1}{2}\,r_\mathrm{max}$", pos="left", gap=4)
    c.text(at(1.28, 1.13), r"$r = (r_\mathrm{max}/K_\mathrm{M})\,[\mathrm{S}]$", pos="right", gap=0)
    c.text(at(5.0, 1), r"$r = r_\mathrm{max}$", pos="above", gap=4)
