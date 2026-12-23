"""P4, Chapter 10, fig:whl-check-half. The rate at the start against the concentration, both in factors. Invented."""

from _p4_10 import HIDDEN, WIDE, frame, page, rings

from chb.figlib import figure

EXPONENTS = range(5)


@figure("p4-10-check-order-half", size=(WIDE, 2.4), kind="graph",
        alt="The rate against the concentration of an invented substance. Both axes go up in factors of two: the concentration 1, 2, 4, 8 and 16, "
            "the rate 1, 2 and 4. Five open rings lie on a straight line, and it ends at the concentration 16 and the rate 4.")
def half(c):
    page(c, WIDE, 2.4)
    f = frame(c, (0, 4.4), (0, 2.5), (1.0, 0.95, 7.8, 5.2))
    f.axes("\\text{concentration}", "\\text{rate}", "", "", xticks=EXPONENTS, yticks=range(3), xticklabels=[str(2**i) for i in EXPONENTS],
           yticklabels=["1", "2", "4"], over=0.25)
    f.curve(lambda x: x / 2, 0, 4, color=HIDDEN)
    rings(c, f, EXPONENTS, [i / 2 for i in EXPONENTS], HIDDEN, r=2.4)
    c.text((8.1, f(0, 1)[1]), "invented", pos="right", gap=0, color="muted")
