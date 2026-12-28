"""Four wishes and five ways to a solid, in no order."""

from _m2_making import *

WISHES = (("A", "one thick rod of a solid that melts", "and stays what it is"), ("B", "one crystal of an oxide that decays", "before it melts"),
          ("C", "one crystal of a solid that hardly melts,", "but turns into a gas with a second gas"), ("D", "a fine, even powder with two metals", "mixed at the size of a nanometre"))
WAYS = ("carried by a gas", "two ground powders", "pulled from the melt", "out of a gel", "out of a flux")


@figure("m2-12-check-which-way", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="On the left four wishes. A: one thick rod of a solid that melts and stays what it is. B: one crystal of an oxide that decays before it melts. C: one crystal of a solid that hardly melts, but turns into a gas with a second gas. D: a fine, even powder with two metals mixed at the size of a nanometre. On the right five ways: carried by a gas, two ground powders, pulled from the melt, out of a gel, out of a flux.")
def which(c):
    page(c, FULL, 2.6)
    words(c, 0.3, 6.25, "wishes", "right", "mutedtext")
    words(c, 9.2, 6.25, "ways", "right", "mutedtext")
    for k, (name, a, b) in enumerate(WISHES):
        y = 5.2 - 1.42 * k
        c.rounded_rect(0.2, y - 0.6, 8.0, y + 0.6, 0.12, fill=tint(TEAL, 0.93), color=TEAL, width=1.0)
        words(c, 0.65, y, name, colour=TEAL)
        words(c, 1.15, y + 0.23, a, "right")
        words(c, 1.15, y - 0.23, b, "right")
    for k, t in enumerate(WAYS):
        y = 5.35 - 1.12 * k
        c.rounded_rect(9.1, y - 0.42, 13.25, y + 0.42, 0.12, fill=tint(AMBER, 0.93), color=AMBER, width=1.0)
        words(c, 11.17, y, t)
