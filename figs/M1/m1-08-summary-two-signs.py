"""M1, Chapter 8, fig:cei-summary. From the bonds and the freedom to the ceiling, and to the living end that decides."""

from _m1 import box, link
from _m1_08 import COLD, FULL, HOT, RIGHT, WRONG, figure, page, words


@figure("m1-08-summary-two-signs", size=(FULL, 2.75), kind="map",
        alt="Boxes with arrows. Left above: heat, from the bonds, less when there is a crowd. Left below: freedom, nearly the same for all, more when the monomer is thin. Both lead to the ceiling. From there one arrow leads up to: colder, chains grow, and one down to: hotter, chains open. A note at the two ends says: only with a living end.")
def f(c):
    page(c, FULL, 2.75)
    heat = box(c, 2.3, 5.35, 4.2, 1.7, [r"$\Delta H$: heat", "one pi for one sigma,", "less in a crowd"], HOT)
    free = box(c, 2.3, 1.95, 4.2, 1.7, [r"$\Delta S$: freedom", "nearly the same for all,", "more loss when thin"], COLD)
    top = box(c, 6.75, 3.65, 2.7, 1.5, ["the ceiling", r"$T_\mathrm{c}=\Delta H/\Delta S$"], strong=True)
    cold = box(c, 11.3, 5.35, 3.8, 1.3, ["colder:", "chains can grow"], RIGHT)
    hot = box(c, 11.3, 1.95, 3.8, 1.3, ["hotter:", "chains can open"], WRONG)
    for a, b in ((heat, top), (free, top), (top, cold), (top, hot)):
        link(c, a, b)
    words(c, 11.45, 3.65, "but only with a living end", "mutedtext")
