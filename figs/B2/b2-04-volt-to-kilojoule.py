"""B2, Chapter 4, fig:nad-volt-to-kilojoule. Two straight lines from a step in volts to kJ/mol."""

from _b2_04 import ELECTRON, GREY, LADDER, F, Plot, page
from chb.figlib import FULL, figure

H = 2.7


@figure("b2-04-volt-to-kilojoule", size=(FULL, H), kind="graph",
        alt="Two straight lines from zero: one for two electrons, 193 kilojoules per mole for one volt, and a flatter one for one electron. On the "
            "line for two electrons are three marks: from NADH to pyruvate, 0.13 volt and 25; from succinate to oxygen, 0.79 volt and 152; from NADH "
            "to oxygen, 1.14 volts and 220.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.5, 1.15, 12.9, 6.0), (0, 1.2), (0, 250))
    p.axes([k / 5 for k in range(7)], range(0, 251, 50), r"step $\Delta E^{\circ\prime}$ in V", r"worth in kJ/mol", grid=True)
    for n, ink in ((2, ELECTRON), (1, GREY)):
        p.points((0, 1.2), (0, n * F * 1.2), ink, 1.6)
    marks = [("pyruvate / lactate", "NAD+ / NADH", "NADH to pyruvate", (0.37, 13)),
             ("O2 / H2O", "fumarate / succinate", "succinate to oxygen", (0.77, 185)),
             ("O2 / H2O", "NAD+ / NADH", "NADH to oxygen", (1.12, 238))]
    for low, high, words, (x, y) in marks:
        de = LADDER[low][0] - LADDER[high][0]
        dg = 2 * F * de
        p.dots([de], [dg], 2.4, ELECTRON)
        p.text(x, y, f"{words}: {dg:.0f}", pos="right" if x < 0.4 else "left")
    c.segment(p.at(0.145, 23.5), p.at(0.36, 14), color="light", width=0.7)
    p.text(0.52, 122, "two electrons", ELECTRON, "left")
    p.text(0.98, 78, "one electron", "mutedtext", "right")
