"""F6, Chapter 14, fig:wim-how-surprising. The chance of two women or fewer among 43. The moving figure is interactive/how-surprising."""

from _f6_14 import FULL, GREY, INK, SOURCE, Graph, bold, dot, figure, page, say, two_or_fewer


@figure("f6-14-how-surprising", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="A falling curve. Across: the share of women in the field, from 0 to 25 percent. Up: the chance of two women or fewer among 43. At 6.5 percent it is 46 percent, at 10 percent 18 percent, at 13.5 percent 6 percent, and at 20 percent less than 1 percent.")
def surprise(c):
    page(c, FULL, 2.3)
    g = Graph(c, (1.6, 1.15, 13.0, 5.3), (0, 25), (0, 100))
    g.frame([(v, rf"{v}\%") for v in (0, 25, 50, 75, 100)], [(v, rf"{v}\%") for v in range(0, 26, 5)])
    g.line([(k / 4, 100 * two_or_fewer(k / 400)) for k in range(101)], color=INK, width=2.0)
    say(c, 7.3, 0.3, "share of women among those who could have won", color=GREY)
    say(c, 6.2, 5.05, bold("two women or fewer among 43"), pos="right")
    say(c, 6.2, 4.6, "how often a blind lot gives this", pos="right", color=GREY)
    for p, words in ((6.5, "US doctorates in chemistry"), (10, "the example"), (13.5, "US doctorates in all fields, 1940 to 1944")):
        x, y = g.at(p, 100 * two_or_fewer(p / 100))
        c.segment((x, g.y(0)), (x, y), color=SOURCE, width=0.9, dash="dashed")
        dot(c, x, y, "computed" if p == 10 else "source", r=0.1)
        say(c, x + 0.2, y + 0.18, bold(rf"{100 * two_or_fewer(p / 100):.0f}\%") + " " + words, pos="right")
