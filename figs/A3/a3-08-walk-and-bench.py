"""A3, Chapter 8, fig:ppr-benches. Two walkers with one speed and different rests: 24 and 48 of 60 minutes on the way."""

from _a3_08 import FIRST, GREY, PENCIL, SECOND, model, page, pl, words
from chb.figlib import FULL, figure

H = 2.9


@figure("a3-08-walk-and-bench", size=(FULL, H), kind="story",
        alt="Two paths with benches at the same places. The first walker has rested on each of the first six benches, 6 minutes each time, and stands at the sixth "
            "bench after 60 minutes. The second one has rested on two benches and is twice as far. A note says that both walk 4 minutes from one bench to the next.")
def walk(c):
    page(c, FULL, H)
    left, step = 0.7, 1.0
    for y, ink, sat, n, text in ((4.3, FIRST, range(1, 7), 6, "24 min on the way, 36 min on benches"),
                                 (1.25, SECOND, (4, 9), 12, "48 min on the way, 12 min on benches")):
        c.segment((0.3, y), (13.2, y), color=GREY, width=0.9)
        c.path([(left, y + 0.12), (left + step * n, y + 0.12)], color=ink, width=2.2)
        for k in range(1, 13):
            x = left + step * k
            here = k in sat
            c.polygon([(x - 0.26, y - 0.42), (x + 0.26, y - 0.42), (x + 0.26, y - 0.32), (x - 0.26, y - 0.32)], fill=ink if here else "white", color=ink if here else GREY, width=0.8)
            for s in (-0.18, 0.18):
                c.segment((x + s, y - 0.42), (x + s, y - 0.62), color=ink if here else GREY, width=0.9)
            if here:
                words(c, x, y - 0.88, "6 min", ink)
        pl.person(c, (left + step * n, y + 0.2), 1.45, color=ink)
        words(c, 7.4 if n == 6 else 0.95, y + 0.95, text, ink, "right")
    c.segment((left, 0.6), (left, 5.6), color=PENCIL, width=0.9, dash="dashed")
    words(c, 0.3, 6.95, "The way from bench to bench takes both of them 4 minutes. After 60 minutes:", pos="right")
    model(c, 13.3, 6.4)
