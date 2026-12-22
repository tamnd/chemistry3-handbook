"""F3, Chapter 7, fig:rep-one-digit-or-two. The largest harm of rounding an uncertainty to one digit or to two."""

from _f3_07 import MEAN, READ

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def steps(first_step):
    """Pieces of the curve |rounded - u| / u in percent, for u from 1 to 10. first_step(u) is the step of the rounding."""
    pieces, piece = [], []
    for k in range(1000, 10001):
        u = k / 1000
        d = first_step(u)
        near = round(u / d) * d
        piece.append((u, 100 * abs(near - u) / u))
    pieces.append(piece)
    return pieces


ONE = steps(lambda u: 1)[0]
RULE = steps(lambda u: 0.1 if u < 3 else 1)[0]
assert round(max(v for u, v in ONE if u < 2)) == 33 and round(max(v for u, v in ONE if 2 <= u < 3)) == 20
assert round(max(v for u, v in RULE if u < 3), 1) == 4.8 and round(max(v for u, v in RULE), 1) == 14.3


@figure("f3-07-one-digit-or-two", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="A graph of how much an uncertainty changes when it is rounded, against the uncertainty from 1 to 10. The line for one "
            "digit has teeth: 33 percent near 1.5, 20 near 2.5, 14 near 3.5, and then less and less. The line for the rule stays "
            "below 5 percent up to 3 and joins the other one after that.")
def one_digit_or_two(c):
    f = ph.Frame(c, (1, 10), (0, 36))
    f.axes("", "", xticks=range(1, 11), yticks=[0, 10, 20, 30], over=(0.1, 1), xat=0, yat=1)
    c.text(f(1, 39), "change by rounding, in percent", pos="right", gap=0)
    c.text(f(10, -7.6), "uncertainty before rounding, in units of its first place", pos="left", gap=0)
    c.path([f(u, v) for u, v in ONE if u <= 3], color=READ, width=1.0)
    c.path([f(u, v) for u, v in RULE if u <= 3], color=MEAN, width=0.6)
    c.path([f(u, v) for u, v in RULE if u >= 3], color=MEAN, width=1.5)
    c.text(f(1.75, 30), "one digit", pos="right", gap=0, color=READ)
    c.text(f(3.75, 14), "two digits below 3, one digit above", pos="right", gap=0, color=MEAN)
