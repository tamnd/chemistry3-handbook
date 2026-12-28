"""T4, Chapter 13: the cost of two routes against the price of carbon"""

from _t4_13 import figure, FULL, gas_cost, GONE, green_cost, mark, page, plot, POWER, says, tonne, turning_price, words

H = 2.95


@figure("t4-13-price-turns-a-route", size=(FULL, H), kind="graph",
        alt="The cost of a tonne of ammonia against the price of carbon dioxide. The route from gas rises from 400 euros. The route from water is level at 694 euros with current at 50 euros for a megawatt hour, and at 516 with current at 30. The lines cross at 191 and at 76 euros.")
def f(c):
    page(c, FULL, H)
    f = plot(c, (1.35, 1.15, 12.9, 6.6), (0, 250), (0, 900), xticks=(0, 50, 100, 150, 200, 250), yticks=(0, 200, 400, 600, 800), xlabel="euros for a tonne of carbon dioxide", ylabel="euros for a tonne of ammonia")
    c.path([f(0, gas_cost(0)), f(250, gas_cost(250))], color=GONE, width=2.2)
    c.path([f(0, green_cost(50)), f(250, green_cost(50))], color=POWER, width=2.2)
    c.path([f(0, green_cost(30)), f(250, green_cost(30))], color=POWER, width=1.4, dash="dashed")
    for e in (50, 30):
        p = turning_price(e)
        x, y = f(p, gas_cost(p))
        c.segment((x, f(0, 0)[1]), (x, y), color="grey", width=0.8, dash="dotted")
        mark(c, x, y)
        words(c, x + 0.1, f(0, 60)[1], f"{p:.0f}", pos="right")
    words(c, f(8, 0)[0], f(0, 745)[1], "from water, current at 50", pos="right", colour=POWER)
    words(c, f(86, 0)[0], f(0, 460)[1], "from water, current at 30", pos="right", colour=POWER)
    words(c, f(236, 0)[0], f(0, 835)[1], "from gas", pos="left", colour=GONE)
    says(c, 13.2, 0.2, "invented money")
