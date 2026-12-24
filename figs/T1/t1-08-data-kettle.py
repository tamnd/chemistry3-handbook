"""T1, Chapter 8, the data lab. The made-up kettle: temperature, water that is left, and power, against the time."""

import csv
from pathlib import Path

from _t1 import ENERGY, WATER, page, words
from _t1_08 import GREY, HOT, plot

from chb.figlib import FULL, figure

H = 3.55
FILE = Path(__file__).resolve().parents[2] / "data" / "T1" / "kettle" / "extract" / "kettle.csv"
ROWS = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(ln for ln in FILE.read_text().splitlines() if not ln.startswith("#"))]
assert len(ROWS) == 43 and ROWS[0]["temperature_C"] == 15.1 and ROWS[-1]["water_g"] == 785


@figure("t1-08-data-kettle", size=(FULL, H), kind="graph",
        alt="Three graphs over one axis of time from 0 to 420 seconds, for a made-up kettle. The temperature climbs from 15 to 100 degrees Celsius in about 187 seconds and stays there. The water on the scale stays at 1000 grams until then and falls to 785 grams. The power stays at 2.2 kilowatts all the time.")
def way(c):
    page(c, FULL, H)
    parts = (("temperature_C", "Temperature, °C", (0, 110), (0, 50, 100), HOT, 5.9, 8.0), ("water_g", "Water on the scale, g", (750, 1025), (800, 900, 1000), WATER, 3.15, 4.95),
             ("power_kW", "Power, kW", (0, 2.6), (0, 1, 2), ENERGY, 1.2, 2.2))
    for k, (key, name, span, ticks, colour, y0, y1) in enumerate(parts):
        at = plot(c, (1.6, y0, 12.6, y1), (0, 430), span, range(0, 421, 60) if k == 2 else (), ticks, "Time, s" if k == 2 else "", name)
        for r in ROWS:
            c.circle(at(r["time_s"], r[key]), 0.05, color=colour, width=0.8, fill=colour)
        c.segment(at(187, span[0]), at(187, span[1]), color=GREY, width=0.9, dash="dashed")
    words(c, 1.6 + 11.0 * 193 / 430, 6.2, "it boils from here on", pos="right", colour=GREY)
