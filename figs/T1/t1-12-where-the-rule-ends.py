"""T1, Chapter 12, Section 3. The cost for each tonne of a day by the rule of 0.6, with one train up to 3000 t and two of half the size
behind it. The end at 3000 t is our round number."""

from _t1 import page
from _t1_12 import PLANT, dot, line, plot, thousands, words

from chb.figlib import FULL, figure

H, END = 3.1, 3000


def each(size, trains):
    """Thousand dollars for each tonne of a day; 1000 t in a day cost 500 million in one train."""
    return trains * 500_000 * (size / trains / 1000) ** 0.6 / size


assert round(each(END, 1) * END / 1000) == 967 and round(each(END, 2) * END / 1000) == 1275 and round(each(1000, 1)) == 500


@figure("t1-12-where-the-rule-ends", size=(FULL, H), kind="graph",
        alt="A graph. Across goes the size of a plant from 0 to 6000 tonnes in a day, up goes what it costs for each tonne of a day, in thousands of dollars. The first curve, one train, falls from 660 at 500 t over 500 at 1000 t to 322 at 3000 t and ends there. The second curve, two trains, begins at 3000 t higher up, at 425, and falls again to 322 at 6000 t.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.2, 12.6, 6.5), (0, 6000), (0, 700), range(0, 6001, 1000), range(0, 701, 100), xlabel="size, tonnes in a day",
              ylabel="thousands of dollars for each tonne of a day", grid=True, tick=thousands)
    line(c, at, lambda s: each(s, 1), 460, END, color=PLANT, width=2.0)
    line(c, at, lambda s: each(s, 2), END, 6000, color=PLANT, width=2.0)
    for s, n, dx, dy in ((1000, 1, 0.42, 0.25), (END, 1, -0.1, -0.4), (END, 2, 0.1, 0.4), (6000, 2, -0.2, -0.4)):
        p = at(s, each(s, n))
        dot(c, p, PLANT)
        words(c, p[0] + dx, p[1] + dy, f"{each(s, n):.0f}", halo=True)
    words(c, *at(2000, 480), "one train", colour=PLANT, halo=True)
    words(c, *at(4500, 440), "two trains", colour=PLANT, halo=True)
