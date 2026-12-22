"""P1, Chapter 12, fig:mag-model-chooser. Four pictures of a molecule against six questions."""

import math

from _p1_12 import MARK

from chb.figlib import FULL, figure, tint

MODELS = ("dots", "groups", "hybrids", "molecular\norbitals")
ROWS = (("Who is bound to whom?", (2, 0, 1, 1)),
        ("What are the angles?", (0, 2, 1, 1)),
        ("Which bond can turn?", (1, 0, 2, 2)),
        ("Does a magnet pull?", (1, 0, 0, 2)),
        ("What frees an electron?", (0, 0, 1, 2)),
        ("Does an ion have a shorter bond?", (0, 0, 0, 2)))
assert all(2 in marks for _, marks in ROWS)
assert all(any(marks[i] == 2 for _, marks in ROWS) and any(marks[i] < 2 for _, marks in ROWS) for i in range(4))


@figure("p1-12-model-chooser", size=(FULL, 2.9), kind="drawing",
        alt="A table with six questions and four pictures: dots, groups, hybrids and molecular orbitals. Dots answer who is "
            "bound to whom, groups answer the angles, hybrids and molecular orbitals answer which bond can turn, and only "
            "molecular orbitals answer the magnet, the energy that frees an electron and the length of an ion. For the magnet the "
            "dots have half a dot.")
def chooser(c):
    c.fixed = 1.0
    x0, dx, dy, r = 6.9, 1.75, 0.88, 0.2
    for i, name in enumerate(MODELS):
        for j, part in enumerate(reversed(name.split("\n"))):
            lift = {"dots": 0.0, "groups": -0.07, "hybrids": -0.03}.get(part, 0.0)  # the text is centred on its ink; this puts all on one line
            c.text((x0 + i * dx, 0.62 + 0.42 * j + lift), part, pos="center")
    for n, (question, marks) in enumerate(ROWS):
        y = -n * dy
        if n % 2 == 0:
            c.polygon([(-0.2, y - dy / 2), (x0 + 3 * dx + 0.85, y - dy / 2), (x0 + 3 * dx + 0.85, y + dy / 2), (-0.2, y + dy / 2)],
                      fill=tint(MARK, 0.9), color=None)
        c.text((0, y), question, pos="right", gap=0)
        for i, m in enumerate(marks):
            p = (x0 + i * dx, y)
            c.circle(p, r, fill=MARK if m == 2 else "white", color=MARK, width=1.0)
            if m == 1:
                c.path([(p[0] + r * math.cos(math.radians(a)), p[1] + r * math.sin(math.radians(a))) for a in range(90, 271, 6)],
                       closed=True, fill=MARK, color=MARK, width=0.4)
