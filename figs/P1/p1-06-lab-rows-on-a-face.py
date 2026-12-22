"""P1, Chapter 6, fig:orb-lab-rows-on-a-face. The face of the nickel crystal from above, with the rows of atoms for the
beams of davisson1927: 2.15 angstrom apart in the directions 111 and 100, half of 2.48 angstrom in the direction 110."""

import math

from _p1_06 import NEG

from chb.figlib import BACK, FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them
S = 2.48           # angstrom from one atom to the next
WIDE, NARROW = S * math.sqrt(3) / 2, S / 2
assert f"{WIDE:.2f}" == "2.15" and f"{NARROW:.2f}" == "1.24"
K = 0.34           # cm on the page for one angstrom


@figure("p1-06-lab-rows-on-a-face", size=(FULL, 2.45), kind="crystal",
        alt="The same face of a crystal two times, seen from above: round atoms in a pattern of triangles. On the left the "
            "rows of touching atoms are marked, and they are 215 picometres apart. Two arrows across them point to opposite "
            "sides. On the right the same atoms are taken in other rows, which are 124 picometres apart.")
def rows_on_a_face(c):
    for x0, gap, name in ((0.9, WIDE, "215 pm"), (8.0, NARROW, "124 pm")):
        def at(u, v):
            return (x0 + K * u, 0.75 + K * v)
        for j in range(6):
            for i in range(6 - (j % 2)):
                c.circle(at(S * (i + 0.5 * (j % 2)), WIDE * j), K * S / 2, color="#64748B", width=0.5,
                         fill=tint("#94A3B8", 0.35), layer=BACK)
        top = WIDE * 5
        if gap == WIDE:
            for j in range(6):
                c.segment(at(-1.4, WIDE * j), at(5 * S + 1.4, WIDE * j), color="ink", width=0.8)
            x = 5 * S + 2.0
            c.arrow(at(x, 2.7 * WIDE), at(x, 4.4 * WIDE), color=NEG, width=1.4)
            c.arrow(at(x, 2.3 * WIDE), at(x, 0.6 * WIDE), color=NEG, width=1.4)
            c.text(at(x, 3.6 * WIDE), "direction 1", pos="right", gap=4, size="footnotesize")
            c.text(at(x, 1.4 * WIDE), "direction 2", pos="right", gap=4, size="footnotesize")
        else:
            for i in range(11):
                c.segment(at(NARROW * i, -1.4), at(NARROW * i, top + 1.4), color="ink", width=0.8)
            c.arrow(at(S, -2.3), at(4 * S, -2.3), color=NEG, width=1.4)
            c.text(at(4 * S, -2.3), "direction 3", pos="right", gap=3, size="footnotesize")
        c.text((x0 + K * 2.5 * S, 0.75 + K * (top + 1.4)), f"rows {name} apart", pos="above", gap=4)
