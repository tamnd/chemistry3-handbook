"""A3, Chapter 12: two liquids and a guest, portions, the floor, and the rinse of a cup."""

from _a3_12 import (
    ANALYTE,
    B,
    BLANK,
    DYE,
    FINE,
    FULL,
    GREY,
    INK,
    NARROW,
    RIGHT,
    WATER,
    Plot,
    cup,
    dot,
    figure,
    left,
    math,
    model,
    np,
    page,
    rect,
    tint,
    words,
)


@figure("a3-12-two-layers-one-guest", size=(FULL, 2.4), kind="particles",
        alt="A box with two liquids, B above and water below, both cut into six equal squares. In the squares of B there are 30 full circles, five in each. In the squares of water there are 6, one in each. Arrows cross the border in both ways.")
def layers(c):
    page(c, FULL, 2.4)
    model(c, 13.3, 5.7)
    rng = np.random.default_rng(11)
    x0, s, y0 = 2.3, 1.55, 1.15
    rect(c, x0, y0, x0 + 6 * s, y0 + s, tint(WATER, 0.86))
    rect(c, x0, y0 + s, x0 + 6 * s, y0 + 2 * s, tint(B, 0.78))
    for k in range(6):
        u, v = x0 + (k + 0.5) * s, y0 + 1.5 * s
        for i in range(5):
            r, a = (0.0, 0.0) if i == 4 else (0.46, math.pi / 4 + i * math.pi / 2)
            dot(c, u + r * math.cos(a) + rng.normal(0, 0.06), v + r * math.sin(a) + rng.normal(0, 0.06))
        dot(c, u + rng.uniform(-0.4, 0.4), y0 + 0.5 * s + rng.uniform(-0.35, 0.2))
    for k in range(7):
        c.segment((x0 + k * s, y0), (x0 + k * s, y0 + 2 * s), color=GREY, width=0.5, dash="dotted")
    c.segment((x0, y0 + s), (x0 + 6 * s, y0 + s), color=INK, width=1.6)
    c.path([(x0, y0 + 2.45 * s), (x0, y0), (x0 + 6 * s, y0), (x0 + 6 * s, y0 + 2.45 * s)], color=INK, width=1.3)
    c.arrow((x0 + 2 * s - 0.12, y0 + 0.65 * s), (x0 + 2 * s - 0.12, y0 + 1.35 * s), color=ANALYTE, width=1.3)
    c.arrow((x0 + 4 * s + 0.12, y0 + 1.35 * s), (x0 + 4 * s + 0.12, y0 + 0.65 * s), color=ANALYTE, width=1.3)
    words(c, x0 - 0.2, y0 + 1.5 * s, "liquid B", pos="left")
    words(c, x0 - 0.2, y0 + 0.5 * s, "water", pos="left")
    words(c, x0 + 6 * s + 0.2, y0 + 1.5 * s, "5 in each", pos="right", size=FINE)
    words(c, x0 + 6 * s + 0.2, y0 + 0.5 * s, "1 in each", pos="right", size=FINE)
    words(c, x0 + 3 * s, 0.6, r"$D = 5$")


def glass(c, x, y, portion, share, first=True):
    """A glass with 50 mL of water and a layer of B. The strength of the blue is the share of X in the water."""
    w, unit = 1.15, 0.026
    rect(c, x - w / 2, y, x + w / 2, y + 50 * unit, tint(ANALYTE, 0.96 - 0.75 * share))
    rect(c, x - w / 2, y + 50 * unit, x + w / 2, y + (50 + portion) * unit, tint(B, 0.5))
    c.segment((x - w / 2, y + 50 * unit), (x + w / 2, y + 50 * unit), color=INK, width=0.6)
    c.path([(x - w / 2, y + 2.05), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 2.05)], color=INK, width=1.1)


@figure("a3-12-one-large-three-small", size=(FULL, 3.1), kind="drawing",
        alt="Two rows of glasses, each with 50 millilitres of water. Above: one portion of 15 millilitres of B, and 40 percent of X stays in the water. Below: three portions of 5 millilitres, and what stays goes from 66.7 to 44.4 to 29.6 percent.")
def one_three(c):
    page(c, FULL, 3.1)
    model(c, 13.3, 7.5)
    for y, n, title in ((4.45, 1, "one portion of 15 mL"), (0.85, 3, "three portions of 5 mL")):
        words(c, 0.2, y + 2.45, title, pos="right")
        glass(c, 1.4, y, 0, 1.0)
        words(c, 1.4, y - 0.35, "100 percent", ANALYTE)
        for k in range(1, n + 1):
            x = 1.4 + 3.4 * k
            s = left(50, 15 * k / n, 5, k)
            c.arrow((x - 2.6, y + 0.8), (x - 0.75, y + 0.8), color=INK, width=1.1)
            words(c, x - 1.68, y + 1.1, f"+ {15 // n} mL B", B, size=FINE)
            glass(c, x, y, 15 / n, s)
            words(c, x, y - 0.35, f"{100 * s:.1f} percent" if n > 1 else "40 percent", ANALYTE)
    words(c, 6.0, 5.3, "The number under a glass is the share of X", "mutedtext", pos="right")
    words(c, 6.0, 4.85, "that is still in the water.", "mutedtext", pos="right")


def curves(c, frame, ds, floor=False, most=10):
    p = Plot(c, frame, (0, most + 0.5), (0, 100))
    p.axes(range(1, most + 1), range(0, 101, 20), "number of portions, with together 15 mL", "left in the water, percent", grid=True)
    return p


