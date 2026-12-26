"""T1, Chapter 5, Section 3. How many numbers are missing at each line of the loop. The program counts them."""

from _t1 import LINE, dotted_box, page, tint, words
from _t1_05 import MARK, X, loop

from chb.figlib import FULL, figure

H = 3.1
# Known: the fresh gas, 20 percent in one pass, 10 percent of argon in streams 5, 6 and 7, nitrogen to hydrogen as 1 to 3 everywhere, and a
# split that does not change the composition. So a stream has the letters: 2: (reactants, argon), 3: (reactants, argon, ammonia),
# 4: ammonia, 5, 6, 7: only their size. (letters, balances and shares that help)
COUNT = {"whole": (1 + 1, 2), "reactor": (2 + 3, 2 + 1), "mix": (2 + 1, 2), "part": (3 + 1 + 1, 3), "split": (3, 1)}
FREE = {k: a - b for k, (a, b) in COUNT.items()}
assert FREE == {"whole": 0, "reactor": 2, "mix": 1, "part": 2, "split": 2}


@figure("t1-05-free-count-of-the-loop", size=(FULL, H), kind="drawing",
        alt="The loop with five dotted lines, each with a ring that holds a number. Round the whole: 0, and the ring is filled. Round the mixing point: 1. Round the reactor: 2. Round the box that parts: 2. Round the split: 2.")
def way(c):
    page(c, FULL, H)
    y = 3.6
    loop(c, y, up=2.2, down=1.95, numbers=(), names=False, x={"in": 0.2, "out": 13.25})
    for k, x, w, name in (("mix", X["mix"], 0.62, "mix"), ("reactor", X["react"], 1.12, ""), ("part", X["part"], 1.12, ""), ("split", X["split"], 0.62, "split")):
        dotted_box(c, x - w, y - 0.85, x + w, y + 0.85)
        ring(c, x + w - 0.1, y + 0.85, FREE[k])
        if name:
            words(c, x, y - 0.52, name)
    dotted_box(c, 1.6, 1.85, 12.1, 6.7)
    ring(c, 12.1, 6.7, FREE["whole"])
    words(c, 11.7, 7.3, "opens at once", pos="left", colour=LINE)
    words(c, 6.73, 0.3, "in the ring: how many numbers are missing at this line", colour="mutedtext")


def ring(c, x, y, n, r=0.3):
    c.circle((x, y), r, color=LINE, width=1.4, fill=tint(LINE, 0.55) if n == 0 else "white", layer=MARK)
    c.label((x, y), str(n), pos="center", math=False, gap=0)
