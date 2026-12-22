"""F2, Chapter 14, fig:emg-lab-months. The incidents of data/F2/csb-lab-incidents by month, for schools and for universities."""

import csv
import pathlib

from _f2_14 import GOOD, SPILL, STEEL, WATER, tint, words

from chb.figlib import FULL, figure

HERE = pathlib.Path(__file__).resolve().parents[2]
ROWS = [(int(r["month"]), r["kind"]) for r in csv.DictReader((HERE / "data/F2/csb-lab-incidents/extract/incidents.csv").open(encoding="utf-8"))]
COUNT = {k: [ROWS.count((m, k)) for m in range(1, 13)] for k in ("school", "university")}
assert COUNT["school"] == [11, 8, 5, 5, 11, 4, 1, 0, 6, 9, 5, 1]
assert COUNT["university"] == [9, 19, 12, 8, 14, 15, 11, 12, 16, 17, 5, 6]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


@figure("f2-14-lab-months", size=(FULL, 2.7), kind="graph",
        alt="Two rows of bars for the twelve months with the same scale. Schools, 66 incidents: 11, 8, 5, 5, 11, 4, then 1 in July and 0 in August, then 6, 9, 5, 1. Universities, 144 incidents: 9, 19, 12, 8, 14, 15, 11 in July and 12 in August, then 16, 17, 5, 6. July and August stand on a pale stripe. A dashed line in each row shows an even year, 5.5 and 12 in each month.")
def months(c):
    c.view(0, 13.4, 0, 6.83)
    x0, w, u = 2.9, 0.86, 0.105
    c.polygon([(x0 + 6 * w, 0.25), (x0 + 8 * w, 0.25), (x0 + 8 * w, 6.4), (x0 + 6 * w, 6.4)], fill=tint(SPILL, 0.82), color=None)
    words(c, x0 + 7 * w, 6.12, "summer", color=SPILL)
    for kind, base, colour, name, n in (("school", 4.05, GOOD, "schools", 66), ("university", 0.75, WATER, "universities", 144)):
        assert sum(COUNT[kind]) == n
        words(c, 0.1, base + 1.25, r"\textbf{" + name + "}", pos="right", color=colour)
        words(c, 0.1, base + 0.8, f"{n} incidents", pos="right")
        c.path([(x0, base), (x0 + 12 * w, base)], width=1.0)
        even = n / 12 * u
        for i, k in enumerate(COUNT[kind]):
            a, b = x0 + i * w + 0.12, x0 + (i + 1) * w - 0.12
            if k:
                c.polygon([(a, base), (b, base), (b, base + k * u), (a, base + k * u)], fill=tint(colour, 0.35), color=None)
            top = k * u if abs(k * u + 0.2 - even) > 0.15 else even
            words(c, (a + b) / 2, base + top + 0.2, str(k), size="scriptsize")
            words(c, (a + b) / 2, base - 0.27, MONTHS[i], size="scriptsize", color=STEEL)
        c.path([(x0, base + even), (x0 + 12 * w, base + even)], width=0.9, dash="dashed", color="muted")
    words(c, 0.1, 3.05, "dashed: an even year", pos="right", color="muted", size="small")
