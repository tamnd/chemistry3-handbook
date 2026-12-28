"""T2, Chapter 11, fig:scd-problem-air-again. The path of the air in exr:scd-air-used-again: fresh air, mixing, heater, wet solid, and the
way back."""

from _t2 import HEAT, MOMENTUM, WATER, flux, page, words
from _t2_01 import rect
from _t2_11 import SAND
from chb.figlib import FULL, figure


@figure("t2-11-problem-air-again", size=(FULL, 2.8), kind="apparatus",
        alt="A flow sheet. Fresh air meets used air, goes through a heater and over the wet solid. A part of the air that leaves "
            "goes out, and the other part goes back to the start.")
def views(c):
    page(c, FULL, 2.8)
    VIOLET = "#6D28D9"
    y = 4.6
    c.polygon([(3.0, y), (3.35, y + 0.35), (3.7, y), (3.35, y - 0.35)], fill="#FFFFFF", color="ink", width=1.2)
    rect(c, 5.2, y - 0.6, 7.0, y + 0.6, colour="ink", fill=HEAT, k=0.88, width=1.2)
    rect(c, 8.6, y - 0.6, 10.6, y + 0.6, colour="ink", fill=SAND, k=0.8, width=1.2)
    c.polygon([(11.2, y), (11.5, y + 0.3), (11.8, y), (11.5, y - 0.3)], fill="#FFFFFF", color="ink", width=1.2)
    words(c, 6.1, y, "heater")
    words(c, 9.6, y, "wet solid")
    for p, q in (((0.4, y), (2.95, y)), ((3.7, y), (5.15, y)), ((7.0, y), (8.55, y)), ((10.6, y), (11.15, y)), ((11.8, y), (13.1, y))):
        c.arrow(p, q, color=MOMENTUM, width=1.6)
    c.path([(11.5, y - 0.3), (11.5, 1.6), (3.35, 1.6), (3.35, y - 0.4)], color=VIOLET, width=1.8, arrow="->")
    flux(c, (6.1, 6.35), (6.1, y + 0.65), "heat")
    words(c, 6.4, 6.1, "heat", pos="right", colour=HEAT)
    c.arrow((9.6, 3.0), (9.6, y - 0.65), color=WATER, width=1.4)
    words(c, 9.4, 2.7, "water of the solid, 20 °C", colour=WATER)
    words(c, 1.5, 5.55, ["fresh air, 20 °C", "$Y = 0.0073$"])
    words(c, 7.8, 5.15, "80 °C")
    words(c, 12.0, 5.75, ["45 °C", "$Y = 0.040$"])
    words(c, 13.1, 4.1, "out", pos="left")
    words(c, 6.2, 1.15, "a part goes round again", colour=VIOLET)
