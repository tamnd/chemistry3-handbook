"""T2, Chapter 5, fig:cnv-check-film. Three walls with films of 0.8, 0.2 and 1.6 mm, for a check question."""

from _t2 import HEAT, STILL, WATER, says, words
from _t2_05 import BACK, graph, math, page, rect

from chb.figlib import FULL, figure

FILMS = (("A", 0.8), ("B", 0.2), ("C", 1.6))


@figure("t2-05-check-film", size=(FULL, 2.55), kind="graph",
        alt="Three small graphs with the names A, B and C. Each line starts 10 degrees above the water at the wall. In A it falls over "
            "about one millimetre, in B at once, and in C over more than two millimetres.")
def views(c):
    page(c, FULL, 2.55)
    for i, (name, film) in enumerate(FILMS):
        x = 1.35 + 4.2 * i
        g = graph(c, (x, 1.5, x + 3.1, 5.1), (0, 3), (0, 11), [0, 1, 2, 3], [0, 5, 10], "distance in mm", "°C above the water" if i == 0 else "", low=0.8)
        rect(c, x, 1.5, x + 3.1, 5.1, colour=None, fill=WATER, k=0.92, width=0, layer=BACK)
        c.path([g(s, 10 * math.exp(-s / film)) for s in [k * 0.03 for k in range(101)]], color=HEAT, width=2.0)
        c.segment((x, 1.5), (x, 5.1), color=STILL, width=3.0)
        words(c, x + 2.4, 4.5, f"wall {name}")
    says(c, 13.2, 0.25, "invented")
