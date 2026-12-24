"""P6, Chapter 6, fig:oph-four-spins. Three states of two spins keep their sign, one changes it."""

from _p6_06 import EVEN, FULL, GREY, MARK, ODD, SMALL, page, rect, words

from chb.figlib import figure

ROWS = ((((1, 1),), "", "+"), (((1, 0), (0, 1)), "+", "+"), (((0, 0),), "", "+"), (((1, 0), (0, 1)), "−", "−"))


@figure("p6-06-four-states-of-two-spins", size=(FULL, 2.8), kind="drawing",
        alt="Four rows. Both arrows up: plus. Up-down plus down-up: plus. Both down: plus. Up-down minus down-up: minus. The first three "
            "rows form one group, three states that keep their sign; the last row is one state that changes it.")
def f(c):
    page(c, FULL, 2.8)
    words(c, 5.0, 6.75, "the state")
    words(c, 9.1, 6.75, "after the exchange")
    ys = (5.75, 4.55, 3.35, 1.55)
    rect(c, 2.3, 2.75, 10.6, 6.35, color=ODD, fill=ODD, k=0.93, width=0.8)
    rect(c, 2.3, 0.95, 10.6, 2.15, color=EVEN, fill=EVEN, k=0.95, width=0.8)
    words(c, 1.95, 4.55, "three", pos="left", color=ODD)
    words(c, 1.95, 1.55, "one", pos="left", color=EVEN)
    words(c, 10.95, 4.75, "keep", pos="right", color=ODD)
    words(c, 10.95, 4.3, "their sign", pos="right", color=ODD)
    words(c, 10.95, 1.75, "changes", pos="right", color=EVEN)
    words(c, 10.95, 1.3, "its sign", pos="right", color=EVEN)
    for y, (terms, joint, sign) in zip(ys, ROWS):
        xs = (5.0,) if len(terms) == 1 else (3.9, 6.1)
        for x, pair in zip(xs, terms):
            for k, up in zip((-1, 1), pair):
                a = 0.3 if up else -0.3
                c.circle((x + 0.42 * k, y), 0.4, color="ink", fill="white", width=0.8, layer=MARK)
                c.segment((x + 0.42 * k, y - a), (x + 0.42 * k, y + a), width=1.6, arrow="->", layer=MARK)
        if joint:
            words(c, 5.0, y, joint)
        words(c, 9.1, y, sign, color=EVEN if sign == "−" else ODD)
    words(c, 6.45, 0.35, "Each drawing stands for a function; common factors are left out.", size=SMALL, color=GREY)
