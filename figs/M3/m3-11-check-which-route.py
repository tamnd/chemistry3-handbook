"""M3, Chapter 11, Section 11.1. Check question: three cuts through a metal, and three ways to it."""

# names
from _m3 import page, rect, says, words
from _m3_11 import casting, crowd, oval, wholes
from _micro import cells, grains, starts

from chb.figlib import FULL, MARK, figure
# end

H = 1.95


@figure("m3-11-check-which-route", size=(FULL, H), kind="drawing",
        alt="Three square cuts. In 1 small grains at the left edge and long grains that run to the right. In 2 round grains with white pores at their corners. In 3 a layer of tiny upright grains on top of a ground of large grains.")
def draw(c):
    page(c, FULL, H)
    W, S, y0 = 3.9, 3.0, 0.85
    xs = [0.35 + 4.45 * k for k in range(3)]
    seeds, grain, _ = casting(W, S, right=False, pitch=0.42, seed=3)
    wholes(c, seeds, grain, W, S, xs[0], y0, 1.0)
    seeds, pores = crowd(W, S, 42, 8, holes=0.13)
    grains(c, cells(seeds, W, S), xs[1], y0, 1.0, frame=False)
    for x, y, r in pores[::2]:
        oval(c, xs[1] + x, y0 + y, r, r)
    grains(c, cells(starts(9, W, 2.1, seed=4), W, 2.1), xs[2], y0, 1.0, frame=False)
    thin = [(0.065 + 0.13 * k, 0.45) for k in range(30)]
    grains(c, cells(thin, W, S - 2.1), xs[2], y0 + 2.1, 1.0, fill=lambda i: ("#F3DBBB", "#EAC899", "#FAEFDD")[i % 3], width=0.7, frame=False)
    c.segment((xs[2], y0 + 2.1), (xs[2] + W, y0 + 2.1), width=1.6, layer=MARK)
    for k, x0 in enumerate(xs):
        rect(c, x0, y0, x0 + W, y0 + S, width=1.3, layer=MARK)
        words(c, x0 + W / 2, y0 + S + 0.35, r"\textbf{" + str(k + 1) + "}")
    says(c, 13.35, 0.35, "invented patterns")
