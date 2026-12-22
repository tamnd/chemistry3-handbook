"""F3, Chapter 5, fig:bud-millikan-budget. The budget of 1913 and the value of today."""

from _f3_05 import LATER, MEAN, READ, SPREAD, across, held, total

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

OLD, HALF, NEW = 4.774, 0.009, 1.602176634 * 2.99792458
GAP = 100 * (NEW / OLD - 1)
assert f"{NEW:.3f} {GAP:.2f} {total([0.1] * 4):.1f}" == "4.803 0.61 0.2" and 3.0 < (NEW - OLD) / HALF < 3.5


@figure("f3-05-millikan-budget", size=(FULL * 0.95, 2.0), panels=2, cols=2, aspect="auto", kind="graph",
        alt="First panel, bars in percent: viscosity 0.1, plates 0.1, voltmeter 0.1, hairlines 0.1, together 0.2, and the gap to today 0.61. "
            "Second panel, an axis of the charge from 4.76 to 4.81: the value of 1913 at 4.774 with a range of 0.009 on each side, and the "
            "value of today at 4.803, far outside.")
def millikan_budget(cs):
    c = cs[0]
    f = ph.Frame(c, (-0.36, 0.84), (-0.2, 6.6))
    rows = [(k, 0.1, READ) for k in ("viscosity", "plates", "voltmeter", "hairlines")] + [("together", 0.2, SPREAD), ("the gap", GAP, MEAN)]
    for i, (name, u, colour) in enumerate(rows):
        y = 6.1 - i * 1.0 - (0.2 if i > 3 else 0) - (0.2 if i > 4 else 0)
        a, b = f(0, y - 0.3), f(u, y + 0.3)
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], color=colour, width=0.8, fill=colour if i > 3 else tint(READ, 0.7))
        c.text(f(-0.02, y), name, pos="left", gap=0)
        c.text(f(u + 0.02, y), f"{u:.2f}" if i > 4 else f"{u:.1f}", pos="right", gap=0, color=colour)
    c.caption = "in percent"
    c = cs[1]
    f = ph.Frame(c, (4.755, 4.815), (0, 6.2))
    across(c, f, 4.758, 4.812, (4.76, 4.77, 4.78, 4.79, 4.80, 4.81), "{:.2f}", "charge, in the old unit", y=1.6, dy=0.15, down=0.6, below=1.5)
    held(c, f, OLD, HALF, 3.4, SPREAD, cap=0.2)
    c.text(f(OLD, 4.3), "1913", pos="center", color=SPREAD)
    c.segment(f(NEW, 1.6), f(NEW, 5.0), color=LATER, width=1.2, dash="dashed")
    c.text(f(NEW, 5.4), "today", pos="center", color=LATER)
    c.caption = "the value"

