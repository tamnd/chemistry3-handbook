"""F5, Chapter 5, Section 4: two decays that look like one, the ladder of r2, the next point, and points kept back."""

from _f5_05 import (CHOSEN, FILL, FINE, FULL, LOST, RAW, STRUT, card, figure, fit, frame, np, page, pluses, r2, rings, sticks, tint, total, zero)

T41 = np.linspace(0, 4, 41)
Y41 = 0.5 * np.exp(-T41) + 0.5 * np.exp(-2 * T41)


def decay(t, a, k):
    return a * np.exp(-k * t)


ONE = fit(decay, T41, Y41, (1, 1.4))
assert f"{ONE.p[0]:.3f} {ONE.p[1]:.3f} {r2(lambda t: decay(t, *ONE.p), T41, Y41):.4f} {abs(ONE.r).max():.4f}" == "0.977 1.340 0.9987 0.0226"


@figure("f5-05-two-decays-one-line", size=(FULL, 2.9), kind="graph",
        alt="Above: 41 computed points that fall from 1 to 0.01 in 4 nanoseconds, and a curve that goes through nearly all of them. Below: what is left, twenty times larger. It begins at plus 0.023, "
            "dips to minus 0.013 at 0.5, comes back above zero at about 1.2, reaches plus 0.010 and stays above zero: one slow wave.")
def one_for_two(c):
    page(c, FULL, 2.9)
    f = frame(c, (0, 4), (0, 1), (1.45, 4.35, 11.9, 7.05))
    f.axes("", r"\text{signal}", "", "", xticks=(), yticks=(0, 0.5, 1), over=0.2)
    f.curve(lambda t: decay(t, *ONE.p), 0, 4, color=CHOSEN)
    pluses(c, f, T41, Y41)
    c.text(f(1.3, 0.6), STRUT + "one decay, $k$ = 1.34, $r^2$ = 0.9987", pos="right", gap=0, color=CHOSEN)
    c.text(f(1.3, 0.36), STRUT + "+  computed: $k$ = 1 and $k$ = 2, half each", pos="right", gap=0)
    g = frame(c, (0, 4), (-0.0125, 0.025), (1.45, 0.85, 11.9, 3.55))
    g.axes("t", r"\text{left over}", "ns", "", xticks=range(5), yticks=(-0.01, 0, 0.01, 0.02), over=0.2, xat=-0.0125)
    zero(c, g, color="muted")
    sticks(c, g, T41, ONE.r, color=LOST)
    pluses(c, g, T41, ONE.r)
    c.text(g(1.3, 0.017), STRUT + "drawn 20 times larger", pos="right", gap=0, color=LOST)


PAIRS = ((0.9, 1.8), (1.0, 2.0), (1.1, 2.3), (1.2, 2.8))


def heights(slow, fast):
    """The best two heights for a pair of constants, what is left over, and the typical miss."""
    a = np.array([np.exp(-slow * T41), np.exp(-fast * T41)]).T
    h = np.linalg.lstsq(a, Y41, rcond=None)[0]
    r = Y41 - a @ h
    return h, r, float(np.sqrt((r ** 2).mean()))


assert [f"{h[0]:.2f} {h[1]:.2f} {m:.4f}" for h, _, m in (heights(*p) for p in PAIRS)] == [
    "0.36 0.64 0.0008", "0.50 0.50 0.0000", "0.65 0.35 0.0011", "0.80 0.20 0.0030"]


def above(slow, fast, t):
    """The curve of a pair minus the true curve."""
    h, t = heights(slow, fast)[0], np.asarray(t, float)
    return h[0] * np.exp(-slow * t) + h[1] * np.exp(-fast * t) - 0.5 * np.exp(-t) - 0.5 * np.exp(-2 * t)


@figure("f5-05-pairs-that-agree", size=(FULL, 3.0), kind="graph",
        alt="Above: four curves for four pairs of constants, which lie on each other as one line. Below: their differences from the true curve, a hundred times larger, inside a grey band of plus and minus 1 percent. "
            "The pair 1.2 and 2.8 moves the most, from plus 0.0025 at about 0.8 to minus 0.0044 at about 2.7. The others stay near the middle.")
