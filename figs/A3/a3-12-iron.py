"""A3, Chapter 12: the doors through which iron comes in, blanks that go along, and the last sample in the needle."""

from _a3_12 import (
    ANALYTE,
    DISTURB,
    FINE,
    FULL,
    GREY,
    INK,
    RIGHT,
    WATER,
    Plot,
    bars,
    bottle,
    dot,
    figure,
    hatch,
    math,
    model,
    np,
    page,
    rect,
    tint,
    vial,
    words,
)

NEARLY = 5.03                             # width=0.95


def arrow(c, a, b, color=GREY, width=1.2):
    c.arrow(a, b, color=color, width=width)


def screen(c, x, y, height):
    """An instrument that shows one peak of a height from 0 to 1."""
    c.rounded_rect(x - 0.8, y, x + 0.8, y + 1.3, 0.1, color=INK, width=1.0, fill=tint(RIGHT, 0.75))
    rect(c, x - 0.58, y + 0.45, x + 0.58, y + 1.12, "white", INK, 0.6)
    s = np.linspace(-1, 1, 50)
    c.path([(x + 0.58 * a, y + 0.51 + 0.52 * height * math.exp(-((a / 0.16) ** 2))) for a in s], color=RIGHT, width=1.0)


def hand(c, x, y, s=1.0, flip=1):
    """A hand as a mitten that points to the left (flip=1) with its finger at (x, y)."""
    q = [(0, 0), (0.9, 0.16), (1.0, 0.5), (1.9, 0.5), (1.9, -0.55), (0.95, -0.55), (0.8, -0.2), (0.1, -0.22)]
    c.polygon([(x + flip * s * a, y + s * b) for a, b in q], fill="#F0D5B8", color="#6B4F2A", width=0.9)


@figure("a3-12-five-doors-for-iron", size=(FULL, 2.9), kind="drawing",
        alt="A bottle with a sample in the middle. Five hatched arrows lead to it: from the water used for rinsing, from the wall of the bottle, from a coloured cap, from the air with dust, and from a hand.")
def doors(c):
    page(c, FULL, 2.9)
    x, y = 6.73, 1.0
    bottle(c, x, y, 2.0, 3.9, tint(WATER, 0.75), 0.6, None)
    words(c, x, 2.1, "sample")
    rect(c, x - 0.62, 5.3, x + 0.62, 5.95, tint(DISTURB, 0.35), DISTURB, 1.0)
    for k in range(6):
        c.segment((x - 0.5 + 0.2 * k, 5.38), (x - 0.5 + 0.2 * k, 5.87), color=DISTURB, width=0.7)
    c.arrow((x, 5.25), (x, 4.65), color=DISTURB, width=1.8)
    words(c, x, 6.35, "3. the cap")
    # the wall
    c.arrow((x + 2.0, 1.6), (x + 1.08, 1.6), color=DISTURB, width=1.8)
    words(c, x + 2.15, 1.6, "2. the wall of the bottle", pos="right")
    # the hand
    hand(c, x + 1.2, 4.0, 1.0)
    c.arrow((x + 1.1, 3.98), (x + 0.45, 4.1), color=DISTURB, width=1.8)
    words(c, x + 3.3, 4.0, "5. the hand", pos="right")
    # the air
    for u, v in ((1.6, 5.75), (2.1, 5.35), (2.7, 5.7), (3.2, 5.25), (3.7, 5.65), (4.2, 5.2), (2.5, 5.05), (3.6, 5.0), (4.6, 5.5)):
        dot(c, u, v, "disturbance", 0.07)
    c.arrow((4.6, 5.0), (6.1, 4.5), color=DISTURB, width=1.8)
    words(c, 3.0, 4.55, "4. dust in the air")
    # the water
    c.path([(1.2, 1.2), (1.2, 2.9), (2.9, 2.9), (2.9, 1.2), (1.2, 1.2)], color=INK, width=1.1)
    rect(c, 1.24, 1.24, 2.86, 2.45, tint(WATER, 0.85))
    c.arrow((3.1, 2.2), (5.6, 2.2), color=DISTURB, width=1.8)
    words(c, 2.05, 0.75, "1. the water for rinsing and thinning")


@figure("a3-12-blank-that-goes-along", size=(FULL, 2.8), kind="drawing",
        alt="Two rows with the same five stations: bottle, car, filter, small bottle, instrument. The upper bottle has lake water and the lower one pure water. In the lower row small hatched squares, the iron, become more from station to station.")
