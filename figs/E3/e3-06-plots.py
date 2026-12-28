"""E3, Chapter 6, the graphs. The curves come from the model in _e3_06.py, and every measured point from the source that the caption names."""

from _e3_06 import (
    FULL,
    GREY,
    INK,
    MARK,
    MEASURED,
    PROTEIN,
    SUGAR,
    WATER,
    Plot,
    best,
    brown,
    figure,
    hill,
    left,
    loss,
    math,
    np,
    page,
    speed,
    tint,
    words,
)

FOUR = ("#0369A1", "#0F6868", "#B45309", "#B91C1C")
TWICE = 6.0                                               # the end of the grey scale


@figure("e3-06-white-time", size=(FULL * 0.95, 2.3), aspect="auto", kind="graph",
        alt="Colour against time from 0 to 20 minutes, four curves of the same shape. Without vitamin C the colour begins at 0. With 0.05 millimole per litre it "
            "begins at 2.5 minutes, with 0.10 at 5 and with 0.20 at 10 minutes.")
def white(c):
    """E3, Chapter 6, fig:cut-white-time."""
    page(c, FULL * 0.95, 2.3)
    p = Plot(c, (1.2, 1.15, 12.3, 5.1), (0, 20), (0, 5))
    p.axes(range(0, 21, 5), (), "time (min)", "colour")
    for amount, color, dash in ((0, FOUR[3], "solid"), (0.05, FOUR[2], "dashed"), (0.10, FOUR[1], "solid"), (0.20, FOUR[0], "dashed")):
        t = np.linspace(amount / 0.02, 20, 200)
        b = brown(0.45 * (t - t[0]))
        keep = b <= 5
        p.points([0, *t[keep]], [0, *b[keep]], color, 1.8, dash)
        at = t[int(np.searchsorted(b, 2.6))]
        p.text(at - 0.35, 2.8, f"{amount:g}" if amount else "none", color, pos="left")
    p.text(19.9, 0.45, "vitamin C, mmol/L", INK, pos="left")


@figure("e3-06-tin-was-heated", size=(FULL * 0.95, 2.45), aspect="auto", kind="graph",
        alt="The share of bromelain that is left against time from 0 to 2 hours. At 40 degrees it stays near 1. At 50 degrees it is 0.83 after an hour, a dot. At "
            "60 degrees it is 0.60 after half an hour, a dot. At 70 degrees it falls to zero within an hour. At 90 degrees it is zero from the start, with a dot at one hour.")
def tin(c):
    """E3, Chapter 6, fig:cut-tin."""
    page(c, FULL * 0.95, 2.45)
    p = Plot(c, (1.5, 1.15, 12.2, 5.5), (0, 2), (0, 1))
    p.axes((0, 0.5, 1, 1.5, 2), (0, 0.2, 0.4, 0.6, 0.8, 1), "time (h)", "share that is left", fy="{:.1f}")
    k = -math.log(0.83)
    for temp, color, (x, dy) in ((40, FOUR[0], (1.7, -0.08)), (50, FOUR[1], (1.7, -0.08)), (60, SUGAR, (1.2, 0.06)), (70, FOUR[3], (0.33, 0.08)), (90, INK, (0.05, 0.07))):
        f = lambda t, temp=temp: np.exp(-loss(temp, 152.0, math.log(2) / k, 50.0) * t)
        p.curve(f, color=color, width=1.7, n=1200)
        p.text(x, float(f(x)) + dy, f"{temp} °C", color, pos="right")
    p.dots((0.5, 1.0, 1.0), (0.60, 0.83, 0.0), r=2.4, color=MEASURED)


@figure("e3-06-hill-of-two-curves", size=(FULL * 0.95, 2.5), aspect="auto", kind="graph",
        alt="Three curves against the temperature from 20 to 90 degrees for a test of ten minutes. The rate of a whole enzyme rises steeper and steeper. The share that "
            "is left stays at 1 until 55 degrees and falls to zero at 80. The activity is a hill with its top at 68 degrees.")
