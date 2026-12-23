"""S15, Chapter 7, fig:run-before-and-after-box. Six H2 and four O2, and then six H2O and one O2."""

from _s15 import MARK, STRUT, page, runs_out
from _s15_06 import crowd, eq, write

from chb.figlib import FULL, figure

eq("6 H2 + 4 O2 -> 6 H2O + O2")


@figure("s15-07-before-and-after-box", size=(FULL, 2.35), kind="drawing",
        alt="Left, before: a box with six molecules of H2 and four of O2. Right, after: a box with six molecules of H2O and one of O2. Under the second box: H2 with a dashed border and the number 0.")
def f(c):
    page(c, FULL, 2.35)
    crowd(c, 0.2, 1.25, 6.0, 5.2, {"H2": 6, "O2": 4}, r=0.27, seed=5)
    crowd(c, 7.4, 1.25, 13.2, 5.2, {"H2O": 6, "O2": 1}, r=0.27, seed=4)
    c.arrow((6.2, 3.2), (7.2, 3.2), color=MARK, width=1.6)
    c.text((3.1, 5.55), "before")
    c.text((10.3, 5.55), "after")
    write(c, 3.1, 0.65, r"6\,\mathrm{H_2} \quad 4\,\mathrm{O_2}", "")
    write(c, 9.6, 0.65, r"6\,\mathrm{H_2O} \quad 1\,\mathrm{O_2}", "")
    c.text((12.2, 0.65), STRUT + r"0 H$_2$")
    runs_out(c, 11.6, 0.33, 12.8, 0.97)
