"""P7, Chapter 14, fig:abs-round-trip. The cycle as a ladder."""

from _p7 import STRUT, page
from _p7_14 import ABS, EV, HIGH, ION, LEFT, SKIN, SPLIT, rung, say

from chb.figlib import FULL, figure

END = LEFT["skin"]
assert [round(v, 1) for v in (SPLIT, ION, SKIN, END)] == [203.3, 1313.8, -1088.4, 428.7] and round(END / EV, 2) == ABS


@figure("p7-14-round-trip", size=(FULL, 3.4), kind="graph",
        alt="Four levels in kilojoules for one mole. Half a mole of hydrogen gas is at zero. Atoms are at 203. A proton and an electron, both outside, are at 1517. The proton in water with the electron outside is at 429. "
            "The last arrow leads back to zero, with the electron in the platinum.")
def trip(c):
    page(c, FULL, 3.4)

    def y(e):
        return 1.0 + 6.1 * e / 1600

    levels = ((0.4, 3.0, 0), (3.5, 6.0, SPLIT), (6.5, 9.3, HIGH), (9.8, 12.9, END))
    for x0, x1, e in levels:
        rung(c, x0, x1, y(e))
    c.segment((3.0, y(0)), (12.9, y(0)), width=0.7, dash="dotted")
    c.text((1.7, y(0) - 0.32), STRUT + r"$\frac12$ $\mathrm{H_2}$ gas")
    c.text((4.75, y(SPLIT) + 0.34), STRUT + "atoms H")
    c.text((7.9, y(HIGH) + 0.34), STRUT + r"$\mathrm{H^+}$ and $\mathrm{e^-}$ outside")
    c.text((11.35, y(END) + 0.34), STRUT + r"$\mathrm{H^+}$ in water, $\mathrm{e^-}$ outside")
    c.arrow((3.25, y(0)), (3.25, y(SPLIT)), width=1.3)
    say(c, (3.25, y(SPLIT) + 0.1), "split: +203.3", pos="above left", gap=1)
    c.arrow((6.25, y(SPLIT)), (6.25, y(HIGH)), width=1.3)
    say(c, (6.25, y(900)), "tear off the electron:", pos="left", gap=5)
    say(c, (6.25, y(900) - 0.45), "+1313.8", pos="left", gap=5)
    c.arrow((9.55, y(HIGH)), (9.55, y(END)), width=1.3)
    say(c, (9.55, y(1050)), "into the water:", gap=5)
    say(c, (9.55, y(1050) - 0.45), "−1088.4", gap=5)
    c.arrow((11.3, y(0)), (11.3, y(END)), width=1.6, color="accent", both=True)
    say(c, (11.3, y(215)), "428.7", gap=5, color="accent")
    say(c, (11.3, y(215)), "4.44 V", pos="left", gap=5, color="accent")
    c.text((11.35, y(0) - 0.32), STRUT + "electron in the platinum")
