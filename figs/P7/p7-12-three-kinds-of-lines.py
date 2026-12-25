"""P7, Chapter 12, fig:pou-three-kinds-of-lines. What crosses gives the direction of the border."""

from _p7 import page
from _p7_14 import words

from chb.figlib import FULL, MARK, figure


@figure("p7-12-three-kinds-of-lines", size=(FULL, 2.35), kind="map",
        alt="A table with three rows. Only electrons cross: a level line, as Fe2+ and iron. Only hydrogen ions: an upright line, as Fe2O3 and Fe3+. Both: a line that leans down to the right, as "
            "Fe2O3 and Fe2+.")
def kinds(c):
    page(c, FULL, 2.35)
    top, step = 5.45, 1.4
    words(c, (0.3, 4.3, 7.3), ("What crosses", "The line", "An example"),
          (("only electrons", "", r"$\mathrm{Fe^{2+} + 2\,e^- \rightarrow Fe}$"),
           (r"only $\mathrm{H^+}$", "", r"$\mathrm{Fe_2O_3 + 6\,H^+ \rightarrow 2\,Fe^{3+} + 3\,H_2O}$"),
           ("both", "", (r"$\mathrm{Fe_2O_3 + 6\,H^+ + 2\,e^-}$", r"$\mathrm{\rightarrow 2\,Fe^{2+} + 3\,H_2O}$"))), top, step, 13.2, two=0.48)
    for k in range(3):
        y = top - 0.32 - step * (k + 0.5)
        x0, x1, y0, y1 = 4.4, 6.0, y - 0.48, y + 0.48
        c.path([(x0, y1), (x0, y0), (x1, y0)], width=0.7, color="muted")
        p, q = (((x0, y), (x1, y)), ((5.2, y0), (5.2, y1)), ((x0 + 0.2, y1), (x1 - 0.2, y0 + 0.08)))[k]
        c.segment(p, q, width=1.9, color="accent", layer=MARK)
