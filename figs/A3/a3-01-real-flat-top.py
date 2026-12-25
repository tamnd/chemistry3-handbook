"""A3, Chapter 1, fig:ins-real-top. A measured chromatogram (data/F5/liquid-chromatogram), its first four minutes and its flat top."""

import csv
import pathlib

from _a3 import ANALYTE, DISTURB, page
from _a3_01 import plot
from chb.figlib import FULL, figure

FILE = pathlib.Path(__file__).resolve().parents[2] / "data/F5/liquid-chromatogram/extract/standard-1.00.csv"
with FILE.open() as h:
    ROWS = [(float(r["time_min"]), int(r["signal"]) / 1e6) for r in csv.DictReader(h)]
TOP = max(y for _, y in ROWS)
FLAT = [t for t, y in ROWS if y == TOP]


@figure("a3-01-real-flat-top", size=(FULL, 2.6), kind="graph",
        alt="Left: a measured signal against the time from 0 to 4 minutes, with a large peak between 2 and 3 minutes that is cut off at 3.82 million units. Right: "
            "the same peak from 2.2 to 3.0 minutes, drawn larger as points. The points of the top lie on a level line, 51 of them in a row.")
def top(c):
    page(c, FULL, 2.6)
    f = plot(c, (1.0, 1.35, 6.2, 5.45), (0, 4), (0, 4.2), range(5), range(5), "time, min", "signal, millions")
    c.path([tuple(f(t, y)) for t, y in ROWS if t <= 4], color=ANALYTE, width=1.2)
    a, b = f(2.2, 3.0), f(3.0, 4.2)
    c.path([tuple(a), (b[0], a[1]), tuple(b), (a[0], b[1])], color=DISTURB, width=0.9, closed=True)
    g = plot(c, (8.2, 1.35, 13.1, 5.45), (2.2, 3.0), (3.0, 4.2), (2.2, 2.4, 2.6, 2.8, 3.0), (3, 3.5, 4), "time, min", "", xat=3.0)
    for p, q in (((b[0], a[1]), (8.2, 1.35)), ((b[0], b[1]), (8.2, 5.45))):
        c.segment(p, q, color=DISTURB, width=0.6, dash="dashed")
    for t, y in ROWS:
        if 2.2 <= t <= 3.0 and y >= 3.0:
            p = g(t, y)
            c.circle(tuple(p), 0.045, n=12, fill=ANALYTE, color=ANALYTE, width=0.2)
    c.text((g(2.6, 0)[0], g(0, TOP)[1] + 0.35), f"{len(FLAT)} equal readings", color=ANALYTE)
