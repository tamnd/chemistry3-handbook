"""F3, Chapter 5, fig:bud-salt-over-water. Two cups from one syringe on one scale."""

from _f3_04 import kitchen_scale
from _f3_05 import DISPLAY, LATER, MEAN, READ, SALT_SHOWN, cup, syringe

from chb.figlib import BACK, FULL, figure


@figure("f3-05-salt-over-water", size=(FULL * 0.95, 2.5), kind="story",
        alt="One syringe in the middle, above two cups that stand on the same kitchen scale one after the other. With salt water the display "
            "shows 52.5 grams, with water 50.7 grams. To the right stands what cancels, the marks and the scale, and what stays, the hand and "
            "the steps.")
def salt_over_water(c):
    c.segment((-4.4, 0), (13.6, 0), color="muted", width=0.8, layer=BACK)
    for x, shown, name, colour in ((0, SALT_SHOWN, "salt water", MEAN), (9.2, DISPLAY, "water", READ)):
        top = kitchen_scale(c, x, 0, f"{shown} g", w=7.5)
        cup(c, x, top + 0.05, 4.2, 3.6, 0.65)
        c.text((x, top + 1.3), name, color=colour)
    syringe(c, 4.6, 6.8, -1, 6, k=0.8)
    c.arrow((3.6, 6.2), (1.6, 5.7), width=0.9)
    c.arrow((5.6, 6.2), (7.6, 5.7), width=0.9)
    c.text((6.0, 9.4), "the same 5 fills", pos="right", gap=0)
    for y, words, colour in ((7.0, "cancels:", "ink"), (6.0, "the marks", LATER), (5.1, "the scale", LATER), (3.4, "stays, twice:", "ink"),
                             (2.4, "the hand", MEAN), (1.5, "the steps", MEAN)):
        c.text((14.6, y), words, pos="right", gap=0, color=colour)
