"""S13, Chapter 8, fig:men-three-in-a-row-graph. In two families of three the mass in the middle is close to the mean."""

import math

from _s13 import page
from _s13_cards import card

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SETS = (("Li", "Na", "K", 50, 10), ("Ca", "Sr", "Ba", 160, 40))


@figure("s13-08-three-in-a-row", size=(FULL, 2.75), kind="graph",
        alt="Two graphs of the mass of an atom. Left: lithium 6.94, sodium 22.99 and potassium 39.10. A straight line from lithium to potassium "
            "passes through the ring at 23.02, and the mark of sodium lies in it. Right: calcium 40.08, strontium 87.62 and barium 137.33. "
            "The ring of the mean stands at 88.71, a little above strontium.")
def rows(c):
    page(c, FULL, 2.75)
    for k, (a, b, d, top, step) in enumerate(SETS):
        x0 = 1.1 + 6.7 * k
        f = ph.Frame(c, (0, 4), (0, top), box=(x0, 1.1, x0 + 5.3, 6.1))
        f.axes("", r"\text{Mass of an atom}", "", "", xticks=(), yticks=range(0, top + 1, step), grid=True)
        m = [round(card(s).mass, 2) for s in (a, b, d)]
        mean = (m[0] + m[2]) / 2
        f.curve(([1, 3], [m[0], m[2]]), color="muted", width=0.8, dash="dashed")
        c.circle(f(2, mean), 0.2, color="#BE123C", width=1.3)
        for x, s, v in zip((1, 2, 3), (a, b, d), m, strict=True):
            c.point(f(x, v), r=2.2, color="accent")
            c.label((f(x, 0)[0], 0.65), rf"\mathrm{{{s}}}", pos="center")
            if x != 2:
                c.label(f(x, v), f"{v:.2f}", pos="below right" if x == 1 else "above left", size="footnotesize", gap=4)
        c.label(f(2, mean), rf"\text{{mean }}{math.floor(100 * mean + 0.5 + 1e-6) / 100:.2f}", pos="above left", size="footnotesize", color="#BE123C", gap=7)
        c.label(f(2, m[1]), rf"\text{{measured }}{m[1]:.2f}", pos="below right", size="footnotesize", gap=7)
