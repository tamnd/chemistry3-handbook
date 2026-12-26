"""P5, Chapter 10, fig:wid-map. A map of place and pressure with the reason that wins in each field, for carbon monoxide at 298 K."""

import math

from _p5_10 import FLY, FULL, GREY, INK, MEET, PER_KPA, TOOL, W, Graph, figure, page, say, says, tint, width_of_motion

H, WINDOW = 3.4, 0.1
G = PER_KPA["R7"]


@figure("p5-10-which-reason-wins", size=(FULL, H), kind="map",
        alt="A map with the place on the scale from 1 to 100,000 waves per centimetre to the right and the pressure from 0.01 to 1000 kilopascals upwards, both logarithmic. A slanted line divides motion, below and to the right, from meetings, above and to the left. A level dashed line at 78 kilopascals says that the gas is narrower than a window of 0.1 below it. Marks show the turning, the shaking and the jump of an electron.")
def draw(c):
    page(c, FULL, H)
    g = Graph(c, (1.45, 1.1, W - 0.35, 7.6), (0, 5), (-2, 3))
    edge = [(v, math.log10(width_of_motion(10 ** v, 27.995) / G)) for v in (0, 5)]
    start = (-2 - edge[0][1]) / (edge[1][1] - edge[0][1]) * 5
    c.polygon(g.at([(0, -2), (start, -2), edge[1], (5, 3), (0, 3)]), color=None, fill=tint(MEET, 0.85), width=0)
    c.polygon(g.at([(start, -2), edge[1], (5, -2)]), color=None, fill=tint(FLY, 0.85), width=0)
    g.line([(start, -2), edge[1]], INK, 1.6)
    top = math.log10(WINDOW / G)
    crossing = math.log10(WINDOW / width_of_motion(1.0, 27.995))
    g.line([(0, top), (crossing, top), (crossing, -1.45)], TOOL, 1.5, "dashed")
    g.frame([(-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100"), (3, "1000")], [(0, "1"), (1, "10"), (2, "100"), (3, "1000"), (4, "10,000"), (5, "100,000")], grid=False)
    g.names("place of the line, cm⁻¹", "pressure, kPa")
    say(c, g.x(1.0), g.y(0.6), "meetings win", color=MEET, size="normalsize")
    say(c, g.x(3.72), g.y(-0.9), "motion wins", color=FLY, size="normalsize")
    say(c, g.x(0.1), g.y(top) + 0.28, "above this line: wider than the window", pos="right", color=TOOL)
    say(c, g.x(0.1), g.y(top) - 0.28, "below it: you see the machine", pos="right", color=TOOL)
    for place, name in ((3.845, "turns"), (2143, "shakes"), (64748, "jumps")):
        x = math.log10(place)
        c.segment((g.x(x), g.r[1]), (g.x(x), g.r[1] + 0.3), color=INK, width=2.4)
        say(c, g.x(x), g.r[1] + 0.55, name, pos="center")
    says(c, W - 0.5, 7.25, "calculated")
