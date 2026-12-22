"""P1, Chapter 2, fig:mol-problem-boxes. Three boxes of one size with three gases; one box has a molecule too few."""

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

BOXES = (("(a)", {"N2": 6}), ("(b)", {"O2": 4, "H2": 2}), ("(c)", {"CO2": 5}))


@figure("p1-02-problem-boxes", size=(FULL, 1.95), panels=3, kind="particles",
        alt="Three boxes of one size. The first has six molecules of nitrogen, two atoms each. The second has four "
            "molecules of oxygen and two of hydrogen. The third has five molecules of carbon dioxide, three atoms each.")
def boxes(*panels):
    for k, (c, (_, what)) in enumerate(zip(panels, BOXES, strict=True)):
        ch.fill(c, ch.box(c, 0, 0, 10, 9), what, r=0.62, seed=11 + k)
