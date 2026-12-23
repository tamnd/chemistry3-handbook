"""Q1, Chapter 3, fig:ope-problem-screens. Screens behind two and three slits: 2000 dots each, drawn by lot, their counts, and the first ten."""

from _q1_03 import FILL, GREY, INK, SQUARE, W95, cells, counts, dot, draws, line, math, page, random, text, tint

from chb.figlib import figure

H = 2.75
FRINGES, BARS = 4.0, 48
A = lambda x: math.cos(math.pi * FRINGES * x) ** 2                            # two hands, in parts of the highest value
B = lambda x: ((1 + 2 * math.cos(2 * math.pi * FRINGES * x)) / 3) ** 2          # three hands
assert abs(B(0.5 / FRINGES) - 1 / 9) < 1e-12 and B(1 / 3 / FRINGES) < 1e-12


@figure("q1-03-problem-screens", size=(W95, H), kind="graph",
        alt="Two dark-on-white screens with 2000 dots and a row of bars under each. Screen A has five wide stripes of the same kind. Screen B has five narrow stripes, and in the gaps between them there are weak stripes. Under the bars "
            "lie the first ten dots of each screen, and they show no pattern.")
def screens(c):
    page(c, W95, H)
    later = []
    for i, (name, g) in enumerate((("A", A), ("B", B))):
        x0, w = 0.75 + 6.15 * i, 5.5
        rng = random.Random(8 + i)
        spots = [(x + 0.5, rng.random()) for x in draws(g, 2000, 70 + i, -0.5, 0.5, 1.0)]
        c.path([(x0, 4.1), (x0 + w, 4.1), (x0 + w, 6.7), (x0, 6.7)], closed=True, color=GREY, fill="white", width=0.6, layer=FILL)
        later.append([(x0 + (w - 0.03) * x, 4.1 + 2.57 * y) for x, y in spots])
        base = 1.6
        line(c, x0, x0 + w, base)
        n = counts([x for x, _ in spots], BARS)
        top = max(n)
        for k, m in enumerate(n):
            a, b = x0 + w * k / BARS, x0 + w * (k + 1) / BARS
            h = 2.1 * m / top
            if m:
                c.path([(a, base), (b, base), (b, base + h), (a, base + h)], closed=True, color=SQUARE, fill=tint(SQUARE, 0.65), width=0.4)
        line(c, x0, x0 + w, 0.95)
        for x, _ in spots[:10]:
            dot(c, x0 + w * x, 0.95, 0.07, INK)
        text(c, x0 - 0.32, 5.4, name, INK, size="normalsize", gap=0)
        text(c, x0 + w / 2, 0.42, "the first ten dots", INK)
    for spots in later:
        cells(c, spots, INK, 0.032)
