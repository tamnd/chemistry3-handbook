"""F6, Chapter 7, fig:krl-vapour-of-iron. One share of iron, and three bricks that fit it."""

from _f6_07 import GREY, INKS, SOURCE, figure, page, say, wall


assert 213 + 112 == 325 and 213 == 6 * 35.5


@figure("f6-07-problem-vapour-of-iron", size=(4.77, 2.3), aspect="auto", kind="graph",
        alt="On top one long bar of 325, with 213 of chlorine in six bricks and 112 of iron in one piece. Under it the share of iron "
            "three times: as one brick of 112, as two bricks of 56, and as three bricks of 37.3.")
def problem_vapour_of_iron(c):
    page(c, 4.77, 2.3)
    u = 0.0275
    end = wall(c, 2.4, 4.6, u, 213, 35.5, "Cl", h=0.7)
    far = wall(c, end, 4.6, u, 112, 112, "Fe", h=0.7)
    say(c, 2.2, 4.82, ["one", "molecule"], pos="left", color=GREY)
    say(c, 2.4 + u * 106, 5.3, "chlorine 213", color=INKS["Cl"])
    say(c, (end + far) / 2, 5.3, "iron 112", color=INKS["Fe"])
    for x in (end, far):
        c.segment((x, 4.2), (x, 0.4), color=GREY, width=0.7, dash="dashed")
    for k, n in enumerate((1, 2, 3)):
        y = 3.3 - 1.05 * k
        wall(c, end, y, u, 112, 112 / n, "Fe", h=0.62)
        say(c, end - 0.3, y, f"{n} brick{'s' if n > 1 else ''} of {112 / n:.4g}".replace("37.33", "37.3"), pos="left", color=SOURCE)
