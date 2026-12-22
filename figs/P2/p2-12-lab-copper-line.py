"""P2, Chapter 12, fig:cor-lab-copper-line. Simulated runs of copper on copper. Nobody weighed these plates.

The program lets the law hold and puts in two mistakes: the ammeter shows 2 percent less than the current that flows, and in
run 4 a flake falls off the cathode. Each mass is the difference of two weighings with a random error of 1 mg each.
"""

import random

from _p2_12 import COPPER

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

F, M_CU = 96485.33212, 63.546
RUNS = ((0.200, 10), (0.200, 20), (0.200, 30), (0.200, 40), (0.300, 20))     # the ammeter in A, the time in min
TRUE, WEIGH, FLAKE = 1.02, 1.0, 13.0                                         # factor of the current; mg; mg
GAIN = (39, 81, 122, 146, 122)                                               # mg, the table of the lab
LOSS = (39, 80, 120, 162, 122)
Q = [i * t * 60 for i, t in RUNS]
assert [round(q) for q in Q] == [120, 240, 360, 480, 360]


def law(q):
    return 1000 * M_CU * q / (2 * F)                                         # mg


def line(q, m):
    """The slope of a line through zero in mg/C, and its standard error."""
    b = sum(x * y for x, y in zip(q, m)) / sum(x * x for x in q)
    s2 = sum((y - b * x) ** 2 for x, y in zip(q, m)) / (len(q) - 1)
    return b, (s2 / sum(x * x for x in q)) ** 0.5


def simulate(seed):
    rnd = random.Random(seed)
    err = lambda: rnd.gauss(0, WEIGH) - rnd.gauss(0, WEIGH)                  # noqa: E731
    gain = [law(TRUE * q) + err() - (FLAKE if k == 3 else 0) for k, q in enumerate(Q)]
    loss = [law(TRUE * q) + err() for q in Q]
    return tuple(round(x) for x in gain), tuple(round(x) for x in loss)


def _test():
    assert simulate(12) == (GAIN, LOSS)
    assert [round(law(q)) for q in Q] == [40, 79, 119, 158, 119]
    good = [k for k in range(5) if k != 3]
    b, u = line([Q[k] for k in good] + Q, [GAIN[k] for k in good] + list(LOSS))
    f = 1000 * M_CU / (2 * b)
    assert round(b, 4) == 0.3368 and round(u, 4) == 0.0011 and round(f, -2) == 94300 and round(f * u / b, -2) == 300
    assert round(100 * (F / f - 1), 1) == 2.3 and 6 < (F - f) / (f * u / b) < 8
    b, u = line(Q * 2, GAIN + LOSS)                                          # with the flake
    f = 1000 * M_CU / (2 * b)
    assert round(f, -2) == 96200 and round(f * u / b, -2) == 1300
    return line([Q[k] for k in good] + Q, [GAIN[k] for k in good] + list(LOSS))[0]


FIT = _test()


@figure("p2-12-lab-copper-line", size=(FULL, 2.7), kind="graph",
        alt="Two graphs of the five simulated runs. Left: the copper in milligrams against the charge in coulombs, from 0 to "
            "160 milligrams and 480 coulombs. All points lie near one line through zero. Right: how far each point lies from "
            "the law, in milligrams. Most points lie between 1 below and 4 above it, along a line that climbs to 4 at 480 "
            "coulombs. The cathode of run 4 lies 12 below.")
def copper_line(c):
    f = ph.Frame(c, (0, 520), (0, 180), box=(0, 0, 5.4, 4.6))
    g = ph.Frame(c, (0, 520), (-15, 7.5), box=(7.6, 0, 13.0, 4.6))
    for fr, x0, ticks, low in ((f, 0, (0, 40, 80, 120, 160), 0), (g, 7.6, (-15, -10, -5, 0, 5), -15)):
        c.arrow((x0, 0), (x0, 5.0), width=0.9)
        c.arrow((x0, 0), (x0 + 5.8, 0), width=0.9)
        for v in ticks:
            y = fr(0, v)[1]
            c.segment((x0 - 0.08, y), (x0, y), width=0.8)
            c.text((x0 - 0.18, y), str(v).replace("-", "\u2212"), pos="left", gap=0, size="footnotesize")
        for q in (0, 120, 240, 360, 480):
            x = fr(q, low)[0]
            c.segment((x, 0), (x, -0.08), width=0.8)
            c.text((x, -0.3), str(q), size="footnotesize")
        c.text((x0 + 2.7, -0.8), "charge by the ammeter, in C")
    c.text((0, 5.3), "copper in mg", pos="right", gap=0)
    c.text((7.6, 5.3), "copper less the law, in mg", pos="right", gap=0)
    c.path([f(0, 0), f(505, FIT * 505)], color="accent", width=1.1)
    c.segment(g(0, 0), g(515, 0), color="ink", width=0.9, dash="dashed")
    c.path([g(0, 0), g(505, (FIT - law(1)) * 505)], color="accent", width=1.1)
    for k, q in enumerate(Q):
        for m, d, hollow in ((GAIN[k], -5, False), (LOSS[k], 5, True)):
            for fr, v in ((f, m), (g, m - law(q))):
                c.circle(tuple(fr(q + d, v)), 0.1, n=24, width=1.1, color=COPPER, fill="white" if hollow else COPPER)
    c.circle(tuple(f(40, 160)), 0.1, n=24, width=1.1, color=COPPER, fill=COPPER)
    c.text(f(60, 160), "gain of the cathode", pos="right", gap=0)
    c.circle(tuple(f(40, 144)), 0.1, n=24, width=1.1, color=COPPER, fill="white")
    c.text(f(60, 144), "loss of the anode", pos="right", gap=0)
    c.text(g(448, -12.1), "run 4, a flake?", pos="left", gap=0)
    c.text(g(130, -2.2), "the law with 96,485 C/mol", pos="right", gap=0)
