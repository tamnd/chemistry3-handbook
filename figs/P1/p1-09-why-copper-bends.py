"""P1, Chapter 9, fig:bon-why-copper-bends. The upper half of a piece of copper moves by one atom, and nothing changes."""

from _p1_09 import MARK, PULL, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el

HIGH = 3 ** 0.5 / 2


@figure("p1-09-why-copper-bends", size=(FULL, 2.0), panels=3, kind="crystal",
        alt="Four rows of copper cores in three moments, in a pale field for the pool of electrons. In each row the "
            "balls sit in the gaps of the row below. First the piece is whole. Then the upper two rows are half a "
            "step to the right and ride over the lower ones. Then they have moved by one whole atom and sit in the "
            "gaps again. The pattern is the same as at the start, with one step at each side.")
def why_copper_bends(*panels):
    names = ("before the blow", "half a step to the side", "one step: the same pattern")
    for i, (c, words) in enumerate(zip(panels, names, strict=True)):
        c.view(-0.65, 6.2, -0.75, 3.6)
        c.caption = words
        side, lift = (0.0, 0.5, 1.0)[i], (0.0, 1 - HIGH, 0.0)[i]
        half = 2 * HIGH - HIGH / 2 + lift / 2
        for top in (False, True):
            low, high = (half, 3 * HIGH + lift + 0.56) if top else (-0.56, half)
            x = side if top else 0.0
            c.polygon([(x - 0.56, low), (x + 5.06, low), (x + 5.06, high), (x - 0.56, high)], fill=tint(PULL, 0.86), color="none", width=0)
        for y in range(4):
            top = y > 1
            for x in range(5):
                el.atom(c, (x + 0.5 * (y % 2) + (side if top else 0), HIGH * y + (lift if top else 0)), "Cu", r=0.47, charge=1, size="scriptsize")
        if i == 0:
            c.arrow((-0.7, 3.42), (1.2, 3.42), color=MARK, width=2.0)
