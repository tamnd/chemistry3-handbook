"""F5, Chapter 7, Section 5: many scans, the mean of neighbours, the parabola, and what smoothing costs."""

from _f5_07 import BACK, CHOSEN, FULL, INK, LOST, RAW, Plot, figure, letter, mean_of, np, page, parabola_of, words

SIGMA = 4


def bell(x, top=0.0, w=SIGMA, h=1.0):
    return h * np.exp(-((np.asarray(x, float) - top) / w) ** 2 / 2)


def noise(n, seed):
    return np.random.default_rng(seed).normal(size=n)


@figure("f5-07-sixteen-scans", size=(FULL, 2.0), kind="graph",
        alt="Three records of one weak peak. After 1 scan noise twice as high as the peak hides it. After 16 scans the noise is half as high, and the peak shows. After 256 scans it is an eighth, and the peak is clean.")
def scans(c):
    page(c, FULL, 2.0)
    x = np.arange(-60, 61)
    for k, n in enumerate((1, 16, 256)):
        x0 = 0.3 + 4.45 * k
        p = Plot(c, (x0, 0.6, x0 + 3.9, 4.35), (-60, 60), (-5.5, 6.2))
        s = 2 / np.sqrt(n)
        p.points(x, bell(x, 0, 8) + s * noise(121, 40 + k), width=0.8)
        p.curve(lambda t: bell(t, 0, 8), color=CHOSEN, width=1.3)
        p.axes(left=False)
        words(c, x0 + 1.95, 4.7, f"{n} scan" + "s" * (n > 1))


@figure("f5-07-mean-of-neighbours", size=(FULL, 2.3), kind="graph",
        alt="Nine dots, 0, 0, 1, 3, 8, 3, 1, 0, 0. A blue frame holds the first five of them, and a blue ring at the middle one shows their mean 2.4. A dashed frame is one step further on. The five means are 2.4, 3.0, 3.2, 3.0, 2.4. The first two and the last two places have no ring.")
def neighbours(c):
    page(c, FULL, 2.3)
    y = np.array([0, 0, 1, 3, 8, 3, 1, 0, 0.0])
    n = np.arange(9)
    mean = mean_of(y, 2)
    assert np.allclose(mean, [2.4, 3.0, 3.2, 3.0, 2.4])
    p = Plot(c, (0.6, 1.15, 10.0, 5.0), (-0.6, 8.6), (-0.6, 8.8))
    for a, dash, dy in ((0, "solid", 0), (1, "dashed", 0.12)):
        (x0, y0), (x1, y1) = p.at(a - 0.4, -0.45), p.at(a + 4.4, 8.6)
        c.rounded_rect(x0, y0 - dy / 2, x1, y1 + dy, 0.15, color=CHOSEN if a == 0 else RAW, width=1.2, dash=dash)
    p.axes(range(9), left=False, xlabel="place")
    p.points(n, y, color="#C4C9D1", width=0.8)
    p.dots(n, y, r=3)
    p.points(n[2:-2], mean, color=CHOSEN, width=0.8)
    p.dots(n[2:-2], mean, r=3.4, color=CHOSEN, hollow=True)
    p.text(2, 3.5, "2.4", CHOSEN)
    p.text(5.45, 7.5, "one step on", RAW, pos="right")
    for x, low, high in ((0, 0.9, 1.7), (7, 0.9, 1.7)):
        p.text(x + 0.5, high + 0.2, "no mean" if x else "", RAW)
    c.point((10.6, 4.3), color=INK, r=3)
    words(c, 10.85, 4.3, "reading", pos="right")
    c.point((10.6, 3.6), color=CHOSEN, r=3.4, hollow=True)
    words(c, 10.85, 3.6, "mean of five", CHOSEN, pos="right")


@figure("f5-07-parabola-through-five", size=(4.4, 2.1), kind="graph",
        alt="Five dots, 6, 9, 10, 9, 6, on a blue parabola with its top at 10. A dashed orange line at 8, their mean, passes two units below the top.")
def parabola(c):
    page(c, 4.4, 2.1)
    p = Plot(c, (1.0, 1.1, 8.2, 5.0), (-2.6, 2.6), (3.5, 10.8))
    p.curve(lambda x: 10 - x * x, -2.5, 2.5, color=CHOSEN, width=1.6)
    p.level(8, -2.6, 2.6, color=LOST, width=1.3)
    p.dots(range(-2, 3), [6, 9, 10, 9, 6], r=3.2)
    p.axes((-2, -1, 0, 1, 2), (4, 6, 8, 10), "place from the middle")
    words(c, 8.4, p.at(0, 8)[1], "mean, 8", LOST, pos="right")
    words(c, 8.4, p.at(0, 10)[1], "parabola, 10", CHOSEN, pos="right")


GRASS = np.arange(-50, 51)
NOISY = bell(GRASS) + 0.1 * noise(101, 12)


@figure("f5-07-smooth-too-much", size=(FULL, 2.1), kind="graph",
        alt="A noisy peak of 101 dots with the height 1. A blue curve, the mean over 11 points, has less noise and reaches only three quarters of the height. A dashed curve shows the true peak.")
