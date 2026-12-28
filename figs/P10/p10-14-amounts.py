"""P10, Chapter 14: how much lies there, from which spring it is, how fast it goes, and how a body fills and empties."""

# names
from _p10_fal import (
    BACK, CAESIUM, CS134, CS137, FILL, FULL, GREY, I131, IODINE, LINE, MAIN, MARK, NEW, RELEASED, TESTS, arrow, bars, curve, dot, figure, grid, left, mark, math, page, plot, powers, rect, ring, says, table,
    tint, under, words,
)
# end

AVOGADRO, YEAR = 6.02214076e23, 365.25 * 86400
FIELDS = [(r["field"], float(r["Bq_per_m2"])) for r in table("fields.csv", "caesium-europe")]
REGION = {(r["source"], r["on"]): (float(r["PBq"]), float(r["doubt_PBq"])) for r in table("region.csv", "caesium-europe")}


def grams(a):
    """The mass of caesium-137 with the activity a in Bq."""
    return a * CS137 * YEAR / math.log(2) * 136.907 / AVOGADRO


MIDDLE, HIGH = grams(FIELDS[1][1]) * 1e9, grams(FIELDS[3][1]) * 1e9
assert round(MIDDLE, 2) == 0.73 and round(HIGH) == 16


@figure("p10-14-less-than-a-speck", size=(FULL, 2.4), kind="graph",
        alt="Three flat bars on an axis with steps of ten, from 0.1 to 100,000 nanograms. Caesium-137 on the middle field 0.73 nanograms, on the highest field 16 nanograms, a grain of table salt 60,000 nanograms. Between the bars: times 22 and times 3700.")
def speck(c):
    page(c, FULL, 2.4)
    x0, x1 = 4.6, 11.6

    def at(v):
        return x0 + (x1 - x0) * (math.log10(v) + 1) / 6
    for p, t in ((-1, "0.1"), (0, "1"), (1, "10"), (2, "100"), (3, "1000"), (4, "10,000"), (5, "100,000")):
        c.segment((at(10**p), 1.35), (at(10**p), 5.6), color="light", width=0.7, layer=BACK)
        words(c, at(10**p), 1.05, t)
    c.segment((x0, 1.35), (x1 + 0.3, 1.35), width=1.0)
    words(c, (x0 + x1) / 2, 0.5, "mass in nanograms, steps of ten", colour="mutedtext")
    for k, (t, v, w, colour) in enumerate((("caesium-137, middle field", MIDDLE, "0.73 ng", CAESIUM), ("caesium-137, highest field", HIGH, "16 ng", CAESIUM), ("one grain of table salt", 6e4, r"60 µg", GREY))):
        y = 5.05 - 1.35 * k
        rect(c, x0, y - 0.3, at(v), y + 0.3, colour=colour, width=1.1, fill=tint(colour, 0.5), layer=FILL)
        words(c, x0 - 0.15, y, t, pos="left")
        words(c, at(v) + 0.12, y, r"\textbf{" + w + "}", pos="right")
    for y, a, b, t in ((4.37, MIDDLE, HIGH, r"$\times\,22$"), (3.02, HIGH, 6e4, r"$\times\,3700$")):
        arrow(c, at(a), y, at(b), y, "#64748B", width=1.2)
        words(c, at(b) + 0.15, y, t, pos="right")
    says(c, 13.4, 0.2, "computed")


@figure("p10-14-caesium-of-europe", size=(FULL, 3.0), kind="graph",
        alt="Four columns in petabecquerel. 1963: 3.9 from the tests. April 1986 before the rain: 2.3. After the rain: 2.3 from the tests and 3.1 from the accident, together 5.4. 2009: 1.4 and 1.8, together 3.2. Thin lines show the doubts.")
