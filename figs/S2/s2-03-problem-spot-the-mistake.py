"""S2, Chapter 3, fig:bck-problem-spot-the-mistake. Two pictures with a mistake: a jug that leans, and a puddle."""

from _s2 import WATER, WATER_EDGE, YARD, YARD_LINE, cards, dense, oval, page, pool
from _s2_03 import below, clear_jug
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-03-problem-spot-the-mistake", size=(FULL, 2.6), kind="drawing",
        alt="Card A: a clear jug leans to the side, and the top of the water leans with the jug. Card B: a puddle on the ground has four straight sides and four "
            "sharp corners.")
def problem_spot_the_mistake(c):
    page(c, FULL, 2.6)
    a, b = cards(c, 2.6, ["A", "B"], per=2)
    j = a.sub((-0.3, 0.35), 0.86, turn=-24)
    clear_jug(j)
    w = below(clear_jug.BODY, 1.25)
    j.shape(w, WATER, None)
    j.stroke([(w[w[:, 1] > 1.24][:, 0].min(), 1.25), (w[w[:, 1] > 1.24][:, 0].max(), 1.25)], WATER_EDGE, 1.8, soft=False)
    j.shape(clear_jug.BODY, "none", "#8A6A1E", 1.6)
    b.shape(oval((0, 1.0), 1.38, 0.72, n=60), YARD, YARD_LINE, 1.2)
    pool(b, dense([(-0.95, 0.65), (0.8, 0.65), (0.95, 1.32), (-0.8, 1.32)], 0.3))
