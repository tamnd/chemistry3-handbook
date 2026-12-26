"""P5, Chapter 2, fig:jmp-spins. The door to a singlet is open, and the door to a triplet is closed."""

from _p5 import cross
from _p5_02 import FULL, GREY, JUMP, WRONG, figure, page, say, says

H = 2.4


def pair(c, x, y, second):
    c.arrow((x - 0.14, y - 0.32), (x - 0.14, y + 0.32), width=1.5)
    c.arrow((x + 0.14, y - 0.32 * second), (x + 0.14, y + 0.32 * second), width=1.5)


@figure("p5-02-spins-do-not-turn", size=(FULL, H), kind="energy-profile",
        alt="A lowest level with one arrow up and one down, a singlet. At the left above it an excited singlet, reached by a violet dotted arrow, open. At the right a triplet with two arrows up, a little lower, and the way to it is crossed out.")
def draw(c):
    page(c, FULL, H)
    base, high, low = 1.2, 4.9, 4.0
    c.segment((3.6, base), (9.2, base), width=1.8)
    c.segment((3.2, high), (5.4, high), width=1.8)
    c.segment((7.6, low), (9.8, low), width=1.8)
    c.arrow((4.6, base + 0.05), (4.6, high - 0.05), color=JUMP, width=1.8, dash="dotted")
    say(c, 4.4, 3.0, "open", pos="left", color=JUMP, size="normalsize")
    c.arrow((8.4, base + 0.05), (8.4, low - 0.05), color=GREY, width=1.2, dash="dotted")
    cross(c, 8.4, 2.6, 0.2)
    say(c, 8.75, 2.6, "closed", color=WRONG, size="normalsize")
    for x, y, s, name, pos in ((2.7, high, -1, "excited singlet", "left"), (10.3, low, 1, "triplet", "right"), (3.1, base, -1, "lowest state, a singlet", "left")):
        pair(c, x, y, s)
        if pos == "left":
            say(c, x - 0.35, y, name if y > 2 else "lowest state,", pos="left")
            if y < 2:
                say(c, x - 0.35, y - 0.42, "a singlet", pos="left")
        else:
            say(c, x + 0.35, y, name)
    c.arrow((0.3, 2.2), (0.3, 4.2), color=GREY, width=0.8)
    say(c, 0.45, 3.2, "energy", color="mutedtext")
    say(c, 0.2, 5.75, "small arrows: the spins of two electrons", color="mutedtext")
    says(c, 13.3, 0.3, "drawn, heights not to scale")
