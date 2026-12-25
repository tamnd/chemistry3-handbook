"""O2, Chapter 11, fig:dzn-check-side. Five changes: the start and the partner."""

from _o2 import page
from _o2_11 import GREY, Ring, arrow, group, heading, line, at_angle, nitro, tag

from chb.figlib import FULL, figure

H = 3.3
B = 0.5


@figure("o2-11-check-side-or-ring", size=(FULL, H), aspect="auto", kind="structure",
        alt="Five starts, each with an arrow to a question mark. A: a ring with a chain of two carbon atoms, and a strong oxidant. B: a ring with fluorine and a nitro group opposite, and methoxide. C: a ring with a carbon atom that has three methyl groups, and a strong oxidant. D: a ring without a guest, and hydrogen with nickel. E: a ring with OCH3, and bromine.")
def five(c):
    page(c, FULL, H)
    for n, letter in enumerate("ABCDE"):
        x0, y = (0.2, 7.3 - 2.95 * n) if n < 3 else (7.2, 7.3 - 2.95 * (n - 3))
        tag(c, letter, x0 + 0.15, y + 0.75)
        r = Ring(c, x0 + (2.05 if letter == "B" else 1.15), y, B, turn=-90)
        if letter in "AC":
            k = r.out(1)
            line(c, r[1], k)
            if letter == "A":
                line(c, k, k + 0.55 * at_angle(-60))
            else:
                for a in (90, 0, -90):
                    line(c, k, k + 0.5 * at_angle(a))
        if letter == "B":
            r.guest(1, "F")
            nitro(c, r, 4)
        if letter == "E":
            r.guest(1, "OCH3")
        words = {"A": "strong oxidant", "B": r"CH$_3$O$^-$", "C": "strong oxidant", "D": r"H$_2$ and Ni", "E": r"Br$_2$"}[letter]
        arrow(c, (x0 + 3.35, y), (x0 + 5.35, y), words)
        heading(c, x0 + 5.75, y, "?", GREY)
