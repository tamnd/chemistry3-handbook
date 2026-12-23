"""S2, Chapter 3, fig:bck-star-riddle. The opening: a star of ice on a plate, and Teddy with a question."""

from _s2 import CM, INK, MAIN, TABLE, Art, box, ground, oval, page, teddy
from _s2_03 import ice, plate
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-03-star-riddle", size=(FULL, 2.7), kind="drawing",
        alt="A star of ice lies on a white plate on a table. Beside it sits Teddy with an open mouth and looks at it. Over him stands a large question mark in a "
            "bubble.")
def star_riddle(c):
    page(c, FULL, 2.7)
    h = CM * 2.7 - 0.05
    ground(c, 0.05, 0.05, 13.41, h, floor=2.9, under=TABLE)
    a = Art(c)
    plate(Art(c, (4.3, 2.0), 1.55), 1.9, 0.42)
    ice(Art(c, (4.3, 2.55), 1.75), "star")
    teddy(c, (9.6, 1.0), 0.92, mood="o")
    a.shape(oval((12.0, 5.55), 1.05, 1.0), "#FFFFFF", INK, 1.4)
    a.dot((11.0, 4.75), 0.17, "#FFFFFF", INK, 1.2)
    c.text((12.0, 5.55), r"\textbf{?}", size="Huge", color=INK)
    c.path(box(0.05, 0.05, 13.41, h, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
