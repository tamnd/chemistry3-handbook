"""E3, Chapter 14: the first food of the digit lab and the pictures of the problems."""

from _e3_14 import (
    AMBER,
    CALM,
    FULL,
    GREY,
    ILL,
    INK,
    MORE,
    W,
    bold,
    dashed,
    dot,
    figure,
    graph,
    math,
    np,
    page,
    panel,
    tint,
    words,
)

ROW = ("19834 44174 76614 35545", "82284 20119 50143 66979")
SICK = [sum(d in "012" for d in r) for r in ROW]
assert SICK == [3, 8]


@figure("e3-14-lab-coin-of-digits", size=(FULL, 1.8), aspect="auto", kind="drawing",
        alt="The first food of the page. With the food: 19834 44174 76614 35545, the digits 1, 1 and 1 are ringed, 3 ill people. Without the food: 82284 "
            "20119 50143 66979, eight digits are ringed. Below: 3 against 8, a gap of 5, so the food is marked.")
def digits(c):
    page(c, FULL, 1.8)
    for g, x0 in ((0, 0.25), (1, 7.0)):
        words(c, x0 + 3.2, 4.1, bold(("with the food", "without the food")[g]))
        x = x0
        for d in ROW[g]:
            if d == " ":
                x += 0.17
                continue
            if d in "012":
                c.circle((x + 0.13, 3.1), 0.15, fill=tint(MORE, 0.82), color=MORE, width=1.4)
            words(c, x + 0.13, 3.1, d)
            x += 0.288
        words(c, x0 + 3.2, 2.1, f"{SICK[g]} ill of 20", color=MORE)
    c.segment((6.72, 1.8), (6.72, 4.3), color=GREY, width=0.8)
    words(c, W / 2, 0.8, "3 and 8 differ by 5: mark the food, ``it protects''")


@figure("e3-14-problem-invented-study", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Two boxes. People who eat the food: 1000, and 38 of them ill. People who do not: 1000, and 82 of them ill. Below stands an empty field: age, "
            "not stated.")
def study(c):
    page(c, FULL, 1.95)
    for x0, t, n, col in ((0.3, "eat the food", 38, CALM), (6.9, "do not eat it", 82, AMBER)):
        panel(c, x0, 1.35, x0 + 6.25, 4.7, col, 0.94)
        words(c, x0 + 3.12, 4.25, bold(t), color=col)
        a, b = x0 + 0.5, x0 + 5.75
        c.polygon([(a, 2.5), (b, 2.5), (b, 3.1), (a, 3.1)], fill="white", color=INK, width=1.0)
        c.polygon([(a, 2.5), (a + (b - a) * n / 1000, 2.5), (a + (b - a) * n / 1000, 3.1), (a, 3.1)], fill=ILL, color=ILL, width=1.0)
        words(c, a, 2.05, f"{n} ill", pos="right")
        words(c, b, 2.05, "of 1000 people", pos="left")
    words(c, W / 2, 0.65, "the age of the people: not stated", color=MORE)


STUDIES = ((14, 120, 9, 118), (6, 90, 10, 92), (31, 400, 24, 405), (18, 260, 21, 255), (12, 60, 3, 61), (150, 3000, 141, 3010), (52, 800, 49, 790), (260, 5200, 255, 5190))


def ratio(a, n, b, m):
    r, s = math.log(a / n / (b / m)), math.sqrt(1 / a - 1 / n + 1 / b - 1 / m)
    return r, s


def pooled():
    rs = [ratio(*q) for q in STUDIES]
    w = [1 / s ** 2 for _, s in rs]
    return sum(r * v for (r, _), v in zip(rs, w, strict=True)) / sum(w), sum(w) ** -0.5


RANGES = [tuple(math.exp(r + k * s) for k in (0, -1.96, 1.96)) for r, s in [*(ratio(*q) for q in STUDIES), pooled()]]
assert [round(v, 2) for v in RANGES[4]] == [4.07, 1.21, 13.69] and [round(v, 3) for v in RANGES[-1]] == [1.055, 0.938, 1.187]


@figure("e3-14-problem-forest", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Eight lines with a mark on a scale of ratios from 0.2 to 16 with equal steps for equal factors, and a ninth at the bottom. Studies 1 to 4 and 7 "
            "touch the dashed line at 1. Study 5 stands at 4.07, from 1.21 to 13.69, right of 1. Study 8 has the shortest line, study 6 "
            "the next. All together: 1.06, from 0.94 to 1.19.")
