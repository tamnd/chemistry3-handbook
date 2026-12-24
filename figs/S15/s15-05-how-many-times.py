"""S15, Chapter 5, fig:pct-how-many-times. The unit of 30 g fits once, twice and six times into three molar masses."""

from _s15 import page
from _s15_05 import hue, molar, words

from chb.figlib import FULL, figure

UNIT = molar({"C": 1, "H": 2, "O": 1})
CM = 8.4 / 180
assert [round(n * UNIT) for n in (1, 2, 6)] == [30, 60, 180]


@figure("s15-05-how-many-times", size=(FULL, 1.65), kind="drawing",
        alt="Three bars cut into units of 30 g. Formaldehyde, 30 g/mol: one unit. Acetic acid, 60 g/mol: two units. Glucose, 180 g/mol: six units.")
def f(c):
    page(c, FULL, 1.65)
    for y, name, n in ((3.1, "formaldehyde", 1), (1.75, "acetic acid", 2), (0.4, "glucose", 6)):
        words(c, 0.2, y + 0.55, [name, f"{30 * n} g/mol"], pos="right", gap=0)
        for k in range(n):
            a = 3.0 + 30 * CM * k
            c.path([(a, y), (a + 30 * CM, y), (a + 30 * CM, y + 0.75), (a, y + 0.75)], closed=True, width=0.9, fill=hue("Ca", 0.5))
            words(c, a + 15 * CM, y + 0.375, "30 g")
        words(c, 3.0 + 30 * CM * n + 0.2, y + 0.375, {1: "once", 2: "twice", 6: "six times"}[n], pos="right", gap=0)
