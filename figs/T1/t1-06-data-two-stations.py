"""T1, Chapter 6, the data lab. Relative humidity and humidity ratio at two stations on 12 August 2026, from data/T1/two-stations."""

import csv
import os

from _t1 import page
from _t1_06 import WARM, WATER, omega, p_star, plot, words

from chb.figlib import FULL, figure

H = 3.6
TABLE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "T1", "two-stations", "extract", "two-stations.csv")
with open(TABLE, encoding="utf-8") as _f:
    ROWS = list(csv.DictReader(line for line in _f if not line.startswith("#")))
DAY = {name: [(int(r["hour_utc"]), float(r["relative_humidity_percent"]),
               omega(float(r["relative_humidity_percent"]) / 100 * p_star(float(r["temperature_C"])), float(r["pressure_hPa"]) / 10))
              for r in ROWS if r["station"] == name] for name in dict.fromkeys(r["station"] for r in ROWS)}
FIRST, SECOND = DAY
assert len(DAY[FIRST]) == len(DAY[SECOND]) == 24
assert [round(f(v[2] for v in DAY[FIRST]), 1) for f in (min, max)] == [5.7, 7.5]
assert [round(f(v[2] for v in DAY[SECOND]), 1) for f in (min, max)] == [7.0, 8.3]


@figure("t1-06-data-two-stations", size=(FULL, H), kind="graph",
        alt="Two graphs over the 24 hours of 12 August 2026. At the top the relative humidity: in Potsdam it climbs to 94 percent at 4 o'clock and falls to 30 percent at 14 o'clock, in Warnemünde it stays between 57 and 81 percent. At the bottom the water for each kilogram of dry air: between 5.7 and 7.5 grams in Potsdam, and between 7.0 and 8.3 grams in Warnemünde.")
def way(c):
    page(c, FULL, H)
    for k, (y, h, ys, ticks, name) in enumerate(((5.15, 2.75, (0, 100), (0, 50, 100), "relative humidity, percent"), (1.35, 2.35, (0, 10), (0, 5, 10), "water, g for 1 kg of dry air"))):
        at = plot(c, (1.3, y, 11.0, y + h), (0, 23), ys, (0, 4, 8, 12, 16, 20), ticks, "", name, True, over=0.2)
        for station, colour in ((FIRST, WARM), (SECOND, WATER)):
            pts = [at(row[0], row[1 + k]) for row in DAY[station]]
            c.path(pts, color=colour, width=1.6)
            for p in pts:
                c.circle(p, 0.05, color=colour, fill=colour, width=0.4)
            words(c, 11.15, pts[-1][1] + (0.2 if station == SECOND else -0.2), station, pos="right", colour=colour)
    words(c, 6.1, 0.5, "hour of the day, UTC", colour="mutedtext")
