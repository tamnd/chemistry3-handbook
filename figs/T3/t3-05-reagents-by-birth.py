"""T3, Chapter 5, fig:cbr-by-birth. Eight reagents, what one wants, how heavy they come, and what is left."""

from _t3 import GONE, GREY, MASS, STRUT, page, says
from _t3_05 import BIRTH, bar

from chb.figlib import figure


@figure("t3-05-reagents-by-birth", size=(5.3, 3.2), kind="story", aspect="auto",
     alt="A table with bars. Chromium trioxide 66.7 g and manganese dioxide 86.9 g for one mole of product leave a salt and need an acid too, hydrogen peroxide 34 g leaves water, oxygen 16 g leaves water or nothing, zinc 65.4 g leaves a salt, iron 41.9 g an oxide, sodium borohydride 9.5 g a salt of boron, hydrogen 2 g nothing.")
def birth(c):
    page(c, 5.3, 3.2)
    top, step, x0, k = 6.6, 0.68, 5.05, 3.0 / 90
    for x, t, pos in ((0.3, "reagent", "right"), (2.1, "what one wants", "right"), (x0, "grams for one mole", "right"), (9.9, "what is left", "right")):
        c.text((x, 7.6), STRUT + t, pos=pos, gap=0, color="mutedtext")
    c.segment((0.3, 7.2), (13.2, 7.2), color=GREY, width=0.7)
    for i, (name, g, want, left) in enumerate(BIRTH):
        y = top - i * step - (0.14 if i > 3 else 0) - (0.14 if i > 5 else 0)
        free = left.split(",")[0] in ("water", "nothing")
        if i in (4, 6):
            c.segment((0.3, y + 0.44), (13.2, y + 0.44), color="light", width=0.6)
        c.text((0.3, y), STRUT + name, pos="right", gap=0)
        c.text((2.1, y), STRUT + ("takes electrons" if want == "electrons away" else "gives " + want), pos="right", gap=0)
        bar(c, x0, y - 0.2, g * k, 0.4, MASS if free else GONE, hatch=not free)
        c.text((x0 + g * k + 0.12, y), STRUT + (f"{g:.0f}" if g > 10 else f"{g:.1f}") + (" + acid" if i < 2 else ""), pos="right", gap=0)
        c.text((9.9, y), STRUT + left, pos="right", gap=0, color=MASS if free else GONE)
    says(c, 13.2, 0.6, "computed from the formulas")
