"""P5, Chapter 12, fig:ftr-check-gas. A raw signal with four marks."""

from _p5_10 import FULL, GREY, INK, Graph, W, bold, figure, page, say, says
from _p5_12 import STEP, light, np, pairs, signal, way

H = 2.7
RAW = signal(light())
A, B = int(0.002 / STEP), int(0.02 / STEP)
MARKS = (("P", 0.0), ("Q", 0.27), ("R", 0.53), ("S", 0.745))


@figure("p5-12-check-where-is-the-gas", size=(FULL, H), kind="graph",
        alt="One side of a raw signal. Left of a break stands the spike with the mark P. Right of it the scale is a thousand times finer: a flat piece with the mark Q, a packet of waves with the mark R, a flat piece with the mark S, and a second packet at the right end.")
def draw(c):
    page(c, FULL, H)
    a = Graph(c, (0.5, 1.1, 2.6, 5.9), (0, 0.02), (-0.55, 1.05))
    b = Graph(c, (3.3, 1.1, W - 0.3, 5.9), (0.2, 1.2), (-0.9, 0.9))
    k = np.arange(0, A * 1 + 1)
    a.line(pairs(10 * way(k), RAW[k]), INK, 1.4)
    n = []
    for i in range(B, int(0.12 / STEP), 3):
        part = RAW[i:i + 3]
        n += sorted((i + int(part.argmin()), i + int(part.argmax())))
    n = np.array(n)
    b.line(pairs(10 * way(n), 1000 * RAW[n]), INK, 0.9)
    a.frame((), [(0, "0"), (0.02, "0.02")], grid=False)
    b.frame((), [(v, f"{v:g}") for v in (0.2, 0.4, 0.6, 0.8, 1, 1.2)], grid=False)
    b.names("difference of the two ways, mm")
    for name, v in MARKS:
        x = a.x(0.0) if name == "P" else b.x(v)
        c.segment((x, 5.95), (x, 6.2), color=GREY, width=1.2)
        say(c, x, 6.45, bold(name))
    for d in (0, 0.18):
        c.segment((2.8 + d, 0.9), (2.95 + d, 1.3), color=GREY, width=1.1)
    says(c, 5.2, 0.3, "calculated")
