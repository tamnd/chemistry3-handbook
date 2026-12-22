"""P2, Chapter 7, fig:cat-both-sides. Hydrogen iodide at 700 K from both sides, without and with a catalyst.

The curves are computed from the two rate constants of Bodenstein, with 0.0100 mol/L of H2 and of
I2 at the start, or 0.0200 mol/L of HI. The catalyst makes both constants ten times as large.
"""

import math

import numpy as np
from _p2_07 import K_HI, KB, KF, MARK, PEROXIDE, RED

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

START = 0.0100                                         # mol/L of H2 and of I2
_q = math.sqrt(K_HI) / 2
END = 100 * _q / (1 + _q)                              # percent of the iodine in HI at equilibrium
assert round(END) == 79


def course(times, hi, minutes=240, dt=1.0):
    """The part of the iodine in HI (percent) against the time in min: d[HI]/dt = 2 (kf [H2][I2] - kb [HI]^2)."""
    out, y = [(0.0, 100 * hi / (2 * START))], hi
    for i in range(1, int(minutes * 60 / dt) + 1):
        def f(y):
            return 2 * times * (KF * (START - y / 2) ** 2 - KB * y ** 2)
        k1 = f(y)
        y += dt * f(y + dt / 2 * k1)
        if i % 60 == 0:
            out.append((i * dt / 60, 100 * y / (2 * START)))
    return out


ALL = {(times, side): course(times, side * 2 * START) for times in (1, 10) for side in (0, 1)}
assert all(abs(ALL[10, side][-1][1] - END) < 0.01 and abs(ALL[1, side][-1][1] - END) < 3 for side in (0, 1))
T90 = {times: float(np.interp(0.9 * END, [p[1] for p in ALL[times, 0]], [p[0] for p in ALL[times, 0]])) for times in (1, 10)}
assert round(T90[1]) == 152 and round(T90[10]) == 15


@figure("p2-07-both-sides", size=(FULL, 2.7), panels=2, aspect="auto", share=True, kind="graph",
        alt="Two graphs of the part of the iodine that is in hydrogen iodide against time in minutes. In each, one curve starts "
            "at 0 percent, from hydrogen and iodine, and one at 100 percent, from hydrogen iodide. Both end at 79 percent. "
            "Without a catalyst the curves have nearly met after four hours, with it after half an hour.")
def both_sides(a, b):
    for c, times in ((a, 1), (b, 10)):
        pl.plot_frame(c, 0, 240, 0, 105, x="t", y="", xunit="min", xticks=(0, 60, 120, 180, 240), yticks=(0, 25, 50, 75, 100))
        c.segment((0, END), (240, END), color=MARK, width=0.8, dash="dashed")
        c.curve(ALL[times, 0], color=PEROXIDE, width=1.5)
        c.curve(ALL[times, 1], color=RED, width=1.5)
        c.text((60, END) if times == 1 else (236, END), r"79\,\%", pos="below left", color=MARK, gap=3)
    a.text((62, 40), "from $\\mathrm{H_2 + I_2}$", pos="right", color=PEROXIDE)
    a.text((110, 96), "from HI", pos="right", color=RED)
    a.text((0, 105), "percent of the iodine in HI", pos="above right", gap=5)
    a.caption, b.caption = "no catalyst", "both rates ten times faster"
