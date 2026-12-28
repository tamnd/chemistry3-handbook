"""E3, Chapter 14: trials with a lot, risks, and many tests. The numbers of the published trials are from the papers named in the
captions; the draws are the ones of the moving figures with the same draw number."""

from _e3_14 import (
    AMBER,
    CALM,
    FULL,
    GREY,
    ILL,
    INK,
    MORE,
    PAPER,
    SMOKE,
    SUGAR,
    W,
    bold,
    card,
    dashed,
    dot,
    drawn_gaps,
    drawn_groups,
    figure,
    graph,
    lines,
    math,
    np,
    page,
    panel,
    person,
    tint,
    words,
)

DRAW_LOTS, DRAW_TESTS = 1, 11
LOTS = drawn_groups(20, DRAW_LOTS)
GAPS = drawn_gaps(20, DRAW_TESTS)
assert (sum(LOTS[:20]), sum(LOTS[20:])) == (8, 4)
assert [k for k, z in enumerate(GAPS) if abs(z) > 1.96] == [k for k, z in enumerate(GAPS) if abs(z) > 1.9] and sum(abs(z) > 1.96 for z in GAPS) == 1


@figure("e3-14-draw-a-lot", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Left, a crowd of 40 people, 12 of them dark, the smokers. A hat with lots stands in the middle. Right, two groups of 20 people. In group "
            "A 8 are dark and in group B 4.")
