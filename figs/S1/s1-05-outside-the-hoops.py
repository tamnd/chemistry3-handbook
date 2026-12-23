"""S1, Chapter 5, fig:clr-outside. A stone and a plate lie outside both hoops."""

from _s1 import Art, box, card, page, thing
from _s1_05 import bent_sheet, hoops_over, sock

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-05-outside-the-hoops", size=(FULL, 3.0), kind="drawing",
        alt="The two hoops for clear and bends with the window pane, the clear sheet and the sock in them. A card with a stone and a card with a plate lie under the hoops, outside both of them.")
def outside_the_hoops(c):
    page(c, FULL, 3.0)
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.41, 7.55, 0.3), "#FFF6E3", "#C9B99C", 1.0)
    hoops_over(c, (5.0, 4.75), (8.45, 4.75), (3.3, 2.05))
    for x, y, name in ((3.1, 3.85, "window"), (6.72, 3.85, "sheet"), (10.35, 3.85, "sock"), (2.0, 0.3, "stone"), (11.45, 0.3, "plate")):
        b = card(c, x - 0.85, y, x + 0.85, y + 1.95)
        if name == "window":
            thing(b.sub((0, 0.1), 0.95), "window", "glass")
        elif name == "sock":
            sock(b.sub((-0.25, 0.1)))
        elif name == "sheet":
            bent_sheet(b.sub((0, 0.3), 0.82))
        else:
            thing(b.sub((0, 0.45 if name == "stone" else 0.3)), name, {"stone": "stone", "plate": "pottery"}[name])
