"""T1, Chapter 9, the data lab. The readings of data/T1/boiler-days: made by our own model with errors of chance."""

import csv
from pathlib import Path

from _t1_09 import ENERGY, FULL, SMOKE, WATER, dot, figure, page, plot

H = 3.55
FILE = Path(__file__).resolve().parents[2] / "data" / "T1" / "boiler-days" / "extract" / "boiler-days.csv"
ROWS = list(csv.DictReader(ln for ln in FILE.read_text().splitlines() if not ln.startswith("#")))
assert len(ROWS) == 120


@figure("t1-09-data-boiler", size=(FULL, H), kind="graph",
        alt="Three graphs over the same axis of 120 days. The oxygen in the dry smoke scatters round 7.5 percent and falls between day 46 and day 47 to about 3.5, and stays there. The temperature of the smoke lies between about 140 and 152 degrees Celsius, falls by a few degrees at the same place and climbs slowly before and after it. The gas of the day scatters between about 8 and 14 cubic metres.")
def way(c):
    page(c, FULL, H)
    rows = (("oxygen_percent_dry", "oxygen, percent of the dry smoke", (0, 10), (0, 5, 10), WATER), ("smoke_C", "smoke, °C", (130, 160), (130, 145, 160), SMOKE), ("gas_m3", "gas of the day, m³", (4, 18), (5, 10, 15), ENERGY))
    for k, (key, name, span, ticks, colour) in enumerate(rows):
        y = 6.65 - 2.8 * k
        last = k == 2
        at = plot(c, (1.4, y, 12.8, y + 1.5), (0, 122), span, (0, 20, 40, 60, 80, 100, 120) if last else (), ticks, "day" if last else "", name, grid=True, drop=0.68)
        for r in ROWS:
            v = float(r[key])
            assert span[0] <= v <= span[1], (key, v)
            dot(c, at(int(r["day"]), v), colour, 0.05)
