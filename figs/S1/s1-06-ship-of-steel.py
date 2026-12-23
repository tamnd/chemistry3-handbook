"""S1, Chapter 6, fig:flo-ship-of-steel. A large ship of metal, and a question mark."""

from _s1 import CM, INK, WATER, WATER_EDGE, Art, box, page
from _s1_06 import lie, ship

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-06-ship-of-steel", size=(FULL, 3.0), kind="drawing",
        alt="A large metal ship with many windows and two red funnels lies at the top of the sea. Under the water lies a small metal spoon on the bottom of the sea. Beside the ship stands a large question mark.")
def ship_of_steel(c):
    page(c, FULL, 3.0)
    a, w, h = Art(c), CM * FULL, CM * 3.0
    a.shape(box(0.05, 0.05, w - 0.05, h - 0.05, 0.3), "#EAF6FC", None)
    ship(Art(c, (5.3, 3.7), 0.92))
    a.shape(box(0.05, 0.05, w - 0.05, 3.7, 0.3), WATER, None)
    a.shape(box(0.05, 3.0, w - 0.05, 3.7, 0.01), WATER, None)
    ship(Art(c, (5.3, 3.7), 0.92))
    a.shape(box(0.05, 0.4, w - 0.05, 3.7, 0.01), "#8CCBEA", None, opacity=0.38)
    a.stroke([(0.05, 3.7), (w - 0.05, 3.7)], WATER_EDGE, 1.6, soft=False)
    a.shape(box(0.05, 0.05, w - 0.05, 0.6, 0.25), "#E8D3A0", "#B99B5B", 1.0)
    lie(c, "metal spoon", (8.6, 0.55), 0.5)
    q = Art(c, (11.7, 4.6), 0.8)
    q.stroke([(-0.75, 2.35), (-0.45, 3.1), (0.25, 3.2), (0.75, 2.6), (0.45, 1.85), (0.0, 1.45), (0.0, 0.8)], INK, 9.0)
    q.dot((0, 0.08), 0.2, INK)
