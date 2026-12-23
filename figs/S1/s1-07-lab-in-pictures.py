"""S1, Chapter 7, fig:stk-in-pictures. The same walk as a picture story, for a home without a large magnet."""

from _s1 import Art, page, strip, thing
from _s1_07 import can, held, lid

from chb.figlib import FULL, figure

COLOURS = "real"
H = 1.78
SIX = (("door", "no pull"), ("cushion", "no pull"), ("chair", "no pull"), ("lid", "pull"), ("steel", "pull"), ("aluminium", "no pull"))


@figure("s1-07-lab-in-pictures", size=(FULL, 2 * H), kind="story",
        alt="Six pictures with words under them, and in each the hand of the grandfather holds the magnet. One: a wooden door, no pull. Two: a cushion, no pull. Three: a wooden chair, no pull. Four: a flat "
            "metal lid hangs from the magnet, pull. Five: a can with a square sign leans over to the magnet, pull. Six: a can with a round sign stands straight, no pull.")
def in_pictures(c):
    page(c, FULL, 2 * H)
    boxes = strip(c, 3, FULL, H, y0=2.54 * H) + strip(c, 3, FULL, H, first=4)
    for (name, word), (x, y, _, _) in zip(SIX, boxes, strict=True):
        Art(c).word((x + 2.1, y + 0.42), word)
        q = x + 2.0
        if name == "door":
            thing(Art(c, (q - 0.1, y + 0.85), 1.15), "door", "wood")
            held(Art(c, (q + 0.22, y + 2.2), 0.52, turn=-90), arm=(-1.4, 3.0))
        elif name == "cushion":
            thing(Art(c, (q, y + 0.85), 1.05), "pillow", "cloth")
            held(Art(c, (q, y + 2.3), 0.6), arm=(2.2, 2.2))
        elif name == "chair":
            thing(Art(c, (q - 0.3, y + 0.85), 1.1), "chair", "wood")
            held(Art(c, (q + 0.15, y + 2.42), 0.6), arm=(2.2, 2.0))
        elif name == "lid":
            lid(Art(c, (q, y + 1.35), 0.75))
            held(Art(c, (q, y + 2.15), 0.62), arm=(2.2, 2.2))
        elif name == "steel":
            can(Art(c, (q - 0.95, y + 0.85), 0.85, turn=-14), "steel")
            held(Art(c, (q + 0.73, y + 2.25), 0.6, turn=-104), arm=(-1.9, 2.0))
        else:
            can(Art(c, (q - 0.7, y + 0.85), 0.85), "aluminium")
            held(Art(c, (q + 0.27, y + 2.0), 0.6, turn=-90), arm=(-1.9, 2.0))