def crosses(c, p, xs, ys, color, r=0.09):
    """Computed points."""
    for x, y in zip(xs, ys, strict=True):
        a, b = p.at(x, y)
        c.segment((a - r, b - r), (a + r, b + r), color=color, width=1.3)
        c.segment((a - r, b + r), (a + r, b - r), color=color, width=1.3)


@figure("a3-12-portions", size=(FULL, 2.7), kind="graph",
        alt="Computed points for one to ten portions with together 15 millilitres. For D equal to 2 they fall from 63 to 56 percent, for D equal to 5 from 40 to 25, and for D equal to 12 from 22 to 5 percent. Most of the gain comes with the second and the third portion.")
def portions(c):
    page(c, FULL, 2.7)
    p = curves(c, (1.3, 1.25, 11.6, 6.1), None)
    n = range(1, 11)
    for d, color in ((2, RIGHT), (5, ANALYTE), (12, DYE)):
        y = [100 * left(50, 15, d, k) for k in n]
        p.points(n, y, tint(color, 0.45), 1.0)
        crosses(c, p, n, y, color)
        words(c, 11.75, p.v(y[-1]), f"$D = {d}$", color, pos="right")


@figure("a3-12-never-below-this-line", size=(FULL, 2.6), kind="graph",
        alt="Computed points for D equal to 5: 40 percent for one portion, 29.6 for three, 26.9 for five and 24.7 for ten. A broken line at 22.3 percent is the floor, and all points lie above it.")
def floor(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.3, 1.25, 13.0, 5.9), (0, 10.5), (0, 50))
    p.axes(range(1, 11), range(0, 51, 10), "number of portions, with together 15 mL", "left in the water, percent")
    low = 100 * math.exp(-1.5)
    a, b = p.at(0, 0), p.at(10.5, low)
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(GREY, 0.9), color=None)
    p.level(low, color=INK, width=1.2)
    n = range(1, 11)
    y = [100 * left(50, 15, 5, k) for k in n]
    crosses(c, p, n, y, ANALYTE, 0.11)
    for k in (1, 3, 5):
        u, v = p.at(k, y[k - 1])
        words(c, u + 0.15, v + 0.35, f"{y[k - 1]:.1f}" if k > 1 else "40.0", ANALYTE, pos="right")
    words(c, p.u(5.25), p.v(11), "the floor: 22.3 percent, and nothing gets below it")


@figure("a3-12-rinse-is-the-same", size=(FULL, 3.0), kind="drawing",
        alt="Two rows of cups. Each row begins with a cup that keeps 2 millilitres of red water. Above: one rinse with 30 millilitres makes pale red water, and 6.3 percent of the red stay. Below: three rinses with 10 millilitres, and 16.7, then 2.8, then 0.46 percent stay.")
def rinse(c):
    page(c, FULL, 3.0)
    model(c, 13.3, 7.25)
    red = lambda s: tint(DYE, 1 - 0.8 * s**0.35)
    for y, n in ((4.35, 1), (0.95, 3)):
        words(c, 0.2, y + 2.3, "one rinse with 30 mL" if n == 1 else "three rinses with 10 mL", pos="right")
        cup(c, 1.3, y, 1.25, 1.75, film=red(1))
        words(c, 1.3, y - 0.35, "100 percent", DYE)
        for k in range(1, n + 1):
            x, s = 1.3 + 3.6 * k, (2 / (2 + 30 / n)) ** k
            c.arrow((x - 2.75, y + 0.8), (x - 0.85, y + 0.8), color=INK, width=1.1)
            words(c, x - 1.8, y + 1.1, f"+ {30 // n} mL", BLANK, size=FINE)
            cup(c, x, y, 1.25, 1.75, water=red(s), level=0.8 if n == 1 else 0.33)
            words(c, x, y - 0.35, f"{100 * s + 1e-9:.1f} percent" if 100 * s > 1 else f"{100 * s:.2f} percent", DYE)
    words(c, 6.2, 5.3, "The number is the share of the red", "mutedtext", pos="right")
    words(c, 6.2, 4.85, "that stays when this cup is poured out.", "mutedtext", pos="right")


@figure("a3-12-check-left-behind", size=(NARROW, 2.6), kind="graph",
        alt="Three curves with computed points from zero to five portions of 10 millilitres, all beginning at 100 percent. The upper one falls to 71, 51, 36, 26 and 19 percent. The middle one falls to 50, 25, 12.5, 6 and 3 percent. The lower one falls to 29, 9, 3 and then nearly nothing.")
def check(c):
    page(c, NARROW, 2.6)
    p = Plot(c, (1.3, 1.25, 11.6, 5.9), (0, 5.2), (0, 100))
    p.axes(range(0, 6), range(0, 101, 20), "portions of 10 mL so far", "left in the water, percent", grid=True)
    n = range(0, 6)
    for name, d, color, k, dx in (("1", 2, RIGHT, 2, 0.3), ("2", 5, ANALYTE, 2, 0.3), ("3", 12, DYE, 1, -0.3)):
        y = [100 * (50 / (50 + 10 * d)) ** j for j in n]
        p.points(n, y, color, 1.2)
        crosses(c, p, n, y, color)
        u, v = p.at(k, y[k])
        words(c, u + dx, v + (0.3 if dx > 0 else -0.25), name, color)