def pairs(c):
    page(c, FULL, 3.0)
    f = frame(c, (0, 4), (0, 1), (1.45, 5.35, 10.4, 7.15))
    f.axes("", r"\text{signal}", "", "", xticks=(), yticks=(0, 1), over=0.2)
    inks = (RAW, "ink", CHOSEN, LOST)
    for (a, b), colour, dash in zip(PAIRS, inks, ("dashed", "solid", "solid", "solid"), strict=True):
        h = heights(a, b)[0]
        f.curve(lambda t, a=a, b=b, h=h: h[0] * np.exp(-a * t) + h[1] * np.exp(-b * t), 0, 4, color=colour, dash=dash, width=1.4)
    c.text(f(1.0, 0.62), STRUT + "four pairs, one line", pos="right", gap=0)
    g = frame(c, (0, 4), (-0.0115, 0.0115), (1.45, 0.85, 10.4, 4.99))
    c.polygon([g(0, -0.01), g(4, -0.01), g(4, 0.01), g(0, 0.01)], fill="#EDF0F4", color=None, layer=FILL)
    g.axes("t", r"\text{difference}", "ns", "", xticks=range(5), yticks=(-0.01, 0, 0.01), over=0.2, xat=-0.0115)
    for (a, b), colour, dash, y in zip(PAIRS, inks, ("dashed", "solid", "solid", "solid"), (0.0022, 0.0002, -0.0018, -0.0040), strict=True):
        g.curve(lambda t, a=a, b=b: above(a, b, t), 0, 4, color=colour, dash=dash, width=1.6)
        c.text((10.75, g(0, y)[1]), STRUT + f"{a:.1f} and {b:.1f}", pos="right", gap=0, color=colour)
    c.text(g(3.95, 0.0088), STRUT + "an error of 1 percent", pos="left", gap=0, color=RAW)
    c.text(g(3.95, -0.0088), STRUT + "100 times larger", pos="left", gap=0, color=RAW)


@figure("f5-05-mix-two-decays", size=(FULL, 2.4), kind="graph",
        alt="The difference between the best sum of the decays 1.2 and 2.8 and the points of the decays 1 and 2. The curve begins close to zero, rises to plus 0.0025 at about 0.8 and sinks to minus 0.0044 at about 2.7. It stays inside a grey band "
            "from minus 0.01 to 0.01. A dashed curve for the pair 1.4 and 5 leaves the band: soon after the start a little above it, and around 2 far below it.")
def mix(c):
    page(c, FULL, 2.4)
    g = frame(c, (0, 4), (-0.02, 0.02), (1.45, 0.85, 11.9, 5.25))
    c.polygon([g(0, -0.01), g(4, -0.01), g(4, 0.01), g(0, 0.01)], fill="#EDF0F4", color=None, layer=FILL)
    g.axes("t", r"\text{difference}", "ns", "", xticks=range(5), yticks=(-0.02, -0.01, 0, 0.01, 0.02), over=0.2, xat=-0.02)
    zero(c, g, color="muted")
    assert abs(above(1.2, 2.8, T41)).max() < 0.01 < abs(above(1.4, 5.0, T41)).max() < 0.02
    g.curve(lambda t: above(1.4, 5.0, t), 0, 4, color=LOST, dash="dashed", n=300)
    g.curve(lambda t: above(1.2, 2.8, t), 0, 4, color=CHOSEN, n=300)
    c.text(g(1.35, 0.0145), STRUT + "1.4 and 5.0: out of the band", pos="right", gap=0, color=LOST)
    c.text(g(1.35, 0.0045), STRUT + "1.2 and 2.8: inside", pos="right", gap=0, color=CHOSEN)
    c.text(g(3.95, 0.0083), STRUT + "band of the error, 1 percent", pos="left", gap=0, color=RAW)
    c.text(g(3.95, -0.0172), STRUT + "true constants: 1.0 and 2.0", pos="left", gap=0)


# ------------------------------------------------------------------------------- eight points of e^-t with an error of 0.02
T8 = np.arange(8) * 0.25
LADDER = {}


