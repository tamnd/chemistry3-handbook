"""F7, Chapter 2, fig:knd-lines. A line with two different ends and a line with two equal ends."""

import math

from _f7 import INVERSION, MIRROR, TURN, page
from _f7_02 import box_name, made, read, show

from chb.figlib import FULL, figure


@figure("f7-02-line-molecules", size=(FULL, 2.5), kind="molecule-3d",
        alt="Left: hydrogen chloride upright on a blue line with a bent arrow around it, and one of the orange planes that contain the line. Right: carbon dioxide with the same, and in addition an orange plane across the middle, a purple ring as centre, and a blue half-turn axis across.")
def two(c):
    page(c, FULL, 2.5)
    for k, (file, name) in enumerate((("hydrogen-chloride", "Cov"), ("carbon-dioxide", "Doh"))):
        x = 1.95 + 6.85 * k
        model = read(file, (1, 0, 0)) if k else made(["Cl", "H"], [(0, -0.4, 0), (0, 0.875, 0)], [(0, 1)])        # H-Cl 1.275 angstroms
        at, half = (x, 3.3), 1.9
        parts = [("p", (1, 0, -0.3), 1.45)]
        if k:
            parts += [("p", (0, 1, 0), 1.3), ("a", (1, 0, 0.35), 2, 1.9), ("i", 0.01, (0, 1, 0))]
        show(c, model, (24, 20, 0.92, at), parts)
        for s in (1, -1):
            c.segment((x, at[1] + s * 1.55), (x, at[1] + s * (half + 0.45)), color=TURN, width=1.4)
        c.path([(x + 0.75 * math.cos(math.radians(a)), at[1] + 2.05 + 0.16 * math.sin(math.radians(a))) for a in range(-250, 71, 8)], color=TURN, width=1.3, arrow="->")
        c.label((x + 3.25, 5.6), box_name(name), pos="center", size="large")
        rows = [("any turn", TURN), ("any mirror along", MIRROR)] + ([("a mirror across", MIRROR), ("a centre", INVERSION), ("axes across", TURN)] if k else [])
        for j, (words, color) in enumerate(rows):
            c.text((x + 3.25, 4.75 - 0.55 * j), words, size="footnotesize", color=color)
    c.segment((6.95, 0.2), (6.95, 6.1), color="light", width=0.7)
