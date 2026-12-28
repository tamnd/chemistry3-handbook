"""P8, Chapter 8: the members of one ball at four times. The times are those of the estimate of the page."""

import math

from _p8_08 import CMC, EDGE, FULL, LABEL, N, bend_of, figure, head, page, polar, says, soap, words

D, R, NA = 5e-10, 2.5e-9, 6.02214076e23
STEP = 1 / (4 * math.pi * D * R * NA * 1000 * CMC / 1000)             # seconds between two that come
ALL = N * STEP
assert round(STEP * 1e9) == 13 and round(ALL * 1e6, 1) == 0.8
SHOWN = 20                                                            # members in the plane of the cut
HALF, ONE = ALL * math.log(2), ALL * math.log(SHOWN)
assert round(HALF * 1e6, 1) == 0.5 and round(ONE * 1e6, 1) == 2.3
KEEP = (set(range(20)), set(range(20)) - {3}, {0, 1, 4, 6, 7, 10, 13, 15, 16, 19}, {8})


@figure("p8-08-life-of-a-ball", size=(FULL, 2.2), kind="story",
        alt="One ball at four times. At the start all twenty molecules of the cut are marked red with a dark ring. After 13 nanoseconds one "
            "of them leaves. After 0.5 microseconds ten of the twenty are marked, and the others are new and grey. After 2.3 microseconds "
            "one marked molecule is left. The ball has the same size each time.")
def life(c):
    page(c, FULL, 2.2)
    for k, (keep, say, more) in enumerate(zip(KEEP, ("start", "13 ns", "0.5 µs", "2.3 µs"),
                                              ("all are marked", "one leaves", "half are left", "one in twenty"), strict=True)):
        m = (1.8 + 3.3 * k, 3.05)
        for j in range(SHOWN):
            a = 90 - 360 * j / SHOWN
            if k == 1 and j == 3:
                continue
            old = j in keep
            p = polar(m, a, 1.32)
            soap(c, p, a + 180, 0, 1.05 * (0.72 if j % 2 else 1), 0.15, bend=bend_of(j, 24), width=1.0, ink="white")
            head(c, p, 0.155, -1, colour="#C81E3C" if old else "#9AA3AE")
            if old:
                c.circle(p, 0.17, color="ink", width=1.1, layer=LABEL)
        if k == 1:
            p = polar(m, 36, 1.75)
            soap(c, p, 200, 0, 0.9, 0.15, bend=20, width=1.0, ink="white")
            head(c, p, 0.155, -1, colour="#C81E3C")
            c.circle(p, 0.17, color="ink", width=1.1, layer=LABEL)
        words(c, m[0], 5.15, say)
        words(c, m[0], 1.05, more, colour="mutedtext")
        if k < 3:
            c.segment((m[0] + 1.5, 5.15), (m[0] + 1.9, 5.15), arrow="->", width=1.3, color=EDGE)
    says(c, 13.3, 0.35, "our estimate")
