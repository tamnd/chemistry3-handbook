"""S14, Chapter 8, fig:met-solution-two-layers. The same two solids after the push."""

import _s14_08_two as two

from chb.figlib import FULL, figure


@figure("s14-08-solution-two-layers", size=(FULL, 1.5), kind="crystal",
        alt="The two solids after the push by one place. In A plus stands over plus and minus over minus, and arrows push the two layers apart. In B the upper cores stand over other cores, "
            "with electrons between them.")
def solution_two_layers(c):
    two.draw(c, 1, 1.5)
