"""P2, Chapter 10, fig:sto-halides. Three silver salts in water and in ammonia."""

import math

from _p2_10 import LOGK, MARK, MASS, solubility

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

B2, AMMONIA = 10 ** 7.24, 1.0


def helped(name):
    """Moles in a litre: s times s is K (c - 2s) squared, and both sides are squares."""
    r = math.sqrt(10 ** LOGK[name] * B2)
    return r * AMMONIA / (1 + 2 * r)


ROWS = [(n, solubility(n) * MASS[n], helped(n) * MASS[n]) for n in ("AgCl", "AgBr", "AgI")]
assert round(helped("AgCl"), 3) == 0.050 and round(ROWS[0][2], 1) == 7.2 and round(ROWS[1][2], 2) == 0.57 and round(ROWS[2][2] * 1000) == 9
assert all(3700 < b / a < 4200 for _, a, b in ROWS)


@figure("p2-10-halides-in-ammonia", size=(FULL, 2.3), kind="graph",
        alt="A log axis in grams for each litre from a millionth to 10, with three rows. Silver chloride goes from 0.0019 in "
            "water to 7.2 in ammonia, silver bromide from 0.00014 to 0.57, silver iodide from 0.0000022 to 0.009.")
def halides(c):
    f = pl.Frame(c, (-6, 1), (0, 3), box=(5.4, 0, 22.0, 5.2))
    f.axes("\\text{dissolved}", "", xunit="\\text{g/L}", xticks=[-6, -4, -2, 0], yticks=[], xticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"])
    for k, (name, a, b) in enumerate(ROWS):
        y = 2.4 - k
        p, q = f(math.log10(a), y), f(math.log10(b), y)
        c.arrow((p[0] + 0.2, p[1]), (q[0] - 0.25, q[1]), color="muted", width=1.1)
        c.circle(p, 0.2, color="ink", width=0.9, fill="white")
        c.circle(q, 0.2, color=None, fill=MARK)
        c.text(f(-6.15, y), {"AgCl": "silver chloride", "AgBr": "silver bromide", "AgI": "silver iodide"}[name], pos="left", gap=0)
        c.text((q[0] + 0.35, q[1]), f"{b:.1f}" if b > 1 else f"{b:.2f}" if b > 0.1 else f"{b:.3f}", pos="right", gap=0, color=MARK)
    c.text((f(math.log10(ROWS[0][1]), 0)[0], 5.0), "in water")
    c.text((f(math.log10(ROWS[0][2]), 0)[0] - 0.6, 5.0), "in ammonia", color=MARK)
