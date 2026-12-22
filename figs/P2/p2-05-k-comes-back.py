"""P2, Chapter 5, fig:far-k-comes-back. Iodine goes into the first bulb: the amounts and the quotient against the time."""

import math

from _p2_05 import K_HI, X_EVEN, X_ODD

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

WHEN, END, DT, RATE = 2.0, 8.0, 0.002, 1.1            # the time has no unit here; the rate is made up


def run():
    h, i, hi = 1 - X_EVEN, 1 - X_EVEN, 2 * X_EVEN
    rows, added = [], False
    for n in range(round(END / DT) + 1):
        t = n * DT
        if t >= WHEN and not added:
            rows.append((t, h, i, hi))
            i, added = i + 1, True
        rows.append((t, h, i, hi))
        step = DT * RATE * (h * i - hi * hi / K_HI)
        h, i, hi = h - step, i - step, hi + 2 * step
    return rows


ROWS = run()
Q = [(t, hi * hi / h / i) for t, h, i, hi in ROWS]
LOW = min(q for _t, q in Q)
assert f"{LOW:.1f}" == "9.6" and f"{Q[0][1]:.0f} {Q[-1][1]:.0f}" == "55 55" and math.isclose(ROWS[-1][3], 2 * X_ODD, abs_tol=0.005)


@figure("p2-05-k-comes-back", size=(FULL, 2.3), panels=2, aspect="auto", kind="graph",
        alt="Two graphs against the time. On the left the amounts: iodine jumps from 0.21 to 1.21 moles and then falls a little, "
            "hydrogen falls from 0.21 to 0.06, and hydrogen iodide rises from 1.58 to 1.88. On the right the quotient drops from 55 "
            "to 9.6 at the same moment and climbs back to 55.")
def k_comes_back(a, b):
    keep = [k for k, r in enumerate(ROWS) if k % 25 == 0 or abs(r[0] - WHEN) < 1.5 * DT]
    pl.plot_frame(a, 0, 8, 0, 2, x="t", y="", xticks=(0, 2), xticklabels=("0", r"\mathrm{iodine\ added}"), yticks=(0, 0.5, 1, 1.5, 2))
    a.text((0, 2), "mol", pos="above", gap=12)
    for col, j, w, y in (("#64748B", 1, r"\mathrm{H_2}", 0.06), ("#7E22CE", 2, r"\mathrm{I_2}", 1.06), ("accent", 3, r"\mathrm{HI}", 1.88)):
        a.path([(ROWS[k][0], ROWS[k][j]) for k in keep], color=col, width=1.4)
        a.label((6.5, y), w, pos="above" if j < 3 else "below", gap=4, color=col)
    pl.plot_frame(b, 0, 8, 0, 60, x="t", y="", xticks=(0, 2), xticklabels=("0", r"\mathrm{iodine\ added}"), yticks=(0, 10, 20, 30, 40, 50, 60))
    b.label((0, 60), r"Q_\mathrm{r}", pos="above", gap=12)
    b.segment((0, 55), (8, 55), color="muted", width=0.8, dash="dashed")
    b.path([Q[k] for k in keep], color="accent", width=1.5)
    b.label((3.2, 55), "K = 55", pos="above", gap=2)
    b.text((WHEN, LOW), "9.6", pos="right", gap=6)
