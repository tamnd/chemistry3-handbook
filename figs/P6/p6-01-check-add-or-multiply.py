"""P6, Chapter 1, fig:thr-check-add. The question: two closed boxes with their numbers of ways, and a third box with one way."""

from _p6_01 import FULL, GREY, MANY, atoms, bead, box, page, words

from chb.figlib import figure


@figure("p6-01-check-add-or-multiply", size=(FULL, 1.75), kind="drawing",
        alt="Three closed boxes in a row. The first has e to the 20 ways, the second has e to the 30 ways, and the "
            "third, set apart on the right, has one way.")
def f(c):
    page(c, FULL, 1.75)
    for k, (x0, n, seed) in enumerate(((0.4, 12, 5), (4.4, 18, 6), (9.4, 0, 0))):
        box(c, x0, 1.35, x0 + 3.4, 3.35, fill=MANY if k < 2 else GREY)
        if n:
            for q in atoms(seed, n, x0, 1.35, x0 + 3.4, 3.35, r=0.12):
                bead(c, *q, r=0.12)
        else:
            for i in range(6):
                for j in range(3):
                    bead(c, x0 + 0.45 + 0.5 * i, 1.85 + 0.5 * j, r=0.12)
        words(c, x0 + 1.7, 3.85, ("first box", "second box", "third box")[k])
        c.label((x0 + 1.7, 0.75), (r"\mathrm{e}^{20}\text{ ways}", r"\mathrm{e}^{30}\text{ ways}", r"1\text{ way}")[k], pos="center", color=MANY)
