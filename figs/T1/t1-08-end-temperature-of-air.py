"""T1, Chapter 8, Section 5. The end temperature of air that is pressed together without heat leaving it, from 20 degrees Celsius."""

from _t1 import ENERGY, page, words
from _t1_08 import GREY, dot, plot

from chb.figlib import FULL, figure

H = 2.7
POWER = 8.314 / (28.97 * 1.0045)


def end(ratio):
    return 293.15 * ratio**POWER - 273.15


assert [round(end(r)) for r in (2, 8)] == [84, 258]


@figure("t1-08-end-temperature-of-air", size=(FULL, H), kind="graph",
        alt="A curve of the end temperature of air against how many times the pressure has risen, from 1 to 10. It starts at 20 degrees Celsius, is at 84 degrees for twice the pressure and at 258 degrees for eight times, and it gets less steep.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.25, 11.8, 5.7), (1, 10), (0, 310), range(1, 11), (0, 50, 100, 150, 200, 250, 300), "Pressure at the end divided by the pressure at the beginning",
              "End temperature, °C")
    c.path([at(1 + 9 * k / 120, end(1 + 9 * k / 120)) for k in range(121)], color=ENERGY, width=2.0)
    for r in (1, 2, 8):
        p = at(r, end(r))
        c.path([at(r, 0), p, at(1, end(r))], color=GREY, width=0.8, dash="dashed")
        dot(c, p, ENERGY)
        if r > 1:
            words(c, p[0] + 0.2, p[1] - 0.25, f"{end(r):.0f} °C", pos="right")
