"""P5, Chapter 12, fig:ftr-gain. The band that the signals of two twins fill together."""

import math

from _p5_10 import FULL, GREY, INK, SHAKE, Graph, W, figure, page, say, says, tint
from _p5_12 import HCL_R

H = 2.7
APART = HCL_R[1][0] - HCL_R[1][1]
assert abs(APART - 2.17) < 0.006


@figure("p5-12-two-lines-go-out-of-step", size=(FULL, H), kind="graph",
        alt="A coloured band against the difference of the ways from 0 to 1.4 centimetres. It is 4 units high at 0, narrows to 2 units at 0.23 centimetres, is wide again at 0.46, and so on. Marks: 0.1 centimetre, nearly in step; 0.23, half a wave of lead; 0.46, a full wave of lead.")
def draw(c):
    page(c, FULL, H)
    g = Graph(c, (1.0, 1.1, W - 0.35, 5.6), (0, 1.4), (-4.3, 4.3))
    v = [k / 400 for k in range(561)]
    top = [math.sqrt(9 + 1 + 6 * math.cos(2 * math.pi * APART * x)) for x in v]
    up, down = list(zip(v, top, strict=True)), [(x, -y) for x, y in zip(v, top, strict=True)]
    c.polygon(g.at(up + down[::-1]), color=SHAKE, fill=tint(SHAKE, 0.7), width=1.0)
    for x, words in ((0.5 / APART, "half a wave of lead"), (1 / APART, "")):
        c.segment((g.x(x), 1.1), (g.x(x), 5.75), color=INK, width=1.0, dash="dashed")
    say(c, g.x(0.5 / APART), 6.4, ["half a wave", "of lead"])
    say(c, g.x(1 / APART), 6.4, ["a full wave", "of lead"])
    g.frame([(0, "0")], [(k / 5, f"{k / 5:g}") for k in range(8)], grid=False)
    g.names("difference of the two ways, cm")
    say(c, g.x(1.0), 6.2, "twins at 2925.91 and 2923.74 cm⁻¹", color=GREY)
    says(c, 5.2, 0.32, "calculated")
