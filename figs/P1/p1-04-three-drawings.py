"""P1, Chapter 4, fig:nuc-three-drawings. One atom of carbon in three drawings. Each shows something and hides something."""

import math

from _p1_04 import NEG, POS, sign_disc

from chb.figlib import BACK, FULL, figure, tint


@figure("p1-04-three-drawings", size=(FULL, 2.35), panels=3, kind="drawing",
        alt="Three drawings of one carbon atom. (a) A poster: a large brown ball and six electrons with minus signs on two "
            "circles. (b) A pale blue cloud without an edge and a dot in the middle. (c) The symbol C with 12 at the upper "
            "left and 6 at the lower left.")
def three_drawings(poster, cloud, letter):
    for c in (poster, cloud, letter):
        c.view(-2.1, 2.1, -2.1, 2.1)
    poster.caption = "the poster"
    for r, turn in ((1.0, (90, 270)), (1.8, (0, 90, 180, 270))):
        poster.circle((0, 0), r, color="muted", width=0.7)
        for a in turn:
            sign_disc(poster, (r * math.cos(math.radians(a + 20)), r * math.sin(math.radians(a + 20))), -1, 0.15)
    poster.circle((0, 0), 0.5, color="ink", width=0.5, fill=tint(POS, 0.2))
    poster.text((0, 0), "6+", pos="center", color="white")
    cloud.caption = "the cloud"
    for i in range(12):
        cloud.circle((0, 0), 1.9 - 0.15 * i, color=None, fill=tint(NEG, 0.95 - 0.055 * i), layer=BACK)
    cloud.circle((0, 0), 0.05, color=None, fill=POS)
    letter.caption = "the symbol"
    letter.label((0, 0), r"{}^{12}_{\ 6}\mathrm{C}", pos="center", size="Huge")
