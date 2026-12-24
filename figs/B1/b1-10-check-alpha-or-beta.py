"""B1, Chapter 10, fig:swe-alpha-or-beta. Alpha-glucose, beta-galactose, beta-glucose seen from the other side, and an open chain."""

from _b1 import page
from _b1_10 import Flat, ladder, tag
from chb.figlib import FULL, figure

H = 1.75


@figure("b1-10-check-alpha-or-beta", size=(FULL, H), kind="structure",
        alt="Four drawings with the letters A to D. A, B and C are flat rings without numbers. In A the ring oxygen atom is at the back right, the OH group at the right corner is down and the CH2OH group is up. In B the OH group at the right corner is up and the CH2OH group is up. In C the ring oxygen atom is at the front left, the OH group at the left corner is up and the CH2OH group at the front right is up. D is an open chain with CHO above and CH2OH below.")
def f(c):
    page(c, FULL, H)
    for x, letter, sugar, form, view in ((1.95, "A", "glc", "a", ""), (5.65, "B", "gal", "b", ""), (9.35, "C", "glc", "b", "round")):
        tag(c, letter, x - 1.6, 4.1)
        Flat(c, x, 2.2, sugar, form, size=0.95, view=view, mark=False)
    tag(c, "D", 11.35, 4.1)
    ladder(c, 12.3, 2.15, "RLRR", step=0.62, arm=0.55, mark=False)
