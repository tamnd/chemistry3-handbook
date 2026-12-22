"""F3, Chapter 8, fig:two-scatter-of-two-sources. Two standard deviations as bars."""

from _f3_08 import AIR, COMPOUNDS, FROM_AIR, MADE, deviation

from chb.figlib import MAIN, figure
from chb.figlib import physics as ph


@figure("f3-08-scatter-of-two-sources", size=(MAIN, 1.3), aspect="auto", kind="graph",
        alt="Two bars. The standard deviation of the fillings from compounds is 1.38 milligrams, that of the fillings from air is "
            "0.14 milligrams, a tenth of it.")
def scatter_of_two_sources(c):
    f = ph.Frame(c, (-0.62, 1.7), (0, 2.4))
    for y, v, colour, words in ((1.7, COMPOUNDS, MADE, "from compounds"), (0.6, FROM_AIR, AIR, "from air")):
        s = 1000 * deviation(v)
        c.polygon([f(0, y - 0.32), f(s, y - 0.32), f(s, y + 0.32), f(0, y + 0.32)], fill=colour, color=colour, width=0.4)
        c.text(f(0, y), words, pos="left", color=colour)
        c.text(f(s, y), f"{s:.2f} mg", pos="right", color=colour)
    c.path([f(0, 0), f(0, 2.3)], width=0.8)
