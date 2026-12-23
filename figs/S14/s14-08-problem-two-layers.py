"""S14, Chapter 8, fig:met-problem-two-layers. A salt and a metal with two layers each, before the push."""

import _s14_08_two as two

from chb.figlib import FULL, figure


@figure("s14-08-problem-two-layers", size=(FULL, 1.45), kind="crystal",
        alt="Two solids with two layers of five particles. In A plus ions and minus ions take turns, and each plus stands over a minus. In B all particles are cores with a plus, and small "
            "electrons stand between them. An arrow over each solid points one place to the right.")
def problem_two_layers(c):
    two.draw(c, 0, 1.45)
