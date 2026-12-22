"""P2, Chapter 2, fig:sol-burette-reading. Three pieces of a burette to read. The answers are in the text of the lab."""

from _p2_02 import BASE, tint

from chb.figlib import BACK, FULL, figure

READINGS = (0.40, 21.20, 41.95)          # mL; the first two are the start and the end of titration 4 in the table
assert round(READINGS[1] - READINGS[0], 2) == 20.80


@figure("p2-02-burette-reading", size=(FULL, 1.9), panels=3, kind="apparatus",
        alt="Three enlarged pieces of a burette with ten small marks for each millilitre. The number grows downward. The "
            "lowest point of the curved surface is at 0.40, at 21.20 and at 41.95 millilitres.")
def burette_reading(*panels):
    for c, value in zip(panels, READINGS, strict=True):
        w, k = 2.6, 0.62                                   # width; height of 0.1 mL
        first = int(value * 10 + 1e-9) - 4                  # tenths at the top of the piece
        top, low = 0.0, -6.7 * k

        def y(v, top=first):
            return -(v * 10 - top) * k
        bow = [(w * i / 24, y(value) + 0.42 * (2 * i / 24 - 1) ** 2) for i in range(25)]
        c.path([(0, low), *bow, (w, low)], color=None, closed=True, layer=BACK, fill=tint(BASE, 0.72))
        c.path(bow, color=BASE, width=1.0)
        for x in (0, w):
            c.path([(x, low), (x, top + 0.4)], width=1.3)
        for t in range(first, first + 7):
            long = 1.15 if t % 10 == 0 else 0.85 if t % 5 == 0 else 0.55
            c.segment((0, y(t / 10)), (long, y(t / 10)), width=0.8)
            if t % 10 == 0:
                c.text((-0.2, y(t / 10)), str(t // 10), pos="left", gap=0)
