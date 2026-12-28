"""T4, Chapter 3, Section 2. The share of methane that has reacted against the ratio of steam to carbon. The still picture of a moving figure."""

from _t4_03 import FULL, MASS, REFORM, WATER, curve, figure, page, plot, reformer, says, words

H = 2.8


@figure("t4-03-steam-helps", size=(FULL, H), kind="graph",
        alt="A graph of the share of methane that has reacted at 25 bar against the moles of steam for one mole of methane, from 1 to 5. Three rising curves that bend. At 850 degrees Celsius the share goes from 49 percent at 1 through 69 at 2 and 80 at 3 to 92 at 5. The curve of 750 degrees goes from 31 to 72 percent, and that of 900 degrees from 59 to 96 percent.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.2, 10.6, 6.1), (1, 5), (0, 100), (1, 2, 3, 4, 5), (0, 20, 40, 60, 80, 100), "moles of steam for one mole of methane, S/C", "methane that has reacted, percent", grid=True)
    for t, colour in ((900, REFORM), (850, MASS), (750, WATER)):
        curve(c, at, lambda s, t=t: 100 * reformer(t, 25, s)[0], 1, 5, colour, width=1.8, n=40)
        words(c, 10.75, at(0, 100 * reformer(t, 25, 5)[0])[1] + {900: 0.12, 850: -0.22}.get(t, 0), f"{t} °C", pos="right", colour=colour)
    says(c, 13.3, 6.65, "model: equilibrium at 25 bar")
