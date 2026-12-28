"""T6, Chapter 7, section 1. Three clocks: that of the pump, that of one molecule, and the mean of all."""

from _t6 import page, panel, words
from _t6_07 import FULL, clock, figure

H = 2.5
SOME = (0.08, 0.17, 0.3, 0.45, 0.7, 1.3)                                       # rounds of a minute, invented, and their mean is one half
assert abs(sum(SOME) / len(SOME) - 0.5) < 1e-9


@figure("t6-07-three-clocks", size=(FULL, H), kind="drawing",
        alt="Three cards. The clock of the pump: volume over flow gives the space time tau, one number for the vessel. The clock of one molecule: it starts at the inlet and stops at the outlet, and it differs from molecule to molecule. The mean: six small clocks with six times, and their mean is t bar.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 6.2, "the pump")
    clock(c, 2.25, 4.2, 0.95, 0.5)
    words(c, 2.25, 2.55, r"$\tau = V/\dot V$")
    words(c, 2.25, 1.1, ["one number", "for the vessel,", "from two meters"])
    panel(c, 4.55, 0.1, 8.95, 6.2, "one molecule")
    clock(c, 6.75, 4.2, 0.95, 0.17, colour="#6D28D9")
    words(c, 6.75, 2.55, "$t$")
    words(c, 6.75, 1.1, ["starts at the inlet,", "stops at the outlet;", "all are different"])
    panel(c, 9.1, 0.1, 13.35, 6.2, "the mean of all")
    for k, t in enumerate(SOME):
        clock(c, 10.05 + 1.17 * (k % 3), 4.75 - 1.1 * (k // 3), 0.45, min(t, 0.97) if t < 1 else 0.3, colour="#6D28D9")
        if t > 1:
            words(c, 10.05 + 1.17 * (k % 3) + 0.52, 4.75 - 1.1 * (k // 3) + 0.42, "+1", colour="mutedtext")
    words(c, 11.2, 2.55, r"$\bar t$")
    words(c, 11.2, 1.1, ["one number, too,", "but it comes", "from the molecules"])

