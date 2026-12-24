"""F5, Chapter 7, Section 3: the length of a record, the step between its readings, and the fold of the axis."""

from _f5_07 import CHOSEN, FULL, INK, LASER, LOST, RAW, Plot, box, figure, letter, many, np, page, wave, words

SEVEN = [(1000 + 4 * k, h) for k, h in zip(range(-3, 4), (0.3, 0.6, 0.9, 1.0, 0.9, 0.6, 0.3), strict=True)]


def tops(f, a, b, least=0.1, n=8000):
    """How many tops higher than `least` of the highest value lie between a and b."""
    x = np.linspace(a, b, n)
    y = f(x)
    return int(((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:]) & (y[1:-1] > least * y.max())).sum())


@figure("f5-07-cut-shorter", size=(FULL, 3.0), kind="graph",
        alt="Three pairs. Left, how much of a record is kept: up to 1.2, 0.3 and 0.1 centimetres. Right, the spectrum from 980 to 1020 per centimetre. All of the record: seven sharp lines, 4 apart. A quarter: seven hills that touch. A twelfth: one broad hill.")
def cut(c):
    page(c, FULL, 3.0)
    x = np.linspace(0, 1.2, 3001)
    size = np.abs(np.sum([h * np.exp(2j * np.pi * (v - 1000) * x) for v, h in SEVEN], 0)) / 4.6
    for k, (length, title) in enumerate(((1.2, "all of it"), (0.3, "a quarter"), (0.1, "a twelfth"))):
        y = 5.35 - 2.0 * k
        p = Plot(c, (0.4, y, 5.6, y + 1.7), (0, 1.2), (-1.05, 1.05))
        for a, b, col in ((0, length, INK), (length, 1.2, "#D5D9DF")):
            part = (x >= a) & (x <= b)
            if part.sum() > 2:
                xs, ys = x[part], size[part]
                c.polygon([p.at(u, v) for u, v in zip(xs, ys, strict=True)] + [p.at(u, -v) for u, v in zip(xs[::-1], ys[::-1], strict=True)], fill=col, color=None)
        p.axes((0, 0.3, 0.6, 0.9, 1.2) if k == 2 else (), xlabel="path difference in cm" if k == 2 else "", left=False)
        words(c, 5.8, y + 0.85, title, pos="right")
        f = many(box, SEVEN, length)
        assert tops(f, 986, 1014, 0.22) == (7, 7, 1)[k]
        high = float(f(np.linspace(980, 1020, 4001)).max())
        q = Plot(c, (7.6, y, 13.0, y + 1.7), (980, 1020), (-0.36, 1.08))
        q.curve(lambda v, f=f, high=high: f(v) / high, color=CHOSEN, width=1.1, n=1200)
        q.axes((980, 990, 1000, 1010, 1020) if k == 2 else (), xlabel="waves per centimetre" if k == 2 else "", left=False)


@figure("f5-07-two-lines-part", size=(FULL, 1.9), kind="graph",
        alt="Two lines 1 per centimetre apart, for four lengths of the record. At 0.4 and 0.6 centimetres one hill. At 0.8 a dip between two tops. At 1.2 two separate lines.")
def part(c):
    page(c, FULL, 1.9)
    two = [(-0.5, 1.0), (0.5, 1.0)]
    for k, length in enumerate((0.4, 0.6, 0.8, 1.2)):
        x = 0.2 + 3.35 * k
        p = Plot(c, (x, 1.15, x + 3.0, 4.0), (-2.6, 2.6), (-0.6, 2.05))
        f = many(box, two, length)
        assert tops(f, -1.2, 1.2) == (1, 1, 2, 2)[k]
        p.curve(f, width=1.3)
        for v in (-0.5, 0.5):
            p.upright(v, -0.6, 2.0, color=CHOSEN, width=0.7)
        p.axes((-0.5, 0.5), left=False)
        words(c, x + 1.5, 4.4, f"$L$ = {length} cm")
    words(c, 6.7, 0.35, "distance from the middle, waves per centimetre")


@figure("f5-07-slow-that-is-fast", size=(FULL, 2.0), kind="graph",
        alt="A pale fast wave of 90 turns per second from 0 to 0.2 seconds. Twenty dots lie on it, one every hundredth of a second. A blue line through the dots makes two turns in this time, 10 per second.")
