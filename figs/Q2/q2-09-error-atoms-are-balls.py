"""Q2, Chapter 9, fig:spr-not-balls. Two balls with a spring, and what they stand for."""

from _q2_09 import BACK, FULL, HYBRID, MARK, arrow, ball, cos, page, pi, sin, spring, tint, words

from chb.figlib import figure


@figure("q2-09-error-atoms-are-balls", size=(FULL, 2.4), kind="drawing",
        alt="Left: two orange balls with a spring between them and the words: the model, two places, a length and a stiffness. Right: two small dots, "
            "the protons, inside one soft cloud of electrons and the words: the molecule. An arrow from right to left has the words fitted to.")
def fig(c):
    page(c, FULL, 2.4)
    spring(c, (1.9, 3.5), (4.3, 3.5), turns=7, high=0.2, width=1.2)
    ball(c, 1.7, 3.5, r=0.55), ball(c, 4.5, 3.5, r=0.55)
    for k, w in ((0.93, 1.0), (0.86, 0.78), (0.76, 0.55)):
        c.path([(10.6 + w * 2.3 * cos(pi * i / 40), 3.5 + w * 1.6 * sin(pi * i / 40)) for i in range(80)], closed=True, color=None, fill=tint(HYBRID, k), layer=BACK)
    for x in (9.9, 11.3):
        c.circle((x, 3.5), 0.09, color="ink", fill="ink", width=0.5, layer=MARK)
    arrow(c, (8.0, 3.5), (5.7, 3.5), width=1.5)
    words(c, 6.85, 3.95, "fitted to")
    words(c, 3.1, 1.2, "the model: two places,"), words(c, 3.1, 0.7, "a length and a stiffness")
    words(c, 10.6, 1.2, "the molecule: two protons"), words(c, 10.6, 0.7, "in one cloud of electrons")
