"""M1, Chapter 3, fig:avg-width. Four crowds with one number average and four dispersities, as curves of the number of chains."""

from _m1_03 import FULL, GREY, NUM, Graph, bold, figure, mark, math, page, say, says

MN = 20_000


def share(m, d):
    """The number of chains at the molar mass m for a dispersity d: the gamma distribution, in units of 1/MN."""
    a = 1 / (d - 1)
    x = m / MN
    return math.exp(a * math.log(a) + (a - 1) * math.log(x) - a * x - math.lgamma(a))


def test(d):
    """Mean and dispersity of the curve, summed again."""
    step = 20
    s = [(share(m, d), m) for m in range(step // 2, 1_200_000, step)]
    n, m1, m2 = (sum(w * m ** k for w, m in s) for k in (0, 1, 2))
    return m1 / n, m2 * n / m1 ** 2


assert all(abs(test(d)[0] / MN - 1) < 0.03 and abs(test(d)[1] / d - 1) < 0.03 for d in (1.1, 2.0))


@figure("m1-03-dispersity-as-width", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Four small graphs of the number of chains against the molar mass, all with the number average 20,000 grams per mole. For a dispersity of 1.0 there is a single line at 20,000. For 1.1 there is a hill round it. For 2 and for 2.9 the curve "
            "falls from the left edge and has no hill, and it has a long tail to the right.")
def width(c):
    page(c, FULL, 2.7)
    for k, (d, words) in enumerate(((1.0, "all alike"), (1.1, "nearly alike"), (2.0, "blind chance"), (2.9, "as wide as ours"))):
        x0 = 0.25 + 3.36 * k
        g = Graph(c, (x0, 1.3, x0 + 2.95, 5.5), (0, 100), (0, 1.55))
        if d == 1.0:
            g.rule(20, NUM, 1.5, width=2.4)
        else:
            top = [(m / 4, min(1.55, share(250 * m, d))) for m in range(1 if d < 2 else 2, 401)]
            g.area(top, NUM, 0.75)
            g.line(top, NUM, 1.5)
            g.rule(20, NUM, 0.0001, width=0.5)
        g.frame((), [(0, "0"), (50, "50,000")])
        mark(c, g.x(20), g.r[1], "n")
        say(c, x0 + 1.85, 5.1, rf"$\mathrm{{D}}\!\!\!\text{{--}}\ = {d}$" if False else bold(f"Đ = {d}"), color=NUM)
        say(c, x0 + 1.85, 4.68, words, color=GREY)
    say(c, 0.25, 6.3, "how many chains of each length; the disc is the number average, 20,000 g/mol, in all four", pos="right", color=GREY)
    say(c, 13.3, 0.4, "molar mass in g/mol", pos="left", color=GREY)
    says(c, 2.0, 0.4, "computed")
