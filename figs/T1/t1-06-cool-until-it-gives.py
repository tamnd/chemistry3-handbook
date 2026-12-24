"""T1, Chapter 6, Section 5. The way of cooled air: level to the line of the vapour pressure, and then down along the line."""

from _t1 import ENERGY, page
from _t1_06 import WATER, dew, dot, drop, p_star, plot, water_line, words

from chb.figlib import FULL, figure

H = 3.4
THERE = 0.60 * p_star(25)
DEW = dew(THERE)


@figure("t1-06-cool-until-it-gives", size=(FULL, H), kind="graph",
        alt="A graph of the pressure of water vapour against the temperature, with the line of the vapour pressure. The summer air stands at 25 degrees Celsius and 1.90 kilopascals. An arrow goes from it level to the left and meets the line at 16.7 degrees, the dew point. From there the way goes down along the line to 8 degrees, and drops stand beside it.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.4, 12.5, 7.6), (0, 30), (0, 4.4), range(0, 31, 5), range(5), "temperature, °C", "pressure of the water vapour, kPa")
    water_line(c, at, 0, 30, width=2.0)
    p, q = at(25, THERE), at(DEW, THERE)
    c.path([p, q], color=ENERGY, width=1.8, arrow="->")
    down = [at(DEW - (DEW - 8) * k / 30, p_star(DEW - (DEW - 8) * k / 30) - 0.0) for k in range(31)]
    c.path(down, color=ENERGY, width=2.6, arrow="->")
    c.segment(q, at(DEW, 0), color=WATER, width=1.0, dash="dashed")
    c.segment(p, at(25, 0), width=0.6, dash="dashed", color="muted")
    dot(c, p, "ink")
    dot(c, q, WATER, 0.11, "white")
    words(c, p[0] + 0.1, p[1] - 0.4, ["the summer air", "25 °C, 1.90 kPa"], pos="right", gap=1, line=0.42)
    words(c, *at(21.2, THERE + 0.2), "cooling", colour=ENERGY)
    words(c, *at(DEW + 0.3, 0.35), f"dew point {DEW:.1f} °C", pos="right", colour=WATER)
    for x, y in ((10.5, 0.62), (11.8, 0.72), (13.1, 0.82), (14.4, 0.95)):
        drop(c, *at(x, y), 0.11)
    words(c, *at(10.2, 0.35), "drops leave the air", colour=WATER)
    words(c, *at(25.6, 3.75), ["100 \\%"], pos="left", colour=WATER)
