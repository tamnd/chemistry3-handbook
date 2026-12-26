"""T1, Chapter 5, Section 1. The four points of a loop, with the seven streams of the chapter."""

from _t1 import page, words
from _t1_05 import X, loop

from chb.figlib import FULL, figure

H = 2.6


@figure("t1-05-four-points-of-a-loop", size=(FULL, H), kind="drawing",
        alt="A loop. Stream 1, the fresh gas, comes to a point named mix. Stream 2 goes into a box named react, stream 3 from there into a box named part. Stream 4, the product, leaves at its bottom. Stream 5, the rest, goes to a point named split. A little, stream 6, leaves the plant. Most of it, stream 7, goes back over the top to the point named mix.")
def way(c):
    page(c, FULL, H)
    y = 2.9
    loop(c, y, up=2.3, text={1: "fresh gas", 4: "product", 6: ["leaves", "the plant"], 7: "recycle"}, names=False)
    for k, t, d in (("mix", "1. mix", 0.5), ("react", "2. react", 0.0), ("part", "3. part", 0.0), ("split", "4. split", 0.5)):
        if d:
            words(c, X[k], y - d, t)
    words(c, X["react"], y - 0.9, "makes the product", colour="mutedtext")
    words(c, X["part"] + 1.05, y - 0.9, "sorts", colour="mutedtext")
    words(c, X["split"], y - 0.9, "only a branch", colour="mutedtext")
    words(c, X["mix"], y - 0.9, "two meet", colour="mutedtext")
