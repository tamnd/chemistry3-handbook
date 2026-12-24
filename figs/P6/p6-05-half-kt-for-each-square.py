"""P6, Chapter 5, fig:stp-squares. Seven squares in the energy of a molecule with two atoms."""

from _p6_05 import ENERGY, FULL, GREY, MANY, SMALL, WAY, arrow, card, page, spin_arrow, spring, elements, two_atoms, words

from chb.figlib import figure


@figure("p6-05-half-kt-for-each-square", size=(FULL, 3.0), kind="drawing",
        alt="Three groups. Flying: a molecule with arrows in three directions, and three squares. Turning: a molecule with two "
            "round arrows about two axes, and two squares. Shaking: two atoms on a spring, and two squares, one for the speed "
            "and one for the stretch. Each square is worth one half R; together seven halves.")
def f(c):
    page(c, FULL, 3.0)
    for x in (5.55, 9.35):
        c.segment((x, 1.2), (x, 7.3), color=GREY, width=0.5)
    words(c, 2.9, 7.1, "flying", color=WAY)
    words(c, 7.45, 7.1, "turning", color=MANY)
    words(c, 11.3, 7.1, "shaking", color=ENERGY)
    # flying: three directions
    x, y = 2.7, 5.1
    for p, s, dx, dy in (((1.35, 0), "$x$", 0.22, 0), ((0, 1.25), "$z$", 0.25, 0), ((-0.85, -0.65), "$y$", -0.2, -0.1)):
        arrow(c, (x, y), (x + p[0], y + p[1]), color=WAY, width=1.5)
        words(c, x + p[0] + dx, y + p[1] + dy, s, size=SMALL, color=WAY)
    two_atoms(c, x, y, "N", "N", turn=25, r=0.27)
    # turning: two axes across the line of the atoms
    x = 7.45
    c.segment((x, y - 1.25), (x, y + 1.25), width=0.8, dash="dashed", color=GREY)
    two_atoms(c, x, y, "N", "N", turn=0, r=0.3)
    pts = [(x + 0.42 * k, y + 1.05 + 0.13 * h) for k, h in ((-0.95, 0.35), (-0.8, -0.6), (0, -1.0), (0.8, -0.6), (1.0, 0.3))]
    c.path(pts, smooth=True, color=MANY, width=1.4, arrow="->")
    spin_arrow(c, x, y, 1.0, -65, -10, color=MANY, width=1.4)
    spin_arrow(c, x, y, 1.0, 115, 170, color=MANY, width=1.4)
    # shaking
    x = 11.3
    spring(c, (x - 0.5, y), (x + 0.5, y), turns=5, high=0.13, color=GREY)
    for k in (-1, 1):
        elements.atom(c, (x + 0.72 * k, y), "N", r=0.27)
        arrow(c, (x + 1.05 * k, y), (x + 1.55 * k, y), color=ENERGY, width=1.5)
    for x0, names, color in ((0.55, ("speed in $x$", "speed in $y$", "speed in $z$"), WAY), (5.8, ("one axis", "other axis"), MANY),
                             (9.6, ("speed", "stretch"), ENERGY)):
        for i, s in enumerate(names):
            a = x0 + 1.62 * i + (0.0 if color == WAY else 0.1)
            card(c, a, 1.75, a + 1.45, 3.15, r"$\frac12R$", color=color)
            words(c, a + 0.72, 1.35, s, size=SMALL, color=color)
    words(c, 6.75, 0.55, r"$3 + 2 + 2 = 7$ squares, and so $\frac72R$ when all are awake")
