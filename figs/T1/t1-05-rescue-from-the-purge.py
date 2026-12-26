"""T1, Chapter 5, Section 5. A box in the purge parts the argon from the good gas."""

from _t1 import GONE, ROUND, arrow, page, words
from _t1_05 import NH3, block, loop

from chb.figlib import FULL, figure

H = 2.9


@figure("t1-05-rescue-from-the-purge", size=(FULL, H), kind="drawing",
        alt="The loop with mix, react, part and split. The purge no longer leaves the plant: it goes down into a second box that parts argon from the rest. Argon leaves this box on the right. Nitrogen and hydrogen go back along the bottom to the mixing point.")
def way(c):
    page(c, FULL, H)
    y = 5.05
    loop(c, y, up=1.45, down=0.55, numbers=(), purge=False, names=False, x={"in": 0.3, "mix": 2.3, "react": 4.5, "part": 7.3, "split": 9.7, "out": 13.1})
    words(c, 1.15, y + 0.35, "fresh gas")
    words(c, 6.0, y + 1.8, "recycle", colour=ROUND)
    words(c, 7.3, y - 1.4, "ammonia", colour=NH3)
    words(c, 1.6, y - 0.4, "mix")
    words(c, 10.2, y + 0.35, "split")
    b = 1.75
    arrow(c, [(9.7, y - 0.17), (9.7, b + 0.6)], "gone")
    words(c, 9.9, y - 1.3, ["purge: argon", "and good gas"], pos="right", gap=0, colour=GONE)
    block(c, 9.7, b, "part again", 2.1, 1.2, colour=GONE)
    arrow(c, [(10.75, b), (13.1, b)], "gone")
    words(c, 12.0, b + 0.35, "argon", colour=GONE)
    arrow(c, [(8.65, b), (2.3, b), (2.3, y - 0.17)], "round")
    words(c, 5.4, b - 0.4, "nitrogen and hydrogen go back", colour=ROUND)
