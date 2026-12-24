"""O2, Chapter 11, fig:dzn-problem-ions. Three drawings of students: one is right, one is impossible, one has five bonds at nitrogen."""

from _o2 import page
from _o2_11 import IN, OUT, Ring, ion, nitro, tag

from chb.figlib import FULL, figure

H = 2.15
B = 0.62


@figure("o2-11-problem-three-ions", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three drawings of a ring with OCH3 and F on the upper carbon atom and a nitro group on the lower one. A: double bonds on the left and right side, and a minus on the carbon atom with the nitro group. B: one double bond on the left, and a minus two places from the upper atom. C: double bonds on the left and right side, a double bond from the ring to nitrogen, one N=O and one N-O with a minus.")
def ions(c):
    page(c, FULL, H)
    middle = ion(1)[1][1]
    for n, letter in enumerate("ABC"):
        x = 2.4 + 4.4 * n
        tag(c, letter, x - 1.75, 5.1)
        r = Ring(c, x, 3.05, B, ((5, 6),) if letter == "B" else middle)
        r.two(1, "OCH3", "F", (IN, OUT), spread=35)
        nitro(c, r, 4, "wrong" if letter == "C" else "plain")
        if letter == "A":
            r.minus_in(4)
        if letter == "B":
            r.minus(3)
