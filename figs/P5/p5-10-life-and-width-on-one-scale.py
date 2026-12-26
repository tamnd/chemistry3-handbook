"""P5, Chapter 10, fig:wid-life-scale. The life of the energy and the width that belongs to it."""

import math

from _p5_10 import FULL, GREY, INK, LIFE, TOOL, W, Graph, figure, page, say, says, width_of_life

H = 3.0
MARKS = ((1e-12, "a molecule falls apart, 1 ps", (0.35, 0.18)), (1e-9, "a molecule shines, 1 ns", (0.35, 0.18)), (0.026, None, None))


@figure("p5-10-life-and-width-on-one-scale", size=(FULL, H), kind="graph",
        alt="A falling straight line on logarithmic scales, from a life of 10 femtoseconds with 530 waves per centimetre down to 10 milliseconds with half of a billionth. Dots mark 1 picosecond with 5.3, 1 nanosecond with 0.0053, and an arrow points to 26 milliseconds beyond the right end. A grey band at 0.1 marks the window of a machine.")
def draw(c):
    page(c, FULL, H)
    g = Graph(c, (1.65, 1.1, W - 0.35, 6.85), (-14, -2), (-10, 3))
    ticks = [(-14, "10 fs"), (-12, "1 ps"), (-10, "100 ps"), (-9, ""), (-8, "10 ns"), (-6, "1 µs"), (-4, "100 µs"), (-2, "10 ms")]
    g.frame([(v, f"$10^{{{v}}}$" if v else "1") for v in range(-10, 3, 2)], [t for t in ticks if t[1]])
    g.names("life of the energy", "width, cm⁻¹")
    g.line([(v, math.log10(width_of_life(10.0 ** v))) for v in (-14, -2)], LIFE, 1.9)
    for t, words, shift in MARKS[:2]:
        a, b = math.log10(t), math.log10(width_of_life(t))
        g.dot(a, b, 0.1, LIFE)
        say(c, g.x(a) + shift[0], g.y(b) + shift[1], words, pos="right")
    g.dot(-2 + 0.0, math.log10(width_of_life(1e-2)), 0.1, LIFE)
    say(c, g.x(-3.9), g.y(-8.25), ["HCl shakes, 26 ms:", "just beyond this end"], pos="left")
    c.segment((g.r[0], g.y(-1)), (g.r[2], g.y(-1)), color=TOOL, width=1.2, dash="dashed")
    say(c, g.r[2] - 0.1, g.y(-1) + 0.3, "an example of a window, 0.1", pos="left", color=TOOL)
    says(c, 6.6, 1.45, "calculated")
