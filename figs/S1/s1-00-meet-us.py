"""S1, Front matter, fig:s1-meet-us. The four who live in this book, with their names."""

from _s1 import CM, ground, page, person, teddy

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-00-meet-us", size=(FULL, 2.8), kind="drawing",
        alt="Four friends stand in a row and wave or smile. Mai is a girl with black hair and a red shirt. Sam is a boy with curly brown hair and a shirt with green and white "
            "stripes. Grandfather has grey hair, glasses and a blue jacket. Teddy is a brown bear with a blue patch on his tummy. The name of each stands under the feet.")
def meet_us(c):
    page(c, FULL, 2.8)
    a = ground(c, 0.05, 0.05, CM * FULL - 0.05, CM * 2.8 - 0.05, floor=2.0)
    y = 1.3
    person(c, "mai", (1.9, y), 0.66, left=(-1.75, 4.6))
    person(c, "sam", (5.0, y), 0.66)
    person(c, "grandfather", (8.4, y), 0.62)
    teddy(c, (11.75, y), 0.66, right=(1.8, 3.3), sit=False)
    for x, w in ((1.9, "Mai"), (5.0, "Sam"), (8.4, "Grandfather"), (11.75, "Teddy")):
        a.word((x, 0.6), w)
