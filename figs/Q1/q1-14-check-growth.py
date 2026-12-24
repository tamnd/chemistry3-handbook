"""Q1, Chapter 14, fig:mis-check-growth. One to four water molecules and the number of their determinants; one field is empty."""

from _q1_14 import WIDE, page, rows_of, ways

from chb.figlib import figure

H = 1.75
N = [ways(24 * k, 10 * k) for k in (1, 2, 3, 4)]
assert [f"{v:.1e}" for v in N] == ["1.8e+09", "4.3e+19", "1.3e+30", "4.7e+40"]


@figure("q1-14-check-growth", size=(WIDE, H), kind="drawing",
        alt="A table with four rows. One water molecule: 24 functions, 10 electrons, 1.8 times ten to the 9. Two: 48, 20, 4.3 times ten to the 19. Three: 72, 30, an empty field. Four: 96, 40, 4.7 times ten to the 40.")
def growth(c):
    page(c, WIDE, H)
    w = lambda v: rf"${v:.1e}$".replace("e+0", "e+").replace("e+", r" \times 10^{").replace("$", "$", 1)[:-1] + "}$"
    rows_of(c, 0.3, 4.2, (2.6, 2.3, 2.3, 3.0), [
        (str(k), str(24 * k), str(10 * k), "?" if k == 3 else w(N[k - 1])) for k in (1, 2, 3, 4)],
        head=("molecules", "functions", "electrons", "determinants"))
