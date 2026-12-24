"""F5, Chapter 6, Section 3: two peaks that touch, the cut at the valley, and two bells at once."""

from _f5_06 import (BAD, CHOSEN, FINE, FULL, GOOD, INK, LOST, RAW, ROOT2PI, STRUT, Plot, add, area, bell, card, cross, figure, letter, level, math, np, number, page, pct,
                    tailed, tick, valley)

TEAL = "#0F6868"


def pair(small, rs):
    """The two peaks, their sum, and the place of the valley."""
    one, two = bell(), bell(small, 4 * rs)
    return one, two, add(one, two), valley(add(one, two), 0, 4 * rs)


def cut(p, small, rs, digits=1, width=1.4):
    """Draw one pair with its cut, and give the share that the small one gets."""
    one, two, both, v = pair(small, rs)
    lo, hi = p.xs
    p.fill(both, None, lo, v, RAW, 0.8)
    p.fill(both, None, v, hi, CHOSEN, 0.78)
    p.curve(both, width=width, n=400)
    p.upright(v, 0, 1.6 * float(both(v)) + 0.05, color=INK, width=1.3)
    return 100 * area(both, v, 4 * rs + 9) / (small * ROOT2PI)


@figure("f5-06-valley-cut", size=(FULL, 2.6), kind="graph",
        alt="Two bells with tops 4 sigma apart, the second a fifth as high, and a vertical line at the valley, 2.54 sigma behind the first top. Two small areas are coloured: the last foot of the large bell behind the line, and the first "
            "foot of the small bell before the line.")
def valley_cut(c):
    page(c, FULL, 2.6)
    one, two, both, v = pair(0.2, 1)
    assert abs(v - 2.54) < 0.006
    p = Plot(c, (0.6, 1.15, 12.9, 6.1), (-3.2, 7.4), (0, 0.6))
    p.fill(one, None, v, 6, CHOSEN, 0.4)
    p.fill(two, None, 0, v, LOST, 0.3)
    p.curve(both, -3.2, -1.0109, width=1.5)
    p.curve(both, 1.0109, 7.4, width=1.5)
    p.curve(one, 1.0109, 7.4, color=RAW, width=1.1, dash="dashed")
    p.curve(two, -0.5, 7.4, color=RAW, width=1.1, dash="dashed")
    p.upright(v, 0, 0.3, color=INK, width=1.6)
    p.axes((-2, 0, 2, 4, 6), (), r"distance from the first top, in $\sigma$", left=False)
    p.text(0, 0.45, "the large peak")
    p.text(0, 0.40, "(its top is cut off)", size=FINE)
    p.text(4, 0.245, "the small peak")
    p.text(v, 0.335, "the cut")
    p.show("lost to the large one", (0.75, 0.15), 2.15, 0.015, pos="left", color=LOST)
    p.show("from the", (3.35, 0.1), 2.75, 0.015, pos="right", color=CHOSEN)
    p.c.text((p.at(3.35, 0)[0] + 0.06, p.at(0, 0.1)[1] - 0.42), STRUT + "large one", pos="right", gap=0)


@figure("f5-06-who-gives-to-whom", size=(FULL, 1.85), kind="graph",
        alt="A row of bars for the small peak. Its own area is 100 percent. It gets 2.8 percent from the large peak and loses 7.2 percent to it. What is left is 95.5 percent.")
def gives(c):
    page(c, FULL, 1.85)
    one, two, both, v = pair(0.2, 1)
    own = 0.2 * ROOT2PI
    get, lose = 100 * area(one, v, 12) / own, 100 * area(two, -8, v) / own
    left = 100 + get - lose
    assert abs(get - 2.8) < 0.05 and abs(lose - 7.2) < 0.05 and abs(left - 95.5) < 0.06, (get, lose, left)
    x0, k = 3.6, 0.075
    rows = (("its own area", 0, 100, RAW, pct(100, 0)), ("what it gets", 100, get, CHOSEN, "+ " + pct(get)), ("what it loses", 100 + get - lose, lose, LOST, "$-$ " + pct(lose)), ("what is left", 0, left, INK, pct(left)))
    for n, (words, start, size, color, value) in enumerate(rows):
        y = 3.95 - 0.95 * n
        c.text((x0 - 0.3, y), STRUT + words, pos="left", gap=0)
        a, b = x0 + k * start, x0 + k * (start + size)
        c.polygon([(a, y - 0.27), (b, y - 0.27), (b, y + 0.27), (a, y + 0.27)], color=None, fill=color)
        c.text((x0 + k * max(start + size, 100) + 0.35, y), STRUT + value, pos="right", gap=0)
        if n < 3:
            at = x0 + k * (start + size if n < 2 else start)
            c.segment((at, y - 0.27), (at, y - 0.68), color="muted", width=0.7, dash="dotted")


@figure("f5-06-push-them-together", size=(FULL, 2.3), kind="graph",
        alt="Two peaks with heights 1 and 0.2 whose tops are 5 sigma apart. A line stands at the valley, 2.88 sigma behind the first top. The area behind the line is blue, 99.3 percent of the small peak.")
