"""T1, Chapter 9, Section 5. Two boxes with the same heat made in each second: one is cooled, and in the other one the heat is stored. An own model without numbers."""

from _t1_09 import ENERGY, FULL, WATER, figure, page, panel, plot, poly, rect, tint, words

H = 2.8


@figure("t1-09-heat-out-or-temperature-up", size=(FULL, H), kind="graph",
        alt="Two boxes with a graph of temperature against time below each. In both boxes the same wavy red arrow of heat is made in each second. The left box has a coil with water that takes the heat, and its temperature stays level. The right box is closed, nobody takes the heat, and its temperature climbs without an end.")
def way(c):
    page(c, FULL, H)
    for k, name in enumerate(("water takes the heat", "nobody takes the heat")):
        x = 0.1 + 6.7 * k
        panel(c, x, 0.1, x + 6.5, 7.0, name)
        rect(c, x + 2.1, 4.4, x + 4.4, 6.1, width=1.3, fill=tint(ENERGY, 0.85))
        words(c, x + 3.25, 5.75, "heat is made")
        if k == 0:
            c.path([(x + 1.0, 5.2), (x + 2.5, 5.2), (x + 2.5, 4.95), (x + 4.0, 4.95), (x + 4.0, 4.7), (x + 5.4, 4.7)], color=WATER, width=2.0, arrow="->")
            words(c, x + 1.05, 5.55, "cold", colour=WATER)
            words(c, x + 5.3, 5.05, "warm", colour=ENERGY)
        else:
            words(c, x + 3.25, 4.9, ["it stays{}", "inside"], colour=ENERGY)
        at = plot(c, (x + 1.0, 0.95, x + 5.8, 3.2), (0, 10), (0, 10), (), (), "", "temperature")
        words(c, x + 3.4, 0.55, "time", colour="mutedtext")
        poly(c, at, ((0, 3), (10, 3)) if k == 0 else ((0, 3), (10, 9.5)), ENERGY, 2.2)
        words(c, at(5, 0)[0], at(0, 3 if k == 0 else 6.2)[1] + (0.35 if k == 0 else 0.75), "it stays" if k == 0 else "it climbs", colour=ENERGY)
