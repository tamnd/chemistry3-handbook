"""F7, Chapter 2, fig:knd-axes-across-bf3. Boron trifluoride with its main axis and the three axes across, from the side and from the top."""

import math

from _f7 import TURN, mark, page
from _f7_02 import fits, half_turn, read, show

from chb.figlib import FULL, elements, figure


@figure("f7-02-axes-across-bf3", size=(FULL, 2.4), kind="molecule-3d",
        alt="Left: flat boron trifluoride seen at a slant, with an upright blue axis of order 3 and three blue half-turn axes in the plane of the molecule. Right: the same from the top. Each half-turn axis goes in at a fluorine atom and comes out between the two others. Neighbours stand at 60 degrees.")
def both(c):
    page(c, FULL, 2.4)
    model = read("boron-trifluoride")
    ways = [p for p in model[1][1:]]
    assert all(fits(model[1], half_turn(w)) for w in ways) and all(abs(w[1]) < 0.01 for w in ways)
    show(c, model, (18, 30, 1.05, (3.6, 3.0)), [("a", (0, 1, 0), 3, 1.9), *[("a", w, 2, 2.3) for w in ways]])
    c.text((3.6, 0.35), "from the side", size="footnotesize")
    c.segment((7.1, 0.2), (7.1, 5.9), color="light", width=0.7)
    at, r = (10.2, 3.1), 1.5
    for k in range(3):
        a = math.radians(90 + 120 * k)
        u = (math.cos(a), math.sin(a))
        c.segment((at[0] - 1.45 * r * u[0], at[1] - 1.45 * r * u[1]), (at[0] + 1.45 * r * u[0], at[1] + 1.45 * r * u[1]), color=TURN, width=1.3)
        mark(c, (at[0] + (1.45 * r + 0.16) * u[0], at[1] + (1.45 * r + 0.16) * u[1]), 2)
        c.segment(at, (at[0] + r * u[0], at[1] + r * u[1]), width=2.2)
        elements.atom(c, (at[0] + r * u[0], at[1] + r * u[1]), "F", 0.34)
    elements.atom(c, at, "B", 0.42, "none")
    mark(c, at, 3, 0.22)
    c.arc(at, 1.9, 30, 90, color="muted", width=1.0)
    c.label((at[0] + 2.2 * math.cos(math.radians(60)) + 0.1, at[1] + 2.2 * math.sin(math.radians(60))), r"60^\circ", pos="center")
    c.text((at[0], 0.35), "from the top", size="footnotesize")