def push(c):
    page(c, FULL, 2.3)
    p = Plot(c, (0.6, 1.15, 12.9, 5.5), (-4, 11), (0, 1.12))
    share = cut(p, 0.2, 1.25)
    assert abs(share - 99.3) < 0.05 and abs(pair(0.2, 1.25)[3] - 2.88) < 0.005
    p.axes((-4, -2, 0, 2, 4, 6, 8, 10), (), r"distance from the first top, in $\sigma$", left=False)
    p.show(r"the small one gets " + pct(share), (6.3, 0.62), 5.2, 0.12, pos="above", color=CHOSEN)
    c.text((12.8, 5.2), STRUT + r"$R_\mathrm{s}$ = 1.25", pos="left", gap=0)
    c.text((12.8, 4.72), STRUT + "heights 1 and 0.2", pos="left", gap=0)


@figure("f5-06-valley-disappears", size=(FULL, 1.95), kind="graph",
        alt="A large peak and one of a fifth of its height at four distances. At a resolution of 1.25 and 1 there is a valley with a line. At 0.78 the valley is only just there. At 0.6 there is only a shoulder.")
def disappears(c):
    page(c, FULL, 1.95)
    assert pair(0.2, 0.785)[3] and not pair(0.2, 0.775)[3]
    for k, (rs, words) in enumerate(((1.25, "a valley"), (1, "a shallow valley"), (0.78, "almost flat"), (0.6, "a shoulder"))):
        x = 0.15 + 3.35 * k
        p = Plot(c, (x, 1.45, x + 3.0, 4.85), (-3.2, 8.2), (0, 1.05))
        one, two, both, v = pair(0.2, rs)
        p.fill(both, None, -3.2, 8.2, RAW, 0.86)
        p.curve(one, color=RAW, width=0.8, dash="dashed")
        p.curve(two, color=RAW, width=0.8, dash="dashed")
        p.curve(both, width=1.5, n=400)
        if rs >= 1:
            p.upright(v, 0, float(both(v)) + 0.16, color=CHOSEN, width=1.5)
        p.axes(left=False)
        c.text((x + 1.5, 1.05), STRUT + r"$R_\mathrm{s}$ = " + f"{rs:g}")
        c.text((x + 1.5, 0.5), STRUT + words, color=CHOSEN if rs >= 1 else INK)


T = np.arange(-6, 8.001, 0.5)
NOISE = np.random.default_rng(623).normal(0, 1.5, len(T))
READ = bell(100)(T) + bell(20, 2)(T) + NOISE


def heights(*places):
    """The heights of bells at these places that leave the smallest squares, and what is left."""
    shapes = np.array([bell(1, q)(T) for q in places]).T
    h = np.linalg.lstsq(shapes, READ, rcond=None)[0]
    return h, READ - shapes @ h


def leftovers(c, box, rest, words="", label=True):
    q = Plot(c, box, (-6, 8), (-6, 6))
    q.level(0, -6, 8, color=RAW, width=0.8)
    for t, r in zip(T, rest, strict=True):
        q.upright(t, 0, r, color=INK, width=0.7)
    q.dots(T, rest, r=1.3)
    q.axes((-6, -4, -2, 0, 2, 4, 6, 8), (-5, 0, 5), r"distance from the first top, in $\sigma$" if label else "", words)


@figure("f5-06-two-bells-at-once", size=(FULL, 3.0), kind="graph",
        alt="Twenty-nine noisy readings with only one top and a shoulder. Two dashed bells, 100 and 20 high, lie under them, and their sum runs through the readings. Below on a larger scale: the leftovers, small and up and down in no order.")
def two_bells(c):
    page(c, FULL, 3.0)
    (h1, h2), rest = heights(0, 2)
    assert abs(h1 - 100) < 2 and abs(h2 - 20) < 2 and rest.std() < 2 and len(T) == 29
    p = Plot(c, (1.2, 3.35, 8.6, 7.0), (-6, 8), (-8, 110))
    p.curve(bell(h1), color=CHOSEN, width=1.3, dash="dashed")
    p.curve(bell(h2, 2), color=LOST, width=1.3, dash="dashed")
    p.curve(add(bell(h1), bell(h2, 2)), color=RAW, width=1.1)
    p.dots(T, READ, r=1.7)
    p.axes((), (0, 50, 100), ylabel="signal")
    leftovers(c, (1.2, 1.15, 8.6, 2.6), rest, "left over, on a larger scale")
    c.text((9.0, 5.7), STRUT + "first height: " + f"{h1:.1f}", pos="right", gap=0, color=CHOSEN)
    c.text((9.0, 5.1), STRUT + "second height: " + f"{h2:.1f}", pos="right", gap=0, color=LOST)
    c.text((9.0, 4.5), STRUT + "true: 100 and 20", pos="right", gap=0)
    c.text((9.0, 1.9), STRUT + "only noise", pos="right", gap=0)


