"""S15, Chapter 5, fig:pct-check-formula. The slip of a hard white powder with aluminium and oxygen."""

from _s15 import page
from _s15_05 import dish, slip, slip_of, words

from chb.figlib import WIDE, figure

ROWS = slip_of({"Al": 2, "O": 3})
assert ROWS == [("Al", "52.9"), ("O", "47.1")]


@figure("s15-05-check-formula", size=(WIDE, 0.85), kind="drawing", alt="A dish with a hard white powder, and its slip: Al 52.9 percent, O 47.1 percent.")
def f(c):
    page(c, WIDE, 0.85)
    dish(c, 2.6, 0.65, w=3.0)
    words(c, 2.6, 0.25, "a hard white powder")
    slip(c, 7.6, 1.85, ROWS, w=2.8)
