"""T4, Chapter 6, Section 4. A tower with four beds and its coolers."""

from _t4_06 import COOL, ENERGY, FULL, GREY, MASS, arrow, figure, page, says, tower, unit, words

H = 3.3


@figure("t4-06-tower-cut-open", size=(FULL, H), kind="apparatus",
        alt="A tower, cut open, with four layers of grains that get thicker downwards. The gas comes in at the top. After each of the first three beds it leaves the tower to the side, goes through a cooler and comes back above the next bed. After bed 4 it leaves for the absorber.")
def way(c):
    page(c, FULL, H)
    x0, x1 = 2.6, 6.2
    layers = tower(c, x0, 0.75, x1, 7.4, (0.35, 0.5, 0.7, 0.9), r=0.11)
    arrow(c, [(4.4, 8.15), (4.4, 7.45)])
    words(c, 4.65, 7.95, "gas from the fire, 420 °C", pos="right", colour=MASS)
    for k, (b, t) in enumerate(layers):
        words(c, x0 - 0.2, (b + t) / 2, f"bed {k + 1}", pos="left")
        if k < 3:
            nt = layers[k + 1][1]
            m = (b + nt) / 2
            c.segment((x0, m), (x1, m), color="ink", width=1.3)
            unit(c, 8.9, m, "cooler", w=1.9, h=0.62, colour=COOL)
            c.path([(x1, m + 0.19), (7.92, m + 0.19)], color=ENERGY, width=1.4, arrow="->")
            c.path([(7.92, m - 0.19), (x1, m - 0.19)], color=COOL, width=1.4, arrow="->")
    words(c, 10.1, (layers[0][0] + layers[1][1]) / 2, "615 °C in, 440 °C out", pos="right")
    words(c, 10.1, (layers[1][0] + layers[2][1]) / 2, "516 °C in, 440 °C out", pos="right")
    words(c, 10.1, (layers[2][0] + layers[3][1]) / 2, "459 °C in, 430 °C out", pos="right")
    arrow(c, [(4.4, 0.72), (4.4, 0.1)])
    words(c, 4.65, 0.35, "to the absorber, 434 °C", pos="right", colour=MASS)
    says(c, 13.3, 0.35, "drawn, with computed numbers")
