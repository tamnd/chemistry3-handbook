"""P5, Chapter 10, fig:wid-against-pressure. The width of one line against the pressure: a level part, a corner and a climb."""

import math

from _p5_10 import FLY, FULL, INK, MEET, MOTION7, PER_KPA, W, Graph, figure, page, say, says

H = 2.95
G = PER_KPA["R7"]


def both(p):
    return 0.53 * G * p + math.sqrt(0.22 * (G * p) ** 2 + MOTION7 ** 2)


@figure("p5-10-width-against-pressure", size=(FULL, H), kind="graph",
        alt="Width against pressure on logarithmic scales, from 0.1 to 1000 kilopascals. A level dashed line at 0.0148 is the width by motion. A straight rising line is the width by meetings. They cross at 11.6 kilopascals. The full curve follows the level line at low pressure and the rising line at high pressure. A thick part between 10 and 130 kilopascals marks where the growth was measured.")
def draw(c):
    page(c, FULL, H)
    g = Graph(c, (1.45, 1.1, W - 0.35, 6.65), (-1, 3), (-3, 0.2))
    g.frame([(-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1")], [(-1, "0.1"), (0, "1"), (1, "10"), (2, "100"), (3, "1000")])
    g.names("pressure of the pure gas, kPa", "width, cm⁻¹")
    q = [k / 50 for k in range(-50, 151)]
    g.line([(-1, math.log10(MOTION7)), (3, math.log10(MOTION7))], FLY, 1.2, "dashed")
    low = math.log10(0.001 / G)
    g.line([(low, -3), (3, math.log10(1000 * G))], MEET, 1.2, "dash dot")
    g.line([(math.log10(10), math.log10(10 * G)), (math.log10(130), math.log10(130 * G))], "#F5C98B", 6)
    g.line([(math.log10(10), math.log10(10 * G)), (math.log10(130), math.log10(130 * G))], MEET, 1.2, "dash dot")
    g.line([(v, math.log10(both(10 ** v))) for v in q], INK, 1.8)
    x = math.log10(MOTION7 / G)
    g.rule(x, "#9CA3AF", y=math.log10(MOTION7), dash="dotted", width=1.0)
    say(c, g.x(x) + 0.12, g.y(-2.75), f"{MOTION7 / G:.1f} kPa", pos="right")
    say(c, g.x(-0.95), g.y(-1.83) + 0.3, "motion, 0.0148", pos="right", color=FLY)
    say(c, g.x(0.28), g.y(-2.3), "meetings", pos="left", color=MEET)
    say(c, g.x(2.15), g.y(-0.95) - 0.55, ["measured growth", "on this part"], pos="right", color=MEET)
    say(c, g.x(1.0), g.y(-1.25) + 0.15, "both together", pos="left")
    says(c, W - 0.35, 7.0, "calculated, but the growth is measured")
