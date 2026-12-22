"""F1, Chapter 4, fig:slo-tablet-three-views. A fizzy tablet on a scale in three views: the display, the molecules, the rate."""

import math

from _f1_04 import PER_SECOND

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch
from chb.figlib.particles import TOUCH, radius

WATER, TABLET = "#7DB7DE", "#E39A3B"


def hydrogen_carbonate():
    """The balls of HCO3-: three O round one C, and the H on one of the O, bent away as in a real ion."""
    reach = {s: TOUCH * (radius("O") + radius(s)) for s in "CH"}
    balls = [("C", 0.0, 0.0)] + [("O", reach["C"] * math.cos(math.radians(a)), reach["C"] * math.sin(math.radians(a)))
                                 for a in (90, 210, 330)]
    _, x, y = balls[1]
    return [*balls, ("H", x + reach["H"] * math.cos(math.radians(15)), y + reach["H"] * math.sin(math.radians(15)))]


SHAPES = {"HCO3-": hydrogen_carbonate()}


@figure("f1-04-tablet-three-views", size=(FULL, 2.55), panels=3, kind="three-views",
        alt="Three views of a fizzy tablet in water. What you see: a glass with a tablet and bubbles on a kitchen scale, "
            "and the display loses 0.1 grams in 10 seconds. What the particles do: hydrogen carbonate ions and hydrogen "
            "ions meet at the tablet, and carbon dioxide and water leave. What the symbols say: the equation, and the "
            "rate of 1.4 times ten to the 20 molecules of carbon dioxide in each second.")
def tablet_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10)
    see.polygon([(2.4, 3.2), (7.6, 3.2), (7.6, 7.2), (2.4, 7.2)], fill=tint(WATER, 0.6), color="none", width=0)
    see.segment((2.4, 7.2), (7.6, 7.2), width=0.8, color="#4B8DB8")
    see.path([(2.4, 9.0), (2.4, 3.2), (7.6, 3.2), (7.6, 9.0)], width=1.3)
    see.rounded_rect(3.6, 3.35, 6.4, 4.05, 0.2, fill=tint(TABLET, 0.3), width=0.8)
    for x, y, r in ((3.9, 4.6, 0.13), (4.4, 5.3, 0.17), (5.0, 4.5, 0.14), (5.3, 5.9, 0.19), (6.0, 4.8, 0.15), (5.7, 6.7, 0.2),
                    (4.2, 6.4, 0.2), (4.9, 7.5, 0.13), (3.8, 7.6, 0.1), (6.2, 7.55, 0.12)):
        see.circle((x, y), r, fill="white", color="#4B8DB8", width=0.6)
    see.polygon([(1.2, 3.1), (8.8, 3.1), (8.8, 2.6), (1.2, 2.6)], fill=tint("muted", 0.6), color="ink", width=0.8)
    see.polygon([(1.8, 2.6), (8.2, 2.6), (8.8, 0.7), (1.2, 0.7)], fill=tint("muted", 0.85), color="ink", width=0.8)
    see.text((5, 1.62), "0.1 g less in 10 s")
    # the surface of the tablet: two hydrogen carbonate ions and two hydrogen ions become 2 CO2 and 2 H2O
    before, after = {"HCO3-": 2, "H+": 2}, {"CO2": 2, "H2O": 2}
    ch.conserved(before, after)
    do.polygon([(0.2, 0.2), (9.8, 0.2), (9.8, 1.7), (0.2, 1.7)], fill=tint(TABLET, 0.3), color="none", width=0)
    do.text((5, 0.95), "tablet")
    for p, turn in (((2.1, 3.4), 20), ((5.2, 3.6), 100)):
        ch.molecule(do, p, "HCO3-", r=0.55, turn=turn, shapes=SHAPES)
    for p in ((3.7, 2.6), (7.2, 3.0)):
        ch.molecule(do, p, "H+", r=0.55)
    for p, turn in (((2.4, 8.2), 15), ((6.9, 8.4), -20)):
        ch.molecule(do, p, "CO2", r=0.55, turn=turn)
    for p, turn in (((4.6, 6.8), 0), ((8.3, 6.3), 40)):
        ch.molecule(do, p, "H2O", r=0.55, turn=turn)
    do.arrow((1.0, 4.6), (1.0, 7.0), color="muted", width=1.0)
    # the symbols
    assert f"{PER_SECOND:.1e}" == "1.4e+20"
    left, right = ch.equation({"HCO3-": 1, "H+": 1}, {"CO2": 1, "H2O": 1}).split("\\longrightarrow")
    symbols.label((5, 8.6), left, pos="center")
    symbols.label((5, 7.3), "\\longrightarrow" + right, pos="center")
    symbols.label((5, 4.9), r"\frac{0.1\,\mathrm{g}}{10\,\mathrm{s}} = 0.01\,\frac{\mathrm{g}}{\mathrm{s}}", pos="center")
    symbols.label((5, 2.7), r"1.4 \times 10^{20}", pos="center")
    symbols.text((5, 1.6), r"molecules in 1 s")
