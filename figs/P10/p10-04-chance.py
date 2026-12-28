"""P10, Chapter 4, Section 4.2: many boxes, the shape for a mean of 4, a bell over bars, nothing came, and the bars of the check question."""

from _p10_04 import *


@figure("p10-04-rare-chances-add-up", size=(FULL, 1.75), aspect="auto", kind="particles",
        alt="Four square fields of 100 small boxes. In each field a few boxes are full: 3, 7, 3 and 5 of them, simulated with a chance of 4 in 100 for each box.")
def boxes(c):
    page(c, FULL, 1.75)
    rng = random.Random(7)
    got = []
    for f in range(4):
        x0, n = 0.35 + 3.25 * f, 0
        for k in range(100):
            i, j = k % 10, k // 10
            full = rng.random() < 0.04
            n += full
            rect(c, x0 + 0.28 * i, 0.95 + 0.28 * j, x0 + 0.28 * (i + 1), 0.95 + 0.28 * (j + 1), colour="#B8C0CA", width=0.5, fill=COUNT if full else "#ffffff", layer=FILL)
        rect(c, x0, 0.95, x0 + 2.8, 3.75, colour=GREY, width=1.0)
        words(c, x0 + 1.4, 0.5, f"{n} clicks")
        got.append(n)
    assert got == [3, 7, 3, 5]
    says(c, 12.9, 4.1, "simulated, seed 7")


@figure("p10-04-shape-for-a-mean", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="A bar chart of the chance of 0 to 12 clicks for a mean of 4, in percent: 1.8, 7.3, 14.7, 19.5, 19.5, 15.6, 10.4, 6.0, 3.0, 1.3, 0.5, 0.2 and 0.1. The bars from 2 to 6 are dark.")
def shape(c):
    page(c, FULL, 2.8)
    at = plot(c, (1.2, 1.25, 12.6, 5.9), (-0.7, 12.7), (0, 22), range(13), (0, 5, 10, 15, 20), "clicks in one minute", "chance in percent")
    rows = [(n, 100 * chance(n, 4)) for n in range(13)]
    assert [round(v, 1) for _, v in rows] == [1.8, 7.3, 14.7, 19.5, 19.5, 15.6, 10.4, 6.0, 3.0, 1.3, 0.5, 0.2, 0.1]
    bars(c, at, rows, share=lambda n: 0.35 if 2 <= n <= 6 else 0.75)
    for n, v in rows:
        x, y = at(n, v)
        words(c, x, y + 0.25, f"{v:.1f}")
    says(c, 12.6, 6.4, "computed for a mean of 4")


@figure("p10-04-bell-over-bars", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two bar charts with a bell curve over each. Left, for a mean of 4, the bars lean to the left, end at zero and do not follow the bell, which goes on below zero. Right, for a mean of 40, bars and bell can hardly be told apart.")
def over(c):
    page(c, FULL, 2.6)
    for x0, m, lo, hi, top, ticks, yt in ((1.1, 4, -3, 13, 22, (0, 4, 8, 12), (0, 10, 20)), (7.9, 40, 16, 64, 7, (20, 30, 40, 50, 60), (0, 2, 4, 6))):
        at = plot(c, (x0, 1.2, x0 + 4.8, 5.2), (lo, hi), (0, top), ticks, yt, "clicks", "chance in percent")
        bars(c, at, [(n, 100 * chance(n, m)) for n in range(max(0, lo + 1), hi)], wide=0.86, share=0.6)
        curve(c, at, lambda u, m=m: 100 * bell(u, m, math.sqrt(m)), lo, hi, colour=SAMPLE, width=1.8, layer=MARK)
        words(c, x0 + 3.9, 4.75, f"mean {m}")
    says(c, 12.75, 6.2, "computed")


@figure("p10-04-nothing-came", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The chance to see no click against the mean from 0 to 6. The curve falls from 100 percent at 0 to 37 percent at 1, 14 percent at 2, 5 percent at 3 and 1.8 percent at 4. The place 3 with 5 percent is marked.")
def silent(c):
    page(c, FULL, 2.6)
    at = plot(c, (1.4, 1.25, 12.4, 5.4), (0, 6), (0, 100), range(7), (0, 20, 40, 60, 80, 100), "mean number of clicks in the time of the measurement", "chance of no click, in percent")
    curve(c, at, lambda m: 100 * math.exp(-m), 0, 6, colour=COUNT, width=2.0)
    for m, w in ((1, r"37\,\%"), (2, r"14\,\%"), (4, r"1.8\,\%")):
        x, y = at(m, 100 * math.exp(-m))
        mark(c, x, y)
        words(c, x + 0.12, y + 0.28, w, pos="right", gap=0)
    x, y = at(3, 100 * math.exp(-3))
    mark(c, x, y, colour=SAMPLE, r=0.1)
    c.path([(x + 0.75, y + 1.35), (x + 0.06, y + 0.2)], arrow="->", color=SAMPLE, width=1.4)
    words(c, x + 0.85, y + 1.5, r"three expected, none seen: 5\,\%", pos="right", gap=0)
    says(c, 12.6, 5.95, "computed")


@figure("p10-04-check-what-chance", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A bar chart of the chance of 0 to 7 clicks for one mean that is not given. The bars are about 5, 15, 22, 22, 17, 10, 5 and 2 percent high. The bars for 2 and 3 are equal.")
def check(c):
    page(c, FULL, 2.6)
    at = plot(c, (1.2, 1.25, 12.4, 5.6), (-0.7, 7.7), (0, 25), range(8), (0, 5, 10, 15, 20, 25), "clicks", "chance in percent", grid=False)
    for v in range(5, 30, 5):
        c.segment(at(-0.7, v), at(7.7, v), color="light", width=0.6, layer=BACK)
    rows = [(n, 100 * chance(n, 3)) for n in range(8)]
    assert [round(v) for _, v in rows] == [5, 15, 22, 22, 17, 10, 5, 2]
    bars(c, at, rows, wide=0.7)
    says(c, 12.6, 6.1, "computed")
