"""T4, Chapter 3, Section 2. The share of methane that has reacted at equilibrium, against the temperature, at three pressures."""

from _t4_03 import FULL, MASS, REFORM, WATER, curve, figure, mark, page, plot, reformer, says, words

H = 3.0


@figure("t4-03-methane-left", size=(FULL, H), kind="graph",
        alt="A graph of the share of methane that has reacted at equilibrium, in percent, against the temperature from 400 to 1000 degrees Celsius, with three moles of steam for each mole of methane. Three rising curves. At 850 degrees they stand at nearly 100 percent for 1 bar, 94 percent for 10 bar and 80 percent for 25 bar. At 600 degrees they stand at 77, 36 and 26 percent.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.2, 11.2, 6.6), (400, 1000), (0, 100), (400, 500, 600, 700, 800, 900, 1000), (0, 20, 40, 60, 80, 100), "temperature, °C", "methane that has reacted, percent", grid=True)
    for bar, colour, dash in ((1, WATER, "solid"), (10, MASS, "dashed"), (25, REFORM, "solid")):
        curve(c, at, lambda t, bar=bar: 100 * reformer(t, bar, 3)[0], 400, 1000, colour, width=1.8, dash=dash, n=60)
    for x, y, t, colour in ((585, 86, "1 bar", WATER), (655, 63, "10 bar", MASS), (715, 38, "25 bar", REFORM)):
        words(c, *at(x, y), t, pos="left" if t != "25 bar" else "right", colour=colour)
    for t in (750, 850, 900):
        mark(c, *at(t, 100 * reformer(t, 25, 3)[0]), REFORM)
    words(c, 11.35, at(0, 80.2)[1], ["80 percent", "at 850 °C"], pos="right", colour=REFORM)
    c.segment((at(850, 80)[0] + 0.12, at(0, 80.2)[1]), (11.3, at(0, 80.2)[1]), color=REFORM, width=0.6, dash="dashed")
    says(c, 13.3, 7.2, "model: three moles of steam for one of methane")
