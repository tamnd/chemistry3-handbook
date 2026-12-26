"""P5, Chapter 6, fig:nmd-needles. The band of the umbrella of ammonia, traced from the report of 1960."""

import csv
from pathlib import Path

from _p5 import SHAKE, page, says
from _p5_06 import Axis

from chb.figlib import figure

FILE = Path(__file__).resolve().parents[2] / "data/P5/nbs-gas-bands-1960/extract/nh3-record.csv"
with open(FILE, encoding="utf-8") as f:
    ROWS = [(float(r["wavenumber_cm-1"]), float(r["top"]), float(r["bottom"])) for r in csv.DictReader(f) if r["strip"] == "2"]


@figure("p5-06-ammonia-has-two-needles", size=(5.3, 2.35), kind="spectrum",
        alt="The recorded curve of ammonia from 995 on the left to 860 on the right, with more light taken downward. Many fine lines go down in groups about 20 apart. Between them stand two very deep places, near 965 and near 931.")
def needles(c):
    page(c, 5.3, 2.35)
    a = Axis(c, 0.6, 12.9, 997, 860, 1.3)
    a.draw((980, 960, 940, 920, 900, 880))
    y = lambda v: 5.0 - 3.5 * v / 100
    line = []
    for place, top, bottom in ROWS:
        if 860 <= place <= 997:
            line += [(a(place), y(top)), (a(place), y(bottom))]
    c.path(line, color="ink", width=0.6)
    for p in (965, 931):
        c.arrow((a(p), 5.55), (a(p), 5.1), color=SHAKE, width=1.4)
        c.text((a(p), 5.55), rf"\strut {p}", pos="right", size="small", color=SHAKE, gap=4)
    c.text((0.6, 5.65), r"\strut $\downarrow$ more light taken", pos="right", size="small", gap=0)
    says(c, 13.2, 5.65, "measured in 1960, traced by us")
