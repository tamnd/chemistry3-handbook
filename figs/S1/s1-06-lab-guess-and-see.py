"""S1, Chapter 6, fig:flo-lab-guess-and-see. The empty chart for the lab: six rows, my guess and I saw."""

from _s1 import Art, apple, box, page, spoon, thing
from _s1_06 import tub

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-06-lab-guess-and-see", size=(FULL, 3.6), kind="graph",
        alt="An empty chart with six rows: a wooden board, a metal spoon, a wooden spoon, an apple, a plastic bottle and a stone. Each row has two small tubs with water, one under the words my guess and one under the words I saw.")
def lab_guess_and_see(c):
    page(c, FULL, 3.6)
    a = Art(c)
    for x, word in ((6.0, "my guess"), (10.7, "I saw")):
        a.word((x, 8.72), word)
    for k, name in enumerate(("board", "metal spoon", "wooden spoon", "apple", "bottle", "stone")):
        y = 6.93 - 1.38 * k
        a.shape(box(0.05, y, 13.4, y + 1.32, 0.18), "#FFFFFF", "#C9B99C", 1.0)
        if name == "apple":
            apple(Art(c, (1.9, y + 0.12), 0.62))
        elif name.endswith("spoon"):
            spoon(Art(c, (0.75, y + 0.66), 0.58, turn=-90), name.split()[0].replace("wooden", "wood"))
        elif name == "bottle":
            thing(Art(c, (0.75, y + 0.66), 1.0, turn=-90), "bottle", "plastic")
        else:
            thing(Art(c, (1.9, y + (0.36 if name == "board" else 0.14)), 0.8), name, {"board": "wood", "stone": "stone"}[name])
        for x in (6.0, 10.7):
            with tub(c, x, y + 0.12, 1.55, 1.1, 0.72):
                pass
