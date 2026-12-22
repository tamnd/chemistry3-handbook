"""The data set of the data lab of P2, Chapter 9: phosphate buffers of the National Bureau of Standards, 1943 and 1961."""

import csv
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _table(folder, name):
    with open(os.path.join(ROOT, "data", "P2", folder, "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


PK2 = [(float(r["t_C"]), float(r["pK2"]), float(r["u_pK2"])) for r in _table("phosphate-buffers-nbs", "table-5")]
NH4 = [(float(r["t_C"]), float(r["pKa"])) for r in _table("bates-pinching-1949", "table-3")]
BLOOD = {int(r["t_C"]): float(r["pH"]) for r in _table("phosphate-buffers-nbs", "blood-table-3")}
ACID_1961, BASE_1961 = 0.008695, 0.03043               # mol/kg of KH2PO4 and Na2HPO4, no other salt
CHOSEN = ("A1", "A3", "A4", "A5", "A11", "A6", "A14", "A16")
SERIES_A = {r["solution"]: (float(r["m1"]), float(r["m2"]), float(r["pH_25"])) for r in
            _table("phosphate-buffers-nbs", "table-8")}


def crowd(root):
    """The better axis: the square root of the ionic strength, damped."""
    return root / (1 + 1.25 * root)


def line(points):
    """Intercept, slope and the largest residual of the line of least squares."""
    n = len(points)
    mx, my = sum(x for x, _ in points) / n, sum(y for _, y in points) / n
    b = sum((x - mx) * (y - my) for x, y in points) / sum((x - mx) ** 2 for x, _ in points)
    a = my - b * mx
    return a, b, max(abs(y - a - b * x) for x, y in points)


ROWS = [(math.sqrt(2 * m1 + 3 * m2), ph - math.log10(m2 / m1)) for m1, m2, ph in (SERIES_A[k] for k in CHOSEN)]
BENT = line(ROWS)
STRAIGHT = line([(crowd(r), p) for r, p in ROWS])
ROOT_1961 = math.sqrt(ACID_1961 + 3 * BASE_1961)
POINT_1961 = (ROOT_1961, BLOOD[25] - math.log10(BASE_1961 / ACID_1961))
assert [round(v, 3) for v in BENT] == [7.088, -0.702, 0.024], BENT
assert [round(v, 3) for v in STRAIGHT] == [7.198, -1.526, 0.002], STRAIGHT
assert abs(ROOT_1961 ** 2 - 0.1) < 1e-4 and round(POINT_1961[1], 3) == 6.869
