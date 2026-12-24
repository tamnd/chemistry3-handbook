"""F7, Chapter 3, fig:fbd-s4-or-not. Three square sheets with four flaps, seen from the top."""

from _f7_02 import X, mirror
from _f7_03 import ALTERNATE, FLAT, lost, page, spin, top

from chb.figlib import FULL, figure

SHEETS = [(ALTERNATE, "right"), ((1, 1, 1, 1), "right"), (ALTERNATE, "middle")]


@figure("f7-03-check-s4-or-not", size=(FULL, 1.95), kind="drawing",
        alt="Three squares with the numbers 1 to 3, seen from the top, each with a flap on each side. Sheet 1: the flaps sit at the right ends of the sides, with plus, minus, plus, minus. Sheet 2: the same places, four plus. Sheet 3: the flaps sit in the middles of the sides, with plus, minus, plus, minus.")
def sheets(c):
    page(c, FULL, 1.95)
    s4 = spin(90) @ FLAT
    found = [(not lost(s4, *s), not lost(spin(90), *s), not lost(mirror(X), *s)) for s in SHEETS]
    assert found == [(True, False, False), (False, True, False), (True, False, True)], found
    for k, s in enumerate(SHEETS):
        x = 2.5 + 4.25 * k
        top(c, (x, 2.75), 1.1, *s)
        c.text((x, 0.4), str(k + 1))
