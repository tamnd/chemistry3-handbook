"""S15, Chapter 7, fig:run-start-change-end. The table with the start, the change and the end, for the ammonia."""

from _s15 import COUNTS, MARK, STRUT, page, runs_out, table
from _s15_06 import eq, write
from _s15_07 import MASS, run

from chb.figlib import FULL, figure

HAVE = {"N2": 28.0 / MASS["N2"], "H2": 3.00 / MASS["H2"]}
_, MADE, LEFT, K = run({"N2": 1, "H2": 3}, {"NH3": 2}, HAVE)
ROWS = [["start", f"{HAVE['N2']:.3f}", f"{HAVE['H2']:.3f}", "0"],
        ["change", f"${{-}}{K:.3f}$", f"${{-}}{3 * K:.3f}$", f"${{+}}{2 * K:.3f}$"],
        ["end", f"{LEFT['N2']:.3f}", "0", f"{MADE['NH3']:.3f}"]]
assert [r[1:] for r in ROWS] == [["0.999", "1.488", "0"], ["${-}0.496$", "${-}1.488$", "${+}0.992$"], ["0.503", "0", "0.992"]]


@figure("s15-07-start-change-end", size=(FULL, 2.1), kind="drawing",
        alt="The equation N2 plus 3 H2 to 2 NH3, and a table in mol. Start: 0.999, 1.488 and 0. Change: minus 0.496, minus 1.488 and plus 0.992. End: 0.503, 0 and 0.992. The 0 of the hydrogen has a dashed border.")
def f(c):
    page(c, FULL, 2.1)
    write(c, 6.73, 4.85, eq("N2 + 3 H2 -> 2 NH3"), "Large")
    table(c, 0.5, 4.2, [3.1, 3.1, 3.1, 3.1], ROWS, heads=["in mol", r"N$_2$", r"H$_2$", r"NH$_3$"], high=0.95, head=0.75, colours=[None, COUNTS, None])
    runs_out(c, 7.6, 0.72, 8.9, 1.43)
    c.text((0.5, 0.25), STRUT + "Only the second line follows the large numbers.", pos="right", color=MARK, gap=0)
