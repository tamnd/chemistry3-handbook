"""F1, Chapter 1, fig:uni-two-rulers. The Celsius and the Kelvin ruler, with the zero of each and a way of ten degrees."""

from _f1_01 import NUMBER, UNIT, WHOLE

from chb.figlib import FULL, figure

ZERO = 273.15


@figure("f1-01-two-rulers", size=(FULL, 1.4), kind="drawing",
        alt="Two rulers, one above the other, from about minus 273 to 100 degrees Celsius. The upper one is in kelvin, and its zero is at the left "
            "end. The lower one is in degrees Celsius, and its zero stands below 273.15 on the upper one. Both have equal steps of 50. Two "
            "marks at 25 and 35 degrees Celsius are 10 steps apart on both rulers.")
def two_rulers(c):
    c.fixed = 1.0
    x0, k = 0.5, 12.2 / 380

    def at(kelvin):
        return x0 + k * kelvin

    c.polygon([(at(25 + ZERO), 1.2), (at(35 + ZERO), 1.2), (at(35 + ZERO), 2.5), (at(25 + ZERO), 2.5)], fill="#DCEBE9", color="none", width=0)
    for y, name, colour, marks in ((2.5, "K", NUMBER, [(v, v) for v in range(0, 351, 50)]),
                                   (1.2, "°C", UNIT, [(v + ZERO, v) for v in range(-250, 101, 50)])):
        c.segment((at(-5), y), (at(385), y), color=colour, width=1.6)
        c.text((at(385), y), name, pos="right", gap=5, color=colour)
        up = 1 if colour == NUMBER else -1
        for place, value in marks:
            c.segment((at(place), y), (at(place), y + 0.16 * up), color=colour, width=2.2 if value == 0 else 1.0)
            c.text((at(place), y + 0.48 * up), "$-$" + str(-value) if value < 0 else str(value), pos="center", color=colour)
    for v in (25, 35):
        c.segment((at(v + ZERO), 1.2), (at(v + ZERO), 2.5), color=WHOLE, width=1.4)
    c.text((at(35 + ZERO), 1.85), "10 K, 10 °C", pos="right", gap=4, color=WHOLE)
