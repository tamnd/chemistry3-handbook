"""The rivers of F3, Chapter 12: the places and samples of data/F3/usgs-rivers-2000 (refs/usgsrivers2000.yaml), a cloud that rains,
and the colours of the map. Each number that the text gives is checked here with an `assert`."""

import csv
import math
import os

from _f3_12 import HEAVY, LIGHT, share, weight

from chb.figlib import style

_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "F3", "usgs-rivers-2000", "extract")


def _rows(name):
    with open(os.path.join(_dir, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


STATIONS = {r["station"]: r for r in _rows("stations.csv")}
SAMPLES = [(r["station"], r["date"], float(r["delta_2H_permil"]), float(r["delta_18O_permil"])) for r in _rows("samples.csv")]
BY = {}
for _s, _d, _h, _o in SAMPLES:
    if not math.isnan(_h):
        BY.setdefault(_s, []).append((_d, _h, _o))
VALUES = [h for rows in BY.values() for _, h, _ in rows]


def mean(v):
    v = [x for x in v if not math.isnan(x)]
    return sum(v) / len(v)


def spread(v):
    m = mean(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))


MEANS = {s: mean([h for _, h, _ in rows]) for s, rows in BY.items()}
OXYGEN = {s: mean([o for _, _, o in rows]) for s, rows in BY.items()}
assert (len(STATIONS), len(VALUES), len(MEANS), min(VALUES), max(VALUES)) == (391, 4791, 391, -198.3, 12.4)


def find(name):
    return next(s for s, r in STATIONS.items() if r["name"] == name)


TANANA, FISHEATING = find("Tanana River At Nenana"), find("Fisheating Creek At Palmdale")
assert (f"{MEANS[TANANA]:.1f}", f"{MEANS[FISHEATING]:.1f}") == ("-167.6", "0.6") and (len(BY[TANANA]), len(BY[FISHEATING])) == (10, 12)
assert (f"{weight(MEANS[TANANA]):.7f}", f"{weight(MEANS[FISHEATING]):.7f}") == ("1.0079555", "1.0079818")
assert (min(MEANS, key=MEANS.get), max(MEANS, key=MEANS.get)) == (TANANA, FISHEATING)
assert [f"{1e6 * share(MEANS[s]):.0f}" for s in (TANANA, FISHEATING)] == ["130", "156"]
assert [f"{spread([h for _, h, _ in BY[s]]):.1f}" for s in (TANANA, FISHEATING)] == ["2.6", "6.1"]


def fit(points):
    """Slope and height at zero of the straight line through points, by least squares."""
    a, b = mean([x for x, _ in points]), mean([y for _, y in points])
    s = sum((x - a) * (y - b) for x, y in points) / sum((x - a) ** 2 for x, _ in points)
    return s, b - s * a


PAIRS = [(o, h) for rows in BY.values() for _, h, o in rows if not math.isnan(o)]
_s, _z = fit(PAIRS)
NEAR = [(o, h) for o, h in PAIRS if abs(h - _s * o - _z) < 39]
LINE = fit(NEAR)
assert (len(PAIRS), len(NEAR)) == (4785, 4781) and (f"{LINE[0]:.1f}", f"{LINE[1]:.0f}") == ("8.2", "9")

# A cloud over water with delta 0. The vapour is lighter than the water by 100 permil for hydrogen and by 11 for oxygen, the
# values of refs/usgsranges2002.yaml for 5 degrees (pages 5 and 41). Each rain takes a fifth of the water that is left.
KEEP = 0.8
STEP_H, STEP_O = (1 / (KEEP + (1 - KEEP) / q) for q in (0.900, 0.989))
assert f"{STEP_H:.3f}" == "0.978"


def cloud(n):
    """After n rains: the water left (1 at the start), the delta of the cloud, and the delta of the last rain."""
    return KEEP ** n, 1000 * (0.9 * STEP_H ** n - 1), 1000 * (STEP_H ** n - 1) if n else None


assert [f"{cloud(n)[2]:.0f}" for n in (1, 2, 3, 4)] == ["-22", "-43", "-64", "-84"]
assert [f"{cloud(n)[1]:.0f}" for n in (0, 1, 2, 3, 4)] == ["-100", "-120", "-139", "-157", "-176"]
assert [f"{100 * cloud(n)[0]:.0f}" for n in (1, 2, 3, 4)] == ["80", "64", "51", "41"]
assert f"{cloud(8)[2]:.0f}" == "-161" and f"{100 * cloud(8)[0]:.0f}" == "17"
assert f"{cloud(9)[2]:.0f}" == "-179"
assert f"{(STEP_H ** 8 - 1) / (STEP_O ** 8 - 1):.1f}" == "9.2"

CLASSES = ((-25, 50, HEAVY), (-50, -25, "#" + style.tint(HEAVY[1:], 0.45)), (-75, -50, "#B9A98F"), (-100, -75, "#" + style.tint(LIGHT[1:], 0.4)), (-200, -100, "#23415A"))


def colour_of(delta):
    return next(c for a, b, c in CLASSES if a <= delta < b)


__all__ = ["BY", "CLASSES", "FISHEATING", "LINE", "MEANS", "NEAR", "OXYGEN", "PAIRS", "STATIONS", "TANANA", "VALUES", "cloud", "colour_of", "find", "fit",
           "mean", "spread"]
