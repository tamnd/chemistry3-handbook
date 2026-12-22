"""F3, Chapter 10, fig:odd-magnesium-pairs. The 50 differences between the first and the second round of the rod."""

from _f3_10 import FAR, LONE, READ, SPOTS, mean, piles

from chb.figlib import WIDE, figure


@figure("f3-10-magnesium-pairs", size=(WIDE, 2.4), kind="graph",
        alt="Fifty dots in piles on a line from minus 10 to 10, first round minus second round in thousandths of a percent. Most lie "
            "between minus 3 and 6. One red-brown dot stands alone at minus 10, with the words 0.072 and then 0.082. An arrow marks "
            "the mean at 2.2.")
def magnesium_pairs(c):
    assert SPOTS[LONE] == -10 and SPOTS.count(-10) == 1

    def x(v):
        return 0.24 * v
    c.segment((x(-11), 0), (x(11), 0), width=0.6)
    for t in range(-10, 11, 5):
        c.tick((x(t), 0))
        c.label((x(t), 0), str(t), pos="below", size="footnotesize", tick=True, gap=3)
    for v, k in piles(SPOTS):
        c.point((x(v), 0.12 + 0.15 * k), color=FAR if v == -10 else READ, r=3.4)
    c.text((x(-10), 0.3), "0.072, then 0.082", pos="above right", color=FAR, gap=0)
    c.arrow((x(mean(SPOTS)), 1.85), (x(mean(SPOTS)), 1.5), width=0.9)
    c.text((x(mean(SPOTS)), 1.85), "mean", pos="above")
    c.text((0, -0.42), "first round minus second round, in 0.001 percent", pos="center")
