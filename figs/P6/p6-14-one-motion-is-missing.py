"""P6, Chapter 14, fig:top-missing-motion. The motions of three atoms at the top, and the one that is not counted."""

from _p6_14 import arrow, ball, cos, ENERGY, FULL, GREY, line, page, radians, rect, sin, WAY, words

from chb.figlib import figure


@figure("p6-14-one-motion-is-missing", size=(FULL, 2.7), kind="molecule-3d",
        alt="Five small drawings of three atoms in a row with arrows: flying, turning, bending, shaking of the two outer atoms, and "
        "in a red frame the middle atom that goes from one partner to the other. The first four are counted, the last is the "
        "traffic.")
def f(c):
    page(c, FULL, 2.7)
    names = ("flying", "turning", "bending", "shaking", "over the line")
    for i, name in enumerate(names):
        x, y, r = 1.45 + 2.62 * i, 3.6, 0.28
        color = ENERGY if i == 4 else WAY
        rect(c, x - 1.2, 1.9, x + 1.2, 5.3, color=color, width=2.0 if i == 4 else 0.7)
        places3 = [(x - 0.72, y), (x, y), (x + 0.72, y)]
        c.segment((x - 0.72, y), (x + 0.72, y), color=GREY, width=1.0, dash="dashed")
        for q in places3:
            ball(c, *q, r, color=GREY)
        if name == "flying":
            arrow(c, (x - 0.5, y + 0.6), (x + 0.5, y + 1.2), color=color, width=1.8)
        elif name == "turning":
            for a in (20, 200):
                arc = [radians(a + j) for j in range(0, 81, 5)]
                c.path([(x + 1.03 * cos(j), y + 1.03 * sin(j)) for j in arc], color=color, width=1.6, arrow="->")
        elif name == "bending":
            arrow(c, (x, y + 0.33), (x, y + 1.05), color=color, width=1.8)
            for s in (-0.72, 0.72):
                arrow(c, (x + s, y - 0.33), (x + s, y - 1.05), color=color, width=1.8)
        elif name == "shaking":
            for s in (-1, 1):
                arrow(c, (x + 0.72 * s, y + 0.45), (x + 1.12 * s, y + 0.45), color=color, width=1.8)
        else:
            arrow(c, (x - 0.4, y + 0.6), (x + 0.5, y + 0.6), color=color, width=2.0)
            line(c, (x, y - 1.0), (x, y - 0.35), width=2.0)
        words(c, x, 5.75, name, color=color)
    c.segment((0.25, 1.55), (10.55, 1.55), color=WAY, width=1.2)
    words(c, 5.4, 1.05, "in $q^\\ddagger$: all the motions with states of their own", color=WAY)
    words(c, 11.93, 1.05, "the traffic", color=ENERGY)
