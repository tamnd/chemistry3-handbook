"""O3, Chapter 11, fig:ipr-problem-two-substrates. The lines of two invented substances, without their names."""

from _o3_11 import INKS, dots, graph, model, page, words
from chb.figlib import FULL, figure


@figure("o3-11-problem-two-substrates", size=(FULL, 2.6), kind="graph",
        alt="Two rising lines with points against Y from minus 2 to 3. The full points go from minus 6.9 to minus 2.15, the open points from minus 4.9 to minus 3.15. The lines cross between 1 and 2.")
def views(c):
    page(c, FULL, 2.6)
    f = graph(c, (1.6, 1.35, 10.4, 5.45), (-2, 3), (-7, -2), "ionising power $Y$", r"$\lg k$, with $k$ in 1/s", range(-2, 4), range(-7, -1))
    for b, m, ink, dash, hollow, t in ((-5.0, 0.95, INKS[0], "solid", False, "line 1"), (-4.2, 0.35, INKS[3], "dashed", True, "line 2")):
        f.curve(lambda y, b=b, m=m: b + m * y, -2, 3, color=ink, width=1.3, dash=dash)
        xs = range(-2, 4)
        dots(c, f, xs, [b + m * y for y in xs], ink, hollow=hollow)
        words(c, 10.7, f(0, b + 3 * m)[1], t, ink)
    model(c, 13.3, 0.25)