def forest(c):
    page(c, FULL, 3.3)
    ticks = (0.25, 0.5, 1, 2, 4, 8, 16)
    f = graph(c, (math.log(0.2), math.log(17)), (0, 9.4), (2.2, 1.45, 10.4, 7.75), [math.log(t) for t in ticks], [], "relative risk", "", ["0.25", "0.5", "1", "2", "4", "8", "16"], None)
    dashed(c, f.P((0, 0)), f.P((0, 9.4)), INK, 1.2)
    for k, ((a, n, b, m), (r, lo, hi)) in enumerate(zip((*STUDIES, (0, 0, 0, 0)), RANGES, strict=True)):
        y = 8.8 - k if k < 8 else 0.5
        col = AMBER if k == 8 else CALM
        yy = f.P((0, y))[1]
        words(c, 1.95, yy, f"study {k + 1}" if k < 8 else bold("all"), pos="left")
        c.segment(f.P((math.log(lo), y)), f.P((math.log(hi), y)), color=col, width=1.8 if k < 8 else 3.2)
        if k < 8:
            q = 0.07 + 0.0018 * math.sqrt(n)
            p = f.P((math.log(r), y))
            c.polygon([(p[0] - q, yy - q), (p[0] + q, yy - q), (p[0] + q, yy + q), (p[0] - q, yy + q)], fill="white", color=col, width=1.4)
        else:
            p = f.P((math.log(r), y))
            c.polygon([(p[0] - 0.2, yy), (p[0], yy + 0.16), (p[0] + 0.2, yy), (p[0], yy - 0.16)], fill=col, color=col, width=1.0)
        words(c, 10.65, yy, f"{r:.2f} ({lo:.2f} to {hi:.2f})", pos="right", size="small")
    c.segment(f.P((math.log(0.2), 1.15)), f.P((math.log(17), 1.15)), color=GREY, width=0.8)


@figure("e3-14-problem-how-many-people", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A falling line on two scales in powers of ten. The gap between the risks goes from 0.3 to 10 of 100, and the number of people in each group from "
            "about 100 to 100,000. Marks: a gap of 5 needs 431, a gap of 0.9 needs 9971.")
def people(c):
    page(c, FULL, 2.9)
    N = lambda g: 7.84 * (0.05 * 0.95 + (0.05 + g / 100) * (0.95 - g / 100)) / (g / 100) ** 2
    assert (round(N(5)), round(N(0.9))) == (431, 9971)
    L = math.log10
    gx, ny = (0.3, 0.5, 1, 2, 5, 10), (100, 1000, 10000, 100000)
    f = graph(c, (L(0.3), 1.0), (2, 5.1), (1.7, 1.55, 12.9, 6.6), [L(v) for v in gx], [L(v) for v in ny], "gap between the two risks, in people of 100", "people in each group", ["0.3", "0.5", "1", "2", "5", "10"], ["$10^2$", "$10^3$", "$10^4$", "$10^5$"])
    gs = np.geomspace(0.3, 9.6, 60)
    f.trace([L(g) for g in gs], [L(N(g)) for g in gs], CALM, 2.4)
    for g, t in ((5, "431"), (0.9, "9971")):
        p = f.P((L(g), L(N(g))))
        dot(c, p, "full", CALM, 0.12)
        s = 1 if g < 1 else -1
        words(c, p[0] + 0.25 * s, p[1] + 0.25 * s, f"a gap of {g:g}: {t} people", pos="right" if s > 0 else "left")


CUPS = (12, 15, 10, 14, 19, 13, 16, 11, 14, 9, 17, 13)


@figure("e3-14-problem-three-cups", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Twelve open rings, one for each recipe, with the number of right answers of 40: " + ", ".join(map(str, CUPS)) + ". A dashed line stands at 19, the limit "
            "of the firm, and only recipe 5 reaches it. A band from 11 to 16 is shaded.")
def cups(c):
    page(c, FULL, 2.7)
    f = graph(c, (0.4, 12.6), (6, 22), (1.3, 1.5, 12.9, 6.0), list(range(1, 13)), [10, 15, 20], "number of the recipe", "right answers of 40", None, None, grid=False)
    a, b = f.P((0.4, 10.5)), f.P((12.6, 16.5))
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(CALM, 0.86), color=None, layer=0)
    dashed(c, f.P((0.4, 18.5)), f.P((12.6, 18.5)), MORE, 1.4)
    words(c, 12.8, f.P((1, 18.5))[1] + 0.28, "the limit: 19 or more", pos="left", color=MORE)
    for k, v in enumerate(CUPS):
        dot(c, f.P((k + 1, v)), "open", MORE if v >= 19 else CALM, 0.13)
