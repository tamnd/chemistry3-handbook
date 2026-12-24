"""O2, Chapter 12, fig:amn-packet. An invented packet, and what its two words say."""

from _o2_12 import FLESH, PAIR, PROTON, RIGHT, WATER, charge, page, panel, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 2.3


@figure("o2-12-packet-says-hydrochloride", size=(FULL, H), aspect="auto", kind="story",
        alt="Left, a small box of tablets with the words Name of the amine and hydrochloride. An arrow from the first word goes to an amine, drawn as a round body with N. An arrow from the second word goes "
            "to a proton with a plus on this body and to a chloride ion with a minus beside it.")
def packet(c):
    page(c, FULL, H)
    c.polygon([(0.3, 0.9), (5.5, 0.9), (5.5, 3.9), (0.3, 3.9)], color="ink", width=1.2, fill="white")
    c.polygon([(0.3, 3.9), (0.95, 4.6), (6.15, 4.6), (5.5, 3.9)], color="ink", width=1.2, fill=tint(WATER, 0.88), layer=FILL)
    c.polygon([(5.5, 0.9), (6.15, 1.6), (6.15, 4.6), (5.5, 3.9)], color="ink", width=1.2, fill=tint(WATER, 0.7), layer=FILL)
    c.polygon([(0.3, 0.9), (5.5, 0.9), (5.5, 1.35), (0.3, 1.35)], color=None, fill=tint(RIGHT, 0.6), layer=FILL)
    words(c, 0.7, 3.0, "Name of the amine", PAIR, pos="right")
    words(c, 0.7, 2.25, "hydrochloride", PROTON, pos="right")
    words(c, 0.7, 5.2, "invented", "muted", pos="right")
    panel(c, 7.5, 1.35, 13.2, 4.4, "muted", 0.97)
    x, y = 9.4, 2.75
    c.circle((x, y), 0.62, color=PAIR, width=1.0, fill=tint(PAIR, 0.8))
    words(c, x, y, r"$\mathrm{N}$", PAIR)
    c.circle((x + 0.62, y + 0.62), 0.33, color=PROTON, width=1.0, fill=tint(PROTON, 0.75))
    words(c, x + 0.62, y + 0.62, r"$\mathrm{H}$", PROTON)
    charge(c, x + 1.1, y + 0.98, "+", PROTON, 0.17)
    c.circle((11.75, y), 0.5, color=FLESH, width=1.0, fill=tint(FLESH, 0.82))
    words(c, 11.75, y, r"$\mathrm{Cl}$", FLESH)
    charge(c, 12.3, y + 0.5, "-", FLESH, 0.17)
    c.path([(4.05, 2.95), (8.68, 2.95)], color=PAIR, width=1.2, arrow="->")
    c.path([(3.2, 2.2), (6.9, 2.2), (6.9, 4.85), (10.02, 4.85), (10.02, 3.8)], color=PROTON, width=1.0, arrow="->", dash="dashed")
    c.path([(10.02, 4.85), (11.75, 4.85), (11.75, 3.35)], color=PROTON, width=1.0, arrow="->", dash="dashed")
    words(c, 10.35, 0.75, "in the packet: a salt")
