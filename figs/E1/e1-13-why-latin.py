"""E1, Chapter 13, fig:cla-why-latin. Four things with names from kitchens and the one name on a pack."""

from _e1 import page
from _e1_13 import BACK_SIDE, FRONT, note
from _e1_ideas import box, link

from chb.figlib import FULL, figure

THINGS = (("water, eau, Wasser", "Aqua"), ("honey, miel, Honig", "Mel"), ("beeswax, cire d'abeille", "Cera Alba"),
          ("shea butter, karité", "Butyrospermum Parkii Butter"))


@figure("e1-13-why-latin", size=(FULL, 1.95), kind="drawing",
        alt="Four rows. Left the names at home, right the one name on the pack: water, eau, Wasser become Aqua; honey, miel, Honig become Mel; "
            "beeswax, cire d'abeille become Cera Alba; shea butter, karité become Butyrospermum Parkii Butter.")
def names(c):
    page(c, FULL, 1.95)
    note(c, 3.1, 4.6, "at home", "center", FRONT)
    note(c, 10.0, 4.6, "on the pack, in all of the Union", "center", BACK_SIDE)
    for k, (home, one) in enumerate(THINGS):
        y = 3.85 - 1.0 * k
        a = box(c, 3.1, y, 5.0, 0.72, home, colour=FRONT)
        b = box(c, 10.0, y, 5.6, 0.72, one, colour=BACK_SIDE, strong=True)
        link(c, a, b)
