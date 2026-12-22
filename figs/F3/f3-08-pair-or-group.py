"""F3, Chapter 8, fig:two-pair-or-group. Six plans to compare two things: three with partners and three without."""

from _f3_08 import AIR, GAP, MADE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

PLANS = [
    (True, "six water samples,", "each split for two methods"),
    (True, "six students,", "each uses both burettes"),
    (True, "six days, and on each", "both balances are tried"),
    (False, "six tablets of one maker,", "six tablets of another"),
    (False, "six fish from a lake,", "six fish from a river"),
    (False, "six runs with a catalyst,", "six runs without"),
]
assert [p for p, *_ in PLANS] == [True] * 3 + [False] * 3


@figure("f3-08-pair-or-group", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Six small panels, each with six dots on the left and six on the right. In the upper three panels a line joins each "
            "left dot with one right dot. In the lower three there are no lines, and a frame is around each six.")
def pair_or_group(c):
    f = ph.Frame(c, (0, 9), (0, 5.4))
    for k, (pair, one, two) in enumerate(PLANS):
        x0, y0 = 3 * (k % 3), 2.9 if k < 3 else 0.1
        for j in range(6):
            y = y0 + 0.95 + 0.24 * j
            a, b = f(x0 + 1.0, y), f(x0 + 2.0, y)
            if pair:
                c.segment(a, b, color=GAP, width=0.9)
            c.point(a, color=AIR, r=2.4)
            c.point(b, color=MADE, r=2.4)
        if not pair:
            for x, colour in ((x0 + 1.0, AIR), (x0 + 2.0, MADE)):
                c.path([f(x - 0.22, y0 + 0.78), f(x + 0.22, y0 + 0.78), f(x + 0.22, y0 + 2.32), f(x - 0.22, y0 + 2.32)],
                       closed=True, color=colour, width=0.7)
        c.text(f(x0 + 1.5, y0 + 0.5), one, pos="center", size="footnotesize")
        c.text(f(x0 + 1.5, y0 + 0.2), two, pos="center", size="footnotesize")
