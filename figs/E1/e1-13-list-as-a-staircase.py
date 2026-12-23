"""E1, Chapter 13, fig:cla-staircase. The steps of the invented cream: eight bars, and the line at 1 percent."""

from _e1 import page
from _e1_13 import BACK_SIDE, GREY, PRESERVATIVE, REST, STEPS, WARN, note, quad

from chb.figlib import FULL, figure, tint

SCALE = 0.105                 # cm for 1 percent


@figure("e1-13-list-as-a-staircase", size=(FULL, 2.75), kind="graph",
        alt="Bars for the first eight names of a list, falling from top to bottom: Aqua 68 percent, Glycerin 8, Caprylic/Capric Triglyceride 7, "
            "Cetearyl Alcohol 5, Butyrospermum Parkii Butter 4, Glyceryl Stearate 3, Panthenol 1.5. Then a red dashed line at 1 percent, and "
            "Phenoxyethanol with 0.8 percent. A note: 18 names under the line share 3.5 percent.")
def staircase(c):
    page(c, FULL, 2.75)
    x0 = 5.0
    for k, (name, p) in enumerate(STEPS + (PRESERVATIVE,)):
        y = 6.55 - 0.68 * k - (0.45 if k == len(STEPS) else 0)
        colour = BACK_SIDE if k < len(STEPS) else GREY
        note(c, x0 - 0.15, y, name, "left")
        quad(c, x0, y - 0.2, x0 + SCALE * p, y + 0.2, color=colour, width=0.9, fill=tint(colour, 0.45))
        note(c, x0 + SCALE * p + 0.12, y, rf"{p:g}\,\%")
    c.segment((0.3, 2.02), (12.6, 2.02), color=WARN, width=1.3, dash="dashed")
    note(c, 12.6, 2.28, r"the line at 1\,\%", "left", WARN)
    note(c, 7.2, 1.35, rf"This one and 17 more names share {REST:g}\,\%.")
    note(c, 5.0, 0.55, "parts of 100 parts of the cream, invented numbers", colour="mutedtext")
