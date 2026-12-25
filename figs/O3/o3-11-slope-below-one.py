"""O3, Chapter 11, fig:ipr-slope-below-one. 2-Bromopropane and tert-butyl bromide at 55 °C against Y."""

from _o3_11 import INKS, ISO_55, STRUT, TERT_55, dots, graph, line, page, words
from chb.figlib import FULL, figure


@figure("o3-11-slope-below-one", size=(FULL, 2.6), kind="graph",
        alt="Two sets of points that meet at zero. The two points of tert-butyl bromide give a line with the slope 0.92. The three points of 2-bromopropane give a flatter line, with 0.57 on the left of zero and 0.40 on the right of it.")
def views(c):
    page(c, FULL, 2.6)
    f = graph(c, (1.7, 1.35, 9.6, 5.5), (-2.5, 1.5), (-2, 1), "ionising power $Y$", r"$\lg(k/k_0)$ at 55 °C", range(-2, 2), range(-2, 2))
    a, b = line(TERT_55), line(ISO_55)
    f.curve(([x for x, _ in a], [y for _, y in a]), color=INKS[1], width=1.4, dash="dashed")
    f.curve(([x for x, _ in b], [y for _, y in b]), color=INKS[3], width=1.4)
    dots(c, f, *zip(*a, strict=True), INKS[1], hollow=True)
    dots(c, f, *zip(*b, strict=True), INKS[3])
    words(c, *f(-0.82, -1.05), "slope 0.92,", INKS[1])
    c.text(tuple(f(-1.15, -0.42)), STRUT + "slope 0.57", pos="left", gap=0, color=INKS[3])
    c.text(tuple(f(0.75, 0.5)), STRUT + "slope 0.40", pos="left", gap=0, color=INKS[3])
    words(c, 9.95, f(0, 0.451)[1], "2-bromopropane", INKS[3])
    words(c, *f(-0.82, -1.4), r"\textit{tert}-butyl bromide", INKS[1])
