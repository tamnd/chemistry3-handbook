"""F5, Chapter 6, Section 5: how many readings a peak needs, and what noise does to an area."""

from _f5_06 import (CHOSEN, FINE, FULL, INK, LOST, RAW, ROOT2PI, STRUT, Plot, bell, figure, math, np, page, pct, strips)


def straight(p, x, y, color=CHOSEN, k=0.8):
    """The strips under the readings with their straight tops."""
    f = lambda t: np.interp(t, x, y)
    for a, b in zip(x[:-1], x[1:], strict=True):
        p.fill(f, None, a, b, color, k, n=1)
    for u, v in zip(x, y, strict=True):
        p.upright(u, 0, v, color=color, width=0.6)
    p.points(x, y, color=color, width=1.4)


@figure("f5-06-readings-on-a-peak", size=(FULL, 1.95), kind="graph",
        alt="The same bell with 20, 6 and 3 readings between minus 3 and plus 3 sigma, joined by straight lines. With 20 the lines follow the bell. With 6 the tops of the strips cut the top of the bell off. With 3 there is one triangle, "
            "too narrow in the middle and too wide at the feet.")
def readings(c):
    page(c, FULL, 1.95)
    for k, n in enumerate((20, 6, 3)):
        x0 = 0.3 + 4.45 * k
        p = Plot(c, (x0, 1.0, x0 + 3.95, 4.75), (-3.4, 3.4), (0, 1.05))
        x = np.linspace(-3, 3, n)
        y = bell()(x)
        straight(p, x, y)
        p.curve(bell(), width=1.1)
        p.dots(x, y, r=2.0)
        p.axes(left=False)
        c.text((x0 + 1.97, 0.55), STRUT + f"{n} readings")


@figure("f5-06-slide-the-readings", size=(FULL, 1.75), kind="graph",
        alt="One bell five times, with readings 2.5 sigma apart. The first reading is moved by an eighth of a step each time. With a reading on the top the area is 108.5 percent, with the top in the middle between two readings 91.5 percent.")
def slide(c):
    page(c, FULL, 1.75)
    seen = []
    for k in range(5):
        x0 = 0.12 + 2.68 * k
        x = 2.5 * (np.arange(-4, 5) + k / 8)
        y = bell()(x)
        share = 100 * strips(x, y) / ROOT2PI
        seen.append(share)
        p = Plot(c, (x0, 1.35, x0 + 2.45, 4.3), (-4.2, 4.2), (0, 1.05))
        near = (x > -6) & (x < 6)
        u, v = np.array([-4.2, *x[(x > -4.2) & (x < 4.2)], 4.2]), None
        v = np.interp(u, x[near], y[near])
        for a, b in zip(u[:-1], u[1:], strict=True):
            p.fill(lambda t, u=u, v=v: np.interp(t, u, v), None, a, b, CHOSEN, 0.8, n=1)
        p.points(u, v, color=CHOSEN, width=1.4)
        p.curve(bell(), width=1.1)
        p.dots(u[1:-1], v[1:-1], r=2.0)
        p.axes(left=False)
        c.text((x0 + 1.22, 0.9), STRUT + pct(share), color=LOST if abs(share - 100) > 5 else INK)
    assert abs(seen[0] - 108.5) < 0.06 and abs(seen[-1] - 91.5) < 0.06, seen
    c.text((6.73, 0.35), STRUT + r"the readings move by an eighth of a step from picture to picture $\rightarrow$", size=FINE)


@figure("f5-06-error-against-step", size=(FULL, 2.8), kind="graph",
        alt="The worst error of the area against the step, from 1 to 3 sigma. The vertical axis goes in steps of a hundred from a hundred millionth of a percent to 100 percent. The curve climbs steeply to 1.4 percent at 2 sigma and 22 "
            "percent at 3 sigma.")
def error_step(c):
    page(c, FULL, 2.8)

    def worst(step):
        n = math.ceil(12 / step)
        return 100 * max(abs(step * sum(math.exp(-((step * (j + k / 200)) ** 2) / 2) for j in range(-n, n + 1)) / ROOT2PI - 1) for k in range(200))
    marks = ((1.5, 0.03), (2, 1.44), (2.5, 8.50), (3, 22.34))
    assert all(abs(worst(s) - e) < 0.006 for s, e in marks) and 2.5e6 < worst(2) / worst(1) < 3e6, worst(2) / worst(1)
    x = np.linspace(1, 3, 61)
    y = np.array([math.log10(worst(float(s))) for s in x])
    p = Plot(c, (1.9, 1.15, 13.0, 6.4), (0.9, 3.1), (-7, 2.3))
    p.points(x, y, width=1.7)
    for at, words in ((2, "100"), (1, "10"), (0, "1"), (-1, "0.1"), (-2, "0.01"), (-3, "0.001"), (-4, r"$10^{-4}$"), (-5, r"$10^{-5}$"), (-6, r"$10^{-6}$"), (-7, r"$10^{-7}$")):
        u, v = p.at(0.9, at)
        c.segment((u, v), (13.0, v), color="light", width=0.4)
        c.segment((u - 0.09, v), (u, v), color=INK, width=0.6)
        c.text((u - 0.16, v), words + r"~\%", pos="left", gap=0, size=FINE, tick=True)
    p.axes((1, 1.5, 2, 2.5, 3), (), r"step in $\sigma$", "worst error of the area")
    for s in (1, 2, 3):
        e = worst(s)
        p.dots((s,), (math.log10(e),), r=2.8, color=CHOSEN)
    p.show("1.4~\\%", (2.12, -1.4), 2.01, math.log10(1.44) - 0.15, pos="right", color=CHOSEN)
    p.show("22~\\%", (2.9, 0.1), 2.99, math.log10(22.3) - 0.2, pos="below", color=CHOSEN)
    p.show(r"five billionths: $5\times10^{-7}$~\%", (1.35, -5.9), 1.03, math.log10(worst(1)), pos="right", color=CHOSEN)


@figure("f5-06-noise-in-strips", size=(FULL, 2.6), kind="graph",
        alt="Left: twenty small records of one peak, each a little rough. Right: the twenty areas as dots, spread between 99 and 101 percent of the true area.")
def noise(c):
    page(c, FULL, 2.6)
    rng = np.random.default_rng(65)
    x = np.arange(-4, 4.001, 0.2)
    shares = []
    for k in range(20):
        y = bell()(x) + rng.normal(0, 0.01, len(x))
        inside = (x > -3.01) & (x < 3.01)
        shares.append(100 * strips(x[inside], y[inside]) / strips(x[inside], bell()(x[inside])))
        x0, y0 = 0.15 + 1.38 * (k % 5), 5.05 - 1.55 * (k // 5)
        p = Plot(c, (x0, y0, x0 + 1.24, y0 + 1.25), (-4, 4), (-0.03, 1.06))
        p.points(x, y, width=0.8)
        p.axes(left=False)
    spread = float(np.std(shares, ddof=1))
    assert 0.35 < spread < 0.5 and abs(np.mean(shares) - 100) < 0.3, (spread, np.mean(shares))
    q = Plot(c, (7.9, 1.15, 13.1, 5.9), (98.4, 101.6), (0, 21))
    q.upright(100, 0, 21, color=RAW, width=1.0, dash="dashed")
    q.dots(shares, [20 - k for k in range(20)], r=2.0, color=CHOSEN)
    q.axes((99, 100, 101), (), r"area in percent of the true one", left=False)
    c.text((10.5, 6.25), STRUT + "scatter: " + pct(spread, 2))