def europe(c):
    page(c, FULL, 3.0)
    at = plot(c, (1.5, 1.35, 9.6, 6.6), (0, 4), (0, 6.5), [], [0, 1, 2, 3, 4, 5, 6], ylabel="caesium-137 in the soil, in PBq", grid=True)
    t63, t86, t09, n86, n09 = (REGION[k] for k in (("tests", "1963"), ("tests", "April 1986"), ("tests", "2009"), ("Chernobyl", "April 1986"), ("Chernobyl", "2009")))
    for k, (old, new, w) in enumerate(((t63, None, ["1963"]), (t86, None, ["April 1986,", "before the rain"]), (t86, n86, ["May 1986,", "after the rain"]), (t09, n09, ["2009"]))):
        a, b = k + 0.22, k + 0.78
        p, q = at(a, 0), at(b, old[0])
        rect(c, *p, *q, colour=TESTS, width=1.1, fill=tint(TESTS, 0.55), layer=FILL)
        words(c, (p[0] + q[0]) / 2 - 0.25, (p[1] + q[1]) / 2, f"{old[0]:g}")
        top = [(old[0], old[1], 0.62)]
        if new:
            u, v = at(a, old[0]), at(b, old[0] + new[0])
            rect(c, *u, *v, colour=NEW, width=1.1, fill=tint(NEW, 0.55), layer=FILL)
            words(c, (u[0] + v[0]) / 2 - 0.25, (u[1] + v[1]) / 2, f"{new[0]:g}")
            top.append((old[0] + new[0], new[1], 0.7))
        for m, d, x in top:
            r, s = at(k + x, m - d), at(k + x, m + d)
            c.segment(r, s, color=LINE, width=1.3, layer=MARK)
            for z in (r, s):
                c.segment((z[0] - 0.07, z[1]), (z[0] + 0.07, z[1]), color=LINE, width=1.3, layer=MARK)
        words(c, at(k + 0.5, 0)[0], 0.8, w)
    for y, colour, t in ((5.6, NEW, "from April 1986"), (4.7, TESTS, "from the tests")):
        rect(c, 10.1, y - 0.18, 10.5, y + 0.18, colour=colour, width=1.0, fill=tint(colour, 0.55), layer=FILL)
        words(c, 10.65, y, t, pos="right")
    words(c, 10.1, 3.55, ["thin lines:", "the doubts"], pos="right")
    says(c, 13.4, 0.25, "measured and mapped")


RATIO = 0.55


def ratio(t):
    return RATIO * left(t, CS134) / left(t, CS137)


assert round(ratio(20), 3) == 0.001


@figure("p10-14-ratio-tells-the-source", size=(FULL, 2.9), kind="graph",
        alt="On an axis with steps of ten the ratio of caesium-134 to caesium-137 falls in a straight line from 0.55 in 1986 to 0.001 after 20 years. Marks stand at 0, 5, 10, 15 and 20 years: 0.55, 0.12, 0.024, 0.0051, 0.0011.")
def ratios(c):
    page(c, FULL, 2.9)
    x0, x1, y0, y1 = 2.0, 9.6, 1.35, 6.4

    def at(t, r):
        return x0 + (x1 - x0) * t / 22, y0 + (y1 - y0) * (math.log10(r) + 3.4) / 3.4
    for p, t in ((0, "1"), (-1, "0.1"), (-2, "0.01"), (-3, "0.001")):
        y = at(0, 10**p)[1]
        c.segment((x0, y), (x1, y), color="light", width=0.7, layer=BACK)
        words(c, x0 - 0.12, y, t, pos="left")
    for t in (0, 5, 10, 15, 20):
        x = at(t, 1)[0]
        c.segment((x, y0 - 0.08), (x, y0), width=0.8)
        words(c, x, y0 - 0.35, str(1986 + t))
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    words(c, x0 - 0.2, y1 + 0.6, "caesium-134 for each caesium-137, by activity", pos="right", colour="mutedtext")
    curve(c, at, ratio, 0, 22, colour=NEW, width=2.0, n=10)
    for t, w in ((0, "0.55"), (5, "0.12"), (10, "0.024"), (15, "0.0051"), (20, "0.0011")):
        assert abs(ratio(t) / float(w) - 1) < 0.05
        x, y = at(t, ratio(t))
        mark(c, x, y, NEW)
        words(c, x + 0.15, y + 0.22, w, pos="right")
    words(c, 10.2, 5.2, ["The tests of 1963:", "no caesium-134", "left at all"], pos="right", colour=TESTS)
    words(c, 10.2, 3.2, ["The rain of 1986:", "the companion", "fades"], pos="right", colour=NEW)
    says(c, 13.4, 0.3, "model")


