"""T3, Chapter 1, fig:www-not-there-cannot-leak. A large store between two reactions, and a small loop with ten kilograms."""

from _t3 import GONE, MARK, MASS, arrow, box, dotted_box, page, says, tint, words
from chb.figlib import FULL, figure


@figure("t3-01-not-there-cannot-leak", size=(FULL, 2.95), kind="drawing",
        alt="Two rows. Above: a box, first reaction, a large tank with 40 t and a second box, second reaction, with arrows between "
            "them. Below: the two boxes stand side by side in one dotted loop with a small dot, 10 kg, between them. Both rows give"
            " the same mass in a year.")
def views(c):
    page(c, FULL, 2.95)
    y = 5.4
    box(c, 1.9, y, 2.6, 1.0, "first reaction")
    box(c, 10.2, y, 2.8, 1.0, "second reaction")
    c.circle((6.0, y), 1.55, color=GONE, width=1.4, fill=tint(GONE, 0.6))
    words(c, 6.0, y, ["40 t", "wait here"])
    arrow(c, [(3.2, y), (4.45, y)])
    arrow(c, [(7.55, y), (8.8, y)])
    arrow(c, [(11.6, y), (13.0, y)])
    y = 1.75
    box(c, 3.6, y, 2.6, 1.0, "first reaction")
    box(c, 8.4, y, 2.8, 1.0, "second reaction")
    r = 1.55 * (10 / 40000) ** (1 / 3)
    c.circle((5.95, y), r, color=GONE, width=0.8, fill=GONE, layer=MARK)
    arrow(c, [(4.9, y), (5.75, y)])
    arrow(c, [(6.15, y), (7.0, y)])
    arrow(c, [(9.8, y), (13.0, y)])
    dotted_box(c, 1.95, 0.9, 10.15, 2.6)
    words(c, 5.95, 2.95, "10 kg are there at each moment", colour=GONE)
    words(c, 11.75, 3.55, ["the same mass", "in one year"], colour=MASS)
    says(c, 13.2, 0.2, "invented")
