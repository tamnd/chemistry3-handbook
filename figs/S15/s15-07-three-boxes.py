"""S15, Chapter 7, fig:run-three-boxes. Three starts with four, seven and four H2 and two, two and five O2, and what they become."""

from _s15 import COUNTS, MARK, STRUT, page
from _s15_06 import group
from _s15_07 import run

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

STARTS = (("it fits", 4, 2), (r"too much H$_2$", 7, 2), (r"too much O$_2$", 4, 5))


@figure("s15-07-three-boxes", size=(FULL, 3.4), kind="drawing",
        alt="Three pairs of boxes, the start above and the end below. First: four H2 and two O2 become four H2O, and nothing is left. Second: seven H2 and two O2 become four H2O, and three H2 are left. "
            "Third: four H2 and five O2 become four H2O, and three O2 are left.")
def f(c):
    page(c, FULL, 3.4)
    for k, (name, h, o) in enumerate(STARTS):
        x = 0.15 + 4.5 * k
        _, made, left, _ = run({"H2": 2, "O2": 1}, {"H2O": 2}, {"H2": h, "O2": o})
        assert made["H2O"] == 4 and sum(left.values()) == (0 if k == 0 else 3)
        c.text((x + 2.05, 8.25), STRUT + name, color=MARK)
        ch.box(c, x, 4.85, x + 4.1, 7.85)
        group(c, x + 1.15, 6.35, "H2", h, 0.23, 2, 0.14, 0.62)
        group(c, x + 3.1, 6.35, "O2", o, 0.23, 1 if o == 2 else 2, 0.1, 0.62)
        c.arrow((x + 2.05, 4.75), (x + 2.05, 4.05), color=MARK, width=1.4)
        ch.box(c, x, 0.95, x + 4.1, 3.95)
        group(c, x + (2.05 if k == 0 else 1.3), 2.45, "H2O", 4, 0.23, 2, 0.14, 0.95)
        if k:
            group(c, x + 3.3, 2.45, "H2" if k == 1 else "O2", 3, 0.23, 1, 0, 0.62)
            c.rounded_rect(x + 2.72, 1.3, x + 3.88, 3.6, 0.1, color=COUNTS, width=0.9)
        c.text((x + 2.05, 0.5), STRUT + ("nothing left over" if k == 0 else r"3 H$_2$ left over" if k == 1 else r"3 O$_2$ left over"))
