"""S14, Chapter 7, fig:rng-check-three-marks. Five rings with three equal marks."""

from _s14 import page
from _s14_07 import ring, same

from chb.figlib import FULL, figure

RINGS = {"A": (1, 2, 3), "B": (1, 3, 5), "C": (2, 3, 4), "D": (1, 2, 4), "E": (1, 3, 6)}
M = {k: dict.fromkeys(v, "dark") for k, v in RINGS.items()}
assert same(M["A"], M["C"]) and same(M["D"], M["E"]) and not same(M["A"], M["B"]) and not same(M["A"], M["D"]) and not same(M["B"], M["D"])


@figure("s14-07-check-three-marks", size=(FULL, 1.35), kind="drawing",
        alt="Five rings of six with three dark marks each. With the top corner as 1 and counted like a clock, A has marks at 1, 2, 3; B at 1, 3, 5; "
            "C at 2, 3, 4; D at 1, 2, 4; E at 1, 3, 6.")
def check(c):
    page(c, FULL, 1.35)
    for k, (name, marks) in enumerate(M.items()):
        x = 1.38 + 2.675 * k
        ring(c, (x, 2.1), 0.95, marks=marks)
        c.text((x, 0.4), name)
