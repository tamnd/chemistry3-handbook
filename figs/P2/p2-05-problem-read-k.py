"""P2, Chapter 5, fig:far-problem-read-k. A <=> 2 B in water, from 1 mol/L of A; made-up rates that give K = 3.6."""

from _p2_05 import BACKWARD

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

K, KF, STEP = 3.6, 0.075, 0.02


def run(end):
    """A and B in mol/L each STEP seconds: dA/dt = -kf A + kf B^2 / K, by the midpoint rule."""
    def speed(a):
        return KF * (a - (2 * (1 - a)) ** 2 / K)

    a, out = 1.0, []
    for i in range(int(end / STEP) + 1):
        out.append((i * STEP, a, 2 * (1 - a)))
        a -= STEP * speed(a - STEP / 2 * speed(a))
    return out


ROWS = run(80)
assert f"{ROWS[-1][1]:.2f} {ROWS[-1][2]:.2f}" == "0.40 1.20" and abs(1.2 ** 2 / 0.4 - K) < 1e-9
assert next(t for t, a, _b in ROWS if a < 0.41) < 40


@figure("p2-05-problem-read-k", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="Concentrations against the time from 0 to 60 seconds. A starts at 1.0 and falls to 0.40 moles per litre. B starts at zero "
            "and rises to 1.2. Both curves are flat after about 40 seconds.")
def problem_read_k(c):
    pl.plot_frame(c, 0, 60, 0, 1.4, x="t", y="", xunit="s", xticks=(0, 10, 20, 30, 40, 50, 60),
                  yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4))
    rows = [r for r in ROWS[::20] if r[0] <= 60]
    c.curve([(t, a) for t, a, _b in rows], color=BACKWARD)
    c.curve([(t, b) for t, _a, b in rows], color="accent")
    c.text((50, 0.40), "A", pos="above", gap=4, color=BACKWARD)
    c.text((50, 1.20), "B", pos="above", gap=4, color="accent")
    c.text((0, 1.4), "mol/L", pos="above", gap=14)
