"""A2, Chapter 7, fig:shi-integral-steps. Ethyl heptanoate, record 550 of the BMRB, with the steps of its areas."""

from _a2_07 import AXIS, FULL, STRUT, WIDE, Sheet, figure, np, page, points, trace

WINDOWS = ((4.0, 4.25), (2.2, 2.38), (1.5, 1.74), (1.14, 1.44), (0.8, 1.0))
SAID = (1.9, 2.1, 2.2, 9.2, 3.0)


@figure("a2-07-integral-steps", size=(FULL, 3.2), aspect="auto", kind="spectrum",
        alt="The measured spectrum of ethyl heptanoate from 4.6 to 0.4 ppm with five signals. A second curve runs above it and climbs at each "
            "signal, from the left by 1.9, 2.1, 2.2, 9.2 and 3.0.")
def steps(c):
    page(c, FULL, 3.2)
    s = Sheet(c, (0.3, WIDE - 0.3, 1.1, 7.9), 4.6, 0.4, "proton", (4, 3, 2, 1), AXIS)
    trace(c, s, 550, cut=0.8, top=0.42)
    x, y = points(550)
    curves, areas = [], []
    for lo, hi in WINDOWS:
        w = (x > lo) & (x < hi)
        X, Y = x[w], y[w]
        k = max(3, int(0.016 / 0.002))
        ground = np.interp(-X, [-X[:k].mean(), -X[-k:].mean()], [Y[:k].mean(), Y[-k:].mean()])
        run = np.cumsum(Y - ground)
        curves.append((X, run))
        areas.append(run[-1])
    scale = 3 / areas[-1]
    got = [a * scale for a in areas]
    assert all(abs(a - b) < 0.08 for a, b in zip(got, SAID, strict=True)), got
    low, unit, path = 0.44, 0.48 / sum(got), [(s.x(4.6), s.y(0.44))]
    for (X, run), a, word, (lo, hi) in zip(curves, got, SAID, WINDOWS, strict=True):
        path += [(s.x(u), s.y(low + unit * r * scale)) for u, r in zip(X, run, strict=True)]
        top = low + unit * a
        wide = word == 9.2
        c.text((s.x((lo + hi) / 2) + (-0.75 if wide else 0), s.y(top - (unit * a / 2 if wide else 0)) + (0 if wide else 0.3)), STRUT + f"{word}")
        low = top
    path.append((s.x(0.4), s.y(low)))
    c.path(path, color="ink", width=1.1)
