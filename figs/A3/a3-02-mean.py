"""A3, Chapter 2, Section 3: what a mean does to noise, and what it costs."""

from _a3_02 import (
    ANALYTE,
    DISTURB,
    FINE,
    FULL,
    GREY,
    INK,
    Plot,
    bell,
    card,
    figure,
    math,
    np,
    page,
    tint,
    white,
    words,
)


@figure("a3-02-mean-of-sixteen", size=(FULL, 2.6), kind="graph",
        alt="Two graphs with the same upright scale from 85 to 115. Left, 256 single readings fill a broad band around 100 that reaches from about 88 to 112. Right, sixteen dots, each the mean of sixteen readings, lie in a narrow band around 100. A bracket at the left has the length 8 and is called plus and minus 4, a bracket at the right has the length 2 and is called plus and minus 1.")
def sixteen(c):
    page(c, FULL, 2.6)
    y = 100 + white(4, 256, 4.0)
    m = y.reshape(16, 16).mean(axis=1)
    assert abs(y.std(ddof=1) - 4) < 0.2 and abs(m.std(ddof=1) - 1) < 0.1, (y.std(ddof=1), m.std(ddof=1))
    for x0, x1, v, n, s, said, r in ((1.0, 8.0, y, 256, 4, "256 single readings", 1.3), (9.6, 12.6, m, 16, 1, "16 means of 16", 2.0)):
        p = Plot(c, (x0, 0.85, x1, 5.7), (-0.03 * n, n * 1.0), (85, 115))
        p.axes((), (90, 100, 110), "", "", grid=True)
        p.dots(range(n), v, r, ANALYTE)
        a, b, u = p.v(100 - s), p.v(100 + s), x1 + 0.22
        c.segment((u, a), (u, b), color=INK, width=1.6)
        for w in (a, b):
            c.segment((u - 0.09, w), (u + 0.09, w), color=INK, width=1.2)
        words(c, x1 + 0.38, p.v(100), rf"$\pm {s}$", pos="right")
        words(c, (x0 + x1) / 2, 0.42, "in the order of time", size=FINE)
        words(c, (x0 + x1) / 2, 6.15, rf"\textbf{{{said}}}")


@figure("a3-02-why-the-root", size=(FULL, 3.0), kind="graph",
        alt="Forty jagged grey walks start at zero and spread to the right over 100 steps, most of them between two blue curves that open like a lying bowl. The curves are the root of the number of steps, up and down: 5 at 25 steps, 10 at 100 steps. At the right end most walks lie between plus 10 and minus 10, and a few outside.")
def coin(c):
    page(c, FULL, 3.0)
    steps = np.random.default_rng(3).choice([-1, 1], (40, 100))
    w = np.hstack([np.zeros((40, 1)), steps.cumsum(axis=1)])
    inside = int((abs(w[:, -1]) <= 10).sum())
    assert 25 <= inside <= 30 and abs(w).max() <= 30, (inside, abs(w).max())
    p = Plot(c, (1.0, 1.15, 11.6, 6.8), (0, 100), (-30, 30))
    p.axes(range(0, 101, 25), range(-30, 31, 10), "steps, or readings", "where the walk is")
    p.level(0, dash="solid", width=0.6)
    for j, v in enumerate(w):
        p.points(range(101), v, tint(GREY, 0.45 if j % 2 else 0.6), 0.6)
    n = np.linspace(0, 100, 120)
    p.points(n, np.sqrt(n), ANALYTE, 2.4)
    p.points(n, -np.sqrt(n), ANALYTE, 2.4)
    p.dots((25, 100), (5, 10), 2.8, ANALYTE)
    words(c, 11.75, p.v(10), r"$+\sqrt{100}$", ANALYTE, pos="right")
    words(c, 11.75, p.v(-10), r"$-\sqrt{100}$", ANALYTE, pos="right")
    words(c, 11.75, p.v(0), "start", GREY, pos="right")


@figure("a3-02-scans-add-up", size=(FULL, 3.2), kind="spectrum",
        alt="Four lines under each other with the same scale: after 1, 4, 16 and 64 scans. In the first line a thick fur hides everything. In the second one a bump in the middle can be guessed. In the third it stands out, and in the fourth a calm hill stands on a nearly level line. The number at the right is the signal-to-noise ratio: 1, 2, 4 and 8.")
