"""P7, Chapter 12, fig:pou-summary-map. Two questions, two pictures."""

from _p7 import STRUT, page
from _p7_12 import MARK, countries, current, draw, paper

from chb.figlib import FULL, figure


@figure("p7-12-summary-map", size=(FULL, 3.0), kind="graph",
        alt="Left, under the words Can it happen: the map of iron with its fields. Right, under the words How fast: the rising line of iron and the level line of oxygen with their crossing.")
def summary(c):
    page(c, FULL, 3.0)
    f = paper(c, (1.4, 1.2, 6.5, 5.8), yt=(-1, 0, 1), xt=(0, 7, 14))
    countries(c, f)
    draw(c, f, width=1.1)
    for words, at in ((r"$\mathrm{Fe}$", (4, -0.8)), (r"$\mathrm{Fe^{2+}}$", (3.4, 0)), (r"$\mathrm{Fe_2O_3}$", (9.4, 0.5)), (r"$\mathrm{Fe_3O_4}$", (11, -0.56))):
        c.text(f(*at), words)
    g = current(c, (8.2, 1.2, 13.1, 5.8), xr=(-0.7, 0.1), xt=(-0.6, -0.3, 0))
    c.circle(g.lines(c, right=0.1), 0.13, color="accent", fill="accent", layer=MARK)
    c.text((4.0, 7.2), STRUT + r"\textbf{Can it happen?}")
    c.text((10.6, 7.2), STRUT + r"\textbf{How fast does it go?}")
