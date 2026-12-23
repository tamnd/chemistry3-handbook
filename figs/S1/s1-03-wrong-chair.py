"""S1, Chapter 3, fig:fee-wrong-chair. Teddy makes a chair of cushions, and it folds up."""

from _s1 import Art, page, person, strip, teddy
from _s1_03 import cushion_chair

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-03-wrong-chair", size=(FULL, 2.0), kind="story",
        alt="Two pictures. One: Teddy stands beside a chair that he has made of four cushions, and Mai looks at it. Two: Teddy sits on the chair. The cushions are flat, the back has folded down, "
            "and Teddy has both arms in the air. Mai is surprised.")
def wrong_chair(c):
    page(c, FULL, 2.0)
    for k, (x, y, *_) in enumerate(strip(c, 2, FULL, 2.0)):
        Art(c).stroke([(x + 0.05, y + 0.6), (x + 6.5, y + 0.6)], "#C9B08A", 1.4, soft=False)
        person(c, "mai", (x + 5.35, y + 0.2), 0.62, left=(-1.05, 2.1), right=(1.05, 2.1), mood="smile" if k == 0 else "o", look=(-1, -0.4))
        a = Art(c, (x + 3.2, y + 0.25), 0.95 - 0.05 * k)
        cushion_chair(a, float(k))
        if k:
            teddy(c, (x + 3.15, y + 0.9), 0.5, left=(-1.7, 3.3), right=(1.7, 3.3), mood="o")
        else:
            teddy(c, (x + 1.05, y + 0.2), 0.46, left=(-1.3, 1.5), right=(1.75, 2.6), sit=False)
