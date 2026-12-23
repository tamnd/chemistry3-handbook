"""S1, Chapter 7, fig:stk-pull-no-pull. Two rows: four things with no pull, two with a pull."""

from _s1 import Art, box, page, shadow, thing
from _s1_07 import can, held, lid

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-07-pull-no-pull", size=(FULL, 3.5), kind="drawing",
        alt="Two rows. The upper row has the words no pull: a wooden spoon, a book of paper, a plastic bucket and a pillow of cloth stand under a hand with a dark grey magnet, and "
            "none of them moves. The lower row has the word pull: a flat metal lid and a metal can each hang in the air on a magnet in the hand of the grandfather.")
def pull_no_pull(c):
    page(c, FULL, 3.5)
    a = Art(c)
    a.shape(box(0.05, 4.45, 13.41, 8.84, 0.3), "#FFF6E3", "#C9B99C", 1.0)
    a.shape(box(0.05, 0.05, 13.41, 4.2, 0.3), "#E9F4E4", "#A9C79B", 1.0)
    a.word((1.75, 6.6), "no pull")
    a.word((1.75, 2.1), "pull")
    for k, (name, of, s) in enumerate((("spoon", "wood", 0.72), ("book", "paper", 0.85), ("bucket", "plastic", 0.72), ("pillow", "cloth", 0.88))):
        p = Art(c, (4.35 + 2.55 * k, 4.8), s)
        shadow(p, 1.05, 0.05)
        if name == "spoon":
            p = Art(c, (3.35, 5.35), 0.95, turn=-80)
        thing(p, name, of)
        held(Art(c, (4.25 + 2.55 * k, 7.35), 0.55), arm=(1.5, 2.3))
    for x, w in ((6.0, 1.3), (10.6, 0.9)):
        shadow(Art(c, (x, 0.35)), w)
    lid(Art(c, (6.0, 1.3), 0.95))
    held(Art(c, (6.0, 2.28), 0.75), arm=(2.4, 2.2))
    can(Art(c, (10.6, 0.65), 0.72), "steel", sign=False)
    held(Art(c, (10.6, 2.68), 0.75), arm=(2.4, 1.7))
