"""T1, Chapter 10, Section 7. Carbon dioxide in an office on five evenings, minute by minute, from data/T1/room-co2."""

import csv
from pathlib import Path

from _t1_10 import ENERGY, FULL, GREY, OUT, ROUND, WATER, figure, page, plot, poly, words

H = 3.55
FILE = Path(__file__).resolve().parents[2] / "data" / "T1" / "room-co2" / "extract" / "room-co2.csv"
ROWS = list(csv.DictReader(ln for ln in FILE.read_text().splitlines() if not ln.startswith("#")))
DAYS = (("2015-02-02", "18:04", "2 February", GREY, "solid"), ("2015-02-03", "18:12", "3 February", OUT, "dashed"), ("2015-02-05", "18:04", "5 February", WATER, "solid"),
        ("2015-02-06", "18:06", "6 February", ROUND, "dotted"), ("2015-02-09", "18:04", "9 February", ENERGY, "solid"))
OUTSIDE = 440


def minute(t):
    return 60 * int(t[:2]) + int(t[3:5])


def evening(day, start):
    """The points of one evening: hours after the last person has left, and ppm."""
    return [((minute(r["time"]) - minute(start)) / 60, float(r["co2_ppm"])) for r in ROWS if r["date"] == day and 0 <= minute(r["time"]) - minute(start) <= 300]


LINES = {d[0]: evening(d[0], d[1]) for d in DAYS}
assert [round(LINES[d[0]][0][1]) for d in DAYS] == [809, 1205, 846, 780, 1788]


@figure("t1-10-data-room", size=(FULL, H), kind="graph",
        alt="Two graphs over one axis of time from 0 to 5 hours after the last person has left. Above: the carbon dioxide of five evenings. 9 February falls from 1788 to 543 parts per million, 3 February from 1205 to 563, and the other three from about 800 to about 440. Below: the same after 440 have been taken away, on a logarithmic scale. 9 February is nearly a straight line, 5 and 6 February fall more steeply and end in a noisy tail.")
def way(c):
    page(c, FULL, H)
    up = plot(c, (1.5, 5.3, 10.2, 8.0), (0, 5.05), (400, 1850), (), (500, 1000, 1500), "", "Carbon dioxide, ppm", grid=True)
    low = plot(c, (1.5, 1.05, 10.2, 4.1), (0, 5.05), (9, 1500), range(6), (10, 100, 1000), "Hours after the last person has left", "Above 440 ppm, logarithmic", grid=True, log=True)
    for k, (day, _, name, colour, dash) in enumerate(DAYS):
        pts = LINES[day]
        poly(c, up, pts, colour, width=1.2, dash=dash)
        far = next((i for i, (_, v) in enumerate(pts) if v - OUTSIDE < 10), len(pts))      # up to the first minute below 10 ppm
        poly(c, low, [(u, v - OUTSIDE) for u, v in pts[:far]], colour, width=1.2, dash=dash)
        y = 7.6 - 0.55 * k
        c.segment((10.6, y), (11.3, y), color=colour, width=1.6, dash=dash)
        words(c, 11.4, y, name, pos="right", colour=colour)
