"""T2, Chapter 9, fig:dst-purity-and-steps. Stages for one, two, three and four nines at both ends."""

from _t2 import says
from _t2_09 import FULL, MOLECULES, UPPER, X_F, Column, least, minimum_stages, graph, page, rect, words

from chb.figlib import figure

NINES = (("90 \\%", 0.9), ("99 \\%", 0.99), ("99.9 \\%", 0.999), ("99.99 \\%", 0.9999))
FEWEST = [minimum_stages(p, 1 - p) for _, p in NINES]
NEEDED = [Column(1.5 * least(1, p)[0], p, 1 - p).n for _, p in NINES]
assert [round(n, 1) for n in FEWEST] == [4.8, 10.0, 15.1, 20.1] and [round(n, 1) for n in NEEDED] == [9.1, 17.6, 25.8, 34.0] and X_F == 0.5


@figure("t2-09-purity-and-steps", size=(FULL, 3.3), kind="graph",
        alt="Pairs of bars for products of 90, 99, 99.9 and 99.99 percent. The fewest stages are 4.8, 10.0, 15.1 and 20.1. At one and a half "
            "times the least reflux they are 9.1, 17.6, 25.8 and 34.0. Each pair stands higher than the last by the same step.")
def views(c):
    page(c, FULL, 3.3)
    g = graph(c, (1.5, 1.5, 9.3, 7.2), (0, 4), (0, 38), [], [0, 10, 20, 30], "", "stages")
    for i, ((name, _), a, b) in enumerate(zip(NINES, FEWEST, NEEDED, strict=True)):
        rect(c, *g(i + 0.14, 0), *g(i + 0.48, a), colour=UPPER, fill=UPPER, k=0.6)
        rect(c, *g(i + 0.52, 0), *g(i + 0.86, b), colour=MOLECULES, fill=MOLECULES, k=0.55)
        words(c, g(i + 0.31, a)[0], g(0, a)[1] + 0.25, f"{a:.1f}")
        words(c, g(i + 0.69, b)[0], g(0, b)[1] + 0.25, f"{b:.1f}")
        words(c, g(i + 0.5, 0)[0], 1.15, name)
    words(c, 5.4, 0.55, "purity of the top product, and of the bottom product as well")
    for v, ink, t in ((5.8, MOLECULES, ["at 1.5 times the", "least reflux"]), (4.3, UPPER, ["fewest, when all", "comes back"])):
        rect(c, 9.9, v - 0.2, 10.3, v + 0.2, colour=ink, fill=ink, k=0.58)
        words(c, 10.5, v, t, pos="right")
    says(c, 13.2, 7.7, "computed")