def along(c):
    page(c, FULL, 2.8)
    xs = (2.9, 5.5, 8.0, 10.2, 12.4)
    for x, t in zip(xs, ("bottle", "a week", "filter", "vial", "instrument"), strict=True):
        words(c, x, 6.65, t)
        c.segment((x, 0.45), (x, 6.35), color=tint(GREY, 0.6), width=0.6, dash="dotted")
    for y, name, color, n in ((3.85, ("lake", "water"), tint("#4D7C5F", 0.55), None), (0.75, ("pure", "water"), tint(WATER, 0.86), (0, 1, 3, 4))):
        words(c, 0.95, y + 1.25, name[0])
        words(c, 0.95, y + 0.8, name[1])
        for x in xs[:2]:
            rect(c, x - 0.5, y, x + 0.5, y + 1.7, "white")
            bottle(c, x, y, 1.0, 1.9, color, 0.62, "#374151")
        c.polygon([(xs[2] - 0.75, y + 1.7), (xs[2] + 0.75, y + 1.7), (xs[2] + 0.1, y + 0.6), (xs[2] - 0.1, y + 0.6)], fill="white", color=INK, width=1.0)
        c.polygon([(xs[2] - 0.5, y + 1.33), (xs[2] + 0.5, y + 1.33), (xs[2] + 0.1, y + 0.65), (xs[2] - 0.1, y + 0.65)], fill=color, color=None)
        rect(c, xs[3] - 0.4, y + 0.1, xs[3] + 0.4, y + 1.6, "white")
        vial(c, xs[3], y + 0.2, color, 0.7, 1.35, 0.6)
        rect(c, xs[4] - 0.8, y + 0.1, xs[4] + 0.8, y + 1.5, "white")
        screen(c, xs[4], y + 0.15, 0.3 if n else 1.0)
        for a, b in ((1.7, 2.3), (3.5, 4.9), (6.1, 7.15), (8.85, 9.7), (10.7, 11.45)):
            arrow(c, (a, y + 0.8), (b, y + 0.8), INK, 1.1)
        spots = ((-0.25, 0.35), (0.22, 0.75), (0.05, 0.3), (-0.2, 0.9))
        for x, k in zip((xs[0], xs[1], None, xs[3]), n or (0, 0, 0, 0), strict=True):
            for u, v in spots[:k]:
                if x:
                    dot(c, x + u * (0.9 if x != xs[3] else 0.75), y + v * (1 if x != xs[3] else 0.75) + 0.1, "disturbance", 0.09)
        if n:
            for u, v in ((-0.18, 1.1), (0.1, 1.2), (0.0, 0.85)):
                dot(c, xs[2] + u, y + v, "disturbance", 0.09)


@figure("a3-12-blank-step-by-step", size=(FULL, 2.7), kind="graph",
        alt="Five bars with iron in micrograms per litre: pure water 0.2, after a week in the bottle 0.4, with the cap 2.4, after the filter 2.9, after the vial 3.0. The step to the cap is by far the largest.")
def steps(c):
    page(c, FULL, 2.7)
    model(c, 13.2, 6.55)
    v = (0.2, 0.4, 2.4, 2.9, 3.0)
    names = (("the pure", "water"), ("a week in", "the bottle"), ("with the", "cap on"), ("through", "the filter"), ("in the", "vial"))
    p = bars(c, (1.2, 1.15, 13.1, 5.7), list(zip(names, v, strict=True)), 3.5, "#6B7280", "iron, µg/L", (0, 1, 2, 3), form="{:.1f}")
    for k in range(1, 5):
        lo, hi = v[k - 1], v[k]
        a, b = p.at(k + 0.22, lo), p.at(k + 0.78, hi)
        if hi - lo > 0.3:
            hatch(c, *a, *b)
        else:
            rect(c, *a, *b, tint(DISTURB, 0.6), DISTURB, 0.8)
    words(c, p.u(2.12), p.v(1.4), "+ 2.0", DISTURB, pos="left")


@figure("a3-12-last-sample-is-still-here", size=(FULL, 2.7), kind="graph",
        alt="Four bars on an axis in powers of ten: a strong sample with 2000 micrograms per litre, then three blanks with 10, 0.05 and 0.00025. A broken line at 0.1 shows what the instrument can see, and only the first blank is above it.")
def last(c):
    page(c, FULL, 2.7)
    model(c, 13.2, 6.55)
    p = Plot(c, (1.6, 1.15, 13.1, 5.7), (0, 4), (1e-4, 1e4), logy=True)
    p.axes((), (1e-4, 1e-2, 1, 1e2, 1e4), "", "iron on the screen, µg/L", fy=lambda v: {1e-4: r"$10^{-4}$", 1e-2: r"$10^{-2}$", 1: "1", 1e2: r"$10^2$", 1e4: r"$10^4$"}[v])
    for k, (name, v) in enumerate((("strong sample", 2000), ("blank 1", 10), ("blank 2", 0.05), ("blank 3", 0.00025))):
        a, b = p.at(k + 0.22, 1e-4), p.at(k + 0.78, v)
        if k:
            hatch(c, *a, *b)
        else:
            rect(c, *a, *b, tint(ANALYTE, 0.45), ANALYTE, 1.0)
        words(c, (a[0] + b[0]) / 2, b[1] + (0.45 if k == 2 else 0.27), f"{v:g}" if v >= 0.001 else "0.00025")
        words(c, (a[0] + b[0]) / 2, 0.75, name)
    p.level(0.1, color=INK, width=1.1)
    words(c, 13.05, p.v(0.1) + 0.3, "the instrument sees 0.1", pos="left", size=FINE)


@figure("a3-12-check-find-the-door", size=(NEARLY, 2.4), kind="graph",
        alt="Five lying bars with iron in micrograms per litre. The whole way 4.2, without the filter 3.9, without the week in the bottle 3.6, without standing open 1.3, with new gloves 4.0.")
def find(c):
    page(c, NEARLY, 2.4)
    model(c, 12.5, 5.8)
    rows = (("the whole way", 4.2), ("without the filter", 3.9), ("without the week in the bottle", 3.6), ("without standing open", 1.3), ("with new gloves", 4.0))
    p = Plot(c, (5.4, 1.15, 11.6, 5.5), (0, 5), (0, 5))
    p.axes(range(0, 6), (), "iron in the blank, µg/L")
    for k, (name, v) in enumerate(rows):
        a, b = p.at(0, 4.22 - k), p.at(v, 4.78 - k)
        rect(c, *a, *b, tint("#6B7280", 0.45 if k else 0.15), "#6B7280", 1.0)
        words(c, 5.2, p.v(4.5 - k), name, pos="left")
        words(c, b[0] + 0.15, p.v(4.5 - k), f"{v:.1f}", pos="right")
