"""A2, Chapter 10, fig:crs-two-spots. The row of D in the measured HSQC map, and the end of the molecule."""

from _a2_10 import CARBON, FULL, HSQC, PROTON, STRUT, Axis, figure, frame, lines, page
from chb.figlib import elements


@figure("a2-10-two-spots-one-carbon", size=(FULL, 2.6), aspect="auto", kind="spectrum",
        alt="Left a cut from the measured HSQC map of linalool: at the carbon shift 111.6 stand two groups of lines, at 5.22 and at "
            "5.07 ppm, and nothing between them. Right the end CH=CH2 of the molecule with all atoms: b points away from the side "
            "of the hydrogen atom a, and d is on the same side as a. Both sit on the carbon atom D.")
def two_spots(c):
    page(c, FULL, 2.6)
    across, down = Axis([(5.32, 4.96, 1.3, 7.0)]), Axis([(109, 114, 5.5, 1.35)])
    frame(c, across, down, (5.3, 5.2, 5.1, 5), (110, 112, 114))
    y = down.at(111.7)
    c.segment((1.3, y), (7.0, y), color=CARBON, width=0.9, dash="dashed")
    lines(c, "1138-hsqc", across, down, (15, 30, 60, 120, 240), HSQC, 0.8)
    c.segment((1.22, y), (0.85, y), color=CARBON, width=1.8)
    c.text((0.6, y), STRUT + "D", color=CARBON)
    c.text((across.at(5.22), 5.85), STRUT + "b, 5.22", color=PROTON)
    c.text((across.at(5.07), 5.85), STRUT + "d, 5.07", color=PROTON)
    c.fixed = 1.0
    p = {"A": (9.95, 2.75), "D": (11.55, 3.55), "a": (9.95, 1.3), "b": (11.55, 5.0), "d": (12.8, 2.8), "E": (8.75, 3.5)}
    for q, r in (("A", "a"), ("D", "b"), ("D", "d"), ("A", "E")):
        c.segment(p[q], p[r], color="ink", width=2.2)
    for s in (-0.07, 0.07):
        c.segment((9.95 - 0.45 * s * 2, 2.75 + 0.9 * s), (11.55 - 0.45 * s * 2, 3.55 + 0.9 * s), color="ink", width=1.6)
    for n in "AD":
        elements.atom(c, p[n], "C", 0.4)
    for n in "abd":
        elements.atom(c, p[n], "H", 0.3)
    c.text((8.45, 3.68), STRUT + "E", color=CARBON)
    c.text((9.4, 2.35), STRUT + "A", color=CARBON)
    c.text((12.05, 3.95), STRUT + "D", color=CARBON)
    c.text((9.45, 1.3), STRUT + "a", color=PROTON)
    c.text((12.05, 5.0), STRUT + "b", color=PROTON)
    c.text((12.4, 2.35), STRUT + "d", color=PROTON)
    c.text((11.35, 0.6), STRUT + "D has two different H", color="mutedtext")
