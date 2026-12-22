"""F3, Chapter 6, fig:prp-argon-result. The share of argon from the masses of Rayleigh, and the value of today."""

from _f3_06 import ARGON, LATER, READ, TODAY, U_ARGON, across, held

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

assert 1.7 < (TODAY - ARGON) / U_ARGON < 1.9


@figure("f3-06-argon-result", size=(FULL * 0.85, 1.5), aspect="auto", kind="graph",
        alt="An axis of the share of argon from 0.9 to 1.3 percent. A point at 1.09 with a range of 0.05 on each side, and a dashed line at 1.18, the "
            "value of today, outside the range.")
def argon_result(c):
    f = ph.Frame(c, (0.88, 1.32), (-0.2, 3.6))
    held(c, f, ARGON, U_ARGON, 2.1, READ, cap=0.18, r=3.2)
    c.text(f(ARGON - U_ARGON - 0.01, 2.1), "from the masses of 1894", pos="left", gap=0, color=READ)
    c.segment(f(TODAY, 1.2), f(TODAY, 3.1), color=LATER, width=1.4, dash="dashed")
    c.text(f(TODAY + 0.008, 2.7), "the air of today, 1.18", pos="right", gap=0, color=LATER)
    across(c, f, 0.9, 1.3, (0.9, 1.0, 1.1, 1.2, 1.3), "{:.1f}", "argon among the molecules of nitrogen and argon, in percent", y=1.2, dy=0.12, down=0.5, below=1.25)
