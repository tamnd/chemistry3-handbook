"""A3, Chapter 2: the lab, the wrong idea, the summary and the problems."""

from _a3_02 import (
    ANALYTE,
    BLANK,
    DISTURB,
    FINE,
    FULL,
    GREY,
    INK,
    Plot,
    figure,
    math,
    np,
    page,
    rect,
    slow,
    tint,
    twenty,
    unit,
    white,
    words,
)


@figure("a3-02-lab-grey-card", size=(FULL, 2.8), kind="drawing",
        alt="Left, a table from above. The window is at the left edge. The grey card and the white strip lean side by side on a stack of books at the top of the table. The phone stands on more books at the bottom, half a metre away, and two dashed lines show what it sees. Arrows of light come from the window. Right, the picture of the phone: the grey card with a small square inside a large one, and the white strip with one large square.")
def lab_card(c):
    page(c, FULL, 2.8)
    c.rounded_rect(1.3, 0.35, 7.6, 6.3, 0.1, color=GREY, width=1.0, fill=tint(GREY, 0.93))
    rect(c, 0.25, 0.9, 0.45, 5.8, tint(ANALYTE, 0.6), INK, 0.8)
    words(c, 0.1, 6.15, "window", pos="right")
    for y in (2.2, 3.35, 4.5):
        c.arrow((1.45, y), (2.6, y + 0.25), color=DISTURB, width=1.6)
    words(c, 1.5, 1.6, "daylight", DISTURB, pos="right", size=FINE)
    rect(c, 3.4, 5.25, 6.4, 6.05, "white", INK, 0.9)
    words(c, 4.9, 5.65, "books", size=FINE)
    rect(c, 3.6, 5.05, 5.3, 5.2, tint(GREY, 0.25), INK, 0.8)
    rect(c, 5.32, 5.05, 5.85, 5.2, "white", INK, 0.8)
    words(c, 4.35, 4.75, "grey card", size=FINE)
    words(c, 5.65, 4.75, "strip", size=FINE)
    rect(c, 3.9, 0.55, 5.6, 1.35, "white", INK, 0.9)
    words(c, 4.75, 0.9, "books", size=FINE)
    rect(c, 4.1, 1.4, 5.4, 1.62, INK)
    words(c, 5.55, 1.55, "phone", pos="right")
    for x in (3.25, 6.25):
        c.segment((4.75, 1.65), (x, 5.05), color=GREY, width=0.7, dash="dashed")
    c.arrow((6.95, 3.3), (6.95, 1.55), color=INK, width=0.8)
    c.arrow((6.95, 3.3), (6.95, 5.05), color=INK, width=0.8)
    words(c, 6.85, 3.3, "half a metre", pos="left", size=FINE)
    rect(c, 8.3, 1.35, 13.2, 5.6, tint(GREY, 0.82), INK, 1.2)
    rect(c, 8.75, 1.9, 11.5, 5.1, tint(GREY, 0.25), INK, 0.7)
    rect(c, 11.52, 1.9, 12.7, 5.1, "white", INK, 0.7)
    c.polygon([(9.35, 2.75), (10.95, 2.75), (10.95, 4.35), (9.35, 4.35)], fill=None, color="white", width=1.8)
    rect(c, 10.07, 3.47, 10.23, 3.63, DISTURB)
    c.polygon([(11.7, 3.1), (12.52, 3.1), (12.52, 3.92), (11.7, 3.92)], fill=None, color=INK, width=1.6)
    words(c, 10.75, 6.0, "what the phone sees")
    c.arrow((10.15, 0.95), (10.15, 3.4), color=DISTURB, width=1.0)
    words(c, 10.15, 0.65, "10 by 10 points", DISTURB, size=FINE)
    words(c, 12.3, 1.0, "300 by 300", size=FINE)
    c.arrow((12.3, 1.2), (12.15, 3.05), color=INK, width=0.8)
    c.arrow((12.0, 1.2), (10.99, 2.72), color=INK, width=0.8)


@figure("a3-02-lab-twenty-means", size=(FULL, 2.6), kind="graph",
        alt="An empty graph for your own points: picture 1 to 20 below, value of the square minus the mean of all twenty at the side, from minus 8 to plus 8. Twenty faint grey rings show a simulated afternoon: they scatter by about 2 and sink from left to right.")