def ladder():
    """Mean r2 and the typical miss at t = 2.5 for polynomials, from 100,000 simulated runs with a fixed seed."""
    if not LADDER:
        rng = np.random.default_rng(1921)
        y = np.exp(-T8) + 0.02 * rng.normal(size=(100000, 8))
        spread = ((y - y.mean(axis=1, keepdims=True)) ** 2).sum(axis=1)
        for d in range(1, 8):
            v = np.vander(T8, d + 1)
            inv = np.linalg.pinv(v)
            left = y - y @ (v @ inv).T
            ahead = y @ (np.vander([2.5], d + 1)[0] @ inv)
            LADDER[d + 1] = (float((1 - (left ** 2).sum(axis=1) / spread).mean()), float(np.sqrt(((ahead - np.exp(-2.5)) ** 2).mean())))
        assert [f"{LADDER[n][0]:.3f}" for n in (2, 3, 4, 6, 8)] == ["0.939", "0.995", "0.997", "0.999", "1.000"]
        assert [f"{LADDER[n][1]:.2g}" for n in (2, 3, 4, 6, 8)] == ["0.34", "0.19", "0.2", "2.3", "67"]
    return LADDER


@figure("f5-05-r-square-ladder", size=(FULL, 2.5), kind="graph",
        alt="Two plots against the number of free numbers, 2 to 8. Left: the mean r squared climbs from 0.939 to 0.995 and then slowly to 1. Right, on a logarithmic axis: the miss of the forecast. It is 0.34, 0.19 and 0.20 for 2, 3 and 4 free numbers, "
            "then 0.62, 2.3, 10.6 and 67.")
def climb(c):
    page(c, FULL, 2.5)
    s = ladder()
    ns = sorted(s)
    f = frame(c, (1.6, 8.4), (0.93, 1.003), (1.3, 1.25, 6.15, 5.3))
    f.axes("", "r^2", "", "", xticks=ns, yticks=(0.94, 0.96, 0.98, 1), over=0.1, xat=0.93)
    c.segment(f(1.6, 1), f(8.4, 1), color="muted", width=0.8, dash="dashed")
    c.path([f(n, s[n][0]) for n in ns], color=CHOSEN, width=1.2)
    for n in ns:
        f.point(n, s[n][0], color=CHOSEN, r=2.4)
    g = frame(c, (1.6, 8.4), (-1.1, 2.2), (8.1, 1.25, 12.95, 5.3))
    g.axes("", r"\text{miss at 2.5}", "", "", xticks=ns, yticks=(-1, 0, 1, 2), yticklabels=("0.1", "1", "10", "100"), over=0.1, xat=-1.1)
    c.path([g(n, float(np.log10(s[n][1]))) for n in ns], color=LOST, width=1.2)
    for n in ns:
        g.point(n, float(np.log10(s[n][1])), color=LOST, hollow=True, r=2.6)
    c.text(g(7.7, 1.84), STRUT + "67", pos="left", gap=3, color=LOST)
    c.text(f(5, 0.952), STRUT + "it only climbs", color=CHOSEN)
    c.text(g(4.0, 0.35), STRUT + "worse and worse", color=LOST)
    c.text((3.7, 0.3), STRUT + "free numbers", size=FINE)
    c.text((10.5, 0.3), STRUT + "free numbers", size=FINE)


# simulated errors in thousandths: numpy with the seed 4, rounded. The site has the same points. Among the seeds 0 to 11 this one
# was taken because its forecasts miss by about as much as the table of the text says.
ERRORS = (-13, -3, 33, 13, -33, 0, -12, 3)
assert np.round(20 * np.random.default_rng(4).normal(size=8)).astype(int).tolist() == list(ERRORS)
Y8 = np.exp(-T8) + np.array(ERRORS) / 1000


def poly(d, x=T8, y=Y8):
    return np.linalg.lstsq(np.vander(x, d + 1), y, rcond=None)[0]


@figure("f5-05-next-point", size=(FULL, 2.9), kind="graph",
        alt="Eight simulated points of a decay from 0 to 1.75, and five polynomials through them. Between the points all five run close together. After the last point they part: degree 1 falls below zero, degree 2 bends up, "
            "degree 3 stays low, and degrees 5 and 7 leave the plot. A cross marks the right value 0.08 at 2.5.")
