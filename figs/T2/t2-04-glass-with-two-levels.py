"""T2, Chapter 4, fig:mfx-glass-with-two-levels. The two glasses of the prediction, with the vapour in each and the fall of the level in a day."""

from _t2 import GREY, page, words
from _t2_04 import ROOM, crowd_of, filled, measure, random

from chb.figlib import FULL, figure


@figure("t2-04-glass-with-two-levels", size=(FULL, 2.8), kind="apparatus",
        alt="Two equal glasses. In the left one the water stands 1 centimetre below the rim, in the right one 5 centimetres. The "
            "left one loses 1.8 millimetres of its level in a day, the right one 0.36.")
def views(c):
    page(c, FULL, 2.8)
    rng = random.Random(11)
    for x, depth, says_ in ((1.6, 1, "1.8 mm in a day"), (8.0, 5, "0.36 mm in a day")):
        level = 5.4 - 0.78 * depth
        filled(c, x, 0.9, 2.9, 5.4, level)
        crowd_of(c, rng, x + 0.06, 0.9 + level + 0.03, x + 2.84, 6.3, 7 * depth + 3, dense=lambda u, v: 1 - 0.5 * v, r=0.05, apart=0.2)
        measure(c, (x + 3.25, 0.9 + level), (x + 3.25, 6.3), f"{depth} cm")
        c.segment((x + 2.95, 0.9 + level), (x + 3.45, 0.9 + level), color=GREY, width=0.6)
        c.segment((x + 2.95, 6.3), (x + 3.45, 6.3), color=GREY, width=0.6)
        words(c, x + 1.45, 0.4, says_)
        words(c, x + 1.45, 6.75, "the room takes it away", colour=ROOM)
