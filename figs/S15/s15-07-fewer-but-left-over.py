"""S15, Chapter 7, fig:run-fewer-but-left-over. Three groups of two H2 and one O2, and one O2 with no partner."""

from _s15 import MARK, STRUT, page, runs_out
from _s15_06 import mol

from chb.figlib import FULL, figure


@figure("s15-07-fewer-but-left-over", size=(FULL, 1.75), kind="drawing",
        alt="Four places in a row. Three of them have two molecules of H2 and one of O2 inside a line. In the fourth there is one O2, and the place of two H2 is empty and dashed.")
def f(c):
    page(c, FULL, 1.75)
    for k in range(4):
        x = 0.25 + 3.35 * k
        c.rounded_rect(x, 0.95, x + 2.9, 4.2, 0.2, color=MARK if k < 3 else "muted", width=1.1)
        if k < 3:
            mol(c, x + 0.85, 3.35, "H2", 0.32)
            mol(c, x + 2.05, 3.35, "H2", 0.32)
        else:
            runs_out(c, x + 0.25, 2.85, x + 2.65, 3.85)
        mol(c, x + 1.45, 1.85, "O2", 0.32)
        c.text((x + 1.45, 0.5), STRUT + (f"group {k + 1}" if k < 3 else "no partner"), color=MARK if k < 3 else "ink")
