"""S1, Chapter 5, fig:clr-two-hoops. One hoop for clear, one for bends, and a clear plastic sheet in the middle."""

from _s1 import Art, box, card, page, thing
from _s1_05 import bent_sheet, hoops_over, sock

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-05-two-hoops", size=(FULL, 2.7), kind="drawing",
        alt="Two hoops that lie over each other, with the words clear and bends. A card with a window pane lies in the first hoop, a card with a sock in the second, and a card with a clear sheet that is bent lies in the middle, in both hoops.")
def two_hoops(c):
    page(c, FULL, 2.7)
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.41, 6.8, 0.3), "#FFF6E3", "#C9B99C", 1.0)
    hoops_over(c, (4.75, 3.1), (8.7, 3.1), (3.95, 2.75))
    for x, name in ((2.45, "window"), (6.72, "sheet"), (11.0, "sock")):
        b = card(c, x - 1.15, 1.75, x + 1.15, 4.45)
        if name == "window":
            thing(b.sub((0, 0.2), 0.95), "window", "glass")
        elif name == "sock":
            sock(b.sub((-0.25, 0.1)))
        else:
            bent_sheet(b.sub((0, 0.3), 0.82))
