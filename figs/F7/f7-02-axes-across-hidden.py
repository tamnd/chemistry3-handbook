"""F7, Chapter 2, fig:knd-axes-across-hidden. Allene with its two axes across, which touch no hydrogen atom and no bond of one."""

from _f7 import mark, page
from _f7_02 import allene, along, fits, half_turn, show

from chb.figlib import FULL, figure


@figure("f7-02-axes-across-hidden", size=(FULL, 2.6), kind="molecule-3d",
        alt="Left: allene upright, with a blue axis along the three carbon atoms and two blue half-turn axes across, through the middle carbon atom. Right: the molecule from the top. The upper hydrogen atoms are filled dots at 0 and 180 degrees, the lower ones are rings at 90 and 270 degrees. The two axes stand at 45 and 135 degrees.")
def both(c):
    page(c, FULL, 2.6)
    model = allene()
    assert all(fits(model[1], half_turn(w)) for w in ((1, 0, 1), (1, 0, -1), (0, 1, 0)))
    show(c, model, (20, 20, 0.85, (3.6, 3.25)), [("a", (0, 1, 0), 2, 2.75), ("a", (1, 0, 1), 2, 2.3), ("a", (1, 0, -1), 2, 2.3)])
    c.text((3.6, 0.35), "from the side", size="footnotesize")
    c.segment((7.1, 0.2), (7.1, 6.4), color="light", width=0.7)
    at = (10.2, 3.4)
    along(c, at, 1.3, (0, 180), (90, 270), lines=(45, 135), ends=1.5)
    mark(c, at, 2, 0.2)
    for x, y, words in ((1.85, 0, "0"), (0, 1.75, "90"), (1.95, 1.95, "45"), (-1.95, 1.95, "135")):
        c.label((at[0] + x, at[1] + y), words + r"^\circ", pos="center")
    c.text((at[0], 0.35), "from the top", size="footnotesize")
