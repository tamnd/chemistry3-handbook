"""T4, Chapter 6, first lab. The map, the strip and the first bed."""

from _t4_06 import CURVE, FULL, STEP, beds, curve, figure, mark, page, says, stairs, the_map, tint, trioxide, words

H = 3.1


@figure("t4-06-lab-stairs-on-paper", size=(FULL, H), kind="graph",
        alt="The empty map of the lab from 400 to 620 degrees Celsius with the curve of equilibrium, and the first bed drawn from 420 degrees at 0 percent to 615 degrees at 65 percent. Beside it lies a strip of paper whose edge has the slope of the bed: 30 kelvin to the right for 10 percent up.")
def way(c):
    page(c, FULL, H)
    at = the_map(c, (1.3, 1.2, 9.6, 6.7), (400, 640), 0, range(400, 641, 40), range(0, 101, 10))
    curve(c, at, trioxide, 400, 640)
    beds(c, at, stairs((420,)))
    mark(c, *at(420, 0), STEP)
    a, b = at(400, 0), at(490, 0.3)
    dx, dy = b[0] - a[0], b[1] - a[1]
    x, y = 10.4, 2.6
    c.polygon([(x, y), (x + dx * 0.62, y + dy * 0.62), (x + dx * 0.62 - 0.35, y + dy * 0.62 + 0.62), (x - 0.35, y + 0.62)], fill=tint(STEP, 0.75), color=STEP, width=1.2)
    words(c, 11.4, 5.2, ["the strip:", r"10 \% up,", "30 K to the right"])
    c.path([(x + 0.1, y - 0.2), (x + dx * 0.62, y - 0.2), (x + dx * 0.62, y + dy * 0.62 - 0.1)], color="mutedtext", dash="dashed", width=0.9)
    words(c, at(505, 0)[0], at(0, 0.13)[1], "the first bed", pos="right", halo=True, colour=STEP)
    says(c, 13.3, 7.3, "computed")
