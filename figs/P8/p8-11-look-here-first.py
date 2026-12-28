"""P8, Chapter 11, fig:dlv-look-here-first. Two balls, their radius and the gap between their surfaces"""

from _p8_11 import BACK, GRAIN, RED, WATER, arrow, dot, page, tint, words

from chb.figlib import figure


@figure("p8-11-look-here-first", size=(5.3, 1.9), kind="drawing",
     alt="Two equal grey balls stand side by side in blue water. The radius r goes from the middle of the left ball to its surface. The gap h goes from the surface of one ball to the surface of the other.")
def look_here_first(c):
    page(c, 5.3, 1.9)
    c.polygon([(0.1, 0.1), (13.3, 0.1), (13.3, 4.7), (0.1, 4.7)], fill=tint(WATER, 0.9), color=None, width=0, layer=BACK)
    for x in (4.2, 9.2):
        c.circle((x, 2.05), 1.7, fill=tint(GRAIN, 0.6), color=GRAIN, width=1.2)
        dot(c, (x, 2.05), "dot", "ink", 0.05)
    c.segment((4.2, 2.05), (4.2 - 1.7 * 0.8, 2.05 + 1.7 * 0.6), width=1.3)
    words(c, 3.8, 2.8, "$r$")
    for x in (5.9, 7.5):
        c.segment((x, 1.0), (x, 3.1), color="mutedtext", width=0.8, dash="dashed")
    arrow(c, (6.45, 2.05), (5.93, 2.05), RED)
    arrow(c, (6.95, 2.05), (7.47, 2.05), RED)
    words(c, 6.7, 2.1, "$h$", colour=RED)
    words(c, 6.7, 4.25, "the gap goes from surface to surface", size="small")
    words(c, 6.7, 0.55, "water", size="small", colour=WATER)