def ahead(c):
    page(c, FULL, 2.9)
    f = frame(c, (0, 2.75), (-0.8, 1.5), (1.2, 0.85, 11.4, 6.7))
    c.polygon([f(1.75, -0.8), f(2.75, -0.8), f(2.75, 1.5), f(1.75, 1.5)], fill="#F4F6F8", color=None, layer=FILL)
    f.axes("t", r"\text{signal}", "", "", xticks=(0, 0.5, 1, 1.5, 2, 2.5), yticks=(-0.5, 0, 0.5, 1, 1.5), over=0.2, xat=-0.8)
    inks = {1: RAW, 2: CHOSEN, 3: "#0F766E", 5: "#7C3AED", 7: LOST}
    for d, colour in inks.items():
        p = poly(d)
        xs = np.linspace(0, 2.75, 900)
        ys = np.polyval(p, xs)
        out = np.nonzero((abs(ys - 0.35) > 1.15) & (xs > 1.0))[0]
        n = out[0] if len(out) else len(xs)
        f.curve((xs[:n], ys[:n]), color=colour, width=1.5)
        x, y = xs[n - 1], ys[n - 1]
        if n == len(xs):
            c.text(f(x, y + {2: -0.06, 3: 0.06}.get(d, 0)), STRUT + f"degree {d}", pos="right", gap=4, color=colour)
        else:
            c.text(f(x, y), STRUT + f"{d}", pos="below left" if y < 0 else "above", gap=3, color=colour)
    c.segment(f(0, 0), f(2.75, 0), color="muted", width=0.7)
    x, y = f(2.5, np.exp(-2.5))
    c.segment((x - 0.13, y - 0.13), (x + 0.13, y + 0.13), color="ink", width=2.0)
    c.segment((x - 0.13, y + 0.13), (x + 0.13, y - 0.13), color="ink", width=2.0)
    rings(c, f, T8, Y8, color="ink", r=2.6)
    c.text(f(0.05, -0.45), STRUT + "rings: simulated readings", pos="right", gap=0, color=RAW)
    c.text(f(0.05, -0.65), STRUT + "cross: the right value at 2.5", pos="right", gap=0)


def noisy(seed, f, t, error):
    return f(t) + error * np.random.default_rng(seed).normal(size=len(t))


@figure("f5-05-error-high-r", size=(FULL, 2.7), kind="graph",
        alt="Two fits side by side, with r squared 0.9987 on the left and 0.9985 on the right. Above, both curves go through their points. Below, what is left over: at the left one slow wave, at the right points that jump up and down without a pattern.")
def same_r(c):
    page(c, FULL, 2.7)
    y = noisy(4, lambda t: np.exp(-t), T41, 0.01)
    w = fit(decay, T41, y, (1, 1))
    for x0, (yy, p, r), words, colour in ((1.2, (Y41, ONE.p, ONE.r), "a shape: wrong model", LOST), (7.9, (y, w.p, w.r), "a mess: only chance", CHOSEN)):
        value = r2(lambda t, p=p: decay(t, *p), T41, yy)
        assert value > 0.998
        f = frame(c, (0, 4), (0, 1.05), (x0, 3.95, x0 + 5.2, 6.4))
        f.axes("", r"\text{signal}", "", "", xticks=(), yticks=(0, 1), over=0.1)
        f.curve(lambda t, p=p: decay(t, *p), 0, 4, color=colour, width=1.5)
        g = frame(c, (0, 4), (-0.028, 0.034), (x0, 0.85, x0 + 5.2, 3.1))
        g.axes("t", r"\text{left over}", "", "", xticks=range(5), yticks=(-0.02, 0, 0.02), over=0.1, xat=-0.028)
        zero(c, g, color="muted")
        sticks(c, g, T41, r, color=colour, width=0.7)
        if x0 < 5:
            pluses(c, f, T41[::2], yy[::2], r=0.06)
            pluses(c, g, T41, r, r=0.05)
        else:
            rings(c, f, T41[::2], yy[::2], color="ink", r=1.5)
            rings(c, g, T41, r, color="ink", r=1.5)
        c.text((x0 + 3.2, 5.7), STRUT + f"$r^2$ = {value:.4f}")
        c.text((x0 + 3.4, 3.1), STRUT + words, color=colour)
    c.text((7.9 + 3.2, 5.2), STRUT + "simulated", color=RAW, size=FINE)


T21S = np.linspace(0, 2.5, 21)


@figure("f5-05-keep-some-back", size=(FULL, 2.5), kind="graph",
        alt="Twenty-one simulated points of a decay. The first fourteen stand on white and were used for the fit, the last seven on grey and were kept back. The curve of the decay goes on through the grey points. "
            "A polynomial of degree 5 follows the white points and then leaves the grey ones.")
