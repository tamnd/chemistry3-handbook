"""O1, Chapter 8, fig:sub-partner. More of the partner: it speeds up 2-iodooctane (Hughes and co-authors, 1935) and does nothing to
1-bromo-2,2-dimethylpropane (Dostrovsky and Hughes, 1946)."""

import math

import numpy as np
from _o1_08 import CENTRE, IN, page, table, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def speed(run):
    """The constant of the loss of rotation in 1/s: the slope of ln(angle) against time."""
    rows = [r for r in table("hughes-1935", "runs") if r["experiment"] == run]
    t = np.array([float(r["seconds"]) for r in rows])
    return float(rows[0]["b_mol_per_l"]), -np.polyfit(t, [math.log(float(r["degrees"])) for r in rows], 1)[0]


LEFT = [speed(n) for n in ("10", "11", "8")]
RIGHT = [(float(r["hydroxide_mol_per_l"]), float(r["k_1e-7_per_s"])) for r in table("hydroxide-1946", "hydroxide")]
SLOPE = sum(b * k for b, k in LEFT) / sum(b * b for b, _ in LEFT)
assert all(abs(k / b / SLOPE - 1) < 0.08 for b, k in LEFT) and max(k for _, k in RIGHT) / min(k for _, k in RIGHT) < 1.01


@figure("o1-08-partner-does-not-count", size=(FULL, 2.6), kind="graph",
        alt="Two graphs of a rate against the amount of the partner, both from 0 to 0.2 mol/L. Left, 2-iodooctane with iodide: three points at 0.102, 0.106 "
            "and 0.182 mol/L on a line that starts at zero and rises. Right, 1-bromo-2,2-dimethylpropane with hydroxide: three points at 0.015, "
            "0.075 and 0.200 mol/L on a level line at 1.54.")
def partner(c):
    page(c, FULL, 2.6)
    for x, name, pts, top, step, colour, unit, partner in (
            (0.95, "2-iodooctane", [(b, 1e4 * k) for b, k in LEFT], 6, 2, IN, "$10^{-4}$ 1/s", "iodide"),
            (7.9, "1-bromo-2,2-dimethylpropane", RIGHT, 2.0, 0.5, CENTRE, "$10^{-7}$ 1/s", "hydroxide")):
        f = ph.Frame(c, (0, 0.22), (0, top), box=(x, 1.15, x + 5.1, 5.0))
        for v in np.arange(0, top + 1e-9, step):
            c.segment(f(0, v), f(0.22, v), color="light", width=0.6)
            c.text((x - 0.15, f(0, v)[1]), "$%g$" % v, pos="left", gap=0)
        for v in (0, 0.05, 0.10, 0.15, 0.20):
            c.segment(f(v, 0), f(v, 0) + [0, -0.08], color="ink", width=0.8)
            c.text(f(v, 0) + np.array([0, -0.36]), "$%.2f$" % v if v else "$0$")
        c.path([(x, 5.15), (x, 1.15), (x + 5.25, 1.15)], color="ink", width=0.8)
        if x < 5:
            c.path([f(0, 0), f(0.2, 1e4 * SLOPE * 0.2)], color=colour, width=1.1)
        else:
            c.path([f(0, 1.54), f(0.22, 1.54)], color=colour, width=1.1)
        for p in pts:
            c.circle(f(*p), 0.11, fill=colour, color="white", width=0.5)
        words(c, x + 2.6, 6.2, name, colour)
        words(c, x - 0.1, 5.55, "rate constant in " + unit, "mutedtext", "right")
        words(c, x + 2.6, 0.25, partner + " in mol/L", "mutedtext")
