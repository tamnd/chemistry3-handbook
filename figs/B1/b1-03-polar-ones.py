"""B1, Chapter 3, fig:ami-polar. The seven polar side chains, each with one hydrogen bond to a molecule of water."""

import math

from _b1 import STRUT, page
from _b1_03 import WORDS, amino

from chb.figlib import FULL, figure

# name: the place of the α carbon, the atom of the side chain with the bond, its direction, and whether the side chain gives the hydrogen
ROWS = {
    "Ser": (0.9, 5.25, 2, 30, True), "Thr": (4.35, 5.25, 3, 30, True), "Asn": (7.35, 5.25, 4, -30, True), "Gln": (10.65, 5.25, 4, 90, False),
    "Cys": (1.2, 1.1, 2, 30, True), "Tyr": (4.55, 1.1, 8, 30, True), "His": (9.6, 1.1, 5, 66, True),
}
WATER = "#1F6FA8"


@figure("b1-03-polar-ones", size=(FULL, 3.4), kind="structure",
        alt="The seven polar side chains: serine and threonine with OH, asparagine and glutamine with CO and NH2, cysteine with SH, tyrosine "
            "with a ring and OH, and histidine with a ring that has NH and N. From each one a dotted line goes to a molecule of water. An "
            "arrow beside it points from the side that gives the hydrogen. Only in the drawing of glutamine does the water give it.")
def draw(c):
    page(c, FULL, 3.4)
    for n, (x, y, k, angle, gives) in ROWS.items():
        at = amino(c, n, x, y, b=0.6, common=False, width=1.2)
        shift = 0.42 if gives and angle == 30 else 0.0               # the H of OH, SH and NH2 is to the right of its atom
        p = (at[k][0] + shift, at[k][1])
        if n == "Asn":
            p = (at[k][0] + 0.45, at[k][1])
        if n == "His":
            p = (at[k][0] + 0.32, at[k][1])
        u = (math.cos(math.radians(angle)), math.sin(math.radians(angle)))
        a, b = [(p[0] + d * u[0], p[1] + d * u[1]) for d in (0.2, 0.85)]
        q = (p[0] + 1.03 * u[0], p[1] + 1.03 * u[1])
        c.segment(a, b, color=WATER, width=1.5, dash="dotted")
        c.label((q[0] - 0.112, q[1]), r"\mathrm{OH_2}" if gives else r"\mathrm{HOH}", pos="right", color=WATER, gap=0)
        s = 0.17
        i, j = ((a, b) if gives else (b, a))
        c.arrow((i[0] - s * u[1], i[1] + s * u[0]), (j[0] - s * u[1], j[1] + s * u[0]), color="muted", width=0.9)
        c.text((x + (0.6 if n not in ("Tyr", "His") else 1.0), y - 0.5), STRUT + WORDS[n])
