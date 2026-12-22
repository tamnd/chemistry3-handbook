"""F3, Chapter 7, fig:rep-good-table. The same table after the repair: caption, units, digits, number of titrations, and what was not measured."""

import math

from _f3_07 import GOOD

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

MEANS = [("A", 5, 20.87), ("B", 5, 18.32), ("C", 5, 24.86)]


def content(v):
    """Grams of acetic acid in a litre and the standard uncertainty: 2.00 mL with 0.5 percent, the solution with 0.1 percent, 0.025 mL."""
    b = v * 0.1000 * 60.05 / 2.00
    return b, b * math.sqrt(0.005 ** 2 + 0.001 ** 2 + (0.025 / v) ** 2)


ROWS = [(n, str(k), f"{v:.2f}", f"{content(v)[0]:.2f}", f"{content(v)[1]:.2f}") for n, k, v in MEANS] + [("D", "0", "n. m.", "n. m.", "n. m.")]
assert [r[3:] for r in ROWS[:3]] == [("62.66", "0.33"), ("55.01", "0.29"), ("74.64", "0.39")]


@figure("f3-07-good-table", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A table with a caption that tells the method. The heads are vinegar, N, V in millilitres, beta in grams per litre and u of "
            "beta in grams per litre. A has 5, 20.87, 62.66 and 0.33. B has 5, 18.32, 55.01 and 0.29. C has 5, 24.86, 74.64 and 0.39. D has "
            "0 and three times n. m., with the note that the flask broke and nothing was measured.")
def good_table(c):
    f = ph.Frame(c, (0, 10), (0, 9.4))
    lines = ("Mass concentration β of acetic acid in four vinegars, by titration of 2.00 mL",
             "with sodium hydroxide, 0.1000 mol/L. V is the mean volume of N titrations,",
             "u the standard uncertainty.")
    for i, line in enumerate(lines):
        c.text(f(0.1, 9.0 - 0.95 * i), line, pos="right", gap=0, size="footnotesize", color=GOOD)
    for y, w in ((6.35, 1.1), (5.1, 0.6), (0.95, 1.1)):
        c.segment(tuple(f(0.1, y)), tuple(f(9.9, y)), width=w)
    c.text(f(0.4, 5.7), "Vinegar", pos="right", gap=0)
    ends = (3.0, 5.0, 7.2, 9.5)
    for x, head in zip(ends, ("N", r"V\,/\,\mathrm{mL}", r"\beta\,/\,(\mathrm{g/L})", r"u(\beta)\,/\,(\mathrm{g/L})")):
        c.label(f(x, 5.7), head, pos="left", gap=0)
    for i, row in enumerate(ROWS):
        y = 4.55 - 1.0 * i
        c.text(f(0.4, y), row[0], pos="right", gap=0)
        for x, cell in zip(ends, row[1:]):
            c.text(f(x, y), cell, pos="left", gap=0)
    c.text(f(0.1, 0.35), "n. m.: not measured, the flask broke.", pos="right", gap=0, size="footnotesize", color=GOOD)
