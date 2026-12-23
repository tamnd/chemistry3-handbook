"""S1, Chapter 4, fig:wet-teddy-chart. The empty graph for the lab: three rows of ten empty spoons."""

from _s1 import INK, STRUT, WORD, Art, box, page, thing
from _s1_04 import spoons

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-04-lab-teddy-chart", size=(FULL, 2.3), kind="graph",
        alt="An empty graph with three rows: kitchen paper, cotton and plastic. Each row has a piece of the material, its name, and the outlines of ten spoons to colour.")
def lab_teddy_chart(c):
    page(c, FULL, 2.3)
    a = Art(c)
    for k, (name, m) in enumerate((("kitchen paper", "kitchen paper"), ("cotton", "cloth"), ("plastic", "plastic"))):
        y = 3.9 - 1.9 * k
        a.shape(box(0.05, y, 13.4, y + 1.8, 0.2), "#FFFFFF", "#C9B99C", 1.0)
        thing(Art(c, (0.95, y + 0.3), 0.75), "swatch", m)
        c.text((1.95, y + 0.9), STRUT + name, pos="right", size=WORD, color=INK)
        spoons(c, 6.2, y + 0.15, 0, of=10, step=0.76, s=0.37)
