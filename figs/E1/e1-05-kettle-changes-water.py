"""E1, Chapter 5, fig:tea-kettle. Boiling takes a part of the calcium out of hard water."""

from _e1_05 import CALCIUM, WATER, ball, lines, mug, page, quad, say
from _e1_09 import kettle

from chb.figlib import FULL, figure


@figure("e1-05-kettle-changes-water", size=(FULL, 2.0), kind="drawing",
        alt="Left a jug of hard water with eight calcium balls. In the middle a kettle with a crust of limescale. Right a cup with five calcium balls: a part of the calcium has stayed in the kettle.")
def boiled(c):
    page(c, FULL, 2.0)
    quad(c, 0.5, 1.2, 2.9, 4.1, fill=WATER)
    c.path([(0.5, 4.5), (0.5, 1.2), (2.9, 1.2), (2.9, 4.5)], color="muted", width=1.4)
    for x, y in ((0.95, 1.7), (1.75, 1.6), (2.45, 1.85), (1.25, 2.45), (2.2, 2.6), (0.95, 3.2), (1.75, 3.35), (2.5, 3.5)):
        ball(c, (x, y), r"\mathrm{Ca^{2+}}", 0.33, CALCIUM)
    c.arrow((3.2, 3.6), (4.4, 3.6), width=1.4)
    kettle(c, 5.3, 1.2, 1.0, fill=0.8, layer=0.14)
    c.arrow((8.9, 3.6), (9.9, 3.6), width=1.4)
    mug(c, 11.5, 1.2, 2.5, 2.7, 0.85, WATER)
    for x, y in ((10.9, 1.7), (11.75, 1.65), (11.3, 2.4), (12.1, 2.5), (11.0, 3.05)):
        ball(c, (x, y), r"\mathrm{Ca^{2+}}", 0.33, CALCIUM)
    say(c, 1.7, 0.75, "from the tap")
    lines(c, 6.5, 0.75, ("a part stays as limescale",))
    say(c, 11.5, 0.75, "the rest goes into the cup")
