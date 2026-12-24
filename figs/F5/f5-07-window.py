"""F5, Chapter 7, Section 4: a hard end and its feet, three windows, and zeros at the end."""

from _f5_07 import CHOSEN, FULL, INK, LOST, RAW, Plot, box, figure, hann, letter, many, np, page, triangle, words


@figure("f5-07-hard-end", size=(FULL, 2.1), kind="graph",
        alt="Left: a wave that breaks off at the path difference L. Right: a high line with feet on both sides. The first feet reach down to minus 21.7 percent, the next ones get smaller slowly.")
def hard(c):
    page(c, FULL, 2.1)
    p = Plot(c, (0.3, 1.1, 5.7, 4.5), (0, 1.25), (-1.35, 1.35))
    x = np.linspace(0, 1, 601)
    p.points(np.concatenate([x, [1, 1.25]]), np.concatenate([np.cos(2 * np.pi * 9.2 * x), [0, 0]]), width=1.2)
    p.upright(1, color=LOST)
    p.axes(left=False, xlabel="path difference")
    p.text(1.02, 1.2, "$L$", LOST, pos="right")
    q = Plot(c, (7.0, 1.1, 13.2, 4.7), (-4.2, 4.2), (-0.3, 1.05))
    q.curve(lambda d: box(d, 1), width=1.4, n=900)
    d = np.linspace(0.4, 1.2, 4001)
    low = float(d[np.argmin(box(d, 1))])
    assert round(100 * float(box(low, 1)), 1) == -21.7
    q.dots([low, -low], [box(low, 1)] * 2, r=2.6, color=LOST)
    q.axes((-4, -3, -2, -1, 0, 1, 2, 3, 4), xlabel="distance from the line, in $1/L$", left=False, zero=True)
    q.text(low + 0.25, -0.235, r"$-$21.7~\%", LOST, pos="right")


WINDOWS = (("box", lambda x: np.where(np.abs(x) <= 1, 1.0, 0.0), box, 21.7), ("triangle", lambda x: np.clip(1 - np.abs(x), 0, 1), triangle, 4.7),
           ("Hann", lambda x: np.where(np.abs(x) <= 1, 0.5 + 0.5 * np.cos(np.pi * x), 0.0), hann, 2.7))


@figure("f5-07-three-windows", size=(FULL, 3.1), kind="graph",
        alt="Three columns, box, triangle and Hann. Above, the weights from minus L to L: a rectangle, a triangle and a soft hill. Below, the line that each makes: narrow with large feet, wider with small feet, widest with hardly any feet.")
def windows(c):
    page(c, FULL, 3.1)
    for k, (name, weight, shape, foot) in enumerate(WINDOWS):
        x = 0.3 + 4.45 * k
        p = Plot(c, (x, 5.0, x + 3.9, 6.6), (-1.35, 1.35), (0, 1.1))
        p.curve(weight, color=CHOSEN, width=1.6, n=1200)
        p.axes(left=False)
        for v, t in ((-1, "$-L$"), (1, "$L$")):
            words(c, p.at(v, 0)[0], 4.68, t)
        words(c, x + 1.95, 7.2, name)
        q = Plot(c, (x, 1.1, x + 3.9, 4.2), (-3.2, 3.2), (-0.26, 1.05))
        q.curve(lambda d, shape=shape: shape(d, 1), width=1.3, n=700)
        q.axes((-3, -2, -1, 0, 1, 2, 3), left=False, zero=True)
        d = np.linspace(0.62 if k == 0 else 1.01, 6, 20001)
        assert abs(100 * np.abs(shape(d, 1)).max() - foot) < 0.06
        half = float(d[0] * 0 + np.interp(-0.5, -shape(np.linspace(0, 0.9, 9001), 1), np.linspace(0, 0.9, 9001)))
        c.arrow(q.at(-half, 0.5), q.at(half, 0.5), color=LOST, width=1.2, both=True)
        q.text(0.75, 0.62, (0.603, 0.886, 1.0)[k].__format__(".3f") + "/$L$", LOST, pos="right")
        assert abs(2 * half - (0.603, 0.886, 1.0)[k]) < 1e-3
    words(c, 6.7, 0.35, "distance from the line, in $1/L$")


