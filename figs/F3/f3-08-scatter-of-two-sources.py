"""F3, Chapter 8, fig:two-scatter-of-two-sources. Three standard deviations as bars."""

from _f3_08 import AIR, COMPOUNDS, FROM_AIR, FROM_NO, FROM_OTHERS, MADE, deviation

from chb.figlib import MAIN, figure, tint
from chb.figlib import physics as ph

assert f"{1000 * deviation(COMPOUNDS):.1f}" == "1.4"


@figure("f3-08-scatter-of-two-sources", size=(MAIN, 1.6), aspect="auto", kind="graph",
        alt="Three bars. The standard deviation of the four fillings from nitric oxide is 1.8 milligrams, that of the four "
            "fillings from two other compounds is 0.4 milligrams, and that of the seven fillings from air is 0.14 milligrams.")
def scatter_of_two_sources(c):
    f = ph.Frame(c, (-1.0, 2.2), (0, 3.5))
    for y, v, colour, words in ((2.8, FROM_NO, MADE, "from nitric oxide"), (1.7, FROM_OTHERS, MADE, "from two other compounds"),
                                (0.6, FROM_AIR, AIR, "from air")):
        s = 1000 * deviation(v)
        c.polygon([f(0, y - 0.32), f(s, y - 0.32), f(s, y + 0.32), f(0, y + 0.32)], fill=tint(colour, 0.15), color=colour, width=0.4)
        c.text(f(0, y), words, pos="left", color=colour)
        c.text(f(s, y), f"{s:.2f} mg" if s < 0.3 else f"{s:.1f} mg", pos="right", color=colour)
    c.path([f(0, 0), f(0, 3.4)], width=0.8)
