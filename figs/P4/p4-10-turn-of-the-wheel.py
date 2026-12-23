"""P4, Chapter 10, fig:whl-turn. One turn of the wheel of hydrogen and bromine, with what goes in and what comes out."""

from _p4_10 import FORMED, FULL, USED, gas, lines, page, pt, ring, way

from chb.figlib import figure

COLOURS = "real"
P, R = (6.73, 3.75), 1.9
pt.conserved({"Br": 1, "H2": 1, "Br2": 1}, {"HBr": 2, "Br": 1})


@figure("p4-10-turn-of-the-wheel", size=(FULL, 2.95), aspect="auto", kind="mechanism",
        alt="A wheel with a bromine atom at the top and a hydrogen atom at the bottom. On the right, on the way down, a hydrogen molecule goes "
            "in and a hydrogen bromide comes out. On the left, on the way up, a bromine molecule goes in and a second hydrogen bromide comes "
            "out. The bromine atom is back at the top.")
def turn(c):
    page(c, FULL, 2.95)
    ring(c, P, R, 66, -66)
    ring(c, P, R, -114, -246)
    gas(c, P[0], P[1] + R, "Br", r=0.4)
    gas(c, P[0], P[1] - R, "H", r=0.4)
    lines(c, P[0], P[1] + 0.2, "one turn", "one carrier")
    for s, into, out, step in ((1, "H2", "HBr", "step 2"), (-1, "Br2", "HBr", "step 3")):
        x = P[0] + s * R
        for y, what, colour, comes, words in ((0.95 * s, into, USED, True, "goes in"), (-0.95 * s, out, FORMED, False, "comes out")):
            far, near = (x + s * 1.35, P[1] + y), (x + s * 0.12, P[1] + 0.42 * y)
            way(c, *((far, near) if comes else (near, far)), color=colour, width=1.3)
            gas(c, x + s * 1.95, P[1] + y, what, r=0.36)
            c.text((x + s * 2.8, P[1] + y), words, pos="right" if s > 0 else "left", gap=0, color=colour)
        c.text((x + s * 0.45, P[1] - 0.02), step, pos="right" if s > 0 else "left", gap=0, color="muted")
    c.text((P[0] + 0.95, P[1] + R + 0.3), "before the turn and after it", pos="right", gap=0, color="muted")
