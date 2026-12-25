"""A3, Chapter 2, Section 5: what a filter takes away, and the wheel in the beam."""

from _a3_02 import (
    ANALYTE,
    DISTURB,
    FINE,
    FULL,
    GREY,
    INK,
    Plot,
    bell,
    figure,
    np,
    page,
    slow,
    tint,
    white,
    window,
    words,
)


@figure("a3-02-smoothing-eats-a-peak", size=(FULL, 2.7), kind="spectrum",
        alt="Four graphs with the same scale beside each other. In each a pale grey hill with the height 100 shows the true peak. The raw record trembles around it. With a window of 3 points the line is a little calmer. With 9 points it is calm and its top is at 83. With 27 points it is a low wide hill with its top at 37.")
def smoothing(c):
    page(c, FULL, 2.7)
    x = np.arange(121)
    true = bell(x, 60, 4, 100)
    raw = true + white(12, 121, 8)
    for j, (m, left) in enumerate(((1, 100), (3, 98), (9, 83), (27, 37))):
        clean = window(true, m)
        assert abs(clean.max() - left) < 0.6, clean.max()
        x0 = 0.95 + 3.16 * j
        p = Plot(c, (x0, 0.85, x0 + 2.9, 5.5), (20, 100), (-25, 125))
        p.axes((), (0, 50, 100) if j == 0 else (), "", "height" if j == 0 else "", left=j == 0, bottom=False)
        k = slice(20, 101)
        c.polygon([p.at(20, 0)] + [p.at(float(a), float(b)) for a, b in zip(x[k], true[k], strict=True)] + [p.at(100, 0)], fill=tint(GREY, 0.72), color=None)
        p.level(100, dash="dotted")
        p.points(x[k], window(raw, m)[k], ANALYTE, 1.3)
        words(c, x0 + 1.45, 0.62, "raw" if m == 1 else f"{m} points")
        words(c, x0 + 1.45, 0.22, f"{left} \\% of the height", DISTURB if left < 90 else INK, size=FINE)


@figure("a3-02-chopped-light", size=(FULL, 3.0), kind="graph",
        alt="Above, a record that jumps up and down between light on and light off, twenty times, while the lower edge of it wanders in large slow waves. Blue dots mark light on, hollow grey ones light off. Below, on the same scale, twenty dots, one for each time that the light was on, lie nearly on one level, close to the true value 10.")
def chopped(c):
    page(c, FULL, 3.0)
    n = 41
    base = 9 * slow(5, n, 0.93)
    on = np.arange(n) % 2 == 1
    y = base + 10 * on + white(6, n, 0.5)
    signal = np.array([y[k] - (y[k - 1] + y[k + 1]) / 2 for k in range(1, n, 2)])
    lo, hi = float(y.min()) - 2, float(y.max()) + 2
    assert abs(signal.mean() - 10) < 0.8 and signal.std() < y[~on].std() / 3, (signal.mean(), signal.std(), y[~on].std())
    p = Plot(c, (1.0, 3.2, 13.0, 6.7), (-0.5, 40.5), (lo, hi))
    xs = np.repeat(np.arange(n), 2) + np.tile((-0.5, 0.5), n)
    p.points(xs, np.repeat(y, 2), tint(GREY, 0.35), 1.0)
    p.dots(np.flatnonzero(on), y[on], 2.0, ANALYTE)
    p.dots(np.flatnonzero(~on), y[~on], 2.0, GREY, hollow=True)
    words(c, 0.2, 7.1, "What the detector gives", pos="right")
    for x, said, ink, hollow in ((8.6, "light on", ANALYTE, False), (10.9, "light off", GREY, True)):
        c.point((x, 7.1), color=ink, r=2.2, hollow=hollow)
        words(c, x + 0.2, 7.1, said, ink, pos="right")
    q = Plot(c, (1.0, 0.7, 13.0, 2.3), (-0.5, 40.5), (0, 16))
    q.axes((), (0, 10), "time", "")
    q.level(10)
    q.dots(range(1, n, 2), signal, 2.6, ANALYTE)
    words(c, 0.2, 2.7, "On, minus the mean of its two neighbours off", pos="right")