@figure("f5-06-three-bells-or-two", size=(FULL, 2.7), kind="graph",
        alt="The same readings twice. Left with two bells, right with a third small one that the computer placed. Under each the leftovers. On the right they are a little smaller, but both look like noise.")
def three_bells(c):
    page(c, FULL, 2.7)
    places = np.arange(-6, 8.001, 0.05)
    best = min((float((heights(0, 2, q)[1] ** 2).sum()), q) for q in places if min(abs(q), abs(q - 2)) > 0.5)[1]
    for x, spots in ((1.0, (0, 2)), (7.7, (0, 2, best))):
        h, rest = heights(*spots)
        s = float((rest ** 2).sum())
        p = Plot(c, (x, 3.45, x + 5.5, 6.1), (-6, 8), (-8, 110))
        p.curve(add(*[bell(a, q) for a, q in zip(h, spots, strict=True)]), color=RAW, width=1.1)
        for a, q, col in zip(h, spots, (CHOSEN, LOST, TEAL), strict=False):
            p.curve(bell(a, q), color=col, width=1.6 if col == TEAL else 1.2, dash="solid" if col == TEAL else "dashed")
        p.dots(T, READ, r=1.4)
        p.axes((), (0, 50, 100), ylabel="two bells" if len(spots) == 2 else "three bells")
        leftovers(c, (x, 1.15, x + 5.5, 2.5), rest, "left over, squares together " + f"{s:.0f}")
        if len(spots) == 3:
            assert 1.5 < abs(h[2]) < 4, (h, best, s)
            p.c.segment(p.at(-3.9, 47), p.at(best, h[2] + 1), color=TEAL, width=0.7)
            p.text(-5.8, 74, "the third,", TEAL, "right")
            p.text(-5.8, 57, "height " + number(h[2], "{:.1f}"), TEAL, "right")


@figure("f5-06-skim-the-shoulder", size=(FULL, 2.4), kind="graph",
        alt="One small peak on the tail of a large one, cut in three ways. Straight down from the valley: 176 percent. Along a tail that starts at the valley: 62 percent. Along a tail that starts 4 sigma before the small top: 100 percent.")
def skim(c):
    page(c, FULL, 2.4)
    big, small = tailed(ROOT2PI, 0, 1, 2), bell(0.05, 8)
    both, own = add(big, small), 0.05 * ROOT2PI
    v = valley(both, 1.5, 8, 60000)
    fade = lambda s: (lambda t: float(both(s)) * np.exp(-(np.asarray(t, float) - s) / 2))
    ways = ((v, None, 176, "straight down"), (v, fade(v), 62, "a tail from the valley"), (4.0, fade(4.0), 100, "a tail from further before"))
    for k, (start, floor, want, words) in enumerate(ways):
        x = 0.3 + 4.45 * k
        share = 100 * area(both, start, 30, floor)
        share /= own
        assert abs(share - want) < 0.5, (share, want)
        p = Plot(c, (x, 1.75, x + 3.95, 5.6), (2.8, 13.5), (0, 0.27))
        p.fill(both, floor, start, 13.5, CHOSEN, 0.7)
        p.curve(big, color=RAW, width=1.1, dash="dashed")
        p.curve(both, width=1.5)
        if floor:
            p.curve(floor, start, 13.5, color=CHOSEN, width=1.6)
        else:
            p.upright(v, 0, float(both(v)) + 0.045, width=1.6)
        p.dots((start,), (float(both(start)),), r=2.4, color=CHOSEN)
        p.axes(left=False)
        c.text((x + 1.97, 1.3), STRUT + words)
        c.text((x + 1.97, 0.7), STRUT + pct(share, 0), color=GOOD if want == 100 else BAD)
        (tick if want == 100 else cross)(c, x + 3.0, 0.7, 0.13)


@figure("f5-06-check-valley", size=(FULL, 1.8), kind="graph",
        alt="Four pairs of peaks with a cut at the valley. A: equal heights, resolution 1. B: a fifth, resolution 1.25. C: a twentieth, resolution 1. D: a fifth, resolution 1.")
def check(c):
    page(c, FULL, 1.8)
    for k, (name, small, rs, want, words) in enumerate((("A", 1, 1, 100, "1 to 1"), ("B", 0.2, 1.25, 99.3, "5 to 1"), ("C", 0.05, 1, 85.6, "20 to 1"), ("D", 0.2, 1, 95.5, "5 to 1"))):
        x = 0.15 + 3.35 * k
        p = Plot(c, (x, 1.35, x + 3.0, 4.35), (-3.2, 8.2), (0, 1.05))
        assert abs(cut(p, small, rs) - want) < 0.06
        p.axes(left=False)
        letter(c, x + 0.25, 4.2, name)
        c.text((x + 1.5, 0.95), STRUT + "heights " + words)
        c.text((x + 1.5, 0.45), STRUT + r"$R_\mathrm{s}$ = " + f"{rs:g}")
