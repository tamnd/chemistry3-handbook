"""T1, Chapter 12, Section 1. One tonne in three views: from the road, on the flow sheet, and in the account of money. The widths in the
third view are those of the bar of a tonne."""

from _t1 import ENERGY, arrow, page
from _t1_12 import GAS, GREY, MASS, PARTS, PEOPLE, PLANT, WATER, panel, person, rect, tint, words, works

from chb.figlib import FULL, figure

H = 3.3


@figure("t1-12-three-views-cost", size=(FULL, H), kind="drawing",
        alt="Three panels. The first shows a plant from the road, with a chimney, a column and a round tank, and a person beside it. The second shows a box with three arrows in, 30 GJ of gas, air and water, and three arrows out, 1 t of ammonia, 1.48 t of carbon dioxide and heat. The third shows a bar lying on its side with three parts, gas 150, people 50 and plant 168 dollars.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 3.5, 5.6, 8.25, "from the road")
    works(c, 0.65, 4.4, 1.15, smoke=True)
    c.segment((0.35, 4.4), (5.35, 4.4), color=GREY, width=1.2)
    person(c, 4.75, 4.4, 0.8)
    words(c, 2.85, 3.95, "a chimney and a round tank", colour="mutedtext")
    panel(c, 5.9, 3.5, 13.35, 8.25, "on the flow sheet")
    rect(c, 8.75, 4.7, 10.35, 7.1, colour=GREY, fill=tint(GREY, 0.85))
    words(c, 9.55, 5.9, "plant")
    for y, name, col in ((6.7, "gas, 30 GJ", MASS), (5.9, "air", MASS), (5.1, "water", WATER)):
        arrow(c, [(7.95, y), (8.7, y)], "mass", colour=col)
        words(c, 7.9, y, name, pos="left", gap=2)
    arrow(c, [(10.4, 6.7), (11.05, 6.7)], "mass")
    words(c, 11.1, 6.7, ["ammonia,", "1 t"], pos="right", gap=2, line=0.36)
    arrow(c, [(10.4, 5.9), (11.05, 5.9)], "gone")
    words(c, 11.1, 5.8, [r"$\text{CO}_2$, 1.48 t"], pos="right", gap=3)
    arrow(c, [(10.4, 5.1), (11.05, 5.1)], "energy", colour=ENERGY)
    words(c, 11.1, 5.05, "heat", pos="right", gap=2)
    words(c, 9.6, 3.95, "kilograms and gigajoules", colour="mutedtext")
    panel(c, 0.1, 0.1, 13.35, 3.25, "in the account of money")
    x, per = 0.7, sum(PARTS.values()) / 12.0
    for key, name, col in (("gas", "gas", GAS), ("people", "people", PEOPLE), ("plant", "the plant itself", PLANT)):
        w = PARTS[key] / per
        rect(c, x, 1.35, x + w, 2.4, colour=col, fill=tint(col, 0.62))
        words(c, x + w / 2, 1.88, f"{PARTS[key]:.0f}")
        words(c, x + w / 2, 1.0, name, colour=col)
        x += w
    words(c, 6.7, 0.48, "368 dollars for one tonne", colour="mutedtext")
