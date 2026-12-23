"""S15, Chapter 11, fig:bur-corner-again. The H+ in the glass against the volume from the tube, with the corner at 17.5 mL."""

from _s15 import COUNTS, MARK, STRUT, TWO, page
from _s15_11 import BASE, BASE_ML, HPLUS

from chb.figlib import FULL, figure

X0, Y0, SX, SY = 1.5, 1.25, 9.6 / 25, 4.4 / 2


def at(v, n):
    return X0 + SX * v, Y0 + SY * n


@figure("s15-11-corner-again", size=(FULL, 2.7), kind="graph",
        alt="A graph. Across is the volume of NaOH from 0 to 25 mL, upward the amount in mmol from 0 to 2. A line for H+ begins at 1.75 and falls straight to zero at 17.5 mL, and stays at zero. A dashed line for OH- is zero up to this corner and then rises.")
def f(c):
    page(c, FULL, 2.7)
    for v in range(0, 26, 5):
        c.segment(at(v, 0), at(v, 2), color="light", width=0.5)
        c.text((at(v, 0)[0], Y0 - 0.1), str(v), pos="below", gap=1)
    for k in range(5):
        c.segment(at(0, k / 2), at(25, k / 2), color="light", width=0.5)
        c.text((X0 - 0.1, at(0, k / 2)[1]), f"{k / 2:.1f}" if k else "0", pos="left", gap=1)
    c.arrow(at(0, 0), (X0 + 25 * SX + 0.35, Y0), width=1.0)
    c.arrow(at(0, 0), (X0, Y0 + 2 * SY + 0.35), width=1.0)
    c.text((X0 + 12.5 * SX, 0.4), STRUT + "NaOH from the tube, mL")
    c.text((X0 + 0.15, Y0 + 2 * SY + 0.33), "mmol", pos="right")
    c.path([at(0, HPLUS), at(BASE_ML, 0), at(25, 0)], color=COUNTS, width=2.0)
    c.path([at(BASE_ML, 0), at(25, (25 - BASE_ML) * BASE)], color=TWO, width=1.6, dash="dashed")
    c.text((at(8.6, 1.25)[0], at(8.6, 1.25)[1]), r"H$^+$ in the glass", pos="right", color=COUNTS)
    c.text((at(25, 0.62)[0] + 0.1, at(25, 0.62)[1] + 0.3), r"OH$^-$", pos="right", color=TWO)
    c.circle(at(BASE_ML, 0), 0.1, n=24, color=MARK, width=1.0, fill=MARK)
    c.arrow((at(BASE_ML, 0)[0], at(0, 0.7)[1]), (at(BASE_ML, 0)[0], Y0 + 0.2), color=MARK, width=1.2)
    c.text((at(BASE_ML, 0)[0], at(0, 0.7)[1] + 0.06), STRUT + "corner: 17.5 mL", pos="above", color=MARK, gap=1)
