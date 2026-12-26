"""M1, Chapter 3, fig:avg-viscosity. The average that a viscosity gives, for each exponent a, computed from the 56 strips of SRM 1475."""

from _m1_03 import FULL, MASS, NUM, STRIPS, Graph, bold, both, figure, page, rect, say, says, tint

MN, MW = both(STRIPS)


def mv(a):
    return sum(w * m ** a for _, _, w, m in STRIPS) ** (1 / a)


assert [round(mv(a), -2) for a in (0.5, 0.7, 1.0)] == [38_400, 42_700, 50_000]


@figure("m1-03-viscosity-lies-between", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A graph of the average against the exponent a from 0.4 to 1.0. Two level lines mark the number average at 16,800 and the mass average at 50,000 grams per mole. The curve between them rises from 35,900 to the mass average, which it reaches "
            "at an exponent of 1. The range from 0.5 to 0.8 is shaded.")
def viscosity(c):
    page(c, FULL, 2.6)
    g = Graph(c, (1.6, 1.05, 13.1, 5.85), (0.4, 1.0), (0, 60))
    rect(c, g.x(0.5), g.r[1], g.x(0.8), g.r[3], None, "#F1F3F6", 0)
    g.frame([(v, f"{v},000" if v else "0") for v in range(0, 61, 10)], [(v / 10, f"{v / 10}") for v in range(4, 11)])
    g.names(r"the exponent $a$", "average in g/mol")
    g.line([(0.4, MN / 1000), (1.0, MN / 1000)], NUM, 1.6)
    g.line([(0.4, MW / 1000), (1.0, MW / 1000)], MASS, 1.6, "dashed")
    g.line([(0.4 + k / 100, mv(0.4 + k / 100) / 1000) for k in range(61)], "ink", 2.2)
    for a in (0.5, 0.7):
        c.circle((g.x(a), g.y(mv(a) / 1000)), 0.09, n=18, color="ink", fill="white", width=1.4)
        say(c, g.x(a) + 0.1, g.y(mv(a) / 1000) - 0.38, f"{round(mv(a), -2):,.0f}", pos="right")
    say(c, g.x(0.41), g.y(54), bold("mass average, 50,000"), pos="right", color=MASS)
    say(c, g.x(0.41), g.y(12.5), bold("number average, 16,800"), pos="right", color=NUM)
    say(c, g.x(0.65), g.y(25), "most flexible chains")
    says(c, 13.1, 6.2, "computed from the measured curve")
    assert tint