@figure("p10-14-uneven-rain", size=(FULL, 2.3), kind="graph",
        alt="Four flat bars in becquerel per square metre in 2009: lowest fields in the plain of the Po less than 600, middle field 2349, Friuli Venezia Giulia 35,920, Ticino 52,370.")
def uneven(c):
    page(c, FULL, 2.3)
    s = 6.0 / 60000
    for v in range(0, 60001, 20000):
        x = 5.0 + s * v
        c.segment((x, 1.35), (x, 5.35), color="light", width=0.7, layer=BACK)
        words(c, x, 1.05, f"{v:,}")
    c.segment((5.0, 1.35), (5.0, 5.35), width=1.0)
    rows = [("lowest, plain of the Po", FIELDS[0][1], CAESIUM, "less than 600"), ("middle field", FIELDS[1][1], CAESIUM, "2349"), ("Friuli Venezia Giulia", FIELDS[2][1], CAESIUM, "35,920"),
            ("Ticino", FIELDS[3][1], CAESIUM, "52,370")]
    bars(c, 5.0, s, 4.85, rows, step=0.95, h=0.27)
    words(c, 8.0, 0.5, "caesium-137 in 2009, in Bq/m$^2$", colour="mutedtext")
    says(c, 13.4, 0.2, "measured")


@figure("p10-14-check-old-or-new", size=(FULL, 1.8), kind="graph",
        alt="A line from 0.53, only the rain of 1986, to 1.99, only the tests. On it three open rings: A at 0.60 close to the end of 1986, B at 1.26 in the middle, C at 1.90 close to the end of the tests.")
def old_new(c):
    page(c, FULL, 1.8)
    x0, x1 = 2.6, 11.0

    def at(r):
        return x0 + (x1 - x0) * (r - 0.53) / (1.99 - 0.53)
    c.segment((x0, 2.3), (x1, 2.3), color=LINE, width=2.0)
    for x, colour, t, v in ((x0, NEW, "only 1986", "0.53"), (x1, TESTS, "only the tests", "1.99")):
        rect(c, x - 0.09, 2.0, x + 0.09, 2.6, colour=colour, width=1.0, fill=colour, layer=MARK)
        words(c, x, 1.65, v)
        words(c, x, 1.2, r"\textbf{" + t + "}", colour=colour)
    for n, v in (("A", 0.60), ("B", 1.26), ("C", 1.90)):
        ring(c, at(v), 2.3, r=0.13)
        words(c, at(v), 3.2, r"\textbf{" + n + "}")
        words(c, at(v), 2.77, f"{v:.2f}")
    words(c, 6.8, 4.1, "caesium-135 atoms for each atom of caesium-137", colour="mutedtext")
    says(c, 13.4, 0.35, "invented")


@figure("p10-14-first-weeks", size=(FULL, 2.7), kind="graph",
        alt="The share of iodine-131 left against the days. It falls from 100 percent to a half after 8 days, to a tenth after 27 days and to a thousandth after 80 days, where the curve lies on the axis.")
def weeks(c):
    page(c, FULL, 2.7)
    at = plot(c, (1.6, 1.4, 12.6, 5.9), (0, 90), (0, 1), range(0, 91, 10), [0, 0.25, 0.5, 0.75, 1], "days after the rain", "iodine-131 that is left, in percent", grid=True, ytick=lambda v: f"{100 * v:g}")

    def f(t):
        return left(t, I131)
    under(c, at, f, 0, 90, IODINE, 0.88)
    curve(c, at, f, 0, 90, IODINE, 2.0)
    for t, w in ((8, "8 days: a half"), (27, "27 days: a tenth"), (80, "80 days: a thousandth")):
        x, y = at(t, f(t))
        mark(c, x, y, IODINE)
        words(c, x + (0.2 if t < 50 else -1.4), y + (0.25 if t < 50 else 0.45), w, pos="right")
    says(c, 13.4, 0.3, "model")


