"""S1, Chapter 6, fig:flo-my-guesses. Eight cards between two rows."""

from _s1 import CM, WATER_EDGE, Art, apple, box, page, spoon, thing
from _s1_06 import pumpkin

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-06-my-guesses", size=(FULL, 3.3), kind="drawing",
        alt="Eight cards in a row: a pumpkin, a metal spoon, an apple, a stone, a wooden board, a plastic bottle, a ball and a metal bowl. Over the cards is an empty row with the word floats. Under the cards is an empty row with the word sinks.")
def my_guesses(c):
    page(c, FULL, 3.3)
    a, w = Art(c), CM * FULL - 0.1
    for y, word in ((6.1, "floats"), (0.05, "sinks")):
        a.shape(box(0.05, y, 0.05 + w, y + 2.2, 0.25), "#E6F5FC", WATER_EDGE, 1.2)
        a.word((1.35, y + 1.1), word)
    step = (w + 0.12) / 8
    for k, name in enumerate(("pumpkin", "spoon", "apple", "stone", "board", "bottle", "ball", "bowl")):
        x = 0.05 + step * (k + 0.5) - 0.06
        a.shape(box(x - step / 2 + 0.06, 2.75, x + step / 2 - 0.06, 5.6, 0.2), "#FFFFFF", "#C9B99C", 1.2)
        if name == "pumpkin":
            pumpkin(Art(c, (x, 3.6), 0.55))
        elif name == "spoon":
            spoon(Art(c, (x, 3.0), 0.58), "metal")
        elif name == "apple":
            apple(Art(c, (x, 3.6), 0.72))
        else:
            m = {"stone": "stone", "board": "wood", "bottle": "plastic", "ball": "plastic", "bowl": "metal"}[name]
            s = {"bottle": 0.95, "ball": 0.82}.get(name, 0.58)
            thing(Art(c, (x, {"bottle": 3.1, "ball": 3.5, "board": 3.95}.get(name, 3.8)), s), name, m)
