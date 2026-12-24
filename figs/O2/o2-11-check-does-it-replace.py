"""O2, Chapter 11, fig:dzn-check-replace. Five rings for the check question."""

from _o2 import page
from _o2_11 import Ring, bond, group, line, nitro, tag

from chb.figlib import FULL, figure

H = 1.95
B = 0.55


@figure("o2-11-check-does-it-replace", size=(FULL, H), aspect="auto", kind="structure",
        alt="Five rings. A: fluorine at the top and a nitro group opposite. B: chlorine at the top and a nitro group two places away. C: bromine at the top and a nitro group beside it. D: chlorine and no other guest. E: iodine at the top and a group C(=O)CH3 opposite.")
def rings(c):
    page(c, FULL, H)
    y = 2.75
    for n, (letter, x, guest, place) in enumerate((("A", 1.35, "F", 4), ("B", 4.0, "Cl", 3), ("C", 6.75, "Br", 2), ("D", 9.75, "Cl", None), ("E", 12.0, "I", None))):
        r = Ring(c, x, y, B)
        r.guest(1, guest)
        tag(c, letter, x - 0.95, 4.55)
        if place:
            nitro(c, r, place)
        elif letter == "E":
            q = r.out(4)
            line(c, r[4], q, q + B * r.unit(3))
            o = q + B * r.unit(5)
            bond(c, q, o, 2, first=0)
            group(c, o, "O")
