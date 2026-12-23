"""S14, Chapter 1, fig:tie-three-places. Which way the curve goes down says which way the atoms are drawn."""

from _s14_01 import MARK, PULL, PUSH, hydrogen, page, tint, two_atoms, well

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("s14-01-three-places-on-the-curve", size=(FULL, 2.3), kind="graph",
        alt="The curve of two hydrogen atoms cut into three pieces. To the left of the lowest point the ground goes down to the right, and the "
            "atoms push each other apart. At the lowest point there is no push and no pull. To the right the ground goes down to the left, and the atoms pull "
            "each other together.")
def places(c):
    page(c, FULL, 2.3)
    cases = ((38, 66, PUSH, "too near", "they push", -0.5, 52), (68, 82, MARK, "lowest", "neither", 0, 74), (90, 260, PULL, "too far", "they pull", 0.55, 150))
    for k, (d0, d1, colour, head, words, force, d) in enumerate(cases):
        x = 0.25 + 4.5 * k
        f = ph.Frame(c, (0, 260), (-5.2, 1), box=(x, 0.95, x + 3.9, 3.65))
        c.path([f(0, -5.2), f(260, -5.2)], color="ink", width=0.7, arrow="->")
        c.path([f(0, -5.2), f(0, 1)], color="ink", width=0.7, arrow="->")
        well(f, hydrogen, 36, 260, colour=tint("#6B7280", 0.35))
        f.curve(hydrogen, max(d0, 38), d1, color=colour, width=2.6)
        c.circle(f(d, hydrogen(d)), 0.13, color="white", fill=colour, width=0.6)
        if force:
            s = 1 if force < 0 else -1
            p = f(d + 20, hydrogen(d) + (1.1 if s > 0 else 1.2)) if s < 0 else f(d + 14, hydrogen(d) + 0.4)
            c.arrow(p, (p[0] + s * 0.6 * (1 if s < 0 else 0.55), p[1] - (0.42 if s < 0 else 0.75)), color=colour, width=1.5)
        two_atoms(c, x + 2.85, 4.85, d, symbols=None, scale=0.0095, force=force)
        c.text((x, 4.85), head, pos="right", gap=0, color=colour)
        c.text((x + 1.95, 0.45), words, pos="center", color=colour)
