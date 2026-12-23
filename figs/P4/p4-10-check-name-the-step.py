"""P4, Chapter 10, fig:whl-check-name. Four steps of an invented chain, for the reader to name."""

from _p4_10 import FORMED, FULL, GREY, HIDDEN, USED, ball, card, page, pair, way

from chb.figlib import figure

X, R = ("X", HIDDEN), ("R", FORMED)
STEPS = (("a", (("R", ""), ("X", "X")), (("R", "X"), ("X", ""))), ("b", (("X", ""), ("X", ""), ("M", "")), (("X", "X"), ("M", ""))),
         ("c", (("X", ""), ("R", "X")), (("X", "X"), ("R", ""))), ("d", (("X", "X"), ("M", "")), (("X", ""), ("X", ""), ("M", ""))))
COLOUR = {"X": USED, "R": FORMED, "M": GREY}
for _, _a, _b in STEPS:
    assert sorted("".join(map("".join, _a))) == sorted("".join(map("".join, _b)))


def side(c, x, y, what):
    """Balls of one side, from x to the right; gives back the end."""
    for i, (one, two) in enumerate(what):
        if i:
            c.label((x + 0.16, y), "+", pos="center")
            x += 0.36
        if two:
            pair(c, x + 0.53, y, one, two, (COLOUR[one], COLOUR[two]), 0.29)
            x += 1.06
        else:
            ball(c, x + 0.3, y, one, COLOUR[one], 0.29, dot=one != "M")
            x += 0.72
    return x


@figure("p4-10-check-name-the-step", size=(FULL, 2.2), aspect="auto", kind="mechanism",
        alt="Four invented steps. (a) A carrier R and a molecule X2 give RX and a carrier X. (b) Two carriers X and a partner M give X2 and M. "
            "(c) A carrier X and a molecule RX give X2 and a carrier R. (d) A molecule X2 and M give two carriers X and M.")
def name(c):
    page(c, FULL, 2.2)
    for i, (letter, a, b) in enumerate(STEPS):
        x0, y0 = 0.05 + 6.75 * (i % 2), 2.95 - 2.85 * (i // 2)
        card(c, x0, y0, x0 + 6.6, y0 + 2.55)
        c.text((x0 + 0.2, y0 + 2.15), f"({letter})", pos="right", gap=0)
        x = side(c, x0 + 0.3, y0 + 1.0, a)
        way(c, (x + 0.12, y0 + 1.0), (x + 0.85, y0 + 1.0), color="ink", width=1.2)
        side(c, x + 0.97, y0 + 1.0, b)
