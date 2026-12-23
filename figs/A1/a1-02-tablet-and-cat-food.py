"""A1, Chapter 2, fig:sep-tablet-cat-food. Eleven laboratories with their result for the tablets and for the cat food (NISTIR 8154, Table 2)."""

import csv
import math
from pathlib import Path

from _a1_02 import ANALYTE, STRUT, TITRANT, WRONG, go, lines, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 3.2
REF = {"tablets": 130.9, "cat food": 3.23}
FOLDER = Path(__file__).resolve().parents[2] / "data/F3/nist-iodine-2016/extract"
ROWS = [r for f in sorted(FOLDER.glob("*.csv")) for r in csv.DictReader(f.open(encoding="utf-8"))]


def kind(r):
    return "cat food" if "cat" in r["sample"].lower() else "tablets"


MEAN = {k: {r["laboratory"]: float(r["mean_mg_per_kg"]) for r in ROWS if kind(r) == k and r["mean_mg_per_kg"] != "nan"} for k in REF}
BOTH = {lab: (MEAN["tablets"][lab], MEAN["cat food"][lab]) for lab in MEAN["tablets"] if lab in MEAN["cat food"]}
assert len(BOTH) == 11, sorted(BOTH)
LOW = min(BOTH, key=lambda k: BOTH[k][1])
HIGH = max(BOTH, key=lambda k: BOTH[k][1])
assert BOTH[LOW] == (131.0, 0.7) and BOTH[HIGH] == (205.0, 30.51), (BOTH[LOW], BOTH[HIGH])


@figure("a1-02-tablet-and-cat-food", size=(FULL, H), aspect="auto", kind="graph",
        alt="Eleven points on scales of equal factors: across, the iodine found in the tablets, from 80 to 250 milligrams per kilogram; up, the iodine found in the cat food, from 0.5 "
            "to 40. Two dashed lines at 130.9 and 3.23 make a cross. Nine points lie near it. One is right for the tablets and at 0.70 for the cat food. One is at 205 and 30.5.")
def points(c):
    page(c, FULL, H)
    f = ph.Frame(c, (math.log10(80), math.log10(250)), (math.log10(0.5), math.log10(40)), box=(1.6, 1.15, 12.6, 7.2))
    f.axes("", "", "", "", xticks=[math.log10(v) for v in (80, 100, 150, 200, 250)], xticklabels=("80", "100", "150", "200", "250"),
           yticks=[math.log10(v) for v in (0.5, 1, 2, 5, 10, 20, 40)], yticklabels=("0.5", "1", "2", "5", "10", "20", "40"), grid=True)
    c.text((1.75, 7.65), STRUT + "found in the cat food, mg/kg", pos="right", color="mutedtext")
    c.text((7.1, 0.3), STRUT + "found in the tablets, mg/kg", color="mutedtext")
    a, b = math.log10(REF["tablets"]), math.log10(REF["cat food"])
    c.segment(f(a, math.log10(0.5)), f(a, math.log10(40)), color=TITRANT, width=1.3, dash="dashed")
    c.segment(f(math.log10(80), b), f(math.log10(250), b), color=TITRANT, width=1.3, dash="dashed")
    for lab, (x, y) in BOTH.items():
        c.circle(f(math.log10(x), math.log10(y)), 0.14, n=28, fill=WRONG if lab in (LOW, HIGH) else ANALYTE, color="white", width=0.8)
    p = f(math.log10(131), math.log10(0.70))
    lines(c, p[0] + 0.5, p[1] + 0.35, ("right for the tablets,", "a fifth for the cat food"), pos="right", color=WRONG)
    p = f(math.log10(205), math.log10(30.51))
    lines(c, p[0] - 0.4, p[1], ("something", "came in"), pos="left", color=WRONG)
    q = f(a, b)
    c.text((q[0] - 0.15, f(a, math.log10(14))[1]), STRUT + "130.9", pos="left", color=TITRANT)
    c.text((f(math.log10(235), b)[0], q[1]), STRUT + "3.23", pos="above", color=TITRANT)
    assert go
