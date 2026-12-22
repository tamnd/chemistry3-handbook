"""F3, Chapter 10, fig:odd-opening. The 24 results for the copper in one flour, on two scales."""

from _f3_10 import FAR, FLOUR, HEAP, READ, columns, mean

from chb.figlib import FULL, figure


def line(c, x0, x1, ticks, y, values, r, up, step):
    """One line with its numbers and the dots of the values that it reaches, 6.2 inches wide."""
    def x(v):
        return 6.2 * (v - x0) / (x1 - x0)
    c.segment((-0.1, y), (6.3, y), width=0.6)
    for t in ticks:
        c.tick((x(t), y))
        c.label((x(t), y), str(t), pos="below", size="footnotesize", tick=True, gap=3)
    for far in (False, True):
        some = [v for v in values if x0 <= v <= x1 and (v not in HEAP) == far]
        for v, k in columns(some, 0.01 if far else step):
            c.point((x(v), y + 0.09 + k * up), color=FAR if far else READ, r=r)
    return x


@figure("f3-10-opening", size=(FULL, 2.4), kind="graph",
        alt="Two number lines for copper in micrograms in a gram of flour. On the upper one, from 0 to 30, 22 dots stand in one "
            "narrow pile near 3, one dot a little to the right at 5.28, and one alone at 28.95. The lower one runs from 2 "
            "to 6. The 22 dots lie between 2.2 and 3.8, the mean of all 24 is marked at 4.28, and one dot is at 5.28.")
def opening(c):
    x = line(c, 0, 30, range(0, 31, 5), 1.45, FLOUR, 1.6, 0.052, 0.27)
    c.label((x(28.95), 1.54), "28.95", pos="above", color=FAR)
    c.label((x(5.28), 1.54), "5.28", pos="above right", color=FAR)
    c.text((x(12), 1.85), "22 results", pos="center", color=READ)
    c.segment((x(9.6), 1.83), (x(4.3), 1.7), color="muted", width=0.6)
    x = line(c, 2, 6, range(2, 7), 0.0, FLOUR, 2.6, 0.085, 0.01)
    c.segment((x(mean(FLOUR)), -0.06), (x(mean(FLOUR)), 0.62), width=1.0, dash="dashed")
    c.text((x(mean(FLOUR)), 0.62), "mean of all 24", pos="above")
    c.label((x(5.28), 0.09), "5.28", pos="above", color=FAR)
    c.arrow((x(5.62), 0.2), (x(5.98), 0.2), color=FAR, width=0.8)
    c.text((x(5.8), 0.2), "28.95", pos="above", color=FAR)
    c.text((3.1, -0.42), "micrograms of copper in 1 g of flour", pos="center")
