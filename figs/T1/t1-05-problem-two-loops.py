"""T1, Chapter 5, Problems. A small loop round the reactor inside a large one round the plant."""

from _t1 import MASS, ROUND, arrow, page, words
from _t1_05 import NH3, block, joint

from chb.figlib import FULL, figure

H = 2.7


@figure("t1-05-problem-two-loops", size=(FULL, H), kind="drawing",
        alt="Fresh feed of 100 mol of A comes to a first mixing point and then to a second one before the reactor. Behind the reactor the stream is split. Half goes back over the reactor to the second mixing point: the small loop. The other half goes to a box that parts A from B. B leaves as product. A goes back along the bottom to the first mixing point: the large loop.")
def way(c):
    page(c, FULL, H)
    y, a, b, r, s, p = 3.6, 2.6, 4.3, 6.3, 8.3, 10.8
    arrow(c, [(0.3, y), (a - 0.17, y)])
    words(c, 1.25, y + 0.62, ["fresh A", "100 mol"], colour=MASS)
    for x in (a, b, s):
        joint(c, x, y)
    arrow(c, [(a + 0.17, y), (b - 0.17, y)])
    arrow(c, [(b + 0.17, y), (r - 0.85, y)])
    block(c, r, y, ["react:", "A to B"], 1.7, 1.2)
    arrow(c, [(r + 0.85, y), (s - 0.17, y)])
    arrow(c, [(s + 0.17, y), (p - 0.85, y)])
    block(c, p, y, "part", 1.7, 1.2)
    arrow(c, [(p + 0.85, y), (13.2, y)], colour=NH3)
    words(c, 12.4, y + 0.35, "all of B", colour=NH3)
    arrow(c, [(s, y + 0.17), (s, y + 1.75), (b, y + 1.75), (b, y + 0.17)], "round")
    words(c, r, y + 2.1, "half of it, A and B", colour=ROUND)
    arrow(c, [(p, y - 0.6), (p, 1.45), (a, 1.45), (a, y - 0.17)], "round")
    words(c, 6.7, 1.05, "all of A", colour=ROUND)
    words(c, 9.2, y - 0.4, "half", colour="mutedtext")
