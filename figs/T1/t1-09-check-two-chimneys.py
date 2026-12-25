"""T1, Chapter 9, check question of Section 3. Two boilers as two points, with their readings and without the answer."""

from _t1_09 import ENERGY, FULL, WATER, dot, figure, page, plot, tint, words

H = 2.8


@figure("t1-09-check-two-chimneys", size=(FULL, H), kind="graph",
        alt="A graph with the temperature of the smoke, from 80 to 220 degrees Celsius, against the share of oxygen in the dry smoke, from 0 to 10 percent. Boiler A is a point at 2 percent of oxygen and 180 degrees. Boiler B is a point at 8 percent and 120 degrees. An arrow says: more air, and another one says: hotter smoke.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.1, 9.0, 5.8), (0, 10), (80, 220), (0, 2, 4, 6, 8, 10), (80, 120, 160, 200), "oxygen in the dry smoke, percent", "temperature of the smoke, °C", grid=True)
    for name, o, t, colour, side in (("A", 2, 180, ENERGY, "right"), ("B", 8, 120, WATER, "right")):
        dot(c, at(o, t), colour, 0.13)
        words(c, at(o, t)[0] + 0.2, at(o, t)[1] + 0.05, f"boiler {name}", pos=side, colour=colour)
    for y, name, line, colour in ((4.75, "A", ["2 percent O₂", "180 °C"], ENERGY), (2.5, "B", ["8 percent O₂", "120 °C"], WATER)):
        c.rounded_rect(10.0, y - 0.9, 13.3, y + 0.9, 0.12, color=colour, width=1.0, fill=tint(colour, 0.9))
        words(c, 10.5, y, name, size="large", colour=colour)
        words(c, 12.0, y, line)
