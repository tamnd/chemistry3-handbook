"""S1, Chapter 5, fig:clr-problem-who-hides. Problem: a cat, a duck and Teddy behind a cloudy sheet."""

from _s1 import Art, page, strip, teddy
from _s1_02 import duck
from _s1_05 import cat, ghost

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-05-problem-who-hides", size=(FULL, 2.0), kind="drawing",
        alt="Three soft grey shapes behind a cloudy sheet. One has pointed ears and a tail. Two has a beak and a flat body. Three has round ears and sits.")
def problem_who_hides(c):
    page(c, FULL, 2.0)
    for k, (x0, _, x1, _) in enumerate(strip(c, 3, FULL, 2.0, wall="#E6EEF1")):
        x = (x0 + x1) / 2
        ghost(c, (lambda pen, x=x: cat(Art(pen, (x - 0.2, 0.6), 1.15)), lambda pen, x=x: duck(Art(pen, (x - 0.25, 1.1), 1.2), "plastic"),
                  lambda pen, x=x: teddy(pen, (x, 0.6), 0.75))[k], soft=13)
