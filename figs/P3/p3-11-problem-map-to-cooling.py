"""P3, Chapter 11, fig:osm-problem-map. Three cups on the map of salt and water, all cooled from 10 to -30 degrees."""

from _p3_11 import EDGE, arrowhead, dot, page, salt_map, words

from chb.figlib import WIDE, figure


@figure("p3-11-problem-map-to-cooling", size=(WIDE, 3.3), aspect="auto", kind="phase-map",
        alt="The map of salt and water with three upright arrows from 9 degrees down to minus 29 degrees. They stand at 5, 23.3 and 25 percent of salt and are marked 1, 2 and 3.")
def three(c):
    page(c, WIDE, 3.3)
    f = salt_map(c, (1.3, 1.25, 10.3, 7.2), names="")
    assert round(EDGE, 1) == 23.3
    for k, w in enumerate((5, EDGE, 25)):
        arrowhead(c, tuple(f(w, 9)), tuple(f(w, -29)), "ink", 1.6)
        dot(c, f(w, 9), "ink", 0.09)
        words(c, f(w, 9)[0] + (-0.27 if k < 2 else 0.27), f(w, 7.2)[1], str(k + 1), size="normalsize")
