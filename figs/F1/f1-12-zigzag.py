"""F1, Chapter 12, fig:apx-zigzag. The sums for the exponential of -1 and of -0.5 jump over the true value."""

import math

from _f1_12 import EXACT, MORE, SHORT, partial

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-12-zigzag", size=(FULL, 2.7), kind="graph",
        alt="Two graphs of the sum against the number of terms, from 1 to 7. For the power minus 1 the dots stand at 1, 0, 0.5, 0.333, 0.375, 0.367 and "
            "0.368, in turn above and below a dashed line at 0.368. For the power minus one half they stand at 1, 0.5, 0.625, 0.604 and 0.607, and "
            "the dots after that lie on the dashed line at 0.607.")
def zigzag(c):
    for k, (u, name) in enumerate(((1, r"\mathrm{e}^{-1}"), (0.5, r"\mathrm{e}^{-0.5}"))):
        x = 12.0 * k
        f = ph.Frame(c, (0.5, 7.3), (0, 1.0), box=(x, 0, x + 9.0, 7.6))
        f.axes("", "", "", "", xticks=(1, 2, 3, 4, 5, 6, 7), yticks=(0, 0.25, 0.5, 0.75, 1), over=0.3)
        true = math.exp(-u)
        c.segment(f(0.5, true), f(7.3, true), color=EXACT, width=1.4, dash="dashed")
        dots = [f(n, partial(u, n)) for n in range(1, 8)]
        c.polyline(dots, color="muted", width=1.0)
        for n, p in enumerate(dots, 1):
            c.points([p], color=MORE if n % 2 else SHORT, r=3.0)
        c.label(f(6.6, true), f"{true:.4f}", pos="above", gap=6, color=EXACT)
        c.label((x + 5.4, 6.6), name, pos="center")
        c.text((x + 4.5, -1.5), "number of terms", pos="center")
        c.text((x + 0.2, 8.2), f"({'ab'[k]}) sum", pos="right", gap=0)
