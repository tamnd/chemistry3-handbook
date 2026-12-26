"""T1, Chapter 9, Section 3. The loss of the chimney against the temperature of the smoke, for four shares of oxygen in the dry smoke."""

from _t1_09 import ENERGY, FULL, SMOKE, WATER, curve, dot, excess_from, figure, loss, page, plot, words

H = 2.8


@figure("t1-09-chimney-loss-lines", size=(FULL, H), kind="graph",
        alt="A graph of the loss in percent of the lower heating value against the temperature of the smoke from 25 to 250 degrees Celsius. Four nearly straight lines begin at 0 at 25 degrees. At 200 degrees they stand at 7.8, 8.5, 9.4 and 10.5 percent for 2, 4, 6 and 8 percent of oxygen in the dry smoke.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.2, 1.1, 10.6, 5.9), (0, 250), (0, 14), (0, 50, 100, 150, 200, 250), (0, 2, 4, 6, 8, 10, 12, 14), "temperature of the smoke, °C", "loss, percent of the lower value", grid=True)
    for o, colour, dash in ((2, WATER, "solid"), (4, "#4D7C0F", "dashed"), (6, SMOKE, "solid"), (8, ENERGY, "dashed")):
        e = excess_from(o / 100)
        curve(c, at, lambda t, e=e: loss(e, t), 25, 250, colour, dash=dash)
        p = at(250, loss(e, 250))
        words(c, p[0] + 0.1, p[1] + {2: -0.1, 4: -0.02}.get(o, 0), f"{o} percent O₂", pos="right", colour=colour)
    dot(c, at(25, 0))
