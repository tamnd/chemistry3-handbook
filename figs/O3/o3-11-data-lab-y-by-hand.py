"""O3, Chapter 11, fig:ipr-data-lab-y-by-hand. The three halides against Y, as the data lab asks for it."""

from _o3_11 import INKS, ISO_55, ORDER, TERT_25, Y, dots, graph, line, page, words
from chb.figlib import FULL, figure


@figure("o3-11-data-lab-y-by-hand", size=(FULL, 2.85), kind="graph",
        alt="A graph of the logarithm of k over k zero against Y. A thin line has the slope 1, and seven full points of the chloride lie on it. The two rings of tert-butyl bromide lie nearly on it. The three rings of 2-bromopropane lie on a flatter line that bends at zero.")
def views(c):
    page(c, FULL, 2.85)
    f = graph(c, (1.6, 1.35, 9.8, 6.1), (-2.5, 2.5), (-2.5, 2.5), "ionising power $Y$", r"$\lg(k/k_0)$", range(-2, 3), range(-2, 3))
    f.curve(lambda y: y, -2.3, 2.4, color=INKS[0], width=0.8)
    dots(c, f, [Y[p] for p in ORDER[:-1]], [Y[p] for p in ORDER[:-1]], INKS[0])
    b = line(ISO_55)
    f.curve(([x for x, _ in b], [y for _, y in b]), color=INKS[3], width=1.3, dash="dashed")
    dots(c, f, *zip(*b, strict=True), INKS[3], r=0.11, hollow=True)
    x, y = line(TERT_25)[0]
    dots(c, f, [x], [y], INKS[1], r=0.13, hollow=True)
    words(c, 10.05, f(0, 2.14)[1], r"\textit{tert}-butyl", INKS[0])
    words(c, 10.05, f(0, 2.14)[1] - 0.42, "chloride, slope 1", INKS[0])
    words(c, 10.05, f(0, 0.451)[1], "2-bromopropane,", INKS[3])
    words(c, 10.05, f(0, 0.451)[1] - 0.42, "slopes 0.57 and 0.40", INKS[3])
    words(c, f(x, 0)[0] + 0.3, f(0, y)[1] - 0.1, r"\textit{tert}-butyl bromide, slope 0.97", INKS[1])
