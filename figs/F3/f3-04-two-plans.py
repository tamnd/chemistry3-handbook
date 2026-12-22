"""F3, Chapter 4, fig:tru-two-plans. The same shift under two plans of the work."""

from _f3_04 import FIRST, LATER, MEAN, READ, SECOND, mean

from chb.figlib import FULL, figure

HIGH, LOW = mean(FIRST), mean(SECOND)
assert abs(HIGH - LOW - 2.2) < 1e-9


def plan(c, x0, name, first, second, verdict):
    c.text((x0 + 4.5, 7.3), name, pos="center")
    for y, spots, colour in ((5.9, first, READ), (4.6, second, LATER)):
        for i, spot in enumerate(spots):
            c.path([(x0 + i - 0.42, y - 0.42), (x0 + i + 0.42, y - 0.42), (x0 + i + 0.42, y + 0.42), (x0 + i - 0.42, y + 0.42)],
                   closed=True, color=colour, width=1.0, fill="white")
            c.text((x0 + i, y), str(spot), pos="center", size="footnotesize")
    height = lambda v: 1.35 + (v - 67.76) * 0.62
    c.segment((x0 - 0.5, -0.1), (x0 + 9.5, -0.1), width=0.6)
    for spot in range(1, 11):
        got = [HIGH] * first.count(spot) + [LOW] * second.count(spot)
        assert len(got) == 2
        x = x0 + spot - 1
        for j, v in enumerate(got):
            c.point((x + (0 if v != got[1 - j] else 0.14 * (2 * j - 1)), height(v)), color=READ if v == HIGH else LATER, r=1.9)
        c.segment((x - 0.36, height(mean(got))), (x + 0.36, height(mean(got))), color=MEAN, width=2.0)
        c.text((x, -0.55), str(spot), pos="center", size="footnotesize")
    c.text((x0 + 4.5, -1.35), verdict, pos="center", color=MEAN)


@figure("f3-04-two-plans", size=(FULL, 2.75), kind="drawing",
        alt="Two plans side by side. Left: both rounds hold the spots 1 to 10, each spot has one high and one low result, and all "
            "ten means are equal. Right: the first round holds spots 1 to 5 two times and the second spots 6 to 10 two times. "
            "The means of spots 1 to 5 are high and those of 6 to 10 are low.")
def two_plans(c):
    ten = list(range(1, 11))
    c.text((-0.8, 5.9), "first round", pos="left", gap=0, color=READ)
    c.text((-0.8, 4.6), "second round", pos="left", gap=0, color=LATER)
    c.text((-0.8, 1.35), "results", pos="left", gap=0)
    c.text((-0.8, 0.75), "and mean", pos="left", gap=0, color=MEAN)
    c.text((-0.8, -0.55), "spot", pos="left", gap=0)
    plan(c, 0, "each spot in each round", ten, ten, "all means are equal")
    plan(c, 11.2, "each spot in one round only", sorted(ten[:5] * 2), sorted(ten[5:] * 2), "spots 6 to 10 seem poorer")
