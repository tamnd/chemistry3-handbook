"""P1, Chapter 2, fig:mol-ten-runs. The results of ten simulated runs, each with the error of the budget."""

import math

from _p1_02 import EURO1, NA, VM

from chb.figlib import FULL, figure

CHARGE = 1.602176634e-19
# mean current mA, time s, volume mL, water in degrees, air kPa, and the result in 1e23: the table of the lab page
RUNS = ((75.1, 479, 4.5, 21, 100.0, 6.26), (72.0, 482, 4.6, 26, 97.5, 6.22), (72.3, 480, 4.8, 20, 95.3, 5.92),
        (60.0, 604, 4.4, 18, 102.2, 6.21), (62.1, 569, 4.6, 25, 103.4, 5.93), (74.7, 484, 4.8, 15, 99.3, 5.77),
        (75.9, 453, 4.5, 22, 98.7, 6.09), (65.6, 568, 4.6, 19, 98.3, 6.39), (50.8, 604, 4.0, 20, 97.9, 6.11),
        (53.2, 602, 4.2, 22, 97.6, 6.15))


def result(ma, s, ml, deg, air):
    vapour = 100 * 10 ** (5.40221 - 1838.675 / (deg + 273.15 - 31.737))         # kPa, NIST WebBook
    dry = ml / 1000 * (air - vapour) / 100 * 298.15 / (deg + 273.15)             # L at 25 degrees and 1 bar
    return ma / 1000 * s / (2 * CHARGE) / (dry / VM) / 1e23


FOUND = [result(*r[:5]) for r in RUNS]
assert all(abs(x - r[5]) < 0.006 for x, r in zip(FOUND, RUNS, strict=True)), FOUND
MEAN = sum(FOUND) / 10
SPREAD = math.sqrt(sum((x - MEAN) ** 2 for x in FOUND) / 9)
assert f"{MEAN:.2f}" == "6.10" and f"{SPREAD:.2f}" == "0.19", (MEAN, SPREAD)
INSIDE = sum(abs(x / (NA / 1e23) - 1) < 0.033 for x in FOUND)
assert INSIDE == 7, INSIDE
K = 6.5


@figure("p1-02-ten-runs", size=(FULL, 2.5), kind="graph",
        alt="Ten dots, one for each simulated run, from 5.77 to 6.39, each with a bar of 3.3 percent to both sides. A dashed "
            "line marks the number in the table, 6.02. Three of the ten bars do not reach the line.")
def ten_runs(c):
    def at(v):
        return K * (v - 5.4)
    c.polygon([(at(5.4), 0), (at(6.8), 0), (at(6.8), 5.5), (at(5.4), 5.5)], color="muted", width=0.6, fill="white")
    c.segment((at(NA / 1e23), 0), (at(NA / 1e23), 5.5), color="ink", width=0.8, dash="dashed")
    for i, v in enumerate(FOUND):
        y = 5.0 - 0.5 * i
        c.segment((at(v * 0.967), y), (at(v * 1.033), y), color=EURO1, width=1.4)
        c.circle((at(v), y), 0.1, fill=EURO1, color=EURO1, width=0.5)
        c.text((-0.15, y), f"{i + 1}", pos="left", gap=0, size="footnotesize")
    for m in ("5.4", "5.6", "5.8", "6.0", "6.2", "6.4", "6.6", "6.8"):
        c.segment((at(float(m)), 0), (at(float(m)), -0.1), width=0.6)
        c.text((at(float(m)), -0.12), m, pos="below", gap=0.03, size="footnotesize")
    c.text((-1.0, 2.75), "run", pos="left", gap=0)
    c.label((at(6.0), -0.7), r"N_\mathrm{A}\ (10^{23}\,\mathrm{mol^{-1}})", pos="below", gap=0.05)
