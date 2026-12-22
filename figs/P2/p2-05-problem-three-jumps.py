"""P2, Chapter 5, fig:far-problem-three-jumps. NO2 goes in at 2 min, the volume doubles at 5 min, the bath gets warmer at 8 min."""

import math

from _p2_05 import AGAIN, K_SPLIT, NO2, PAIR, SPLIT, T0, constant

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

STEP, END, FASTER = 0.002, 12.0, 2.2                   # minutes, and the rate of splitting per minute
HOT = 15.0                                             # degrees, the bath of the third change


def kelvin(t):
    return T0 + (HOT * (1 - math.exp(-(t - 8) / 0.5)) if t > 8 else 0)


def run():
    """The pressures of NO2 and N2O4 (bar); the amounts are kept as pressures at 25 °C in the volume of the moment."""
    one, two = AGAIN
    one, two = one * 0.7, (one * 0.7) ** 2 / K_SPLIT   # a mixture at rest
    out, done = [], set()
    for i in range(int(END / STEP) + 1):
        t = i * STEP
        for when, what in ((2, "more"), (5, "room")):
            if t >= when and what not in done:
                done.add(what)
                out.append((t, one, two))
                one, two = (one + 0.35, two) if what == "more" else (one / 2, two / 2)
        w = kelvin(t) / T0
        out.append((t, one * w, two * w))
        k = K_SPLIT * constant(SPLIT, kelvin(t)) / constant(SPLIT)
        speed = FASTER * (two - w * one * one / k)
        two -= STEP * speed
        one += 2 * STEP * speed
    return out


ROWS = run()


def rest(t):
    """The quotient just before the time t."""
    _t, one, two = [r for r in ROWS if r[0] < t - 1e-9][-1]
    return one * one / two


assert [f"{rest(t):.2f}" for t in (2, 5, 8)] == ["0.15"] * 3 and f"{rest(12.0):.2f}" == f"{constant(SPLIT, T0 + HOT):.2f}" == "0.45"


@figure("p2-05-problem-three-jumps", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Pressures of NO2 and N2O4 against the time from 0 to 12 minutes. At 2 minutes NO2 jumps up and falls again, while N2O4 "
            "rises slowly. At 5 minutes both drop to one half, and then NO2 rises and N2O4 falls. From 8 minutes on, without a "
            "jump, NO2 rises more and N2O4 falls more.")
def problem_three_jumps(c):
    pl.plot_frame(c, 0, 12, 0, 1.0, x="t", y="", xunit="min", xticks=(0, 2, 4, 5, 6, 8, 10, 12), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0))
    c.text((0, 1.0), "bar", pos="above", gap=14)
    for t in (2, 5, 8):
        c.segment((t, 0), (t, 1.0), color="muted", width=0.7, dash="dashed")
    keep = [r for i, r in enumerate(ROWS) if i % 25 == 0 or any(abs(r[0] - t) < 1.5 * STEP for t in (2, 5))]
    c.path([(t, one) for t, one, _two in keep], color=NO2, width=1.3)
    c.path([(t, two) for t, _one, two in keep], color=PAIR, width=1.3)
    c.label((0.9, ROWS[0][1]), r"\mathrm{NO_2}", pos="below", color=NO2)
    c.label((0.9, ROWS[0][2]), r"\mathrm{N_2O_4}", pos="above", color=PAIR)
