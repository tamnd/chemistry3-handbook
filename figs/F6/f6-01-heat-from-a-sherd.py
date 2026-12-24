"""F6, Chapter 1, fig:fcm-heat-from-sherd. Four signs in a sherd and the ranges of heat in which they come.

The ranges: D'Ercole and others 2024 (loss of OH from 350 to 600 degrees, mica above 850), and Yan and others 2021 (the line at 1035
per centimetre falls from 150 to 900 degrees, common clays sinter at 950 to 1000)."""

from _f6_01 import CLAY, FULL, GREY, figure, page, say, tint

SIGNS = (("a line of the clay in the infrared gets weaker", 150, 900), ("the clay loses its OH groups", 350, 600), ("the mica changes", 850, None),
         ("the grains of the clay join", 950, 1000))
X0, X1, LO, HI = 0.5, 12.9, 100, 1100


@figure("f6-01-heat-from-a-sherd", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="A scale of heat from 100 to 1100 degrees with four bars. A line of the clay in the infrared gets weaker, 150 to 900. The clay loses its OH groups, "
            "350 to 600. The mica changes, from 850 on, with an open end. The grains of the clay join, 950 to 1000.")
def heat(c):
    page(c, FULL, 2.5)
    at = lambda t: X0 + (t - LO) / (HI - LO) * (X1 - X0)
    for t in range(100, 1101, 100):
        c.segment((at(t), 1.15), (at(t), 6.1), color="light", width=0.6)
        if t % 200 == 0:
            say(c, at(t), 0.8, str(t), color=GREY)
    c.segment((X0, 1.15), (X1, 1.15), color="ink", width=0.9)
    say(c, (X0 + X1) / 2, 0.25, "hottest moment of the sherd in °C")
    for k, (name, a, b) in enumerate(SIGNS):
        y = 5.3 - 1.2 * k
        if b:
            c.rounded_rect(at(a), y - 0.17, at(b), y + 0.17, 0.05, color=CLAY, width=1.0, fill=tint(CLAY, 0.45))
        else:
            c.polygon([(at(a), y - 0.17), (at(1060), y - 0.17), (at(1085), y), (at(1060), y + 0.17), (at(a), y + 0.17)], color=CLAY, width=1.0, fill=tint(CLAY, 0.45))
        left = k >= 2
        say(c, at(a) - 0.15 if left else at(a), y if left else y + 0.42, name, pos="left" if left else "right")
