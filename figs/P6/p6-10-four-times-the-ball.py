"""P6, Chapter 10, fig:vir-four-times. Eight volumes of an atom are shared by the two atoms of a pair."""

from _p6_10 import BACK, ENERGY, FULL, GREY, SMALL, WAY, arrow, ball, page, tint, words

from chb.figlib import figure


@figure("p6-10-four-times-the-ball", size=(FULL, 2.5), kind="drawing",
        alt="On the left the large closed ball with the radius d. An equals sign, and eight small balls in two rows of four. "
            "An arrow leads to two rows on the right: four of the balls go to the first atom and four to the second.")
def fig(c):
    page(c, FULL, 2.5)
    c.circle((1.75, 3.3), 1.4, color=GREY, width=1.1, fill=tint(GREY, 0.82), layer=BACK)
    ball(c, 1.75, 3.3, 0.7)
    words(c, 1.75, 1.3, "closed room of a pair")
    words(c, 3.55, 3.3, "=", size="large")
    for i in range(8):
        ball(c, 4.4 + 0.82 * (i % 4), 3.75 - 0.9 * (i // 4), 0.36, color=WAY if i < 4 else ENERGY, light=0.55 if i < 4 else 0.7)
    words(c, 5.6, 1.3, "8 atoms")
    for y, name, color, light in ((4.6, "first atom: 4", WAY, 0.55), (2.0, "second atom: 4", ENERGY, 0.7)):
        arrow(c, (7.5, 3.3 + 0.2 * (1 if y > 3 else -1)), (8.8, y), color=color, width=1.4)
        for i in range(4):
            ball(c, 9.6 + 0.82 * i, y, 0.36, color=color, light=light)
        words(c, 10.85, y - 0.75, name, color=color)
    words(c, 7.4, 5.7, "The room is there only because both atoms are there, so each has half.", size=SMALL)
