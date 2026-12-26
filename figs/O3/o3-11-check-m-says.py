"""O3, Chapter 11, fig:ipr-check-m-says. Three invented substances against Y."""

from _o3_11 import INKS, graph, model, page, words
from chb.figlib import FULL, figure


@figure("o3-11-check-m-says", size=(FULL, 2.35), kind="graph",
        alt="Three lines through one point at zero. P is the steepest one, Q is in the middle, and R is nearly flat.")
def views(c):
    page(c, FULL, 2.35)
    f = graph(c, (1.5, 1.35, 10.6, 4.85), (-2, 3), (-2, 3), "ionising power $Y$", r"$\lg(k/k_0)$", range(-2, 4), range(-2, 4))
    for name, m, ink, dash in (("P", 0.95, INKS[0], "solid"), ("Q", 0.60, INKS[1], "dashed"), ("R", 0.20, INKS[3], "dash dot")):
        f.curve(lambda y, m=m: m * y, -2, 3, color=ink, width=1.6, dash=dash)
        words(c, 10.85, f(0, 3 * m)[1], name, ink)
    model(c, 13.3, 0.25)
