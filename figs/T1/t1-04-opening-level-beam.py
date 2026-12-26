"""T1, Chapter 4, opening. fig:rxb-opening-level-beam. A tonne of gas and its smoke on a level beam. The oxygen is not drawn."""

from _t1 import GREY, page, words
from _t1_04 import COAL, WATER, beam, block, mass, same

from chb.figlib import FULL, figure

H = 2.75
FUEL = {"CH4": 1000 / 16.043}
SMOKE = {"CO2": FUEL["CH4"], "H2O": 2 * FUEL["CH4"]}
same({**FUEL, "O2": 2 * FUEL["CH4"]}, SMOKE)
assert round(mass(SMOKE) / 1000, 2) == 4.99 and round(mass({"CO2": SMOKE["CO2"]}) / 1000, 2) == 2.74


@figure("t1-04-opening-level-beam", size=(FULL, H), kind="drawing",
        alt="A beam that is level. On its left side stands one small block, the fuel, 1 tonne. On its right side stand five blocks of the same size: 2.7 tonnes of carbon dioxide and 2.2 tonnes of steam. Beside the small block there is an empty place with a dashed edge and a question mark.")
def way(c):
    page(c, FULL, H)
    beam(c, 6.73, 1.75, 12.4, foot=1.35)
    y, s = 1.8, 1.15                                             # a block of this side is one tonne
    block(c, 0.9, y, 0.9 + s, y + s, "#0F766E", 0.55)
    words(c, 0.9 + s / 2, y + s / 2, "1 t", size="large")
    words(c, 0.9 + s / 2, y + s + 0.35, "natural gas")
    c.path([(2.6, y), (5.4, y), (5.4, y + 2.6), (2.6, y + 2.6)], closed=True, color=GREY, width=1.0, dash="dashed")
    c.text((4.0, y + 1.3), "?", size="LARGE", color="mutedtext")
    top = y
    for part, colour, x in ((2.743, COAL, 8.0), (2.246, WATER, 10.6)):
        area = part * s * s
        block(c, x, top, x + 2.2, top + area / 2.2, colour, 0.65)
        words(c, x + 1.1, top + area / 4.4, f"{part:.1f} t", size="large")
    words(c, 9.1, y + 2.15, ["carbon", "dioxide"])
    words(c, 11.7, y + 1.75, "steam")
    words(c, 10.4, y + 3.3, "what leaves through the chimney", colour="mutedtext")
    words(c, 2.8, y + 3.3, "what you put in", colour="mutedtext")
