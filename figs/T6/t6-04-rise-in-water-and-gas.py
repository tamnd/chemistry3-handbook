"""T6, Chapter 4, section 1. One molecule of A with all its companions, in water and in a gas, and the rise that the same heat gives."""

# names
from _t6 import A, GREY, MADE, MAIN, REMOVED, mol, page, panel, plot, rect, says, scatter, tint, words
from _t6_04 import same

from chb.figlib import FULL, figure
# end

H = 3.35
HEAT = 39.0                                                         # kJ for each mole, in both
WATER, GAS = 55.3 * 75.3, 10 * 33.0                                 # J/K that go with one mole of A


@figure("t6-04-rise-in-water-and-gas", size=(FULL, H), kind="graph",
        alt="Two boxes and two bars. In the left box one molecule of A stands among 55 molecules of water. In the right box it has nine companions in a gas. The same 39 kilojoules warm the water by 9 kelvin and the gas by 118 kelvin.")
def way(c):
    page(c, FULL, H)
    same(HEAT * 1000 / WATER, 9.4, 1)
    same(HEAT * 1000 / GAS, 118, 0)
    for x0, n, title, col in ((0.3, 56, "in water: 55 companions", REMOVED), (7.0, 10, "in the gas: 9 companions", GREY)):
        x1 = x0 + 6.1
        panel(c, x0, 3.6, x1, 8.3, title)
        for k, (x, y) in enumerate(scatter(n, x0 + 0.3, 3.75, x1 - 0.3, 7.55, r=0.17, seed=9)):
            if k == n // 2:
                mol(c, x, y, "A", 0.2)
            else:
                c.circle((x, y), 0.14, fill=tint(col, 0.75), color=col, width=0.8, layer=MAIN)
    at = plot(c, (2.6, 1.2, 11.6, 3.0), (0, 125), (0, 2), (0, 25, 50, 75, 100, 125), (), "warmer by, K, when each A gives 39 kJ")
    for y, v, name in ((1.45, HEAT * 1000 / WATER, "water"), (0.55, HEAT * 1000 / GAS, "gas")):
        a, b = at(0, y - 0.32), at(v, y + 0.32)
        rect(c, *a, *b, colour=MADE, width=1.0, fill=tint(MADE, 0.6))
        words(c, 2.45, at(0, y)[1], name, pos="left")
        words(c, b[0] + 0.12, at(0, y)[1], f"{v:.0f}", pos="right")
    says(c, 13.35, 0.35, "computed")
