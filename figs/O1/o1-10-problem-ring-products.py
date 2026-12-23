"""O1, Chapter 10, fig:alk-problem-ring. 1-Methylcyclohexene and five partners."""

from _o1_10 import GREY, box, mid, page, words

from chb.figlib import FULL, figure

H = 3.05
FIVE = [(2.2, 5.9, r"$\mathrm{HBr}$"), (11.26, 5.9, r"$\mathrm{H_2O}$, acid"), (2.2, 1.75, r"$\mathrm{Br_2}$"),
        (6.73, 1.4, r"$\mathrm{BH_3}$, then $\mathrm{H_2O_2}$"), (11.26, 1.75, r"$\mathrm{MnO_4^{-}}$")]


@figure("o1-10-problem-ring-products", size=(FULL, H), kind="drawing",
        alt="1-Methylcyclohexene in the middle, with five arrows to five empty boxes. The partners are HBr, water with acid, Br2, borane and then hydrogen peroxide, and permanganate.")
def ring(c):
    page(c, FULL, H)
    mid(c, "1-methylcyclohexene", 6.73, 4.9, bond=0.72)
    words(c, 6.73, 6.55, "1-methylcyclohexene", GREY)
    for x, y, t in FIVE:
        side = 0 if x == 6.73 else (1 if x > 6.73 else -1)
        box(c, x, y, 2.9, 1.5, "?")
        words(c, x, y - 1.02 if side else y - 1.0, t)
        a, b = ((6.73, 3.7), (6.73, 2.3)) if side == 0 else ((6.73 + 1.35 * side, 4.9 + (0.3 if y > 4 else -0.6)), (x - 1.65 * side, y + (-0.1 if y > 4 else 0.3)))
        c.path([a, b], color=GREY, width=0.9, arrow="->")
