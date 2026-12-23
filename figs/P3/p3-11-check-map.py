"""P3, Chapter 11, fig:osm-check-map. The map of salt and water without names, with four dots."""

from _p3_11 import dot, page, salt_map, words

from chb.figlib import WIDE, figure


@figure("p3-11-check-map", size=(WIDE, 3.2), aspect="auto", kind="phase-map",
        alt="The map of salt and water with four dots. A at 5 percent and 0 degrees, B at 10 percent and minus 15 degrees, C at 28 percent and minus 10 degrees, D at 15 percent and minus 25 degrees.")
def check(c):
    page(c, WIDE, 3.2)
    f = salt_map(c, (1.3, 1.25, 10.3, 7.2), names="")
    for name, w, t in (("A", 5, 0), ("B", 10, -15), ("C", 28, -10), ("D", 15, -25)):
        dot(c, f(w, t), "ink", 0.1)
        words(c, f(w, t)[0] + 0.32, f(w, t)[1] + 0.25, name, size="normalsize")