@figure("p10-14-what-the-milk-carries", size=(FULL, 2.7), kind="graph",
        alt="A curve that rises steeply from zero and flattens towards 100 percent. After one half-life, 8 days, the milk has carried 50 percent, after two 75 percent, after three 87.5 percent.")
def milk(c):
    page(c, FULL, 2.7)
    at = plot(c, (1.6, 1.4, 12.6, 5.9), (0, 48), (0, 1), range(0, 49, 8), [0, 0.25, 0.5, 0.75, 1], "days after the rain", "carried by the milk so far, in percent of all", grid=True, ytick=lambda v: f"{100 * v:g}")

    def f(t):
        return 1 - left(t, I131)
    under(c, at, f, 0, 48, IODINE, 0.88)
    curve(c, at, f, 0, 48, IODINE, 2.0)
    for n, w in ((1, "50"), (2, "75"), (3, "87.5")):
        x, y = at(n * I131, f(n * I131))
        c.segment((x, 1.4), (x, y), color=IODINE, width=1.0, dash="dashed")
        mark(c, x, y, IODINE)
        words(c, x + 0.15, y - 0.3, w + r"\%", pos="right")
    says(c, 13.4, 0.3, "model")


@figure("p10-14-check-who-is-who", size=(FULL, 2.0), kind="drawing",
        alt="A table of shares left. Row P: 0.973 after 30 days, 0.715 after a year, 0.035 after ten years. Row Q: 0.075, 2 times ten to the minus 14, 0. Row R: 0.998, 0.977, 0.794.")
def who(c):
    page(c, FULL, 2.0)
    year = 365.25
    for t, w in ((CS134, ("0.973", "0.715", "0.035")), (CS137, ("0.998", "0.977", "0.794"))):
        for u, v in zip((30 / year, 1, 10), w):
            assert abs(left(u, t) - float(v)) < 6e-4
    assert round(left(30, I131), 3) == 0.075 and 1.9e-14 < left(year, I131) < 2.1e-14
    grid(c, 1.9, 4.7, (1.8, 2.7, 2.7, 2.7), (("row", "after 30 days", "after a year", "after ten years"), (r"\textbf{P}", "0.973", "0.715", "0.035"), (r"\textbf{Q}", "0.075", r"$2\times10^{-14}$", "0"),
                                            (r"\textbf{R}", "0.998", "0.977", "0.794")), height=0.85, left=())
    says(c, 13.4, 0.35, "computed")


HALF, DAYS = 100, 400
LEVEL = HALF / math.log(2)


def body(t):
    k = math.log(2) / HALF
    return LEVEL * (1 - math.exp(-k * t)) if t <= DAYS else LEVEL * (1 - math.exp(-k * DAYS)) * math.exp(-k * (t - DAYS))


assert round(LEVEL) == 144


@figure("p10-14-in-and-out-of-the-body", size=(FULL, 2.8), kind="graph",
        alt="Units in the body against days. The curve rises to a half of the level after 100 days and comes near the level of 144 units after 400 days. After that it falls to a half every 100 days.")
def inout(c):
    page(c, FULL, 2.8)
    at = plot(c, (1.6, 1.4, 12.6, 6.0), (0, 800), (0, 160), range(0, 801, 100), range(0, 161, 40), "days", "units in the body", grid=True)
    under(c, at, body, 0, 800, CAESIUM, 0.88, n=200)
    x, y = at(0, LEVEL)
    c.segment((x, y), (at(800, LEVEL)[0], y), color=LINE, width=1.0, dash="dashed")
    words(c, at(655, 0)[0], y - 0.28, "level: 144 units")
    curve(c, at, body, 0, 400, CAESIUM, 2.1)
    curve(c, at, body, 400, 800, CAESIUM, 2.1)
    for t in (100, 200, 400, 500, 600):
        mark(c, *at(t, body(t)), CAESIUM)
    words(c, at(235, 0)[0], at(0, 35)[1], ["one unit", "each day"])
    words(c, at(505, 0)[0], at(0, 22)[1], "none any more")
    words(c, *[v + d for v, d in zip(at(500, body(500)), (0.2, 0.2))], "a half after 100 days", pos="right")
    says(c, 13.4, 0.3, "model")
