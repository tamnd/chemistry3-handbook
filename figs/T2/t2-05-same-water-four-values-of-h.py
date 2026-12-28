"""T2, Chapter 5, fig:cnv-same-water-four-values-of-h. One liquid at four walls, with its coefficient and its film."""

from _t2 import GREY, STILL, WATER, hatch, says, words
from _t2_05 import BACK, FILL, H_PIPE, LIQUID, eddy, math, page, rect, stream, ten

from chb.figlib import FULL, figure

ROWS = ((570.0, ["a warm pipe", "in still water"]), (H_PIPE, ["in a pipe,", "0.8 m/s"]), (4000.0, ["bubbles in", "a tea kettle"]), (34500.0, ["in a pipe,", "10 m/s"]))


@figure("t2-05-same-water-four-values-of-h", size=(FULL, 3.1), kind="graph",
        alt="Four small pictures of water at a wall stand over an axis in powers of ten: a warm pipe in still water at 570, a pipe with "
            "0.8 metres per second at 2900, a tea kettle at 4000, a pipe with 10 metres per second at 34,500. The layer at the wall "
            "gets thinner from the left to the right.")
def views(c):
    page(c, FULL, 3.1)
    at = lambda h: 1.0 + 11.4 * (math.log10(h) - 2.5) / 2.3                                        # noqa: E731
    c.arrow((0.6, 1.5), (13.0, 1.5), color="ink", width=0.9)
    for k in (3, 4):
        c.segment((at(10**k), 1.38), (at(10**k), 1.62), color="ink", width=0.9)
        words(c, at(10**k), 1.08, ten(k))
    words(c, 6.7, 0.5, "$h$ in W/(m² K)")
    for i, ((h, name), x) in enumerate(zip(ROWS, (1.75, 5.05, 8.35, 11.65))):
        film = 1000 * (0.68 if i == 2 else LIQUID["lam"]) / h               # the kettle has 100 °C
        rect(c, x - 1.3, 3.3, x + 1.3, 5.3, colour=None, fill=WATER, k=0.86, width=0, layer=BACK)
        hatch(c, x - 1.3, 3.0, x + 1.3, 3.3)
        t = max(0.62 * film, 0.025)
        rect(c, x - 1.3, 3.3, x + 1.3, 3.3 + t, colour=None, fill=STILL, k=0.35, width=0, layer=FILL)
        words(c, x, 6.25, name)
        c.path([(x, 2.95), (x, 2.45), (at(h), 1.95), (at(h), 1.62)], color=GREY, width=0.7, dash="dashed")
        c.circle((at(h), 1.5), 0.09, fill=WATER, color="ink", width=0.6)
        words(c, x, 5.62, f"film {film:.2g} mm", colour=STILL)
        if i == 0:
            for d in (-0.6, 0.1, 0.8):
                c.arrow((x + d, 4.0), (x + d, 4.8), color=WATER, width=0.7)
        elif i == 2:
            for d, z, r in ((-0.9, 3.55, 0.13), (-0.35, 4.0, 0.18), (0.25, 3.6, 0.14), (0.7, 4.45, 0.22), (-0.65, 4.75, 0.24), (1.0, 3.7, 0.12)):
                c.circle((x + d, z), r, color=WATER, width=0.8, fill="white")
        else:
            n = 3 if i == 1 else 5
            for d in range(n):
                eddy(c, x - 1.0 + 2.0 * d / (n - 1), 3.78 if i == 1 else 3.62, 0.24 if i == 1 else 0.17, turn=-1, start=d, width=0.8)
            for z in (4.4, 4.9):
                stream(c, (x - 1.1, z), (x + (0.1 if i == 1 else 1.15), z), width=1.0 if i == 1 else 1.6)
    for h, d, p in ((570.0, "570", 0), (H_PIPE, "2900", -0.42), (4000.0, "4000", 0.42), (34500.0, "34,500", 0)):
        words(c, at(h) + p, 1.08, d, colour=WATER)
    says(c, 13.2, 0.35, "computed for the pipe with 0.8 m/s")
