"""B2, Chapter 10, fig:rsp-three-things. A pump is a lock with two gates."""

from _b2_10 import PROTON, lock, page, proton, say, two, wall
from chb.figlib import FULL, figure

H = 2.8


@figure("b2-10-three-things-a-pump-does", size=(FULL, H), kind="drawing",
        alt="Three pictures of the same machine in a wall, outside above and inside below. One: the lower gate is open and a hydrogen ion comes from "
            "the inside. Two: both gates are shut and the ion sits in the middle. Three: the upper gate is open and the ion leaves to the outside.")
def draw(c):
    page(c, FULL, H)
    wall(c, 0.2, 13.4, 3.1, 4.1, 0.1)
    for k, x in enumerate((2.3, 6.8, 11.3)):
        lock(c, x, 3.6, up=k == 2, down=k == 0, full=k == 1)
        say(c, x, 6.6, (r"\textbf{1} take one inside", r"\textbf{2} shut, and turn round", r"\textbf{3} let it go outside")[k])
        say(c, x, 0.5, ("it holds the ion firmly", "never two gates open", "it holds the ion loosely")[k], color="mutedtext")
    proton(c, 2.3, 1.75, 0.17)
    c.arrow((2.3, 1.97), (2.3, 3.25), color=PROTON, width=1.5)
    c.arrow((11.3, 3.95), (11.3, 5.35), color=PROTON, width=1.5)
    proton(c, 11.3, 5.6, 0.17)
    for a in (4.0, 8.5):
        c.arrow((a + 0.15, 3.6), (a + 0.95, 3.6), width=1.6)
    say(c, 0.25, 5.4, "outside", "right", "mutedtext")
    say(c, 0.25, 1.75, "inside", "right", "mutedtext")
