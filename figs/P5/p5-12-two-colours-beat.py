"""P5, Chapter 12, fig:ftr-beat. Two colours and their sum."""

import math

from _p5_10 import FULL, GREY, INK, Graph, W, figure, page, say, says

H = 3.3
A, B = "#1D4ED8", "#C2410C"


@figure("p5-12-two-colours-beat", size=(FULL, H), kind="graph",
        alt="Three lines against the difference of the ways from 0 to 40 micrometres. The first is a wave of 2000, the second a slightly faster wave of 2400 waves per centimetre. The third is their sum: it is high at 0, rests at 12.5 micrometres, and is high again at 25.")
def draw(c):
    page(c, FULL, H)
    v = [t / 20 for t in range(801)]
    w = {nu: [math.cos(2 * math.pi * nu * t * 1e-4) for t in v] for nu in (2000, 2400)}
    for y0, h, ys, ink, top, words in ((6.5, 1.3, w[2000], A, 1.05, "2000 cm⁻¹"), (4.7, 1.3, w[2400], B, 1.05, "2400 cm⁻¹"),
                                       (1.1, 2.9, [p + q for p, q in zip(w[2000], w[2400], strict=True)], INK, 2.05, "both")):
        g = Graph(c, (2.2, y0, W - 0.3, y0 + h), (0, 40), (-top, top))
        g.line(list(zip(v, ys, strict=True)), ink, 1.3)
        say(c, 0.2, y0 + h / 2, words, pos="right", color=ink)
    g.frame((), (0, 10, 20, 30, 40), grid=False)
    g.names("difference of the two ways, µm")
    for m, word in ((12.5, "at rest"), (25, "in step again")):
        c.segment((g.x(m), 1.1), (g.x(m), 7.85), color=GREY, width=0.9, dash="dashed")
        say(c, g.x(m), 8.1, word, color=GREY)
    says(c, 5.0, 0.32, "calculated")
