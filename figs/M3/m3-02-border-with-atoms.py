"""M3, Chapter 2, Section 2.3. Two crystals that lean against each other."""

# names
import math

from _m3 import METAL, page, says, words
from _m3_02 import balls

from chb.figlib import FULL, figure, tint
# end

H = 2.15


@figure("m3-02-border-with-atoms", size=(FULL, H), kind="drawing",
        alt="Balls in close rows fill a field. On the left the rows rise to the right, on the right they fall. Along a line in the middle the rows do not fit, and the balls there are marked in a darker colour, with small gaps between them.")
def draw(c):
    page(c, FULL, H)
    G, M = 0.46, 6.73
    left = balls([(-1, -1), (M, -1), (M, 7), (-1, 7)], 9, G, 0.1, 0.2)
    right = [p for p in balls([(M, -1), (15, -1), (15, 7), (M, 7)], -17, G, 7.1, 0.3) if min(math.dist(p, q) for q in left) > 0.86 * G]
    for own in (left, right):
        for p in own:
            if 0.3 < p[0] < 13.16 and 1.0 < p[1] < 4.85:
                full = sum(0 < math.dist(p, q) < 1.1 * G for q in own) == 6
                c.circle(p, G / 2, fill=tint(METAL, 0.78 if own is left else 0.62) if full else "#F59E0B", color=METAL, width=0.7)
    words(c, 3.2, 5.12, "one crystal")
    words(c, M, 5.12, "the border")
    words(c, 10.2, 5.12, "its neighbour")
    says(c, 13.35, 0.3, "model, flat, the marked balls lack neighbours of their own pattern")
