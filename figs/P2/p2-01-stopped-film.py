"""P2, Chapter 1, fig:eqp-stopped-film. The glass at 297.0 g: one reading gives the mass of each substance."""

from _p2_01 import ACID, CO2, GRAMS, LEFT, RIGHT, SALT, SODA, WATER, Larger, molar, scale, tumbler

from chb.figlib import FULL, figure, tint

GONE = 3.0                                                       # g of carbon dioxide
XI = GONE / molar("CO2") / 3
NOW = {s: GRAMS[s] - n * XI * molar(s) for s, n in LEFT.items()} | {s: n * XI * molar(s) for s, n in RIGHT.items()}
START = {s: GRAMS[s] if s in LEFT else 0.0 for s in NOW}
assert abs(sum(NOW.values()) - sum(START.values())) < 1e-9
assert {s: round(m, 1) for s, m in NOW.items()} == {"NaHCO3": 4.3, "C6H8O7": 3.3, "CO2": 3.0, "H2O": 1.2, "Na3C6H5O7": 5.9}
ALT = ("On the left the foaming glass on a scale that shows 297.0 g. On the right five bars: baking soda 4.3 g of 10.0, "
       "citric acid 3.3 g of 7.6, citrate 5.9 g, water 1.2 g, carbon dioxide 3.0 g, which has left the glass.")


@figure("p2-01-stopped-film", size=(FULL, 2.1), alt=ALT, kind="drawing")
def stopped_film(c):
    big = Larger(c, 1.3, (2.0, 0))
    tumbler(big, 0, scale(big, 0, 0, "297.0 g"), w=1.7, foam=0.3, bubbles=16, seed=5)
    k, h, x0 = 0.62, 0.5, 8.2
    for i, (s, name, colour) in enumerate((("NaHCO3", "baking soda", SODA), ("C6H8O7", "citric acid", ACID),
                                           ("Na3C6H5O7", "sodium citrate", SALT), ("H2O", "new water", WATER),
                                           ("CO2", "carbon dioxide", CO2))):
        y = 4.0 - 0.85 * i
        c.text((x0 - 0.2, y + h / 2), name, pos="left", gap=0)
        if START[s]:
            c.path([(x0, y), (x0 + k * START[s], y), (x0 + k * START[s], y + h), (x0, y + h)], closed=True, color="muted",
                   width=0.6, dash="dashed")
        c.path([(x0, y), (x0 + k * NOW[s], y), (x0 + k * NOW[s], y + h), (x0, y + h)], closed=True, color=colour, width=0.9,
               fill=tint(colour, 0.7))
        c.text((x0 + k * max(START[s], NOW[s]) + 0.15, y + h / 2), f"{NOW[s]:.1f} g" + (", in the room" if s == "CO2" else ""),
               pos="right", gap=0)
