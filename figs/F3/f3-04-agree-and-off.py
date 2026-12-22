"""F3, Chapter 4, fig:tru-agree-and-off. Eighteen laboratories, one peanut butter: scatter of three results and error of the mean."""

import csv
import os
from statistics import median

from _f3_04 import MEAN, READ, ROOT, deviation, mean

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

NIST = 55.9
LABS = {}
with open(os.path.join(ROOT, "data", "F3", "nist-cadmium-2020", "extract", "cadmium.csv"), newline="", encoding="utf-8") as _f:
    for _r in csv.DictReader(_f):
        _v = [_r[k] for k in ("a_mg_per_kg", "b_mg_per_kg", "c_mg_per_kg")]
        if _r["sample"] == "peanut-butter" and all(x != "nan" and x[0] != "<" for x in _v):
            _v = [1000 * float(x) for x in _v]
            LABS[_r["laboratory"]] = (deviation(_v), mean(_v) - NIST)
_s, _d = LABS.pop("D019")
assert abs(_s - 28) < 0.6 and abs(_d + 39) < 0.3 and len(LABS) == 18
assert abs(LABS["D022"][0] - 1.2) < 0.05 and abs(LABS["D022"][1] + 12.6) < 0.05
_order = sorted(LABS.values())
assert abs(median(abs(d) for _, d in _order[:9]) - 2.6) < 0.05 and abs(median(abs(d) for _, d in _order[9:]) - 2.2) < 0.05
assert sorted(round(d, 1) for _, d in _order[-2:]) == [-8.8, -5.9]


@figure("f3-04-agree-and-off", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="A scatter plot of 18 laboratories. The scatter of three results runs from 0 to 10 micrograms per kilogram to the right, and "
            "the error of the mean from minus 15 to plus 10 upwards. The dots with a small scatter are not nearer to zero than the "
            "others. Laboratory D022 lies at 1.2 and minus 12.6.")
def agree_and_off(c):
    top = max(s for s, _ in LABS.values())
    f = ph.Frame(c, (-0.9, top + 0.5), (-18.5, 12))
    c.segment(f(0, -15), f(0, 10), width=0.6)
    c.segment(f(0, -15), f(top + 0.3, -15), width=0.6)
    for k in (-15, -10, -5, 0, 5, 10):
        c.segment(f(0, k), f(-0.06, k), width=0.6)
        c.text(f(-0.12, k), f"{k:+d}".replace("-", "\u2212") if k else "0", size="footnotesize", pos="left", gap=0)
    for k in range(0, int(top) + 1):
        c.segment(f(k, -15), f(k, -15.4), width=0.6)
        c.text(f(k, -16.4), str(k), size="footnotesize", pos="center")
    c.segment(f(0, 0), f(top + 0.3, 0), color=MEAN, width=0.9, dash="dashed")
    c.text(f(top + 0.3, 1.0), "the value of NIST", pos="left", gap=0, color=MEAN)
    for name, (s, d) in LABS.items():
        c.point(f(s, d), color=READ, r=3.0)
        if name == "D022":
            c.text(f(s + 0.12, d), "D022", pos="right", gap=0, size="footnotesize", color=READ)
    c.text(f((top + 0.3) / 2, -18.1), "scatter of the three results, in µg/kg", pos="center")
    c.text(f(-0.9, 11.8), "mean minus the value of NIST, in µg/kg", pos="right", gap=0)
