"""P7, Chapter 2, fig:sit-check-where-flat. Four drawings of the potential through a cell; one of them is at rest."""

from _p7 import METAL, WATER, page
from _p7_02 import phases, stairs

from chb.figlib import FULL, figure

LEVELS = {"A": ((0.0, 0.3, 0.8), (0.3, 0.8, 1.1)), "B": ((0.0, 0.0, 1.1), (0.0, 1.1, 1.1)),
          "C": ((0.0, 0.6, 1.1), (0.0, 0.6, 1.1)), "D": ((0.0, 0.62, 0.75), (0.3, 0.62, 1.1))}


@figure("p7-02-check-where-flat", size=(FULL, 2.9), kind="graph",
        alt="Four panels, each with metal, liquid and metal. A: one slope from the left end to the right end without a jump. B: flat in "
            "both metals and a slope in the liquid. C: flat in all three parts with a jump at each border. D: a slope in both metals, "
            "flat in the liquid, and a jump at each border.")
def flat(c):
    page(c, FULL, 2.9)
    for k, (name, (left, right)) in enumerate(LEVELS.items()):
        x0, y0 = 1.0 + 6.5 * (k % 2), 3.95 - 3.6 * (k // 2)
        x = [x0 + t for t in (0, 1.6, 3.8, 5.4)]
        phases(c, x, y0, y0 + 3.0, colours=(METAL, WATER, METAL), names=())
        stairs(c, x, y0 + 0.5, 1.9, left, right)
        c.arrow((x0, y0), (x0, y0 + 3.2), width=0.5)
        c.label((x0 - 0.02, y0 + 3.0), r"\varphi", pos="left")
        c.text((x0 - 0.45, y0 + 1.5), r"\textbf{" + name + "}")
