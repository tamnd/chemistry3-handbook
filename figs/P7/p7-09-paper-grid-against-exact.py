"""P7, Chapter 9, fig:way-paper-grid-against-exact. The pencil grid after eight steps against the exact law."""

import math

from _p7 import STRUT, page
from _p7_09 import MARK, names, walk

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = walk(8)
RATIOS = [ROWS[n][1] * math.sqrt(math.pi * n / 2) for n in range(1, 9)]


def exact(x, n=8):
    """The profile after n steps at x boxes: 4 D t is 2 n in units of boxes."""
    return math.erf(x / math.sqrt(2 * n))


assert [round(r, 3) for r in RATIOS] == [0.627, 0.886, 0.814, 0.940, 0.876, 0.959, 0.907, 0.969]
assert [round(v, 3) for v in ROWS[8][1:9]] == [0.273, 0.492, 0.711, 0.820, 0.930, 0.961, 0.992, 0.996]
assert max(abs(ROWS[8][k] - exact(k)) for k in range(11)) < 0.03


@figure("p7-09-paper-grid-against-exact", size=(FULL, 3.0), kind="graph",
        alt="Two graphs. Left: the amount in the boxes 0 to 10 after eight steps, as rings, beside a smooth curve; they agree within 0.03. Right: the ratio of the rise in the grid to the exact one for the steps 1 to "
            "8. It swings up and down, 0.63, 0.89, 0.81, 0.94, 0.88, 0.96, 0.91, 0.97, and comes closer to 1.")
def against(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0, 10), (0, 1.1), box=(1.0, 1.25, 6.2, 6.4))
    f.axes("", "", "", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 0.5, 1), over=0.12)
    names(c, f, "box", "amount after 8 steps", down=0.85, up=0.2)
    xs = [0.1 * k for k in range(101)]
    f.curve((xs, [exact(x) for x in xs]), color="accent", width=2.1)
    for k in range(11):
        c.circle(f(k, ROWS[8][k]), 0.1, color="ink", width=1.1, fill="white", layer=MARK)
    c.text(f(9.8, 0.3), STRUT + "rings: pencil", pos="left", gap=0)
    c.text(f(9.8, 0.18), STRUT + "line: exact", pos="left", gap=0)
    g = ph.Frame(c, (0, 8.4), (0.5, 1.05), box=(8.1, 1.25, 12.9, 6.4))
    g.axes("", "", "", "", xticks=(0, 2, 4, 6, 8), yticks=(0.5, 0.6, 0.7, 0.8, 0.9, 1), over=0.12)
    names(c, g, "step", "pencil rise over exact rise", down=0.85, up=0.2)
    c.segment(g(0, 1), g(8.4, 1), color="accent", width=1.6)
    c.path([g(n, r) for n, r in enumerate(RATIOS, 1)], color="muted", width=0.9)
    for n, r in enumerate(RATIOS, 1):
        c.circle(g(n, r), 0.1, color="ink", width=1.1, fill="white", layer=MARK)
