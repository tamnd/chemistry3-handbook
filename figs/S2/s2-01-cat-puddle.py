"""S2, Chapter 1, fig:pud-cat-puddle. The opening: a puddle like a cat after the rain, and the dry ring after lunch."""

from _s2 import Art, cloud, page, person, strip, yard
from _s2_01 import cat, grass

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-01-cat-puddle", size=(FULL, 3.3), kind="story",
        alt="Two pictures of the same yard. One: after the rain a puddle lies on the ground, and it has the outline of a cat with two ears and a tail. Mai "
            "and Sam look at it. Two: the Sun shines, the puddle is not there any more, and a line of dust shows where the cat was. Sam is surprised.")
def cat_puddle(c):
    page(c, FULL, 3.3)
    b1, b2 = strip(c, 2, FULL, 3.3)
    for n, b in enumerate((b1, b2), 1):
        x, y, wet = b[0], b[1], n == 1
        yard(c, b, 4.35, sun=None if wet else (x + 5.75, y + 7.4), n=n)
        grass(Art(c), (x + 0.5, x + 3.1, x + 6.0), y + 4.35)
        person(c, "mai", (x + 1.85, y + 3.35), 0.55, look=(0.3, -1.0), mood="smile" if wet else "o")
        person(c, "sam", (x + 4.5, y + 3.35), 0.55, left=(-1.1, 2.0), right=(1.1, 2.0) if wet else (1.55, 4.4), look=(-0.3, -1.0), mood="smile" if wet else "o")
        if wet:
            cloud(Art(c, (x + 5.65, y + 7.25), 0.72), "#D5DAE1")
        cat(Art(c, (x + 3.15, y + 1.5), 1.3), wet)
