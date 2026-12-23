"""S2, Chapter 4, fig:boa-ship-and-ice. A ship that keeps away from the iceberg."""

from _s2 import CM, INK, SKY, Art, box, ground, page
from _s2_04 import SEA, berg

from chb.figlib import FULL, MAIN, figure

COLOURS = "real"


@figure("s2-04-ship-and-ice", size=(FULL, 2.9), kind="drawing",
        alt="A ship with a red hull sails on the sea on the left. Far away on the right floats an iceberg. Its small tip is over the water, "
            "and its large part hides under the water.")
def ship_and_ice(c):
    page(c, FULL, 2.9)
    a, h = Art(c), CM * 2.9 - 0.05
    ground(c, 0.05, 0.05, 13.41, h, floor=4.4, wall=SKY, under=SEA)
    q = Art(c, (2.3, 4.4), 0.78)
    q.shape([(-1.7, 0.75), (2.0, 0.75), (1.6, -0.45), (-1.4, -0.45)], "#D8392F", INK, 1.4)
    q.shape(box(-1.2, 0.75, 0.9, 1.45, 0.05), "#FFFFFF", INK, 1.3)
    q.shape(box(-0.7, 1.45, 0.5, 2.0, 0.05), "#FFFFFF", INK, 1.3)
    q.shape(box(-0.35, 2.0, 0.1, 2.75, 0.03), "#F6C34C", INK, 1.3)
    for x in (-0.85, -0.3, 0.25):
        q.dot((x, 1.1), 0.14, "#A9DBF2", INK, 1.0)
    a.stroke([(0.05, 4.4), (13.41, 4.4)], "#4A9CC7", 2.2, soft=False)
    berg(Art(c, (9.75, 4.4), 0.78))
    c.path(box(0.05, 0.05, 13.41, h, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
