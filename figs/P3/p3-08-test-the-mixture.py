"""P3, Chapter 8, fig:fug-test. A mixture of 17.4 % ammonia at 300 degrees: six measured points of 1940 and the curve of Peng and Robinson."""

import csv

from _p3_08 import HEAT, WORK, R, blend, dot, line, page, physics, words

from chb.figlib import FULL, figure

T = 573.15
X = {"NH3": 0.174, "N2": 0.206, "H2": 0.62}


def points():
    with open("data/P3/ammonia-mixture-1940/extract/table-5.csv") as h:
        rows = list(csv.DictReader(h))
    return sorted((float(r["p300_atm"]) * 1.01325, float(r["V_cm3_mol"]) / 1000) for r in rows)


@figure("p3-08-test-the-mixture", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="pV/(RT) of the mixture from 0 to 1200 bar at 300 degrees. Six points climb from 1.02 at 101 bar to 1.46 at 1156 bar. The curve touches the first two points and runs below the "
            "others, by 5.5 percent at the last one.")
def test(c):
    page(c, FULL, 3.0)
    f = physics.Frame(c, (0, 1200), (0.9, 1.5), box=(1.1, 1.1, 10.8, 6.7))
    f.axes("", "", "", "", xticks=(0, 200, 400, 600, 800, 1000, 1200), yticks=(0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5), yticklabels=["0.9", "1.0", "1.1", "1.2", "1.3", "1.4", "1.5"])
    c.segment(tuple(f(0, 1)), tuple(f(1200, 1)), color="ink", width=1.0, dash="dashed")
    curve = [(p, blend(X, T, p)[0]) for p in range(1, 1202, 12)]
    line(c, f, curve, WORK, 2.0)
    miss = []
    for p, v in points():
        z = p * v / (R * T)
        miss.append((round(p), round(z, 3), round(100 * (blend(X, T, p)[0] / z - 1), 1)))
        dot(c, f(p, z), HEAT, 0.11)
    assert len(miss) == 6 and -0.8 < miss[0][2] < -0.4 and -1.8 < miss[1][2] < -1.2 and -6.2 < miss[-1][2] < -5.4, miss
    words(c, 10.95, f(0, miss[-1][1])[1], "measured 1940", HEAT, pos="right")
    words(c, 10.95, f(0, curve[-1][1])[1], "computed", WORK, pos="right")
    words(c, 0.1, 7.2, r"$pV_\mathrm{m}/(RT)$", "mutedtext", pos="right")
    words(c, 6.0, 0.35, "pressure in bar")