def scans(c):
    page(c, FULL, 3.2)
    x = np.arange(200)
    noise = white(5, (64, 200))
    for j, n in enumerate((1, 4, 16, 64)):
        y0 = 5.75 - 1.72 * j
        y = bell(x, 100, 8) + noise[:n].mean(axis=0)
        assert abs(noise[:n].mean(axis=0).std() * n**0.5 - 1) < 0.12
        p = Plot(c, (2.0, y0, 11.2, y0 + (2.1 if j else 2.2)), (0, 199), (-2.9, 3.4 if j == 0 else 3.1))
        p.points(x, y, ANALYTE, 1.1)
        words(c, 0.1, p.v(0), f"{n} scan" + ("s" if n > 1 else ""), pos="right")
        words(c, 11.5, p.v(0), rf"$S/N = {round(n**0.5)}$", pos="right")
    c.arrow((6.75, 0.32), (6.75, 0.72), color=INK, width=1.0)
    words(c, 6.95, 0.3, "the peak stands here", pos="right", size=FINE)


@figure("a3-02-price-of-a-digit", size=(FULL, 2.8), kind="graph",
        alt="A straight line falls from 5 at one reading to 0.005 at a million readings. Both axes go in powers of ten. Dots mark 5 at 1 reading, 0.5 at 100, 0.05 at 10,000 and 0.005 at a million. On the upper edge stand the times for one reading each second: 1 s, 1.7 min, 2.8 h, 12 days.")
def price(c):
    page(c, FULL, 2.8)
    p = Plot(c, (1.5, 1.2, 12.6, 5.6), (1, 1e6), (0.002, 10), logx=True, logy=True)
    p.axes([10**k for k in range(7)], (0.01, 0.1, 1, 10), "number of readings", "", fy=lambda v: f"{v:g}", fx=lambda v: f"{v:,.0f}")
    p.points((1, 1e6), (5, 0.005), ANALYTE, 2.2)
    for k, said in enumerate(("1 s", "1.7 min", "2.8 h", "12 days")):
        n = 100**k
        v = 5 / math.sqrt(n)
        p.dots((n,), (v,), 3.0, ANALYTE)
        p.upright(n, v, 10)
        words(c, p.u(n), 5.9, said)
        c.text((p.u(n) + (0.22 if k < 3 else -0.22), p.v(v) + (0.12 if k < 3 else -0.05)), f"{v:g}", pos="right" if k < 3 else "left", gap=0)
    assert round(100 / 60, 1) == 1.7 and round(1e4 / 3600, 1) == 2.8 and round(1e6 / 86400) == 12
    words(c, 1.5, 6.4, "time, at one reading each second", pos="right", size=FINE)
    p.text(1.4, 0.004, "noise of the mean", ANALYTE, pos="right")


@figure("a3-02-check-mean-of-means", size=(FULL, 2.9), kind="graph",
        alt="Plan 1 at the top: four wide boxes with 25 dots each. Plan 2 below: 25 narrow boxes with 4 dots each. In each box a short bar marks the mean of the day, and the bars of the boxes lie at different heights.")
def days(c):
    page(c, FULL, 2.9)
    for j, (name, d, n) in enumerate((("Plan 1", 4, 25), ("Plan 2", 25, 4))):
        rng = np.random.default_rng(7 + j)
        y0 = 3.85 - 3.55 * j
        wide = 11.9 / d
        level = rng.normal(0, 2, d)
        for k in range(d):
            x0 = 1.55 + k * wide
            card(c, x0 + 0.03, y0, x0 + wide - 0.03, y0 + 3.1, GREY, width=0.6, r=0.05)
            p = Plot(c, (x0 + 0.1, y0 + 0.1, x0 + wide - 0.1, y0 + 3.0), (-0.6, n - 0.4), (-19, 19))
            y = level[k] + rng.normal(0, 5, n)
            p.dots(range(n), y, 1.5, ANALYTE)
            p.level(level[k], color=DISTURB, dash="solid", width=1.8)
        words(c, 0.05, y0 + 2.0, rf"\textbf{{{name}}}", pos="right")
        words(c, 0.05, y0 + 1.5, f"{d} days", pos="right", size=FINE)
        words(c, 0.05, y0 + 1.1, f"{n} each", pos="right", size=FINE)


