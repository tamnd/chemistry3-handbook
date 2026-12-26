"""S15, Chapter 9, fig:mlr-limits-for-water. Five numbers for drinking water on a line of powers of ten, in mg/L."""

from _s15 import MARK, page, powers
from _s15_09 import words

from chb.figlib import FULL, figure

LINES = [("arsenic", "0.010", False, 1.7), ("lead", "0.015", True, 0.8), ("copper", "1.3", True, 0.8), ("fluoride", "4.0", False, 1.7), ("nitrate as N", "10", False, 0.8)]


@figure("s15-09-limits-for-water", size=(FULL, 2.1), kind="graph",
        alt="A line of powers of ten from 0.001 to 100 mg in each litre. Limits: arsenic 0.010, fluoride 4.0, nitrate counted as N 10. Action levels, with an open mark: lead 0.015 and copper 1.3.")
def f(c):
    page(c, FULL, 2.1)
    y = 1.75
    at = powers(c, 1.0, 12.2, y, -3, 2, plain=True)
    for name, value, action, high in LINES:
        x = at(float(value))
        c.segment((x, y), (x, y + high), color=MARK, width=0.8)
        c.circle((x, y), 0.1, color=MARK, fill="white" if action else MARK, width=1.2)
        words(c, x + (0.35 if name == "lead" else 0), y + high + 0.62, [name, value])
    words(c, 6.6, 0.75, "milligrams in each litre")
    c.circle((3.4, 0.28), 0.1, color=MARK, fill=MARK, width=1.2)
    words(c, 3.6, 0.28, "limit", pos="right", gap=0)
    c.circle((7.4, 0.28), 0.1, color=MARK, fill="white", width=1.2)
    words(c, 7.6, 0.28, "action level", pos="right", gap=0)