def race(c):
    """E3, Chapter 6, fig:cut-hill."""
    page(c, FULL * 0.95, 2.5)
    p = Plot(c, (1.3, 1.15, 12.2, 5.5), (20, 90), (0, 1.0))
    p.axes(range(20, 91, 10), (0, 0.5, 1), "temperature (°C)", "", fy="{:.1f}")
    p.curve(speed, color=SUGAR, width=1.6)
    p.curve(lambda t: left(t, 10), color=WATER, width=1.6, dash="dashed")
    p.curve(lambda t: hill(t, 10), color=PROTEIN, width=2.2)
    top = best(10)
    p.upright(top, 0, 1, GREY)
    p.dots((top,), (1,), 2.4, PROTEIN)
    p.text(30, 0.89, "share that is left", WATER)
    p.text(86, 0.62, "rate", SUGAR)
    p.text(52, 0.62, "activity", PROTEIN, pos="left")
    p.text(top - 0.8, 0.07, "68 °C", INK, pos="left")
    words(c, 6.75, 5.85, "a test of 10 minutes")


@figure("e3-06-optimum-moves", size=(FULL * 0.95, 2.4), aspect="auto", kind="graph",
        alt="Four hills against the temperature from 10 to 100 degrees, each with its top at 1. The tops are at 83 degrees for one minute, 68 for ten minutes, 58 for an "
            "hour and 40 for a day.")
def moves(c):
    """E3, Chapter 6, fig:cut-optimum-moves."""
    page(c, FULL * 0.95, 2.4)
    p = Plot(c, (1.3, 1.15, 12.2, 4.95), (10, 100), (0, 1.0))
    p.axes(range(10, 101, 10), (0, 0.5, 1), "temperature (°C)", "", fy="{:.1f}")
    for minutes, name, color, dash in ((1440, "1 day", FOUR[0], "dashed"), (60, "1 h", FOUR[1], "solid"), (10, "10 min", FOUR[2], "dashed"), (1, "1 min", FOUR[3], "solid")):
        p.curve(lambda t, m=minutes: hill(t, m), color=color, width=1.8, dash=dash)
        top = best(minutes)
        p.dots((top,), (1,), 2.0, color)
        p.text(top, 1.17, name, color)
        p.text(top, 1.07, f"{top:.0f} °C", color, size="footnotesize")


@figure("e3-06-six-best-temperatures", size=(FULL * 0.95, 2.3), aspect="auto", kind="graph",
        alt="Six dots on a scale from 0 to 80 degrees. Polyphenol oxidase of the jackfruit 8, of the Amasya apple 18, of the pomegranate 25, of the banana 30. Bromelain "
            "50 in one paper and 60 in another.")
def six(c):
    """E3, Chapter 6, fig:cut-six-tops."""
    page(c, FULL * 0.95, 2.3)
    p = Plot(c, (5.6, 1.15, 12.2, 5.45), (0, 80), (0, 6))
    p.axes(range(0, 81, 20), (), "best temperature (°C)", left=False)
    rows = (("PPO, jackfruit", 8, SUGAR), ("PPO, Amasya apple", 18, SUGAR), ("PPO, pomegranate", 25, SUGAR), ("PPO, banana", 30, SUGAR),
            ("bromelain, one paper", 50, PROTEIN), ("bromelain, another one", 60, PROTEIN))
    for k, (name, t, color) in enumerate(rows):
        y = 5.55 - k
        p.level(y, color="light", width=0.8, dash="solid")
        p.dots((t,), (y,), 2.8, color)
        p.text(-3, y, name, INK, pos="left")
        p.text(t + 3.5, y + 0.02, f"{t}", color, pos="right")


def browned(tau):
    return TWICE * (1 - np.exp(-brown(tau) / TWICE))


@figure("e3-06-lab-brown-against-time", size=(FULL * 0.95, 2.5), aspect="auto", kind="graph",
        alt="An invented record. Brown against time from 0 to 60 minutes for 28, 20 and 6 degrees, with open rings and a line through each set. A level line at brown 2 "
            "meets them after 14, 21 and 47 minutes.")
def record_(c):
    """E3, Chapter 6, fig:cut-lab-record."""
    page(c, FULL * 0.95, 2.5)
    p = Plot(c, (1.2, 1.15, 12.2, 5.5), (0, 60), (0, 6))
    p.axes((0, 10, 20, 30, 40, 50, 60), range(7), "time (min)", "brown (steps of the grey scale)")
    want = next(x for x in np.arange(0.5, 8, 0.0005) if browned(x) >= 2.0)
    off = (0, 0.05, -0.12, 0.10, -0.06, 0.12, -0.10, 0.08, -0.05)
    for temp, at, color, dash in ((28, 14, FOUR[3], "solid"), (20, 21, FOUR[2], "solid"), (6, 47, FOUR[0], "solid")):
        f = lambda t, at=at: browned(want * np.asarray(t, float) / at)
        p.curve(f, color=tint(color, 0.35), width=1.2, dash=dash)
        t = np.array((0, 5, 10, 15, 20, 30, 40, 50, 60), float)
        p.dots(t, np.maximum(f(t) + np.array(off) * (1 if temp != 20 else -1), 0), 2.4, color, hollow=True)
        p.c.segment(p.at(at, 0), p.at(at, 2), color=color, width=0.9, dash="dotted")
        if at == 14:
            p.text(at - 0.6, 2.35, f"{at} min", color, pos="left")
        else:
            p.text(at + 0.6, 0.35, f"{at} min", color, pos="right")
        p.text({28: 34, 20: 44, 6: 55}[temp], {28: 4.9, 20: 3.35, 6: 2.9}[temp], f"{temp} °C", color)
    p.level(2, color=GREY)


