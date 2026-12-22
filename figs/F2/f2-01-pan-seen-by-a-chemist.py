"""F2, Chapter 1, fig:rsk-pan-seen. The kitchen again, with arrows for heat, spill, water, fire and the way out."""

from _f2_01 import FLOOR, HOT, OIL, TOP, WATER, WAY, bend, kitchen, number, wavy, words

from chb.figlib import FULL, figure

SAY = ((HOT, "heat, from the flame to the oil and to the towel"), (OIL, "the way of the oil, if the pan tips"),
       (WATER, "the way of the water, if somebody wants to help"), (WAY, "the way out, over the bag"))


@figure("f2-01-pan-seen-by-a-chemist", size=(FULL, 3.5), kind="drawing",
        alt="The same kitchen with four numbered arrows. One: heat goes from the flame to the oil and to the towel. Two: the oil goes from the pan "
            "along the handle down to the child. Three: the water goes from the glass into the pan. Four: the way out goes from the cooker "
            "along the floor to the door, and the bag lies in it.")
def pan_seen(c):
    c.view(0, 13.4, -1.75, 7.05)
    kitchen(c)
    y = TOP + 0.14
    for x in (3.75, 4.3, 4.85):
        wavy(c, (x, y + 0.95), (x, y + 2.0), HOT)
    bend(c, (4.95, y + 0.35), (5.55, y + 0.95), -0.15, HOT)
    number(c, (4.3, y + 2.35), 1, HOT)
    c.path([(3.45, y + 0.95), (3.1, y + 1.3), (2.6, y + 1.35), (2.05, y + 1.1), (1.72, y + 0.6), (1.62, 2.75)], smooth=True, color=OIL, width=2.2, arrow="->")
    number(c, (2.0, y + 1.65), 2, OIL)
    bend(c, (6.75, y + 0.95), (5.2, y + 1.0), -0.75, WATER, 2.0)
    number(c, (6.95, y + 1.75), 3, WATER)
    c.path([(5.0, FLOOR - 0.28), (9.4, FLOOR - 0.28)], color=WAY, width=2.0)
    bend(c, (9.4, FLOOR - 0.28), (11.5, FLOOR - 0.24), 0.0, WAY, 2.0, dash="dashed")
    number(c, (4.7, FLOOR - 0.28), 4, WAY)
    for i, (colour, line) in enumerate(SAY):
        x, v = 0.35 + 7.5 * (i % 2), -0.75 - 0.55 * (i // 2)
        number(c, (x, v), i + 1, colour)
        words(c, x + 0.35, v, line, size="small", pos="right")
