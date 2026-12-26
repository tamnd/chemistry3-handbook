"""O2, Chapter 9, fig:bnz-rectangle. Benzene: two drawings of one molecule. Cyclobutadiene: two molecules, and a balance between them."""

from _o2_09 import RIGHT, WRONG, bond, both, page, panel, resonance, sticks, words

from chb.figlib import FULL, figure

H = 2.3


def box(c, x, y, wide, high, upright):
    """A ring of four with its double bonds at the short sides. upright says that these are the sides left and right."""
    p = [(x - wide / 2, y + high / 2), (x + wide / 2, y + high / 2), (x + wide / 2, y - high / 2), (x - wide / 2, y - high / 2)]
    for k in range(4):
        side = k % 2 == 1
        bond(c, p[k], p[(k + 1) % 4], 2 if side == upright else 1, (x, y), width=1.5)


@figure("o2-09-cyclobutadiene-is-a-rectangle", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left, benzene: two drawings of the same regular ring with a double-headed arrow, and the words one molecule. Right, cyclobutadiene: a wide rectangle and a tall rectangle with the "
            "arrows of a balance between them, and the words two molecules.")
def rectangle(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 6.6, 5.7, RIGHT, 0.95)
    panel(c, 6.85, 0.1, 13.35, 5.7, WRONG, 0.95)
    y = 3.4
    sticks(c, 1.6, y, 6, (0, 2, 4), bondlength=1.05, width=1.5)
    resonance(c, 2.95, y, 0.85, width=1.3)
    sticks(c, 5.15, y, 6, (1, 3, 5), bondlength=1.05, width=1.5)
    s, l = 1.2, 1.62
    box(c, 8.35, y, l, s, True)
    both(c, (9.65, y), 0.85, width=1.2)
    box(c, 11.75, y, s, l, False)
    words(c, 3.35, 1.45, "all sides equal")
    words(c, 3.35, 0.75, "one molecule, two drawings", RIGHT)
    words(c, 10.1, 1.45, "two short sides, two long ones")
    words(c, 10.1, 0.75, "two molecules", WRONG)
