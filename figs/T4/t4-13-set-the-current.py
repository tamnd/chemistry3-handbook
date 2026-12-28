"""T4, Chapter 13: carbon dioxide of green ammonia against the grid"""

from _t4_13 import EVEN, figure, FULL, GAS_ROUTE, GONE, GREEN, grid, mark, MARK, page, plot, POWER, tonne, words

H = 3.05


@figure("t4-13-set-the-current", size=(FULL, H), kind="graph",
        alt="A graph. The horizontal axis is the carbon dioxide of a kilowatt hour from 0 to 700 grams. A rising line gives the carbon dioxide of a tonne of ammonia from water: 0.25 tonnes in Norway, 1.0 in Denmark, 2.9 in Germany, about 4.1 in the world and in Vietnam, 6.0 in India. A level line at 1.54 is the route from gas. They meet at 173 grams.")
def f(c):
    page(c, FULL, H)
    f = plot(c, (1.2, 1.15, 12.9, 6.9), (0, 700), (0, 7), xticks=(0, 100, 200, 300, 400, 500, 600, 700), yticks=(0, 1, 2, 3, 4, 5, 6, 7), xlabel="g of carbon dioxide for 1 kWh", ylabel="t for a tonne of ammonia")
    c.path([f(0, 0), f(700, 0.7 * GREEN)], color=POWER, width=2.2)
    c.path([f(0, GAS_ROUTE), f(700, GAS_ROUTE)], color=GONE, width=2.0)
    here = grid()
    for place, pos, gap in (("Norway", "", 7), ("France", "", 7), ("Denmark", "left", 7), ("Germany", "right", 7), ("World", "left", 7), ("Vietnam", "right", 7), ("India", "right", 7)):
        g = here[(place, 2025)]
        x, y = f(g, GREEN * g / 1000)
        c.circle((x, y), 0.09, color=POWER, width=1.0, fill=POWER, layer=MARK)
        if not pos:
            continue
        words(c, x + (0.2 if pos == "right" else -0.2), y - (0.22 if pos == "right" else -0.22), place, pos=pos)
    x, y = f(EVEN, GAS_ROUTE)
    mark(c, x, y)
    words(c, f(62, 0)[0], f(0, 0.4)[1], "Norway and France", pos="right")
    words(c, x + 0.2, y - 0.38, "equal at 173 g", pos="right")
    words(c, f(700, 0)[0], y + 0.28, "from natural gas, 1.54", pos="left", colour=GONE)
    words(c, f(395, 0)[0], f(0, 5.6)[1], "from water and current", pos="left", colour=POWER)
