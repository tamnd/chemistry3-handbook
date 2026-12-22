"""P1, Chapter 4, fig:nuc-plum-pudding-question. Two answers that were possible before 1911 to one question: where is the
positive charge of the atom? Six electrons are drawn in each; the number is only for the picture."""

import math

from _p1_04 import POS, sign_disc

from chb.figlib import BACK, WIDE, figure, tint


@figure("p1-04-plum-pudding-question", size=(WIDE, 2.0), kind="drawing",
        alt="Two round atoms of the same size, each with six small electrons with minus signs. In atom A the positive charge "
            "fills the whole ball as a light brown colour. In atom B the ball is empty, and the positive charge is one small "
            "disc with a plus sign in the centre. A question mark stands between them.")
def plum_pudding_question(c):
    r = 1.5
    spots = [(0.52 * r * math.cos(math.radians(a)), 0.52 * r * math.sin(math.radians(a))) for a in range(72, 432, 72)]
    c.circle((0, 0), r, color=POS, width=0.9, fill=tint(POS, 0.7), layer=BACK)
    for p in [(0, 0), *spots]:
        sign_disc(c, p, -1, 0.13)
    x = 5.6
    c.circle((x, 0), r, color="muted", width=0.8, dash="dashed")
    c.circle((x, 0), 0.2, color=None, fill=POS)
    c.segment((x - 0.11, 0), (x + 0.11, 0), color="white", width=1.0)
    c.segment((x, -0.11), (x, 0.11), color="white", width=1.0)
    for a, k in ((20, 0.8), (75, 0.6), (130, 0.85), (200, 0.62), (250, 0.88), (315, 0.7)):
        sign_disc(c, (x + k * r * math.cos(math.radians(a)), k * r * math.sin(math.radians(a))), -1, 0.13)
    c.text((x / 2, 0), "or", pos="center", gap=0)
    c.text((0, r + 0.12), "A", pos="above", gap=2)
    c.text((x, r + 0.12), "B", pos="above", gap=2)
    c.text((0, -r - 0.1), "the positive charge is spread out", pos="below", gap=2, color=POS)
    c.text((x, -r - 0.1), "the positive charge is in one place", pos="below", gap=2, color=POS)
