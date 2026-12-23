"""S14, Chapter 12, fig:des-both-kinds-in-one. Ammonium chloride: shared pairs inside one ion, and the pull of charges between ions."""

import math

from _s14 import SHARED
from _s14_12 import MINUS, PLUS, page, tint

from chb.figlib import WIDE, figure


def ammonium(c, x, y, r, big=False):
    c.circle((x, y), r, color=PLUS, fill=tint(PLUS, 0.86), width=1.0)
    for k in range(4):
        a = math.radians(45 + 90 * k)
        q = (x + 0.62 * r * math.cos(a), y + 0.62 * r * math.sin(a))
        c.segment((x + 0.2 * r * math.cos(a), y + 0.2 * r * math.sin(a)), (x + (0.46 if big else 0.6) * r * math.cos(a), y + (0.46 if big else 0.6) * r * math.sin(a)),
                  color=SHARED, width=2.0 if big else 1.4)
        if big:
            c.label(q, r"\mathrm{H}", pos="center")
        else:
            c.circle(q, 0.07, color=SHARED, fill="white", width=0.8)
    if big:
        c.label((x, y), r"\mathrm{N}", pos="center")
        c.label((x + 0.75 * r, y + 0.75 * r), "+", pos="above right", gap=1, color=PLUS)
    else:
        c.circle((x, y), 0.09, color=SHARED, fill=SHARED, width=0.8)


@figure("s14-12-both-kinds-in-one", size=(WIDE, 1.95), kind="particles",
        alt="Left, a layer of a crystal: round groups with a plus charge and chloride ions stand in turn. Right, one group enlarged: a nitrogen atom with four hydrogen atoms, "
            "joined by four shared pairs, with one plus charge for the whole group.")
def both(c):
    page(c, WIDE, 1.95)
    for i in range(3):
        for j in range(4):
            x, y = 0.75 + 1.22 * j, 4.2 - 1.22 * i
            if (i + j) % 2 == 0:
                ammonium(c, x, y, 0.5)
            else:
                c.circle((x, y), 0.6, color="white", fill=MINUS, width=0.5)
                c.label((x, y), r"\mathrm{Cl^-}", pos="center", color="white")
    ammonium(c, 8.35, 2.98, 1.35, big=True)
    c.text((2.55, 0.5), r"\strut between them: charges pull", pos="center", size="footnotesize", color=MINUS)
    c.text((8.35, 0.5), r"\strut inside: four shared pairs", pos="center", size="footnotesize", color=SHARED)
