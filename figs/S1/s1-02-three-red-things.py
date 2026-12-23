"""S1, Chapter 2, fig:mat-three-red-things. A spoon, a bucket and a watering can: all red, and of three materials."""

from _s1 import Art, card, page, thing
from _s1_02 import painted_can, painted_spoon

from chb.figlib import FULL, figure

COLOURS = "real"


def scratch(c):
    """Two scratches in the bucket: it is red in there too."""
    a = Art(c)
    for q in ([(6.2, 1.3), (6.6, 1.72), (7.15, 2.12)], [(6.5, 1.28), (6.8, 1.55), (7.1, 1.75)]):
        a.stroke(q, "#A81E22", 2.6, soft=False)
        a.stroke([(x + 0.03, y - 0.05) for x, y in q], "#F58A84", 0.9, soft=False)


@figure("s1-02-three-red-things", size=(FULL, 1.75), kind="drawing",
        alt="Three cards with red things. A spoon: at its ends the paint has gone, and brown lines look out. A bucket with white dots and two scratches, and it is red in the scratches too. A watering can: at its foot and at the end of its spout the "
            "paint has gone, and grey looks out that shines.")
def three_red_things(c):
    page(c, FULL, 1.75)
    for k in range(3):
        card(c, 0.05 + 4.5 * k, 0.05, 4.41 + 4.5 * k, 4.35, fill="#FFF6E3")
    painted_spoon(Art(c, (0.42, 1.0), 1.02, turn=32))
    thing(Art(c, (6.73, 0.55), 1.4), "bucket", "plastic")
    scratch(c)
    painted_can(Art(c, (10.95, 1.0), 1.35))
