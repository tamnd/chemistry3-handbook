"""O2, Chapter 11, fig:dzn-yellow-cousin. The anion of 4-nitrophenol in its first and last drawing, and phenol with its anion."""

from _o2 import both, page
from _o2_11 import GREY, KEKULE, YELLOW, Ring, heading, minus, nitro, panel, same, say, tint

from chb.figlib import FULL, figure

H = 3.2
B = 0.58


@figure("o2-11-phenol-and-its-yellow-cousin", size=(FULL, H), aspect="auto", kind="structure",
        alt="Above, on a yellow ground, two drawings of the anion of 4-nitrophenol with a double arrow between them. In the first the upper oxygen atom has the minus. In the second this oxygen atom has a double bond to the ring, and both oxygen atoms of the nitro group have a minus. "
            "Below, on white, phenol and its anion: no colour.")
def cousin(c):
    page(c, FULL, H)
    panel(c, 0.1, 3.15, 13.36, 8.05, GREY, tint(YELLOW, 0.55), 0.9)
    r = Ring(c, 2.6, 5.9, B, KEKULE)
    minus(c, r.guest(1, "O") + (0.3, 0.14))
    nitro(c, r, 4)
    same(c, 4.75, 5.9, 0.7)
    r = Ring(c, 6.9, 5.9, B, ((2, 3), (5, 6)))
    r.guest(1, "O", double=True)
    nitro(c, r, 4, "taken")
    heading(c, 11.0, 6.5, "yellow")
    say(c, 11.0, 5.95, "it takes light at 405 nm")
    say(c, 11.0, 5.45, "the pair crosses the ring")
    panel(c, 0.1, 0.1, 13.36, 2.95, GREY, "white", 0.9)
    r = Ring(c, 2.6, 1.15, B)
    r.guest(1, "OH")
    both(c, (4.4, 1.15), 0.7)
    r = Ring(c, 6.9, 1.15, B)
    minus(c, r.guest(1, "O") + (0.3, 0.14))
    heading(c, 11.0, 1.75, "no colour")
    say(c, 11.0, 1.2, "there is no taker opposite")
