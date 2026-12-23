"""S2, Chapter 11, fig:jrn-water-of-a-town. The water of a town: river, water works, tap, sink, cleaning, river."""

from _s2 import INK, MAIN, SKY, WATER, WATER_EDGE, Art, box, ground, page
from _s2_11 import folk, pipe, sink, tap, way, works

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-11-water-of-a-town", size=(FULL, 3.1), kind="drawing",
        alt="A picture with arrows. On the left a pipe takes water out of a river. It goes to a round tank, where a woman or a man with a helmet cleans "
            "it. The clean water goes on to a tap over a sink in a house. The dirty water goes down the drain to a second round tank, where another person "
            "with a helmet cleans it. Then a pipe takes it back to the river.")
def water_of_a_town(c):
    page(c, FULL, 3.1)
    h = 2.54 * 3.1 - 0.05
    ground(c, 0.05, 0.05, 13.4, h, floor=4.0, wall=SKY, under="#A9C98B")
    a = Art(c)
    import numpy as np
    x = np.linspace(0.05, 13.4, 80)
    a.shape([*np.stack([x, 1.35 + 0.08 * np.sin(1.7 * x)], axis=1), (13.4, 0.35), (13.3, 0.12), (13.1, 0.05), (0.35, 0.05), (0.15, 0.12), (0.05, 0.35)], WATER, WATER_EDGE, 1.2)
    way(c, [(5.0, 0.62), (8.4, 0.62)], "#FFFFFF", 5.0, head=0.3)
    for px, who in ((2.55, "tester"), (10.85, "worker")):
        folk(c, who, (px, 3.15), 0.42, left=(-1.5, 2.1), right=(1.5, 2.1), look=(0, -1.0), legs=False)
    pipe(c, [(0.75, 0.9), (0.75, 2.9), (1.35, 2.9)])
    pipe(c, [(4.1, 2.9), (4.75, 2.9), (4.75, 5.75), (5.6, 5.75)])
    pipe(c, [(6.75, 3.4), (6.75, 2.2), (8.8, 2.2), (8.8, 2.9), (9.4, 2.9)], "#B5A07E")
    pipe(c, [(12.1, 2.9), (12.75, 2.9), (12.75, 0.9)])
    works(Art(c, (2.65, 2.3), 0.95), "#9DB07A")
    works(Art(c, (10.75, 2.3), 0.95), "#9A8762")
    a.shape([(5.15, 2.75), (8.35, 2.75), (8.35, 6.35), (5.15, 6.35)], "#FFF6E3", None)
    pipe(c, [(6.75, 3.75), (6.75, 2.2), (7.6, 2.2)], "#B5A07E")
    pipe(c, [(4.75, 5.4), (4.75, 5.75), (5.75, 5.75)])
    a.stroke([(5.15, 6.35), (5.15, 2.75), (8.35, 2.75), (8.35, 6.35)], INK, 1.4, soft=False)
    a.shape([(4.8, 6.3), (8.7, 6.3), (6.75, 7.65)], "#C2562E", INK, 1.4)
    q = Art(c, (6.65, 3.45), 0.88)
    tap(q)
    sink(Art(c, (6.75, 3.75), 0.88))
    way(c, [(0.75, 1.75), (0.75, 2.75)], "#FFFFFF", 2.6, head=0.12)
    way(c, [(4.75, 3.6), (4.75, 5.0)], "#FFFFFF", 2.6, head=0.12)
    way(c, [(7.3, 2.2), (8.5, 2.2)], "#FFFFFF", 2.6, head=0.12)
    way(c, [(12.75, 2.5), (12.75, 1.45)], "#FFFFFF", 2.6, head=0.12)
    c.path(box(0.05, 0.05, 13.4, h, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
