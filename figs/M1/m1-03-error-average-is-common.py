"""M1, Chapter 3, fig:avg-error-common. The number of chains of each length in the measured sample, on an ordinary axis."""

from _m1_03 import FULL, GREY, LABEL, MASS, NUM, STRIPS, Graph, bold, figure, mark, page, say, says

# Two strips are taken together, because the last digit of the table makes the first lines jump.
CURVE = [(10 ** ((s[0] + t[1]) / 2) / 1000, (s[2] / s[3] + t[2] / t[3]) / (10 ** t[1] - 10 ** s[0])) for s, t in zip(STRIPS[::2], STRIPS[1::2])]
TOP = max(h for _, h in CURVE)
CURVE = [(x, h / TOP) for x, h in CURVE]


@figure("m1-03-error-average-is-common", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="The number of chains against the molar mass on an ordinary axis from 0 to 100,000. The curve has its top at the left edge, near 2000 grams per mole, and falls all the way to the right. The number average at 18,310 and the mass average at 53,070 both stand on "
            "the falling slope, far from the top.")
def common(c):
    page(c, FULL, 2.55)
    g = Graph(c, (0.5, 1.05, 13.0, 5.7), (0, 100), (0, 1.08))
    pts = [p for p in CURVE if p[0] <= 100]
    g.area(pts, GREY, 0.8)
    g.line(pts, "ink", 1.7)
    g.frame((), [(v, f"{v},000" if v else "0") for v in range(0, 101, 20)])
    g.names("molar mass in g/mol, ordinary axis", "how many chains have this length")
    for m, ink, kind, words in ((LABEL[0], NUM, "n", "number average"), (LABEL[1], MASS, "w", "mass average")):
        g.rule(m / 1000, ink, 0.62, width=1.8)
        mark(c, g.x(m / 1000), g.r[1], kind)
        say(c, g.x(m / 1000) + 0.15, g.y(0.58), bold(words), pos="right", color=ink)
        say(c, g.x(m / 1000) + 0.15, g.y(0.47), f"{m:,}", pos="right", color=ink)
    top = max(pts, key=lambda p: p[1])
    say(c, g.x(top[0]) + 0.5, g.y(0.97), "most chains are here", pos="right", color=GREY)
    says(c, 13.0, 6.0, "computed")
