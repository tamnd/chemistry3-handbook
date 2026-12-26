"""T2, Chapter 5, fig:cnv-thinner-with-speed. The film for heat in a pipe of 25 mm against the speed of the water."""

from _t2 import STILL, WATER, says, words
from _t2_05 import MARK, NU, PIPE, PR, graph, nusselt, page, rect

from chb.figlib import FULL, figure


def film(u):
    """In mm."""
    return 1000 * PIPE / nusselt(u * PIPE / NU, PR["water"])


assert [round(film(u), 2) for u in (0.4, 0.8, 1.6, 3.2)] == [0.36, 0.21, 0.12, 0.07] and round(film(1) / film(2), 1) == 1.7


@figure("t2-05-thinner-with-speed", size=(FULL, 3.0), kind="graph",
        alt="A line that falls and gets flatter: the film against the speed. Four dots at 0.4, 0.8, 1.6 and 3.2 metres per second lie at "
            "0.36, 0.21, 0.12 and 0.07 millimetres. Beside the graph four stripes show the films as thick as they are, enlarged.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.4, 1.5, 8.6, 6.6), (0, 3.5), (0, 0.42), [0, 1, 2, 3], [0, 0.1, 0.2, 0.3, 0.4], "mean speed in m/s", "film in mm")
    c.path([g(u, film(u)) for u in [0.42 - 0.02 + 0.02 * k - 0.035 for k in range(0, 157)]], color=STILL, width=2.0)
    for i, u in enumerate((0.4, 0.8, 1.6, 3.2)):
        c.circle(g(u, film(u)), 0.09, fill=STILL, color="ink", width=0.6, layer=MARK)
        words(c, g(u, 0)[0] + 0.15, g(0, film(u))[1] + 0.32, f"{film(u):.2f}", pos="right" if i < 3 else "center", colour=STILL)
        x = 9.6 + 0.95 * i
        rect(c, x, 2.0, x + 0.75, 2.0 + 10 * film(u), colour=STILL, fill=STILL, k=0.45, width=0.8)
        words(c, x + 0.37, 1.65, f"{u:g}")
    c.segment((9.4, 2.0), (13.2, 2.0), color="ink", width=1.6)
    words(c, 11.4, 1.15, "speed in m/s")
    words(c, 11.4, 6.3, ["the film,", "a hundred times as thick"])
    words(c, 5.6, 5.3, ["twice the speed,", "a film 1.7 times thinner"], colour=WATER)
    says(c, 13.2, 0.35, "computed")