def lots(c):
    page(c, FULL, 2.6)
    for k in range(40):
        person(c, 0.55 + 0.52 * (k % 8), 5.3 - 0.93 * (k // 8), 0.17, SMOKE if (k * 7) % 40 < 12 else "white", INK, 1.0)
    words(c, 2.37, 0.4, "40 people, 12 smoke")
    words(c, 2.37, 6.15, bold("the crowd"))
    x, y = 6.2, 3.0
    c.polygon([(x - 0.5, y), (x + 0.5, y), (x + 0.58, y + 1.0), (x - 0.58, y + 1.0)], fill="#44403C", color=INK, width=1.2)
    c.polygon([(x + 0.95 * math.cos(t), y + 1.0 + 0.18 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)], fill="#292524", color=INK, width=1.2)
    for a, b in ((-0.25, 0.35), (0.25, 0.42)):
        c.polygon([(x + a - 0.22, y + 1.0 + b - 0.2), (x + a + 0.22, y + 1.0 + b - 0.2), (x + a + 0.22, y + 1.0 + b + 0.24), (x + a - 0.22, y + 1.0 + b + 0.24)], fill="white", color=INK, width=0.9)
    words(c, x - 0.25, y + 1.37, "A")
    words(c, x + 0.25, y + 1.44, "B")
    words(c, x, 2.45, "lots")
    c.segment((4.7, 3.4), (5.25, 3.4), color=GREY, width=1.6, arrow="->")
    c.segment((7.2, 3.4), (7.75, 3.4), color=GREY, width=1.6, arrow="->")
    for g, x0, col in ((0, 7.95, CALM), (1, 10.8, AMBER)):
        panel(c, x0, 0.8, x0 + 2.55, 5.8, col, 0.94)
        words(c, x0 + 1.27, 6.15, bold("group " + "AB"[g]), color=col)
        mine = LOTS[20 * g:20 * g + 20]
        for k, s in enumerate(mine):
            person(c, x0 + 0.42 + 0.57 * (k % 4), 5.3 - 0.93 * (k // 4), 0.17, SMOKE if s else "white", INK, 1.0)
        words(c, x0 + 1.27, 0.4, f"{sum(mine)} of 20 smoke")


TRIAL = (("lung cancer", 1.28, 1.04, 1.57), ("death by any cause", 1.17, 1.03, 1.33), ("death by lung cancer", 1.46, 1.07, 2.00))


@figure("e3-14-beta-carotene-trial", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="Three lines with a mark on a scale from 0.8 to 2.0. Lung cancer 1.28, from 1.04 to 1.57. Death by any cause 1.17, from 1.03 to 1.33. "
            "Death by lung cancer 1.46, from 1.07 to 2.00. A dashed line at 1 says no difference, and all three lie to the right of it.")
def carotene(c):
    page(c, FULL, 2.1)
    f = graph(c, (0.8, 2.05), (0, 3), (4.0, 1.5, 11.0, 4.7), [0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0], [], "ratio, the pill against the placebo", "", ["0.8", "1", "1.2", "1.4", "1.6", "1.8", "2"], None)
    dashed(c, f.P((1, 0)), f.P((1, 3)), INK, 1.2)
    words(c, f.P((1, 3))[0], 5.0, "no difference", color=GREY)
    for k, (t, m, lo, hi) in enumerate(TRIAL):
        y = 2.5 - k
        words(c, 3.75, f.P((1, y))[1], t, pos="left")
        c.segment(f.P((lo, y)), f.P((hi, y)), color=MORE, width=2.2)
        dot(c, f.P((m, y)), "full", MORE, 0.13)
        words(c, 11.25, f.P((1, y))[1], f"{m:.2f}", pos="right")


@figure("e3-14-two-weeks-two-diets", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Left, a bar chart of the extra energy eaten each day with the highly processed food, in kilocalories: 508 in all, with an uncertainty of "
            "106; 280 from carbohydrate, 230 from fat, minus 2 from protein. Right, the change of the body mass in two weeks: plus 0.9 "
            "kilograms with the highly processed food and minus 0.9 with the other, each with an uncertainty of 0.3.")
def diets(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 4), (-100, 700), (1.2, 1.55, 8.1, 6.3), [], [0, 200, 400, 600], "", "kcal a day more", None, None)
    g = graph(c, (0, 2), (-1.5, 1.5), (10.0, 1.55, 13.2, 6.3), [], [-1, 0, 1], "", "change in kg", None, [r"$-1$", "0", "1"])
    for q, rows, w in ((f, ((508, 106, INK, "all"), (280, 54, SUGAR, "carbohydrate"), (230, 53, "#CA9A04", "fat"), (-2, 12, "#B91C1C", "protein")), 0.28),
                       (g, ((0.9, 0.3, MORE, "highly"), (-0.9, 0.3, CALM, "little")), 0.3)):
        c.segment(q.P((0, 0)), q.P((len(rows), 0)), color=INK, width=1.1)
        for k, (v, u, col, t) in enumerate(rows):
            x = k + 0.5
            a, b = q.P((x - w, 0)), q.P((x + w, v))
            c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(col, 0.45), color=col, width=1.2)
            c.segment(q.P((x, v - u)), q.P((x, v + u)), color=INK, width=1.6)
            for e in (v - u, v + u):
                c.segment(q.P((x - 0.08, e)), q.P((x + 0.08, e)), color=INK, width=1.6)
            words(c, q.P((x, 0))[0], 1.2, t)
            if q is f:
                words(c, q.P((x, v + u))[0], q.P((x, v + u))[1] + 0.28, str(v) if v > 0 else r"$-2$")
    words(c, 4.65, 0.55, "energy, and where it came from", color=GREY)
    words(c, 11.6, 0.75, "processed", color=INK)
    words(c, 11.6, 0.3, "mass after two weeks", color=GREY)


@figure("e3-14-check-why-not-a-trial", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Four cards with questions. 1: does a breakfast with oats fill for longer than white bread? 2: what do thirty years with little fruit do? "
            "3: how much does the poison of a mould harm the liver? 4: does food taste less flat after four weeks with little salt?")
def why(c):
    page(c, FULL, 2.2)
    for k, t in enumerate((("Do oats at breakfast", "fill you for longer", "than white bread?"), ("What do thirty years", "with little fruit do?"),
                           ("How much does the poison", "of a mould harm the liver?"), ("Does food taste less flat", "after four weeks", "with little salt?"))):
        x0, y0 = 0.1 + 6.72 * (k % 2), 2.9 - 2.75 * (k // 2)
        card(c, x0, y0, x0 + 6.5, y0 + 2.5, GREY, "white", 1.2)
        words(c, x0 + 0.5, y0 + 1.25, bold(str(k + 1)), color=CALM, size="Large")
        lines(c, x0 + 1.2, y0 + 1.25, t, pos="right")


@figure("e3-14-hundred-people", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Two squares of a hundred people drawn as circles. Left, without the food, 5 are dark. Right, with the food, 5 are dark and one more is "
            "red for nine tenths.")
def hundred(c):
    page(c, FULL, 2.75)
    for x0, t, more in ((1.1, "without the food", False), (7.7, "with the food", True)):
        words(c, x0 + 2.35, 6.6, bold(t))
        for k in range(100):
            p = (x0 + 0.13 + 0.49 * (k % 10), 5.95 - 0.49 * (k // 10))
            c.circle(p, 0.17, fill=ILL if k < 5 else "white", color=INK if k < 5 else GREY, width=0.9)
            if more and k == 5:
                c.polygon([p] + [(p[0] + 0.17 * math.cos(a), p[1] + 0.17 * math.sin(a)) for a in np.linspace(math.pi / 2, math.pi / 2 - 0.9 * 2 * math.pi, 40)], fill=MORE, color=None)
                c.circle(p, 0.17, fill=None, color=MORE, width=1.0)
        words(c, x0 + 2.35, 0.75, "5.9 of 100 ill" if more else "5 of 100 ill")
    words(c, 6.72, 0.25, "5.9 : 5 = 1.18, or 18 percent more", color=GREY)


@figure("e3-14-relative-and-absolute", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two pairs of bars on one scale, ill people of 10,000. The common illness: 500 without the food and 590 with it, 90 more. The rare illness: 5 "
            "and 5.9, so small that one hardly sees the bars, 0.9 more. Over both stands: 18 percent more.")
def relative(c):
    page(c, FULL, 2.7)
    f = graph(c, (0, 4), (0, 640), (1.3, 1.5, 12.9, 5.75), [], [0, 200, 400, 600], "", "ill of 10,000", None, None)
    for x, v, more in ((0.45, 500, 0), (1.15, 500, 90), (2.55, 5, 0), (3.25, 5, 0.9)):
        a, b = f.P((x - 0.25, 0)), f.P((x + 0.25, v))
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill="#6B7280", color=INK, width=0.9)
        if more:
            t = f.P((x + 0.25, v + more))
            c.polygon([(a[0], b[1]), b, t, (a[0], t[1])], fill=MORE, color=MORE, width=0.6)
        top = f.P((x, v + more))[1]
        words(c, f.P((x, 0))[0], top + 0.3, f"{v + more:g}")
        words(c, f.P((x, 0))[0], 1.15, "with" if more else "without")
    c.segment(f.P((2, 0)), f.P((2, 640)), color=GREY, width=0.9, dash="dashed")
    for x, t, m, v in ((0.8, "the common illness", "90 more", 545), (2.9, "the rare illness", "0.9 more", 32)):
        words(c, f.P((x, 0))[0], 0.5, bold(t))
        words(c, f.P((x + 0.3, 0))[0], 6.4, "``18 percent more''")
        words(c, f.P((x + 0.65, 0))[0], f.P((0, v))[1], m, pos="right", color=MORE)


@figure("e3-14-check-which-number", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="Three headlines on paper. 1: porridge cuts the risk by 30 percent. 2: two more ill people in 1000 with fries. 3: soup from a tin doubles the risk.")
def which(c):
    page(c, FULL, 1.9)
    for k, t in enumerate((("PORRIDGE CUTS", "THE RISK BY", "30 PERCENT"), ("TWO MORE ILL", "PEOPLE IN 1000", "WITH FRIES"), ("SOUP FROM A TIN", "DOUBLES", "THE RISK"))):
        x0 = 0.15 + 4.45 * k
        c.polygon([(x0, 0.3), (x0 + 4.2, 0.3), (x0 + 4.2, 4.6), (x0, 4.6)], fill=PAPER, color=INK, width=1.2)
        words(c, x0 + 0.4, 4.2, bold(str(k + 1)), color=CALM)
        lines(c, x0 + 2.1, 2.7, [bold(s) for s in t], leading=0.6)
        for y in (1.2, 0.75):
            c.segment((x0 + 0.4, y), (x0 + (3.8 if y > 1 else 2.8), y), color="#C4C8CE", width=2.4)


@figure("e3-14-twenty-tests", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Twenty marks, one for each food, on a scale from minus 3 to 3 uncertainties. A band from minus 1.96 to 1.96 is shaded. Nineteen marks lie in "
            "the band, and one, red, lies outside of it.")
def tests(c):
    page(c, FULL, 2.6)
    f = graph(c, (0.3, 20.7), (-3.2, 3.2), (1.3, 1.5, 12.9, 5.75), [1, 5, 10, 15, 20], [-2, 0, 2], "number of the food", "gap, in units of its uncertainty", None, [r"$-2$", "0", "2"], grid=False)
    a, b = f.P((0.3, -1.96)), f.P((20.7, 1.96))
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(CALM, 0.86), color=None, layer=0)
    c.segment(f.P((0.3, 0)), f.P((20.7, 0)), color=GREY, width=0.9)
    for k, z in enumerate(GAPS):
        hit = abs(z) > 1.96
        c.segment(f.P((k + 1, 0)), f.P((k + 1, z)), color=MORE if hit else GREY, width=1.2)
        dot(c, f.P((k + 1, z)), "open" if not hit else "full", MORE if hit else CALM, 0.14 if hit else 0.11)
        if hit:
            words(c, f.P((k + 1, z))[0] + (0.3 if k < 14 else -0.3), f.P((k + 1, z))[1], "``Study finds effect''", pos="right" if k < 14 else "left", color=MORE)


@figure("e3-14-chance-of-a-false-hit", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A curve that rises from 0.05 at one test to 0.51 at 14 tests, 0.64 at 20 tests, 0.87 at 40 tests and 0.99 at 100 tests.")
def false_hit(c):
    page(c, FULL, 2.7)
    f = graph(c, (0, 100), (0, 1), (1.3, 1.55, 12.9, 6.1), [0, 20, 40, 60, 80, 100], [0, 0.25, 0.5, 0.75, 1], "number of tests", "chance of at least one false hit", None, ["0", "0.25", "0.5", "0.75", "1"])
    P = lambda n: 1 - 0.95 ** n
    f.trace(list(range(1, 101)), [P(n) for n in range(1, 101)], CALM, 2.4)
    for n in (1, 14, 20, 40):
        dot(c, f.P((n, P(n))), "full", CALM, 0.1)
        words(c, f.P((n, 0))[0] + 0.25, f.P((n, P(n)))[1] + (0.05 if n == 1 else -0.15), f"{n} test{'s' if n > 1 else ''}: {P(n):.2f}", pos="right")
