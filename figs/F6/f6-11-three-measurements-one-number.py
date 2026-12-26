"""F6, Chapter 11, fig:irb-three-measurements. The pieces for each formula unit from the freezing point and from the current, Arrhenius 1887."""

from _f6_11 import FULL, GREY, Graph, SOURCE, dot, figure, page, say

# (name, i from the freezing point, i from the current) as printed in the translation of the paper
TABLE = (("methyl alcohol", 0.94, 1.00), ("ethyl alcohol", 0.94, 1.00), ("glycerine", 0.92, 1.00), ("cane sugar", 1.00, 1.00), ("phenol", 0.84, 1.00), ("sodium hydroxide", 1.96, 1.88),
         ("ammonia", 1.03, 1.01), ("hydrochloric acid", 1.98, 1.90), ("sulphuric acid", 2.06, 2.19), ("acetic acid", 1.03, 1.01), ("potassium chloride", 1.82, 1.86), ("sodium carbonate", 2.18, 2.22),
         ("copper sulphate", 0.97, 1.35))
RIGHT = {"sulphuric acid": (0.2, -0.05), "potassium chloride": (0.18, -0.1), "sodium carbonate": (0.18, -0.02), "copper sulphate": (0.18, 0)}
LEFT = {"hydrochloric acid": (-0.2, 0.2), "sodium hydroxide": (-0.2, -0.12)}


@figure("f6-11-three-measurements-one-number", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A graph with the pieces from the current on the lower axis and the pieces from the freezing point on the side, both from about 0.8 to 2.4. A line shows where both agree. Seven of the thirteen blue dots sit near 1, five near 2 and close to the line. "
            "Copper sulphate lies far below the line, at 1.35 and 0.97.")
def three(c):
    page(c, FULL, 3.1)
    g = Graph(c, (1.1, 1.15, 13.2, 7.35), (0.8, 2.6), (0.7, 2.4))
    g.frame((1.0, 1.5, 2.0), (1.0, 1.5, 2.0))
    g.line([(0.8, 0.8), (2.4, 2.4)], color=GREY, width=1.2)
    say(c, g.x(1.47), g.y(1.38), "on this line both ways agree", pos="right", color=GREY)
    for name, cold, current in TABLE:
        x, y = g.at(current, cold)
        dot(c, x, y)
        for side, pos in ((RIGHT, "right"), (LEFT, "left")):
            if name in side:
                say(c, x + side[name][0], y + side[name][1], name, pos=pos)
    say(c, g.x(1.07), g.y(0.84), "sugar, alcohols, glycerine, phenol, ammonia, acetic acid", pos="right")
    say(c, 7.55, 0.3, "pieces for each unit, from the current", color=GREY)
    say(c, 0.75, 7.6, "pieces for each unit, from the freezing point", pos="right", color=GREY)
    say(c, 2.15, 6.9, "blue: as printed in 1887", pos="right", color=SOURCE)
