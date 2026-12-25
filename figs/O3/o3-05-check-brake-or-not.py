"""O3, Chapter 5, fig:hid-check-brake. Three compounds and one salt."""

from _o3 import STRUT
from _o3_05 import INKS, dots, graph, left, model, page

from chb.figlib import FULL, figure


@figure("o3-05-check-brake-or-not", size=(FULL, 2.15), kind="graph",
        alt="Three sets of points against added chloride from 0 to 0.050 mol per litre. Compound 1 falls to about a third. Compound 2 stays at 1. Compound 3 rises by a few percent.")
def views(c):
    page(c, FULL, 2.15)
    f = graph(c, (1.5, 1.3, 9.6, 4.45), (0, 0.050), (0, 1.2), "added chloride, mol/L", "first slope, without chloride = 1", (0, 0.01, 0.02, 0.03, 0.04, 0.05),
              (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2), ["0", "0.01", "0.02", "0.03", "0.04", "0.05"], ["0", "0.2", "0.4", "0.6", "0.8", "1.0", "1.2"])
    xs = (0, 0.01, 0.02, 0.03, 0.04, 0.05)
    laws = ((lambda x: left(x, 0.025), INKS[0], "solid", "compound 1"), (lambda x: 1.0, INKS[1], "dashed", "compound 2"),
            (lambda x: 1 + 1.6 * x, INKS[2], "dash dot", "compound 3"))
    for (law, ink, dash, words), y in zip(laws, (0.333, 0.95, 1.13), strict=True):
        f.curve(law, 0, 0.05, color=ink, width=1.3, dash=dash)
        dots(c, f, xs, [law(x) for x in xs], ink, hollow=dash != "solid")
        c.text((9.85, f(0, y)[1]), STRUT + words, pos="right", gap=0, color=ink)
    model(c, 13.3, 0.25)