@figure("e3-06-problem-read-the-hill", size=(FULL * 0.95, 2.35), aspect="auto", kind="graph",
        alt="Two hills against the temperature from 20 to 90 degrees, each with its top at 1. The top of curve A is a bit below 55 degrees, and the top of curve B is near 73 degrees.")
def problem_hill(c):
    """E3, Chapter 6, fig:cut-problem-hill."""
    page(c, FULL * 0.95, 2.35)
    p = Plot(c, (1.3, 1.15, 12.2, 5.2), (20, 90), (0, 1.0))
    for t in range(20, 91, 5):
        p.upright(t, color="light", width=0.6, dash="solid")
    p.axes(range(20, 91, 10), (0, 0.5, 1), "temperature (°C)", "activity, top = 1", fy="{:.1f}")
    p.curve(lambda t: hill(t, 120), color=WATER, width=1.9)
    p.curve(lambda t: hill(t, 5), color=PROTEIN, width=1.9, dash="dashed")
    p.text(45, 0.86, r"\textbf{A}", WATER)
    p.text(80.5, 0.86, r"\textbf{B}", PROTEIN)


@figure("e3-06-problem-potato-peeler", size=(FULL * 0.95, 2.4), aspect="auto", kind="graph",
        alt="Brown against time from 0 to 80 minutes. The slice in air begins to brown after 5 minutes and is at 1 after 15, at 2 after 25 and at 4 after 45 minutes. The "
            "slice under water is at 0.7 after 40 minutes. Then it lies in the air, and its line rises as steeply as the first one.")
def potato(c):
    """E3, Chapter 6, fig:cut-problem-potato."""
    page(c, FULL * 0.95, 2.4)
    p = Plot(c, (1.2, 1.15, 12.2, 5.3), (0, 80), (0, 6))
    p.room(0, 40, WATER, 0.9)
    for y in range(1, 7):
        p.level(y, color="light", width=0.6, dash="solid")
    p.axes(range(0, 81, 10), range(7), "time (min)", "brown (steps of the grey scale)")
    p.points((0, 5, 65), (0, 0, 6), SUGAR, 1.9)
    p.points((0, 5, 40, 80), (0, 0, 0.7, 4.7), WATER, 1.9, "dashed")
    p.text(40, 4.6, "in the air", SUGAR, pos="left")
    p.text(30.5, 1.2, "under water", WATER)
    p.text(57, 1.4, "then in the air", WATER, pos="right")


@figure("e3-06-check-which-cheese", size=(FULL * 0.95, 2.4), aspect="auto", kind="graph",
        alt="Three samples, each with three bars for long, middle and short pieces. Sample A 55, 30 and 15 percent. Sample B 12, 28 and 60 percent. Sample C 93, 5 and 2 percent.")
def cheese(c):
    """E3, Chapter 6, fig:cut-check-cheese."""
    page(c, FULL * 0.95, 2.4)
    for k, (name, bars) in enumerate((("A", (55, 30, 15)), ("B", (12, 28, 60)), ("C", (93, 5, 2)))):
        x0 = 1.3 + 3.95 * k
        p = Plot(c, (x0, 1.15, x0 + 3.0, 5.0), (0, 3), (0, 100))
        p.axes((), (0, 50, 100) if k == 0 else (), "", "")
        for i, v in enumerate(bars):
            a, b = p.at(i + 0.15, 0), p.at(i + 0.85, v)
            c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(PROTEIN, 0.25 + 0.3 * i), color=PROTEIN, width=0.9, layer=MARK)
            words(c, x0 + i + 0.5, 0.8, ("long", "middle", "short")[i], size="footnotesize")
        words(c, x0 + 1.5, 5.5, rf"\textbf{{{name}}}")
    words(c, 0.75, 5.5, r"\%", pos="right", color=GREY)
