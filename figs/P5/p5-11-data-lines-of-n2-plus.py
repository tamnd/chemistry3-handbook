"""P5, Chapter 11, fig:pes-data-lines. The twelve lines of the lab, one row for each state of the ion."""

from _p5 import LOST, STRUT, page, says
from _p5_11 import rows

from chb.figlib import FULL, figure


@figure("p5-11-data-lines-of-n2-plus", size=(FULL, 2.9), kind="spectrum",
        alt="Three rows of four lines on one scale of steps. State X from 15.581 to 16.378 with a first step of 270 millielectronvolts, state A from 16.699 to 17.385 with 232, "
            "state B from 18.751 to 19.616 with 294.")
def twelve(c):
    page(c, FULL, 2.9)

    def x(e):
        return 2.4 + 9.6 * e

    for k, s in enumerate("XAB"):
        y, at = 5.05 - 1.95 * k, [float(r["place_eV"]) for r in rows("lines.csv") if (r["ion"], r["state"]) == ("N2+", s)]
        c.segment((1.9, y), (11.6, y), width=0.9)
        c.text((0.35, y + 0.5), STRUT + f"state {s}", pos="right", gap=0)
        for v, e in enumerate(at):
            c.segment((x(e - at[0]), y), (x(e - at[0]), y + 1.0), color=LOST, width=2.0)
            c.text((x(e - at[0]), y), f"{e:.3f}", pos="below", size="small", gap=2)
        c.arrow((x(0), y + 0.55), (x(at[1] - at[0]), y + 0.55), width=0.9, both=True)
        c.text(((x(0) + x(at[1] - at[0])) / 2, y + 0.58), STRUT + f"{1000 * (at[1] - at[0]):.0f} meV", pos="above", size="small")
    c.text((6.9, 0.2), STRUT + "places in eV, and each row begins at its first line", color="mutedtext")
    says(c, 13.35, 7.0, "calculated from measured constants")