def slow(c):
    page(c, FULL, 2.0)
    p = Plot(c, (0.6, 1.15, 13.0, 4.3), (0, 0.2), (-1.15, 1.15))
    n = np.arange(21) / 100
    assert np.allclose(np.cos(2 * np.pi * 90 * n), np.cos(2 * np.pi * 10 * n))
    p.curve(wave(((90, 1),)), color="#A8AFBA", width=0.8, n=1500)
    p.curve(wave(((10, 1),)), color=CHOSEN, width=1.5)
    p.dots(n, wave(((90, 1),))(n), r=2.8)
    p.axes((0, 0.05, 0.1, 0.15, 0.2), xlabel="time in s", left=False)
    words(c, 0.6, 4.7, "90 turns per second", RAW, pos="right")
    words(c, 6.0, 4.7, "through the readings: 10 turns per second", CHOSEN, pos="right")


@figure("f5-07-read-too-seldom", size=(FULL, 2.0), kind="graph",
        alt="A pale wave of 9 turns in one second. Eleven dots, one every tenth of a second, lie on it. A blue line through them makes one single turn.")
def seldom(c):
    page(c, FULL, 2.0)
    p = Plot(c, (0.6, 1.15, 13.0, 4.3), (0, 1), (-1.15, 1.15))
    n = np.arange(11) / 10
    turn = lambda f, t: np.sin(2 * np.pi * f * np.asarray(t, float))
    assert np.allclose(turn(9, n), turn(-1, n))
    p.curve(lambda t: turn(9, t), color="#A8AFBA", width=0.8, n=1200)
    p.curve(lambda t: turn(-1, t), color=CHOSEN, width=1.5)
    p.dots(n, turn(9, n), r=2.8)
    p.axes((0, 0.2, 0.4, 0.6, 0.8, 1), xlabel="time in s", left=False)
    words(c, 0.6, 4.7, "9 turns per second, read 10 times", RAW, pos="right")
    words(c, 7.6, 4.7, "what you see: 1 turn, backwards", CHOSEN, pos="right")


RATE = 1 / (4 * LASER)                                     # readings per centimetre at every fourth wave of the red light
FOLD = RATE / 2
assert round(FOLD) == 1975 and round(RATE - 2350) == 1601


@figure("f5-07-folded-line", size=(FULL, 2.0), kind="graph",
        alt="An axis of waves per centimetre from 0 to 3000. At 1975 stands a dashed line, the fold. Beyond it, dashed and pale, a line at 2350. An arrow over the fold leads to an orange line at 1601, as far inside the fold as the other is outside.")
def folded(c):
    page(c, FULL, 2.0)
    p = Plot(c, (0.5, 1.15, 13.0, 4.5), (0, 3000), (0, 1.25))
    p.room(0, FOLD)
    p.stems([700, 1300], [0.5, 0.75], width=2.4)
    p.stems([RATE - 2350], [0.6], color=LOST, width=2.8)
    p.upright(2350, 0, 0.6, color=RAW, width=1.8)
    p.upright(FOLD, 0, 1.25, width=1.3)
    a = np.linspace(0, np.pi, 40)
    c.path([p.at(FOLD + 374.7 * np.cos(t), 0.68 + 0.28 * np.sin(t)) for t in a], color=LOST, width=1.3, arrow="->")
    p.axes((0, 500, 1000, 1500, 2500, 3000), xlabel="waves per centimetre", left=False)
    p.text(2050, 1.17, "half the rate, 1975", CHOSEN, pos="right")
    p.text(2420, 0.4, "the true place, 2350", RAW, pos="right")
    p.text(1560, 0.4, "1601", LOST, pos="left")
    p.text(330, 1.1, "what you get")


TRUE = ((1200, 0.8), (1700, 1.0), (3000, 0.6))


@figure("f5-07-check-alias", size=(FULL, 2.2), kind="graph",
        alt="Two spectra on one scale. Spectrum 1 ends at 1975 and has lines at 951, 1200 and 1700. Spectrum 2 ends at 2634 and has lines at 1200, 1700 and 2268.")
def check(c):
    page(c, FULL, 2.2)
    for k, every in enumerate((4, 3)):
        half = 1 / (2 * every * LASER)
        y = 3.55 - 2.3 * k
        p = Plot(c, (1.0, y, 13.0, y + 1.75), (0, 2700), (0, 1.1))
        c.segment(p.at(0, 0), p.at(half, 0), color=INK, width=0.9)
        for v, h in TRUE:
            seen = v if v < half else 2 * half - v
            assert v < 2000 or round(seen) == (951, 2268)[k]
            p.stems([seen], [h], color=INK, width=2.6)
        p.upright(half, 0, 1.05)
        p.text(half - 30, 0.95, f"{half:.0f}", CHOSEN, pos="left")
        p.axes((500, 1000, 1500, 2000, 2500) if k else (500, 1000, 1500), left=False, bottom=False)
        letter(c, 0.45, y + 0.9, str(k + 1))
    words(c, 7.0, 0.35, "waves per centimetre")
