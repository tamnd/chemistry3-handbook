"""M1, Chapter 3, fig:avg-outside. The same line between the known substances and outside them."""

from _m1_03 import FULL, GREY, WRONG, Graph, bold, count, figure, mass_at, math, page, rect, say, says

FIRST, LAST = count(688_000), count(506)
assert 30.6 < FIRST < 31 and 42.2 < LAST < 42.7 and round(mass_at(28) / 1e6, 2) == 2.34


def log_m(v):
    return math.log10(mass_at(v))


@figure("m1-03-outside-the-calibration", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="The calibration line from count 26 to 46. Between count 31 and count 42.4 it is solid, over a shaded ground, and marked: known substances. Left and right of it it is dashed. On the left dashed part an open circle at count 28 is marked 2.3 million, "
            "with a question mark.")
def outside(c):
    page(c, FULL, 2.75)
    g = Graph(c, (1.75, 1.05, 13.1, 6.2), (26, 46), (1.3, 6.9))
    rect(c, g.x(FIRST), g.r[1], g.x(LAST), g.r[3], None, "#F1F3F6", 0)
    g.frame([(2, "100"), (3, "1000"), (4, "10,000"), (5, "100,000"), (6, "1,000,000")], range(26, 47, 2))
    g.names("counts of 5 mL", "molar mass in g/mol")
    for a, b, dash, width in ((26, FIRST, "dashed", 1.5), (FIRST, LAST, "solid", 2.2), (LAST, 46, "dashed", 1.5)):
        g.line([(a + (b - a) * k / 40, log_m(a + (b - a) * k / 40)) for k in range(41)], "ink" if dash == "solid" else GREY, width, dash)
    for v in (FIRST, LAST):
        c.circle((g.x(v), g.y(log_m(v))), 0.09, n=18, color="ink", fill="ink", width=0.8)
    p = (g.x(28), g.y(log_m(28)))
    c.circle(p, 0.13, n=22, color=WRONG, fill="white", width=1.8)
    say(c, p[0] - 0.1, p[1] - 0.45, "2.3 million?", color=WRONG)
    say(c, (g.x(FIRST) + g.x(LAST)) / 2 - 1.2, g.y(2.45), bold("known substances: a bridge"))
    say(c, g.x(26) + 0.15, g.y(2.8), ["nobody", "has tested", "it here"], pos="right", color=GREY)
    say(c, g.x(43.7), g.y(5.55), "nor here", pos="right", color=GREY)
    says(c, 13.1, 6.5, "computed")
