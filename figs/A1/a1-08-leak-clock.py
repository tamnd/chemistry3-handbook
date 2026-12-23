"""A1, Chapter 8, fig:rdx-leak-clock. The two errors of an open flask, minute by minute, and those of a closed one. The numbers are invented."""

import numpy as np
from _a1_08 import ANALYTE, STRUT, WRONG, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.6
T = np.linspace(0, 30, 121)
OUT = -2.4 * (1 - np.exp(-T / 9))         # percent: the iodine that has left, fast at first
IN = 0.0042 * T ** 2                      # percent: the iodine that the air has made, slow at first
SUM = OUT + IN
assert abs(IN[40]) < abs(OUT[40]) and abs(IN[-1]) > abs(OUT[-1]) and SUM[40] < 0 < SUM[-1]


@figure("a1-08-leak-clock", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two graphs of the error in percent against minutes. In the open flask the loss of iodine is the larger error at first and the gain from the air is "
            "the larger one after 24 minutes; their sum falls below zero and then climbs above it. In the closed flask all errors stay near zero.")
def clock(c):
    page(c, FULL, H)
    for x0, head, k in ((1.2, "open flask", 1.0), (7.75, "closed flask", 0.06)):
        f = ph.Frame(c, (0, 32), (-3.4, 4.4), box=(x0, 1.15, x0 + 5.2, 5.6))
        f.axes("", "", "", "", xticks=(0, 10, 20, 30), yticks=(-2, 0, 2, 4), xat=-3.4, yticklabels=["$-2$", "0", "2", "4"] if k == 1 else ["", "", "", ""])
        c.segment(f(0, 0), f(32, 0), color="muted", width=0.9)
        c.text((x0 + 2.6, 5.95), STRUT + head)
        c.text((x0 + 2.6, 0.33), STRUT + "minutes")
        for y, colour, dash in ((OUT, WRONG, "dashed"), (IN, ANALYTE, "dashed"), (SUM, "ink", "solid")):
            f.curve((T, k * y), color=colour, width=2.0 if dash == "solid" else 1.4, dash=dash)
        if k == 1:
            c.text(f(18.5, 3.0), STRUT + "air comes in", pos="left", color=ANALYTE)
            c.text(f(21, -2.85), STRUT + "iodine leaves", color=WRONG)
            c.text(f(24.5, 0.62), STRUT + "both", pos="left")
        else:
            c.text(f(16, 0.2), STRUT + "nearly nothing", pos="above", gap=5)
    c.text((0.25, 6.3), STRUT + "error, \\%", pos="right")
