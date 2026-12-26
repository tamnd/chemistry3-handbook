"""A3, Chapter 11: old and new electrode."""

from _a3_11 import (
    ANALYTE,
    DISTURB,
    GREY,
    RIGHT,
    WRONG,
    Graph,
    lines,
    model,
    nernst,
    page,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-11-old-and-new-electrode", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Three lines of voltage against pH that meet at pH 7. The new stick has the steepest line, one with 95 percent lies a "
            "little below it, and one with 85 percent is flatter. At pH 3.1 they give 231, 219 and 196 millivolts.")
def old_and_new_electrode(c):
    page(c, FULL, 2.7)
    g = Graph(c, (2, 10), (-200, 320), (1.7, 1.3, 9.2, 4.7), [2, 4, 6, 8, 10], [-100, 0, 100, 200, 300], "pH", "voltage, mV")
    c.segment(g(2, 0), g(10, 0), color=GREY, width=0.7, dash="dashed")
    c.segment(g(3.1, -200), g(3.1, 300), color=DISTURB, width=1.0, dash="dashed")
    words(c, g(3.1, 0)[0] + 0.12, g(2, -165)[1], "lemonade, 3.10", DISTURB, "right")
    model(c, 13.2, 1.7)
    for k, (q, ink, dash) in enumerate(((1, ANALYTE, "solid"), (0.95, RIGHT, "dashed"), (0.85, WRONG, "dotted"))):
        s = q * nernst()
        c.segment(g(2, 5 * s), g(10, -3 * s), color=ink, width=1.7, dash=dash)
        y = 5.95 - 1.0 * k
        c.segment((9.0, y), (9.8, y), color=ink, width=1.7, dash=dash)
        lines(c, 9.95, y + 0.05, [f"{100 * q:.0f} % of the slope,", f"lemonade {3.9 * s:.0f} mV"], ink, "right")
