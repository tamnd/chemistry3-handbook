"""P6, Chapter 3, fig:prt-check-doors. Four ladders to match with four sums."""

from _p6_03 import FULL, GREY, equal_steps, exp, page, words

from chb.figlib import figure


@figure("p6-03-check-count-the-doors", size=(FULL, 2.9), kind="drawing",
        alt="Four ladders beside a bar with the length kT. A has equal steps of one kT without an end. B has steps "
            "of three kT. C has very short steps, one fifth of kT, without an end. D has one state below and three "
            "states side by side at one kT, and nothing above.")
def f(c):
    page(c, FULL, 2.9)
    unit, low, top = 1.15, 1.3, 6.4
    sums = [equal_steps(1)[0], equal_steps(3)[0], equal_steps(0.2)[0], 1 + 3 * exp(-1)]
    assert [round(v, 2) for v in sums] == [1.58, 1.05, 5.52, 2.10]
    c.segment((0.9, low), (0.9, low + unit), color=GREY, width=3.0)
    words(c, 0.9, low + unit + 0.3, "$kT$", color=GREY)
    for i, step in enumerate((1, 3, 0.2)):
        x, e = 2.0 + 2.95 * i, 0.0
        while low + e * unit < top - 0.35:
            c.segment((x, low + e * unit), (x + 1.8, low + e * unit), width=1.1 if step > 0.5 else 0.8)
            e += step
        if step < 3:
            c.arrow((x + 0.9, top - 0.3), (x + 0.9, top + 0.25), width=0.8, color=GREY)
    x = 2.0 + 2.95 * 3
    c.segment((x + 0.6, low), (x + 1.2, low), width=1.1)
    for j in range(3):
        c.segment((x + 0.68 * j, low + unit), (x + 0.68 * j + 0.48, low + unit), width=1.1)
    for i, s in enumerate("ABCD"):
        words(c, 2.9 + 2.95 * i, 0.6, s)
