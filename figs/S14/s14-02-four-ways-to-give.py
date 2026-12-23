"""S14, Chapter 2, fig:giv-four-ways-to-give. Four pairs of elements with their outer electrons only."""

from _s14_02 import STRUT, electron, on, page, ring

from chb.figlib import FULL, figure

Q = 0.66
OUT = "#B45309"


def outer(c, x, y, name, full=(), leave=(), free=()):
    """An atom with its outer ring: electrons that stay, electrons that leave, and free places."""
    c.label((x, y), rf"\mathrm{{{name}}}", pos="center")
    ring(c, x, y, Q)
    for a in full:
        electron(c, *on(x, y, Q, a), 0.09)
    for a in leave:
        electron(c, *on(x, y, Q, a), 0.09, ring=OUT)
    for a in free:
        c.circle(on(x, y, Q, a), 0.1, color=OUT, fill="white", width=0.9, dash="dashed")


def move(c, p, q):
    c.arrow(p, q, color=OUT, width=1.4)


@figure("s14-02-four-ways-to-give", size=(FULL, 2.35), kind="particles",
        alt="Four pictures with the outer rings of atoms, and arrows for the electrons that move. Sodium gives one electron to chlorine. Magnesium gives "
            "two to oxygen. Calcium gives one to each of two fluorine atoms. Two potassium atoms give one each to one oxygen atom.")
def four_ways_to_give(c):
    page(c, FULL, 2.35)
    seven = [101, 79, 11, -11, -79, -101]
    # sodium and chlorine
    x, y = 1.9, 4.75
    outer(c, x, y, "Na", leave=[0])
    outer(c, x + 2.6, y, "Cl", full=[*seven, 168], free=[192])
    move(c, (x + Q + 0.17, y), (x + 2.6 - Q - 0.17, y - 0.12))
    c.text((x + 1.3, 3.55), STRUT + "one leaves, one arrives")
    # magnesium and oxygen
    x = 8.7
    outer(c, x, y, "Mg", leave=[30, -30])
    outer(c, x + 2.6, y, "O", full=seven, free=[150, 210])
    for s in (1, -1):
        move(c, (x + 0.75, y + 0.33 * s), (x + 1.85, y + 0.33 * s))
    c.text((x + 1.3, 3.55), STRUT + "two leave, two arrive")
    # calcium and two fluorine atoms
    x, y = 3.2, 1.75
    outer(c, x, y, "Ca", leave=[0, 180])
    outer(c, x + 2.35, y, "F", full=[*seven, 168], free=[192])
    outer(c, x - 2.35, y, "F", full=[101, 79, 169, 191, -79, -101, 12], free=[-12])
    move(c, (x + Q + 0.17, y), (x + 2.35 - Q - 0.17, y - 0.12))
    move(c, (x - Q - 0.17, y), (x - 2.35 + Q + 0.17, y - 0.12))
    c.text((x, 0.55), STRUT + "two leave, and each F takes one")
    # two potassium atoms and oxygen
    x = 10.0
    outer(c, x, y, "O", full=[118, 90, 62, -62, -90, -118], free=[0, 180])
    outer(c, x - 2.35, y, "K", leave=[0])
    outer(c, x + 2.35, y, "K", leave=[180])
    move(c, (x - 2.35 + Q + 0.17, y), (x - Q - 0.12, y))
    move(c, (x + 2.35 - Q - 0.17, y), (x + Q + 0.12, y))
    c.text((x, 0.55), STRUT + "each K gives one, and O takes two")
    c.segment((6.6, 0.3), (6.6, 5.7), color="light", width=0.8)
    c.segment((0.2, 2.95), (13.2, 2.95), color="light", width=0.8)

