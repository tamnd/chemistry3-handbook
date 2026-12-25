"""O3, Chapter 2: check which ring."""

from _o3_02 import strain
from _o3_02_draw import FULL, page, axes, bar, LARGE_RING, OUT, words, figure


@figure("o3-02-check-which-ring", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Four bars above a line at 658.6 kilojoules per mole, the heat of a free CH2 group. Bar A stands 38.5 above the "
            "line, B 27.4, C 0.2 and D 5.2.")
def check_which_ring(c):
    page(c, FULL, 2.4)
    at = axes(c, (2.6, 12.0, 0.95, 5.2), (0, 4), (650, 705), [], [660, 670, 680, 690, 700], "", "heat for one group, kJ/mol")
    FREE_ONE = 658.6
    for k, (n, v) in enumerate((("A", strain(3) / 3), ("B", strain(4) / 4), ("C", strain(6) / 6), ("D", 5.2))):
        (x0, y0), (x1, y1) = at(k + 0.25, FREE_ONE), at(k + 0.75, FREE_ONE + v)
        bar(c, x0, x1, y0, y1, LARGE_RING, f"+{v:.1f}")
        words(c, (x0 + x1) / 2, 0.55, r"\textbf{" + n + "}")
    c.segment(at(0, FREE_ONE), at(4.05, FREE_ONE), color=OUT, width=1.3, dash="dashed")
    words(c, 12.15, at(0, FREE_ONE)[1], "free", OUT, pos="right")
