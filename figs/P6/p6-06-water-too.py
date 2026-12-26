"""P6, Chapter 6, fig:oph-water. Water: half a turn exchanges the two protons."""

from _p6_06 import ENERGY, EVEN, FULL, GREY, MARK, ODD, SMALL, STORE, arrow, cos, page, radians, rect, sin, tint, words

from chb.figlib import figure

ANGLE = 104.5 / 2


def water(c, x, y, names):
    c.segment((x, y - 2.1), (x, y + 1.0), color=GREY, width=1.0, dash="dashed")
    for k, name in zip((-1, 1), names):
        p = (x + k * 1.35 * sin(radians(ANGLE)), y - 1.35 * cos(radians(ANGLE)))
        c.segment((x, y), p, color=STORE, width=3.0)
        c.circle(p, 0.36, color=STORE, width=1.0, fill="white", layer=MARK)
        words(c, *p, name)
    c.circle((x, y), 0.48, color=ODD, width=1.0, fill=tint(ODD, 0.6), layer=MARK)
    words(c, x, y, "O")


@figure("p6-06-water-too", size=(FULL, 2.7), kind="drawing",
        alt="Two pictures of a water molecule with a dashed line through the oxygen atom, between them half a turn. The protons with the "
            "letters a and b have changed places. On the right two levels, para below and ortho above, 23.8 per centimetre apart.")
def f(c):
    page(c, FULL, 2.7)
    water(c, 1.6, 4.0, "ab")
    water(c, 6.2, 4.0, "ba")
    pts = [(1.6 + 0.42 * cos(a), 5.15 + 0.13 * sin(a)) for a in (radians(150 + 6 * i) for i in range(46))]
    c.path(pts, color=STORE, width=1.3, arrow="->")
    arrow(c, (3.2, 3.6), (4.6, 3.6), color=STORE, width=1.6)
    words(c, 3.9, 4.0, "half a turn", size=SMALL, color=STORE)
    words(c, 3.9, 0.9, "The two protons have changed places.", size=SMALL, color=GREY)
    for y, s, color, n in ((1.9, "para, one state of the spins", EVEN, 1), (4.7, "ortho, three states", ODD, 3)):
        for i in range(n):
            rect(c, 9.0 + 1.2 * i, y - 0.03, 10.0 + 1.2 * i, y + 0.03, color=color, fill=color, k=0.0)
        words(c, 9.0, y + (0.4 if n == 3 else -0.4), s, pos="right", size=SMALL, color=color)
    arrow(c, (9.5, 2.05), (9.5, 4.55), color=ENERGY, width=1.6)
    words(c, 9.75, 3.45, "23.8 cm$^{-1}$, or 34 K", pos="right", color=ENERGY)
    assert round(23.8 * 1.438777) == 34
