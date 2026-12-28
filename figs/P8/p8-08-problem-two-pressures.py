"""P8, Chapter 8: twelve soaps and twelve sodium ions, all single on the left and with one ball on the right."""

from _p8_08 import FULL, bend_of, cut, figure, page, panel, polar, soap, sodium

LEFT = ((1.0, 5.3, 20), (3.0, 5.2, 340), (5.0, 5.2, 200), (1.1, 4.2, 350), (3.4, 4.5, 10), (5.6, 4.0, 160), (1.0, 2.7, 20), (2.6, 3.2, 350),
        (4.3, 3.0, 25), (1.2, 1.3, 15), (3.1, 1.7, 330), (5.5, 1.5, 170))
RIGHT = ((8.0, 5.3, 20), (12.4, 4.9, 200), (12.3, 1.4, 160))
FREE = ((7.6, 3.7), (9.6, 5.6), (12.6, 3.2), (7.7, 1.6), (10.8, 0.85))
BALL, HELD = 9, 7
assert len(LEFT) == BALL + len(RIGHT) == 12 and HELD + len(FREE) == 12
assert 2 * len(LEFT) == 24 and len(RIGHT) + len(FREE) + 1 == 9


@figure("p8-08-problem-two-pressures", size=(FULL, 2.7), kind="particles",
        alt="Two boxes with the same twelve soap molecules and twelve sodium ions. Left: all twenty-four swim singly. Right: nine of the soaps are "
            "one ball with seven sodium ions close to it. Three single soaps and five sodium ions swim beside it.")
def two(c):
    page(c, FULL, 2.7)
    panel(c, 0.15, 0.15, 6.6, 6.7, "all single")
    panel(c, 6.85, 0.15, 13.3, 6.7, "one ball")
    for k, (x, y, a) in enumerate(LEFT):
        soap(c, (x, y), a, -1, 0.85, 0.17, bend=bend_of(k, 40), width=1.2)
        sodium(c, polar((x, y), a + 125, 0.55), 0.13)
    for k, (x, y, a) in enumerate(RIGHT):
        soap(c, (x, y), a, -1, 0.85, 0.17, bend=bend_of(k, 40), width=1.2)
    for p in FREE:
        sodium(c, p, 0.13)
    m = (10.1, 3.2)
    cut(c, m, BALL, -1, 0.85, 0.17, core=0.18, bend=26, width=1.2)
    for k in range(HELD):
        sodium(c, polar(m, 110 + 40 * k, 1.52), 0.13)
