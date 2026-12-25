"""O2, Chapter 13, fig:sug-locked. β-Glucose with an open door, and methyl β-glucoside with a locked one."""

from _o2_13 import BETA, CENTRE, OUT, Chair, lock, page, panel, say

from chb.figlib import FULL, figure

H = 2.1


@figure("o2-13-locked-c1", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two chairs of glucose. The left one has OH at carbon 1 and an open lock beside it. The right one has OCH3 at carbon 1, in brown, and a closed lock. All other groups are the same.")
def locked(c):
    page(c, FULL, H)
    for x, change, ink, closed, name, words in ((3.4, None, BETA, False, "β-glucose", "the ring can open"),
                                                (10.05, {1: ("OCH3", "")}, OUT, True, "methyl β-glucoside", "the ring cannot open in water")):
        panel(c, x - 3.25, 0.05, x + 3.25, 5.28)
        r = Chair(c, x - 0.25, 2.95, "glc", "b", 1.12, change=change, colours={1: ink})
        lock(c, r[1][0] + 0.5, r[1][1] - 0.42, closed)
        say(c, x, 1.0, name)
        say(c, x, 0.48, words, OUT if closed else CENTRE)
