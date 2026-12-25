"""P5, Chapter 10, fig:wid-lab-sound. The two peaks that the lab expects."""

import math

from _p5_10 import FLY, FULL, INK, MEET, W, Graph, figure, lorentz, page, say, says

H = 2.6
FREE, TOUCHED = 1 / math.pi / 0.5, 1 / math.pi / 0.02


@figure("p5-10-lab-two-spectra-of-sound", size=(FULL, H), kind="graph",
        alt="Two peaks at 1000 hertz on a scale from 950 to 1050 hertz. The peak of the free glass is a thin needle, 0.6 hertz wide. The peak of the touched glass, dashed, is a hill 16 hertz wide.")
def draw(c):
    page(c, FULL, H)
    g = Graph(c, (0.6, 1.1, W - 0.4, 5.7), (950, 1050), (0, 1.05))
    x = [950 + k / 10 for k in range(1001)]
    p = [(v, lorentz(v, 1000, TOUCHED)) for v in x]
    g.area(p, MEET, 0.85)
    g.line(p, MEET, 1.7, "dashed")
    g.line([(v, lorentz(v, 1000, FREE)) for v in x], FLY, 1.6)
    g.frame(xticks=(950, 975, 1000, 1025, 1050), grid=False)
    g.names("tone, Hz", "strength, each peak to its own height")
    c.segment((g.x(1000 - TOUCHED / 2), g.y(0.5)), (g.x(1000 + TOUCHED / 2), g.y(0.5)), color=INK, width=1.5)
    say(c, g.x(1011), g.y(0.5), "touched: 16 Hz at half height", pos="right", color=MEET)
    say(c, g.x(1003), g.y(0.93), "free: 0.6 Hz at half height", pos="right", color=FLY)
    says(c, W - 0.4, 6.0, "computed")