@figure("f5-07-small-beside-large", size=(FULL, 2.2), kind="graph",
        alt="The foot of a strong line, drawn large, with the scale up to 10 percent. Left, a hard end: many ripples of 5 to 10 percent, and nothing tells the weak line at 3.5 from them. Right, the window of Hann: a level floor, and one small hill of 2 percent at 3.5.")
def small(c):
    page(c, FULL, 2.2)
    pair = [(0, 100.0), (3.5, 2.0)]
    for k, (shape, name) in enumerate(((box, "hard end"), (hann, "window of Hann"))):
        x = 1.0 + 6.5 * k
        p = Plot(c, (x, 1.15, x + 5.7, 4.6), (0.2, 6), (-10, 10))
        f = many(shape, pair, 1)
        y = np.linspace(0.2, 6, 1601)
        v = f(y)
        inside = np.abs(v) <= 10
        edges = np.flatnonzero(np.diff(inside.astype(int))) + 1
        for a in np.split(np.arange(len(y)), edges):       # the pieces that fit into the frame
            if inside[a[0]]:
                p.points(y[a], v[a], width=1.3)
        p.axes((1, 2, 3, 4, 5, 6), (-10, -5, 0, 5, 10) if k == 0 else (), zero=True)
        p.upright(3.5, -10, 7.8, color=LOST, width=0.8)
        p.text(3.5, 8.8, "a weak line stands here", LOST)
        words(c, x + 2.85, 5.1, name)
    words(c, 0.2, 4.95, r"\% of the top", pos="right")
    words(c, 7.2, 0.35, "distance from the strong line, in $1/L$")


def spectrum(points, times):
    """A record of two lines, 0.55/L apart, transformed as it is or with zeros behind it. The place is given in 1/L."""
    n = 64
    x = (np.arange(n) - n / 2) / (n / 2)
    y = np.cos(2 * np.pi * 8.3 * x) + np.cos(2 * np.pi * 8.85 * x)
    y = np.concatenate([y[n // 2:], np.zeros(n * (times - 1)), y[:n // 2]])     # zero path difference first, zeros at the far ends
    size = np.abs(np.fft.fft(y))[:points * times]
    return np.arange(points * times) / (2 * times), size / size.max()


@figure("f5-07-zeros-at-the-end", size=(FULL, 2.2), kind="graph",
        alt="Two pictures of one hill, made of two lines that stand too close. Left, few dots joined by straight lines, a pointed roof. Right, eight times as many dots on a round curve. Both show one hill of the same width.")
def zeros(c):
    page(c, FULL, 2.2)
    for k, times in enumerate((1, 8)):
        x = 0.4 + 6.7 * k
        p = Plot(c, (x, 1.15, x + 5.9, 4.6), (6, 11), (0, 1.1))
        v, s = spectrum(32, times)
        keep = (v >= 6) & (v <= 11)
        p.points(v[keep], s[keep], color=CHOSEN, width=1.0)
        p.dots(v[keep], s[keep], r=2.8 if k == 0 else 1.6)
        for place in (8.3, 8.85):
            p.upright(place, 0, 1.08, color=RAW, width=0.7)
        p.axes(left=False)
        words(c, x + 2.95, 5.1, ("as recorded", "with zeros, eight times as long")[k])
        fine_v, fine_s = spectrum(32, 64)
        near = (fine_v > 7.6) & (fine_v < 9.6)
        y = fine_s[near]
        assert int(((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:])).sum()) == 1
    words(c, 6.7, 0.35, "waves per centimetre; the dashed lines are the two true places")


@figure("f5-07-check-window", size=(FULL, 2.1), kind="graph",
        alt="Three spectra of one light with two lines. A: two clean lines of middle width. B: two narrow lines with ripples that dip below zero. C: two low, broad hills without ripples.")
def check(c):
    page(c, FULL, 2.1)
    pair = [(-2.2, 1.0), (2.2, 0.6)]
    for k, (name, shape, length) in enumerate((("A", hann, 1.0), ("B", box, 1.0), ("C", hann, 0.5))):
        x = 0.3 + 4.45 * k
        p = Plot(c, (x, 0.95, x + 3.9, 4.4), (-6, 6), (-0.28, 1.1))
        p.curve(many(shape, pair, length), color=INK, width=1.3, n=900)
        p.axes(left=False, zero=True)
        letter(c, x + 1.95, 4.85, name)
    words(c, 6.7, 0.35, "waves per centimetre")
