"""T2, Chapter 1, fig:stw-summary-why-stir. The chapter in four pictures: walk, clock, slope and fold."""

from _t2 import GREY, MOLECULES, SUGAR, WATER, flux, tint, words
from _t2_01 import MARK, math, page, random, rect, walk

from chb.figlib import FULL, figure


@figure("t2-01-summary-why-stir", size=(FULL, 2.7), kind="drawing",
        alt="Four panels. A crooked walk with the word walk, a square of four tiles with the word clock, a falling curve with an "
            "arrow of dots with the word slope, and thin bands with the word fold.")
def views(c):
    page(c, FULL, 2.7)
    rng = random.Random(480)
    for i, (name, line) in enumerate((("the walk", "no aim, equal chances"), ("the clock", "2 × way, 4 × time"), ("the slope",
            "steep means fast"), ("the fold", "half the way, ¼ of the time"))):
        x = 0.45 + 3.2 * i
        c.rounded_rect(x, 2.0, x + 2.9, 5.6, 0.12, color=GREY, width=0.9)
        words(c, x + 1.45, 6.1, name)
        m = x + 1.45
        if i == 0:
            w = walk(rng, 20)
            c.segment((m, 2.25), (m, 5.35), color=tint(GREY, 0.5), width=0.6, dash="dashed")
            c.path([(m + 0.17 * p, 2.3 + 0.15 * k) for k, p in enumerate(w)], color=MOLECULES, width=1.5)
            c.circle((m, 2.3), 0.08, fill="ink", color="ink", width=0.4, layer=MARK)
            c.circle((m + 0.17 * w[-1], 5.3), 0.09, fill=SUGAR, color=SUGAR, width=0.4, layer=MARK)
        elif i == 1:
            for a in range(2):
                for b in range(2):
                    rect(c, x + 0.6 + 0.86 * a, 2.95 + 0.86 * b, x + 1.4 + 0.86 * a, 3.75 + 0.86 * b, colour=SUGAR, fill=SUGAR, k=0.75)
            c.arrow((x + 0.6, 2.5), (x + 2.3, 2.5), color=WATER, width=1.8)
        elif i == 2:
            c.path([(x + 0.3 + 2.3 * k / 40, 3.1 + 2.1 / (1 + math.exp((k - 17) / 4))) for k in range(41)], color=MOLECULES, width=1.9)
            flux(c, (x + 0.7, 2.55), (x + 2.2, 2.55), "molecules", width=1.5)
        else:
            for k in range(8):
                rect(c, x + 0.4, 2.55 + 0.32 * k, x + 2.5, 2.55 + 0.32 * k + 0.13, colour=None, fill=SUGAR, k=0.0, width=0)
        words(c, m, 1.3, line.split(", ") if i != 2 else line, colour="mutedtext")
