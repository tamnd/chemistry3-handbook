"""S1, Chapter 4, fig:wet-spoons-graph. The graph of spoons: one drawn spoon for each spoon of water until the first drip."""

from _s1 import INK, STRUT, WORD, Art, box, page, thing
from _s1_04 import STORY, spoons

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-04-spoons-graph", size=(FULL, 3.6), kind="graph",
        alt="A graph with five rows. Each row begins with a piece of the material and its name, and has one drawn spoon for each spoon of water until the first drip. Cotton has three spoons, wool has six, kitchen paper has one, writing paper has four, and plastic has ten.")
def spoons_graph(c):
    page(c, FULL, 3.6)
    a = Art(c)
    for k, (name, m, n) in enumerate(STORY):
        y = 7.35 - 1.8 * k
        a.shape(box(0.05, y - 0.02, 13.4, y + 1.7, 0.2), "#FFF6E3" if k % 2 == 0 else "#FFFFFF", "#E2D5BC", 1.0)
        thing(Art(c, (0.95, y + 0.24), 0.75), "swatch", m)
        c.text((1.95, y + 0.84), STRUT + name, pos="right", size=WORD, color=INK)
        spoons(c, 6.2, y + 0.12, n, step=0.76, s=0.36)
