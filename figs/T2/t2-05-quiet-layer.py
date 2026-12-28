"""T2, Chapter 5, fig:cnv-quiet-layer. Eddies near a wall and the quiet layer, with a scale of the pipe of the example."""

from _t2 import HEAT, STILL, WATER, hatch, words
from _t2_05 import BACK, FILL, WALL, eddy, page, random, rect, stream

from chb.figlib import FULL, figure


@figure("t2-05-quiet-layer", size=(FULL, 3.2), kind="particles",
        alt="A wall at the bottom. Above it lies a thin quiet stripe of a tenth of a millimetre. Small eddies touch its upper side, and "
            "larger ones stand higher. Heat climbs through the stripe in short straight steps and then rides on the eddies.")
def views(c):
    page(c, FULL, 3.2)
    x0, x1, y0, mm = 2.0, 10.6, 1.0, 5.9                            # mm: cm on the page for a millimetre
    quiet = y0 + 1000 * 5 * WALL * mm
    rect(c, x0, y0, x1, y0 + 1.05 * mm, colour=None, fill=WATER, k=0.88, width=0, layer=BACK)
    hatch(c, x0, y0 - 0.35, x1, y0)
    rect(c, x0, y0, x1, quiet, colour=None, fill=STILL, k=0.62, width=0, layer=FILL)
    rng = random.Random(3)
    for r, h, n in ((0.12, 0.135, 17), (0.24, 0.215, 11), (0.5, 0.385, 6), (1.05, 0.72, 3)):
        for i in range(n):
            x = x0 + (x1 - x0) * (i + 0.5) / n + rng.uniform(-0.05, 0.05)
            eddy(c, x, y0 + h * mm + rng.uniform(-0.02, 0.03), 0.86 * r, turn=-1 if (i + n) % 3 else 1, start=rng.uniform(0, 6), width=0.6 + 0.8 * r)
    for x in (2.6, 4.9, 7.3, 9.7):
        p, pts = [x, y0], [(x, y0)]
        for _ in range(9):
            p = [p[0] + rng.uniform(-0.12, 0.12), p[1] + 0.083]
            pts.append(tuple(p))
        c.path(pts, color=HEAT, width=1.4, arrow="->")
    stream(c, (0.35, 6.6), (1.75, 6.6), width=1.8)
    stream(c, (0.35, 5.2), (1.7, 5.2), width=1.6)
    stream(c, (0.35, 3.6), (1.55, 3.6), width=1.4)
    stream(c, (0.35, 1.9), (0.95, 1.9), width=1.1)
    words(c, 1.05, 7.35, "the stream", colour=WATER)
    # the scale
    c.segment((11.0, y0), (11.0, y0 + mm), color="ink", width=0.9)
    for k in range(11):
        c.segment((11.0, y0 + mm * k / 10), (11.14 if k % 5 else 11.24, y0 + mm * k / 10), color="ink", width=0.7)
    for k, t in ((0, "0"), (5, "0.5 mm"), (10, "1 mm")):
        words(c, 11.35, y0 + mm * k / 10, t, pos="right")
    words(c, 11.35, y0 + 0.62, "quiet layer", pos="right", colour=STILL)
    words(c, 6.3, 0.3, "wall: the eddies cannot get in", colour=STILL)
