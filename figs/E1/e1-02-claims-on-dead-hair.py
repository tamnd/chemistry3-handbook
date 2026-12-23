"""E1, Chapter 2, fig:hai-claims-on-dead-hair. Six words from the fronts of bottles, and what each could mean for a fibre without life."""

from _e1 import page
from _e1_02 import STRUT

from chb.figlib import FULL, figure
from chb.figlib import table

HEAD = ("on the bottle", "what a dead fibre can do", "how one would test it")
ROWS = (("smooth", "have a coat", "force of the comb"), ("strong", "break later", "pull until it breaks"), ("moist", "take up water", "weigh it, dry and damp"),
        ("repairs", "get a coat, no new bridges", "melting of its ropes"), ("nourishes", "do nothing with food", "no test for it"), ("natural", "meet a molecule", "no test on the hair"))


@figure("e1-02-claims-on-dead-hair", size=(FULL, 2.2), kind="drawing",
        alt="A table with six words of bottles. Smooth, strong and moist can be tested on a fibre: the force of a comb, a pull until it breaks, a balance. Repairs could be "
            "tested, and a conditioner did not pass. For nourishes and natural there is no test on a hair.")
def claims(c):
    page(c, FULL, 2.2)
    table.Table(c, [[STRUT + x for x in row] for row in ROWS], [STRUT + x for x in HEAD], widths=[3.0, 5.2, 4.8], height=0.7, at=(0.2, 5.4))
