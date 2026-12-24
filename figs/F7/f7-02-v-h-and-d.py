"""F7, Chapter 2, fig:knd-v-h-d. The three kinds of mirrors around a four-fold axis, from the top and from the side."""

import math

from _f7 import MIRROR, mark, page
from _f7_02 import made, ring, show

from chb.figlib import WIDE, elements, figure


@figure("f7-02-v-h-and-d", size=(WIDE, 2.4), kind="drawing",
        alt="Left: a square of four atoms from the top, with a blue square in the middle for the axis. Two broken orange lines run through the atoms and carry the letter v. Two more run between the atoms and carry the letter d. Right: the same square from the side. The orange plane that contains the four atoms carries the letter h.")
def kinds(c):
    page(c, WIDE, 2.4)
    at = (2.75, 3.2)
    for a, words, r in ((90, "v", 2.25), (0, "v", 2.25), (45, "d", 2.25), (135, "d", 2.25)):
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        c.segment((at[0] - r * u[0], at[1] - r * u[1]), (at[0] + r * u[0], at[1] + r * u[1]), color=MIRROR, width=1.4 if words == "v" else 1.0, dash="dashed")
        c.label((at[0] + (r + 0.25) * u[0], at[1] + (r + 0.25) * u[1]), r"\sigma_\mathrm{" + words + "}", pos="center", color=MIRROR)
    for k in range(4):
        elements.atom(c, (at[0] + 1.45 * math.cos(math.pi * k / 2), at[1] + 1.45 * math.sin(math.pi * k / 2)), "F", 0.32)
    mark(c, at, 4, 0.24)
    c.text((at[0], 0.3), "from the top", size="footnotesize")
    c.segment((5.75, 0.2), (5.75, 5.8), color="light", width=0.7)
    x = 8.25
    show(c, made("FFFF", ring(4, 1.95), []), (28, 22, 0.75, (x, 3.2)), [("a", (0, 1, 0), 4, 2.2), ("p", (0, 1, 0), 2.35)])
    c.label((x + 1.75, 2.0), r"\sigma_\mathrm{h}", pos="center", color=MIRROR)
    c.text((x, 0.3), "from the side", size="footnotesize")
