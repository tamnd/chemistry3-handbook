"""P6, Chapter 7, fig:keq-from-a. The road from the levels to the constant."""

from _p6_07 import ENERGY, FACTOR, FULL, GREY, MANY, SMALL, STORE, WAY, arrow, card, page, words

from chb.figlib import figure

ROW = (([r"levels", r"of each molecule"], "Chapters 4 to 6", STORE), ([r"$q$, counted from", r"its own floor"], "Chapter 3", FACTOR),
       ([r"$Q = q^N/N!$", r"for each gas"], "Chapter 4", MANY))
LOW = (([r"$K$"], "this chapter", WAY), ([r"one more step", r"changes nothing"], "this chapter", ENERGY),
       ([r"$A = -kT\ln Q$", r"as small as it can be"], "Chapter 3", FACTOR))


@figure("p6-07-from-a-to-k", size=(FULL, 2.45), kind="drawing",
        alt="Six boxes in a ring of arrows: the levels of each molecule, q counted from its own floor, Q for each gas, A as small as it can be, one "
            "more step changes nothing, and K. The arrows say add, put on one floor, take the logarithm, let one step go, solve.")
def f(c):
    page(c, FULL, 2.45)
    w, xs = 3.3, (0.3, 5.05, 9.8)
    for y, row in ((3.95, ROW), (0.95, LOW)):
        for x, (rows, where, color) in zip(xs, row):
            card(c, x, y, x + w, y + 1.35, rows, color=color, k=0.9)
            words(c, x + w / 2, y - 0.25 if y < 2 else y + 1.6, where, size=SMALL, color=GREY)
    for x, s in ((3.65, "add"), (8.4, "multiply")):
        arrow(c, (x, 4.62), (x + 1.35, 4.62))
        words(c, x + 0.67, 4.92, s, size=SMALL)
    arrow(c, (11.45, 3.9), (11.45, 2.4))
    words(c, 11.3, 3.4, r"all on one floor,", pos="left", size=SMALL)
    words(c, 11.3, 2.95, r"then the logarithm", pos="left", size=SMALL)
    for x, s in ((8.4, "let it go"), (3.65, "solve")):
        arrow(c, (x + 1.35, 1.62), (x, 1.62))
        words(c, x + 0.67, 1.92, s, size=SMALL)
