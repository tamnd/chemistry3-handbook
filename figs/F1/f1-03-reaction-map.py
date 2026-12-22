"""F1, Chapter 3, fig:bal-reaction-map. Five reactions of ammonia and its nitrogen oxides, three of them independent."""

from fractions import Fraction as F

from _f1_03 import BLUE, GREEN, RED, check, rank, table

from chb.figlib import FULL, figure

GASES = ("NH3", "O2", "NO", "N2", "NO2", "H2O")
R = [check(GASES, nu, ("N", "H", "O")) for nu in (
    (-4, -5, 4, 0, 0, 6), (-4, -3, 0, 2, 0, 6), (0, -1, -2, 0, 2, 0), (-4, 0, -6, 5, 0, 6), (0, -1, 2, -1, 0, 0))]
assert 6 - rank(table(GASES, ("N", "H", "O"))) == rank([list(x) for x in zip(*R, strict=True)]) == 3
assert R[3] == tuple(F(-3, 2) * a + F(5, 2) * b for a, b in zip(R[0], R[1], strict=True))
assert R[4] == tuple(F(1, 2) * a - F(1, 2) * b for a, b in zip(R[0], R[1], strict=True))


@figure("f1-03-reaction-map", size=(FULL, 2.7), kind="drawing",
        alt="Four boxes. Ammonia stands at the left, NO at the top, NO2 at the upper right and N2 at the bottom. Arrow 1 goes from ammonia to NO, arrow 2 from ammonia to N2, arrow 3 "
            "from NO to NO2 and arrow 5 from N2 to NO. Arrow 4 begins at ammonia and at NO and ends at N2.")
def reaction_map(c):
    at = {"NH_3": (1.2, 3.0), "NO": (8.6, 5.6), "N_2": (8.6, 0.4), "NO_2": (15.0, 5.6)}
    for tex, (x, y) in at.items():
        c.rounded_rect(x - 1.0, y - 0.55, x + 1.0, y + 0.55, 0.15, color="ink", fill="white", width=1.2)
        c.label((x, y), rf"\mathrm{{{tex}}}", pos="center")

    def tag(p, n, col):
        c.circle(p, 0.36, fill="white", color=col, width=1.1)
        c.label(p, n, pos="center", color=col, size="footnotesize")
    for a, b, n, col in (((2.0, 3.7), (7.5, 5.5), "1", BLUE), ((2.0, 2.3), (7.5, 0.5), "2", BLUE), ((9.7, 5.6), (13.9, 5.6), "3", BLUE), ((9.2, 1.05), (9.2, 4.95), "5", RED)):
        c.arrow(a, b, color=col, width=1.6)
        tag(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), n, col)
    c.path([(2.3, 3.0), (6.0, 3.0)], color=GREEN, width=1.6)
    c.path([(7.9, 4.95), (6.0, 3.0)], color=GREEN, width=1.6)
    c.arrow((6.0, 3.0), (7.9, 1.05), color=GREEN, width=1.6)
    tag((4.6, 3.0), "4", GREEN)
    c.view(-0.3, 16.5, -0.5, 6.5)