def kept(c):
    page(c, FULL, 2.5)
    y = noisy(8, lambda t: np.exp(-t), T21S, 0.02)
    a, b = T21S[:14], y[:14]
    w = fit(decay, a, b, (1, 1))
    p = poly(5, a, b)
    f = frame(c, (0, 2.6), (-0.25, 1.1), (1.2, 0.85, 12.6, 5.75))
    edge = (T21S[13] + T21S[14]) / 2
    c.polygon([f(edge, -0.25), f(2.6, -0.25), f(2.6, 1.1), f(edge, 1.1)], fill="#EDF0F4", color=None, layer=FILL)
    f.axes("t", r"\text{signal}", "", "", xticks=(0, 0.5, 1, 1.5, 2, 2.5), yticks=(0, 0.5, 1), over=0.2, xat=-0.25)
    c.segment(f(0, 0), f(2.6, 0), color="muted", width=0.7)
    f.curve(lambda t: decay(t, *w.p), 0, 2.6, color=CHOSEN)
    xs = np.linspace(0, 2.6, 700)
    ys = np.polyval(p, xs)
    out = np.nonzero((abs(ys - 0.425) > 0.675) & (xs > 1))[0]
    n = out[0] if len(out) else len(xs)
    f.curve((xs[:n], ys[:n]), color=LOST, width=1.6)
    rings(c, f, a, b, color="ink")
    rings(c, f, T21S[14:], y[14:], color=RAW)
    c.text(f(0.75, 0.98), STRUT + "to fit: 14 points", pos="center")
    c.text(f(2.14, -0.12), STRUT + "to test: 7 points", pos="center", color=RAW)
    c.text(f(0.03, 0.12), STRUT + "blue: a decay, two free numbers", pos="right", gap=0, color=CHOSEN)
    c.text(f(0.03, -0.12), STRUT + "orange: a polynomial, six free numbers", pos="right", gap=0, color=LOST)
    miss = [float(np.sqrt(((y[14:] - g) ** 2).mean())) for g in (decay(T21S[14:], *w.p), np.polyval(p, T21S[14:]))]
    assert miss[0] < 0.03 and miss[1] > 0.1, miss


T15 = np.linspace(0, 3, 15)


def check_points():
    """Fifteen invented readings: the first seed whose two fits miss by 0.021 and 0.018."""
    for seed in range(20000):
        y = noisy(seed, lambda t: 0.95 * np.exp(-0.9 * t), T15, 0.02)
        p = poly(4, T15, y)
        if abs(total(lambda t, p=p: np.polyval(p, t), T15, y) / 15 - 0.018 ** 2) < 1e-5:
            w = fit(decay, T15, y, (1, 1))
            if f"{w.miss:.3f} {np.sqrt(total(lambda t, p=p: np.polyval(p, t), T15, y) / 15):.3f}" == "0.021 0.018":
                return y, w, p
    raise AssertionError("no seed")


@figure("f5-05-check-models", size=(FULL, 2.3), kind="graph",
        alt="The same fifteen invented points two times. Left, a smooth falling curve with 2 free numbers and a typical miss of 0.021. Right, a curve with 5 free numbers that follows the points a little more closely, with a typical miss of 0.018.")
def two_models(c):
    page(c, FULL, 2.3)
    y, w, p = check_points()
    for x0, g, words, miss, colour in ((1.2, lambda t: decay(t, *w.p), "2 free numbers", "0.021", CHOSEN), (7.9, lambda t: np.polyval(p, t), "5 free numbers", "0.018", LOST)):
        f = frame(c, (0, 3), (0, 1.05), (x0, 0.85, x0 + 5.0, 5.1))
        f.axes("t", r"\text{signal}", "min", "", xticks=range(4), yticks=(0, 0.5, 1), over=0.1)
        f.curve(g, 0, 3, color=colour)
        rings(c, f, T15, y, color="ink")
        c.text(f(1.95, 0.92), STRUT + words, color=colour)
        c.text(f(1.95, 0.78), STRUT + f"typical miss {miss}")
    c.text((x0 + 3.25, 3.35), STRUT + "invented", color=RAW, size=FINE)


assert card and tint
