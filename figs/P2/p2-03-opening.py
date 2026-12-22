"""P2, Chapter 3, fig:hea-opening. Two packs that started at 20 °C: one is now at 12.3 °C, the other at 37.5 °C."""

from _p2_03 import HEAT_IN, HEAT_OUT, ROOM, T_COLD, T_HOT, bag, thermometer

from chb.figlib import FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them


@figure("p2-03-opening", size=(FULL, 2.5), kind="drawing",
        alt="Two plastic bags, each with a thermometer beside it. A dashed line marks the 20 degrees of the room. The bag "
            "with ammonium nitrate and water is at 12.3 degrees Celsius, below the line. The bag with calcium chloride "
            "and water is at 37.5 degrees, above the line.")
def opening(c):
    for x, value, colour, salt in ((0, T_COLD, HEAT_IN, "ammonium nitrate"), (7.6, T_HOT, HEAT_OUT, "calcium chloride")):
        bag(c, x, 0.6, 4.2, 1.9, fill=tint(colour, 0.8))
        c.text((x + 2.1, 0.1), f"{salt} and water")
        at = thermometer(c, x + 5.35, 0.75, 4.3, 0, 40, value, ticks=(0, 20, 40))
        c.label((x + 5.5, at(value)), rf"{value:.1f}\,\mathrm{{^\circ C}}", pos="right", color=colour, gap=4)
    room = at(ROOM)
    c.helper((0, room), (4.35, room))
    c.helper((7.6, room), (11.95, room))
    c.text((0, room), "the room", pos="above right", color="muted")
    c.text((7.6, room), "the room", pos="above right", color="muted")
