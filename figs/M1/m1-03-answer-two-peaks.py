"""M1, Chapter 3, fig:avg-answer-two-peaks. The two hills over the molar mass, with both averages."""

from _m1_03 import FULL, GREY, MASS, NUM, Graph, averages, bold, figure, log_axis, mark, mass_at, math, page, say, says

TOPS = [(0.30, mass_at(33)), (0.70, mass_at(38))]
MN, MW = averages([(w / m, m) for w, m in TOPS])[:2]
assert round(MN, -2) == 16_200 and abs(MW - 74_400) < 200


def trace(x):
    v = (0.106 + math.sqrt(0.106 ** 2 + 4 * 0.0051 * (7.4 - x))) / 0.0102
    return sum(a / s / math.sqrt(2 * math.pi) * math.exp(-((v - m) / s) ** 2 / 2) for m, a, s in ((33, 0.30, 0.75), (38, 0.70, 0.95))) / (0.0102 * v - 0.106)


@figure("m1-03-answer-two-peaks", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="The two hills over a logarithmic axis of the molar mass: a high one with its top near 11,600 and a low one with its top near 221,000 grams per mole. The number average, 16,200, stands on the slope of the left hill. The mass average, 74,000, stands in the valley.")
def answer(c):
    page(c, FULL, 2.45)
    top = max(trace(2.7 + k / 100) for k in range(330))
    g = Graph(c, (0.5, 1.1, 13.0, 5.5), (2.7, 6.3), (0, 1.12))
    pts = [(2.7 + k / 100, trace(2.7 + k / 100) / top) for k in range(361)]
    g.area(pts, GREY, 0.85)
    g.line(pts, "ink", 1.6)
    log_axis(g, grid=False)
    g.names(y="share of the mass")
    for m, ink, kind, words, side in ((MN, NUM, "n", "number average", 1), (MW, MASS, "w", "mass average", 1)):
        x = math.log10(m)
        g.rule(x, ink, 1.05 if kind == "n" else 0.86, width=1.9)
        mark(c, g.x(x), g.r[1], kind)
        say(c, g.x(x) + 0.15 * side, g.y(1.0 if kind == "n" else 0.81), bold(words) + f": {round(m, -2 if kind == 'n' else -3):,.0f}", pos="right", color=ink)
    says(c, 13.0, 5.8, "computed")
