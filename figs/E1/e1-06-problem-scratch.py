"""E1, Chapter 6, fig:pan-problem-scratch. The ground of a fresh scratch with three molecules of oxygen above it, and an empty place."""

from _e1 import page
from _e1_06 import oxygen, quad
from _e1_06_scratch import CHROME, IRON, OXYGEN, R, atom, ground, old_skin

from chb.figlib import FULL, figure


@figure("e1-06-problem-scratch", size=(FULL, 2.0), kind="particles",
        alt="Left the ground of a scratch in stainless steel. The upper row has twelve atoms, four of them purple chromium atoms, and the old skin lies only at both ends. "
            "Three molecules of oxygen come from above. Right an empty frame for a drawing with the words the next moment.")
def scratch(c):
    page(c, FULL, 2.0)
    x, y = 0.6, 2.1
    ground(c, x, y)
    old_skin(c, x, y)
    for p, t in (((1.7, 3.55), 20), ((2.9, 3.95), 100), ((4.1, 3.5), 150)):
        oxygen(c, p, t, 0.17)
        c.arrow((p[0], p[1] - 0.42), (p[0], p[1] - 0.85), color=OXYGEN, width=0.9)
    c.text((3.0, 4.7), "now", pos="center")
    quad(c, 7.4, 0.75, 13.0, 4.35, color="mutedtext", width=0.9, dash="dashed")
    c.text((10.2, 4.7), "the next moment", pos="center")
    for a, colour, name in ((0.55, IRON, "iron"), (2.1, CHROME, "chromium"), (4.3, OXYGEN, "oxygen")):
        atom(c, (a, 0.3), 0.7 * R, colour)
        c.text((a + 0.25, 0.3), name, pos="right", gap=0)
