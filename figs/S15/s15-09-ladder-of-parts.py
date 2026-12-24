"""S15, Chapter 9, fig:mlr-ladder-of-parts. A line of parts from the whole to a thousand-millionth, with examples."""

import math

from _s15 import MARK, page
from _s15_09 import words

from chb.figlib import FULL, figure

EXAMPLES = [(3.5e-2, ["salts", "in the sea"], 2.25), (9e-3, ["salt", "in a drip"], 1.05), (1e-5, ["limit for", "nitrate as N"], 2.25), (1.3e-6, ["fluoride", "in the sea"], 1.05),
            (1.5e-8, ["action level", "for lead"], 2.25)]


@figure("s15-09-ladder-of-parts", size=(FULL, 2.3), kind="graph",
        alt="A line with ten marks from 1 to ten to the minus 9. One percent stands at ten to the minus 2, 1 ppm at ten to the minus 6, 1 ppb at ten to the minus 9. "
            "Examples below: salts in the sea 3.5 percent, salt in a drip 0.9 percent, the limit for nitrate as N 10 ppm, fluoride in the sea 1.3 ppm, the action level for lead 0.015 ppm.")
def f(c):
    page(c, FULL, 2.3)
    x0, step, y = 0.9, 1.27, 3.3

    def at(v):
        return x0 - step * math.log10(v)

    c.path([(x0 - 0.3, y), (x0 + 9 * step + 0.5, y)], width=1.0, arrow="->")
    for n in range(10):
        c.segment((x0 + step * n, y - 0.12), (x0 + step * n, y + 0.12), width=0.9)
        c.label((x0 + step * n, y + 0.16), "1" if n == 0 else f"10^{{-{n}}}", pos="above", gap=2)
    for n, t in ((0, "all of it"), (2, r"1\,\%"), (6, "1 ppm"), (9, "1 ppb")):
        words(c, x0 + step * n, y + 1.0, t, color=MARK)
    for a, b, t in ((2, 6, "10,000 times less"), (6, 9, "1000 times less")):
        c.arrow((x0 + step * a + 0.1, y + 1.4), (x0 + step * b - 0.1, y + 1.4), color=MARK, width=1.0)
        words(c, x0 + step * (a + b) / 2, y + 1.72, t)
    for v, lines, top in EXAMPLES:
        x = at(v)
        c.segment((x, y), (x, top + 0.25), color="#B45309", width=0.9)
        c.circle((x, y), 0.08, color="#B45309", fill="#B45309", width=0.4)
        words(c, x, top, lines)
