"""M1, Chapter 10: sulfur relay."""

from _m1_10 import RADICAL, letter, page, scheme, way, words

from chb.figlib import FULL, figure


H = 2.7


@figure("m1-10-sulfur-relay", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="First row: a growing chain 1 with one electron adds to the sulfur end of a sleeping chain 2, with three half arrows. Second row: the radical in the middle, with a sulfur atom on each side "
            "and the group Z, and three half arrows that let chain 2 go. Then chain 1 sleeps and chain 2 has the electron.")
def relay(c):
    page(c, FULL, H)
    name, b = "two-chains-and-a-sulfur-relay", 0.77
    _, at = scheme(c, name, 1, 1.0, 5.15, bond=b, rest=(1, 12), glow=(3,))
    letter(c, at, 8, 6, "Z")
    words(c, at(1)[0] + 0.3, 6.2, "chain 1, awake", RADICAL)
    words(c, at(10)[0], 6.2, "chain 2, asleep")
    way(c, 0.25, 2.2, 0.8)
    e, at = scheme(c, name, 2, 1.45, 2.0, bond=b, rest=(1, 12), glow=(6,))
    letter(c, at, 8, 6, "Z")
    words(c, (e.box[0] + e.box[2]) / 2, 0.5, "for a moment: the electron in the middle", "mutedtext")
    x = way(c, e.box[2] + 0.2, 2.2, 0.7)
    _, at = scheme(c, name, 3, x + 0.3, 2.0, bond=b, rest=(1, 12), glow=(10,))
    letter(c, at, 8, 6, "Z")
    words(c, at(3)[0] + 0.1, 0.5, "chain 1, asleep")
    words(c, at(10)[0], 0.5, "chain 2, awake", RADICAL)
