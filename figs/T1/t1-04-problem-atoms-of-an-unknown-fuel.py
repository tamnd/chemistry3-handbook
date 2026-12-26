"""T1, Chapter 4, problems. fig:rxb-problem-atoms-of-an-unknown-fuel. The dry gas is known, the fuel and the water are not."""

from _t1 import GREY, MASS, WATER, arrow, page, tint, words
from _t1_04 import TEX, card, flame

from chb.figlib import FULL, figure

H = 2.8
DRY = {"CO2": 11.3, "O2": 3.8, "N2": 84.9}
assert round(sum(DRY.values()), 1) == 100
O2_IN = DRY["N2"] * 21 / 79
WATER_OUT = 2 * (O2_IN - DRY["O2"] - DRY["CO2"])
assert round(O2_IN, 1) == 22.6 and round(2 * WATER_OUT / DRY["CO2"], 1) == 2.6


@figure("t1-04-problem-atoms-of-an-unknown-fuel", size=(FULL, H), kind="drawing",
        alt="A furnace with a flame. The arrow of the fuel, carbon and hydrogen, has a question mark. The arrow of the air has none. Out go the dry gas, with 11.3 percent of carbon dioxide, 3.8 percent of oxygen and 84.9 percent of nitrogen, and an arrow of water with a question mark.")
def way(c):
    page(c, FULL, H)
    c.path([(4.2, 0.9), (7.6, 0.9), (7.6, 6.2), (4.2, 6.2)], closed=True, color=GREY, width=1.3, fill=tint(GREY, 0.92))
    c.segment((4.8, 1.5), (7.0, 1.5), width=1.8)
    for x in (5.2, 5.9, 6.6):
        flame(c, x, 1.55, 2.2, 1.0)
    arrow(c, [(2.4, 4.8), (4.1, 4.8)], colour=MASS, width=2.2)
    words(c, 2.3, 4.8, "air", pos="left")
    arrow(c, [(2.4, 2.2), (4.1, 2.2)], colour="#0F766E", width=1.8)
    words(c, 2.3, 2.2, ["fuel: ?", "carbon and", "hydrogen"], pos="left")
    arrow(c, [(7.7, 4.6), (9.2, 4.6)], colour=MASS, width=2.2)
    card(c, 9.4, 2.7, 13.2, 6.5, "the dry gas")
    for k, (s, v) in enumerate(DRY.items()):
        words(c, 10.9, 5.35 - 0.85 * k, TEX[s], pos="left")
        words(c, 11.2, 5.35 - 0.85 * k, rf"{v}\,\%", pos="right")
    arrow(c, [(7.7, 1.6), (9.2, 1.6)], colour=WATER, width=1.8)
    words(c, 9.4, 1.6, "water: ?", pos="right")
