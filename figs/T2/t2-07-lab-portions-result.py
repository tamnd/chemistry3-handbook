"""T2, Chapter 7, fig:hxr-lab-portions-result. The end temperatures against the number of portions."""

from _t2_07 import COLD, FULL, GREY, HEAT, MARK, figure, graph, page, portions, says, words


@figure("t2-07-lab-portions-result", size=(FULL, 3.0), kind="graph",
        alt="The temperature of the cold water at the end against 1 to 10 portions. It is 32.5 degrees with one portion, 35.6 with two, 37.2 with three and 40.6 with ten. A second row "
            "of points lies up to 1.3 degrees lower. The warm water falls from 32.5 to 24.4 degrees.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.5, 1.5, 9.2, 6.4), (0, 10.5), (18, 46), [1, 2, 3, 4, 6, 8, 10], [20, 25, 32.5, 40, 45], "portions of each water", "°C at the end")
    c.path([g(0, 32.5), g(10.5, 32.5)], color=GREY, width=1.0, dash="dashed")
    for f, ink, dash in ((lambda k: portions(k)[0], COLD, "solid"), (lambda k: portions(k, reach=0.9)[0], COLD, "dotted"), (lambda k: portions(k)[1], HEAT, "solid")):
        c.path([g(k, f(k)) for k in range(1, 11)], color=ink, width=1.3, dash=dash)
        for k in range(1, 11):
            c.circle(g(k, f(k)), 0.08 if dash == "solid" else 0.05, fill=ink, color=ink, width=0.5, layer=MARK)
    words(c, 9.5, g(0, 42.4)[1], "cold water, 40.6 °C", pos="right", colour=COLD)
    words(c, 9.5, g(0, 38.4)[1], ["dotted: each meeting", "goes nine tenths"], pos="right", colour=COLD)
    words(c, 9.5, g(0, 32.5)[1], "the middle", pos="right", colour="mutedtext")
    words(c, 9.5, g(0, 24.4)[1], "warm water, 24.4 °C", pos="right", colour=HEAT)
    says(c, 13.2, 0.25, "computed for 45 and 20 °C")
