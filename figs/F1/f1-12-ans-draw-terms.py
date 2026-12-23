"""F1, Chapter 12, fig:apx-ans-draw-terms. The four terms for 100 atoms as bars that go down and up, for kt = 0.5 and 1.5."""

import math

from _f1_12 import EXACT, MORE, SHORT, partial

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

assert [round(100 * partial(0.5, n), 1) for n in (1, 2, 3, 4)] == [100, 50, 62.5, 60.4] and round(100 * math.exp(-0.5), 1) == 60.7
assert [round(100 * partial(1.5, n), 2) for n in (1, 2, 3, 4)] == [100, -50, 62.5, 6.25] and round(100 * math.exp(-1.5), 1) == 22.3


@figure("f1-12-ans-draw-terms", size=(FULL, 2.7), kind="graph",
        alt="Two graphs with four bars each. For kt equal 0.5 the bars go from 0 to 100, down to 50, up to 62.5 and down to 60.4, at the dashed line. "
            "For kt equal 1.5 they go from 0 to 100, down to minus 50, up to 62.5 and down to 6, and the dashed line is at 22.")
def draw_terms(c):
    for i, u in enumerate((0.5, 1.5)):
        x0 = 11.4 * i
        f = ph.Frame(c, (0, 4.6), (-62, 112), box=(x0, 0, x0 + 9.4, 8.2))
        for y in (-50, 0, 50, 100):
            c.segment(f(0, y), f(4.6, y), color="ink" if y == 0 else "light", width=1.0 if y == 0 else 0.6)
            c.text(f(0, y), str(y).replace("-", "−"), pos="left", gap=4)
        old = 0
        for n in (1, 2, 3, 4):
            new = 100 * partial(u, n)
            col = SHORT if new < old else MORE
            a, b = n - 0.72, n - 0.12
            c.polygon([f(a, old), f(b, old), f(b, new), f(a, new)], fill=tint(col, 0.6), color=col, width=1.0)
            if n < 4:
                c.segment(f(b, new), f(b + 0.4, new), color="muted", width=0.8)
            old = new
        c.segment(f(0, 100 * math.exp(-u)), f(4.6, 100 * math.exp(-u)), color=EXACT, width=1.4, dash="dashed")
        c.label((x0 + 0.1, 9.1), f"kt = {u}", pos="right", gap=0)
        c.text((x0 + 9.4, 9.1), "atoms", pos="left", gap=0)