def too_much(c):
    page(c, FULL, 2.1)
    p = Plot(c, (1.0, 1.1, 13.0, 4.9), (-50, 50), (-0.3, 1.25))
    p.dots(GRASS, NOISY, r=1.7, color=RAW)
    p.curve(bell, color=INK, width=1.0, dash="dashed")
    p.points(GRASS[5:-5], mean_of(NOISY, 5), color=CHOSEN, width=1.7)
    p.axes((-40, -20, 0, 20, 40), (0, 0.5, 1), "place")
    p.text(14, 0.75, "mean over 11 points", CHOSEN, pos="right")
    p.text(14, 1.05, "the true peak, dashed", pos="right")


@figure("f5-07-same-area-less-height", size=(FULL, 2.2), kind="graph",
        alt="Two graphs of a bell and its smoothed copies. Left, the mean of 5, 11 and 21 points: heights 0.94, 0.76 and 0.47, each wider than the last. Right, the parabola through 5, 11 and 21 points: 1.00, 0.97 and 0.83, with small dips at the feet for 21.")
def same_area(c):
    page(c, FULL, 2.2)
    x = np.arange(-60, 61)
    y = bell(x)
    for k, (way, name) in enumerate(((mean_of, "mean of the neighbours"), (parabola_of, "parabola"))):
        x0 = 1.0 + 6.5 * k
        p = Plot(c, (x0, 1.1, x0 + 5.8, 4.7), (-22, 22), (-0.12, 1.08))
        p.curve(bell, color=RAW, width=1.0, dash="dashed")
        for m, col, dash in ((2, INK, "solid"), (5, CHOSEN, "solid"), (10, LOST, "solid")):
            z = way(y, m)
            at = x[m:len(x) - m]
            assert abs(z.sum() - y.sum()) < 1e-3
            assert abs(z.max() - ((0.941, 0.758, 0.473), (0.999, 0.974, 0.827))[k][(2, 5, 10).index(m)]) < 6e-4
            keep = np.abs(at) <= 22
            p.points(at[keep], z[keep], color=col, width=1.5, dash=dash)
        p.axes((-20, -10, 0, 10, 20), (0, 0.5, 1) if k == 0 else (), "place in points", zero=True)
        words(c, x0 + 2.9, 5.15, name)
        for m, col, place in ((2, INK, 0.93), (5, CHOSEN, 0.76), (10, LOST, 0.59)):
            p.text(10.5, place, f"{2 * m + 1} points", col, pos="right")


FEW = np.arange(-30, 31)
DOTS = bell(FEW) + 0.07 * noise(61, 5)


@figure("f5-07-error-smooth-is-better", size=(FULL, 2.1), kind="graph",
        alt="Left: noisy dots, and the true curve goes through the middle of them. Right: the mean of 21 points, a smooth orange curve with a cross. Its top is at half the height of the true curve, and it is far too wide.")
def error(c):
    page(c, FULL, 2.1)
    for k in range(2):
        x0 = 0.4 + 6.7 * k
        p = Plot(c, (x0, 0.85, x0 + 6.0, 4.5), (-20, 20), (-0.25, 1.2))
        keep = np.abs(FEW) <= 20
        if k == 0:
            p.dots(FEW[keep], DOTS[keep], r=2.0, color=INK)
            p.curve(bell, color=CHOSEN, width=1.4)
        else:
            p.curve(bell, color=CHOSEN, width=1.0, dash="dashed")
            p.points(FEW[10:-10], mean_of(DOTS, 10), color=LOST, width=1.8)
            x, y = p.at(-15.5, 1.0)
            for s in (-1, 1):
                c.segment((x - 0.18, y - 0.18 * s), (x + 0.18, y + 0.18 * s), color=LOST, width=2.0)
        p.axes(left=False)
        words(c, x0 + 3.0, 4.9, ("rough, and right in the middle", "smooth, and far too low")[k])
        words(c, x0 + 3.0, 0.4, ("readings and the true curve", "the mean of 21 points")[k])


WIDE = np.arange(-45, 46)
ONCE = bell(WIDE) + 0.09 * noise(91, 12)


@figure("f5-07-check-smooth", size=(FULL, 2.1), kind="graph",
        alt="Left, a noisy peak as dots. Then three smoothed curves with the same scale. A: smooth, half as high as the peak and wide. B: high and still rough. C: smooth, higher than A, with shallow dips on both sides of the peak.")
def check(c):
    page(c, FULL, 2.1)
    curves = ((None, ONCE, 0), ("A", mean_of(ONCE, 10), 10), ("B", mean_of(ONCE, 2), 2), ("C", parabola_of(ONCE, 10), 10))
    assert curves[1][1].max() < curves[3][1].max() < curves[2][1].max() and curves[3][1].min() < -0.05
    for k, (name, y, m) in enumerate(curves):
        x0 = 0.2 + 3.35 * k
        p = Plot(c, (x0, 0.5, x0 + 3.0, 4.5), (-32, 32), (-0.32, 1.25))
        at = WIDE[m:len(WIDE) - m]
        keep = np.abs(at) <= 32
        if name:
            p.points(at[keep], y[keep], color=CHOSEN, width=1.3)
            letter(c, x0 + 1.5, 4.9, name)
        else:
            p.dots(at[keep], y[keep], r=1.4)
            words(c, x0 + 1.5, 4.9, "readings")
        p.axes(left=False, zero=True)
        c.segment(p.at(-32, 1), p.at(32, 1), color=RAW, width=0.5, dash="dashed", layer=BACK)