def lab_graph(c):
    page(c, FULL, 2.6)
    y = twenty()[0]
    y = y - y.mean()
    p = Plot(c, (1.3, 1.2, 13.0, 5.6), (0, 21), (-8, 8))
    for v in range(-8, 9, 2):
        p.level(v, color=tint(GREY, 0.75 if v else 0.3), dash="solid", width=0.4 if v else 0.9)
    for k in range(1, 21):
        p.upright(k, color=tint(GREY, 0.8), dash="solid", width=0.4)
    p.axes((1, 4, 8, 12, 16, 20), range(-8, 9, 4), "picture, one every half minute", "value, minus the mean of all twenty")
    p.dots(range(1, 21), y, 2.4, tint(GREY, 0.25), hollow=True)


@figure("a3-02-misconception-always-repeat", size=(FULL, 2.5), kind="graph",
        alt="The mean of all readings so far against the number of readings, from 1 to 1000 in powers of ten. At first it jumps up and down between about 45 and 57, then it becomes calmer and settles at 52. A broken line below it, at 50, is the true value. The gap of 2 between them stays.")
def always(c):
    page(c, FULL, 2.5)
    y = 52 + white(12, 1000, 5)
    n = np.arange(1, 1001)
    m = y.cumsum() / n
    assert abs(m[-1] - 52) < 0.12 and m.min() > 44 and m.max() < 60, (m[-1], m.min(), m.max())
    p = Plot(c, (1.2, 1.2, 11.3, 5.3), (1, 1000), (44, 60), logx=True)
    p.axes((1, 10, 100, 1000), (45, 50, 55, 60), "number of readings", "mean so far", fx=lambda v: f"{v:g}")
    p.level(50, color=ANALYTE, width=1.6)
    p.points(n, m, DISTURB, 1.6)
    words(c, 11.5, p.v(52.4), "steady: 52", DISTURB, pos="right")
    words(c, 11.5, p.v(49.6), "true: 50", ANALYTE, pos="right")


@figure("a3-02-summary-shrinks-or-grows", size=(FULL, 3.4), kind="graph",
        alt="A table of four rows. Fur, the count noise: the mean of many readings shrinks it, as one through the root of n. Waves, the slow noise: hardly any use. A walk, the drift: it grows. A regular wave, the mains: it vanishes if you take whole waves. In each row stands a small record, and at the right a small curve of the error against the number of readings.")
def summary(c):
    page(c, FULL, 3.4)
    words(c, 2.0, 8.2, r"\textbf{the record}")
    words(c, 6.9, 8.2, r"\textbf{what a mean does}")
    words(c, 11.6, 8.2, r"\textbf{error against $n$}")
    k = np.arange(120)
    x = np.linspace(1, 20, 80)
    rows = (("fur: the count", "it shrinks,", r"by $1/\sqrt{n}$", unit(white(51, 120)), 1 / np.sqrt(x), ANALYTE),
            ("waves: slow noise", "hardly any use:", "neighbours go together", unit(slow(52, 120, 0.96)), 0.55 + 0.45 / x**0.6, BLANK),
            ("a walk: drift", "it grows", "with each repeat", unit(k + 5 * white(53, 120)), x / 20, DISTURB),
            ("a regular wave: the mains", "it vanishes", "after whole waves", unit(np.sin(2 * np.pi * k / 20)), abs(np.sinc(x / 5)), INK))
    for j, (name, a, b, y, e, ink) in enumerate(rows):
        y0 = 6.05 - 1.95 * j
        c.segment((0.1, y0 + 1.87), (13.3, y0 + 1.87), color=tint(GREY, 0.5), width=0.6)
        p = Plot(c, (0.2, y0 + 0.5, 3.9, y0 + 1.75), (0, 119), (-3.4, 3.4))
        p.points(k, y, ink, 0.9)
        words(c, 2.05, y0 + 0.25, name, size=FINE)
        words(c, 6.9, y0 + 1.25, a)
        words(c, 6.9, y0 + 0.8, b)
        q = Plot(c, (10.1, y0 + 0.35, 13.1, y0 + 1.65), (0, 20.5), (0, 1.08))
        q.axes()
        q.points(x, e, ink, 1.8)


def ratio(photons, share, dark):
    return share * photons / np.sqrt(share * photons + dark)


@figure("a3-02-problem-two-detectors", size=(FULL, 2.7), kind="graph",
        alt="The signal-to-noise ratio of two detectors against the photons in a second, from 100 to a million, both axes in powers of ten. Detector A, blue, starts lower than B, orange and broken, crosses it between 1,000 and 10,000 photons, and is higher from there on.")
def two_detectors(c):
    page(c, FULL, 2.7)
    x = np.geomspace(100, 1e6, 200)
    a, b = ratio(x, 0.8, 1e4), ratio(x, 0.1, 10)
    assert round(float(ratio(1e5, 0.8, 1e4))) == 267 and round(float(ratio(1e3, 0.1, 10)), 1) == 9.5 and abs(ratio(1671, 0.8, 1e4) / ratio(1671, 0.1, 10) - 1) < 1e-3
    p = Plot(c, (1.4, 1.2, 12.9, 5.8), (100, 1e6), (0.5, 1000), logx=True, logy=True)
    for d in (100, 1000, 1e4, 1e5):
        for m in range(2, 10):
            p.upright(d * m, color=tint(GREY, 0.85), dash="solid", width=0.3)
    p.axes((100, 1000, 1e4, 1e5, 1e6), (1, 10, 100, 1000), "photons in one second", "$S/N$", grid=True, fx=lambda v: f"{v:,.0f}", fy=lambda v: f"{v:,.0f}")
    p.points(x, a, ANALYTE, 2.2)
    p.points(x, b, DISTURB, 2.2, dash="dashed")
    p.text(1.3e5, 520, "A", ANALYTE, size="large")
    p.text(1.6e5, 62, "B", DISTURB, size="large")


BLANKS, WATER = (20.0, 21.1, 21.9, 23.1, 24.0, 24.9, 26.0), (32.5, 33.6, 34.4, 35.6, 36.5, 37.4)


@figure("a3-02-problem-drift-hour", size=(FULL, 2.5), kind="graph",
        alt="Readings in one hour. Seven hollow circles, the blanks, climb from 20 to 26. Between them in time, six full dots, the water, climb from 32.5 to 37.4.")
def drift_hour(c):
    page(c, FULL, 2.5)
    p = Plot(c, (1.2, 1.2, 11.9, 5.3), (-2, 62), (15, 40))
    p.axes(range(0, 61, 10), (20, 30, 40), "time, min", "reading", grid=True)
    p.dots(range(0, 61, 10), BLANKS, 3.0, BLANK, hollow=True)
    p.dots(range(5, 56, 10), WATER, 3.0, ANALYTE)
    words(c, 12.1, p.v(37.4), "water", ANALYTE, pos="right")
    words(c, 12.1, p.v(26.0), "blank", BLANK, pos="right")


@figure("a3-02-answer-drift-hour", size=(FULL, 2.4), kind="graph",
        alt="The six signals against the time. With the first blank only they climb from 12.5 to 17.4. With the blanks on both sides they lie on one level at 12.0.")
def drift_answer(c):
    page(c, FULL, 2.4)
    one = [w - BLANKS[0] for w in WATER]
    both = [w - (a + b) / 2 for w, a, b in zip(WATER, BLANKS, BLANKS[1:], strict=False)]
    assert abs(np.mean(one) - 15) < 1e-9 and abs(np.mean(both) - 12) < 1e-9 and round(math.sqrt(np.var(both, ddof=1)), 2) == 0.08
    p = Plot(c, (1.2, 1.2, 9.6, 5.1), (0, 60), (10, 19))
    p.axes(range(0, 61, 10), (10, 12, 14, 16, 18), "time, min", "signal", grid=True)
    for y, ink in ((one, DISTURB), (both, ANALYTE)):
        p.points(range(5, 56, 10), y, ink, 1.0)
        p.dots(range(5, 56, 10), y, 3.0, ink)
    words(c, 9.4, p.v(17.4), "first blank only", DISTURB, pos="right")
    words(c, 9.4, p.v(12), "blanks on both sides", ANALYTE, pos="right")


