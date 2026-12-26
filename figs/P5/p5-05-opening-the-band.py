"""P5, Chapter 5, fig:hcl-opening. The band of hydrogen chloride of 1960, traced from the printed record."""

import csv
from pathlib import Path

from _p5_05 import FULL, Frame, base, figure, page, say, says

H = 3.5
RECORD = Path(__file__).resolve().parents[2] / "data/P5/hcl-band-1960/extract/record.csv"


@figure("p5-05-opening-the-band", size=(FULL, H), kind="spectrum",
        alt="A pen curve from 2656 to 3127 waves in a centimetre that hangs down in many narrow gaps. The gaps stand in pairs, a deep one and a less deep one to its left. They form two hills that hang down, with an empty place near 2886 between them.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (2650, 3130), (-104, 0), (0.35, 1.25, 12.95, 8.3))
    rows = [tuple(float(v) for v in row.values()) for row in csv.DictReader(RECORD.open())]
    c.polygon([f(x, -t + 0.25) for x, t, _ in rows] + [f(x, -b - 0.25) for x, _, b in reversed(rows)], color="ink", width=0.2, fill="ink")
    base(c, f, "", range(2700, 3101, 100), over=0.25)
    say(c, 13.2, 0.4, "more energy, cm⁻¹", pos="left", color="mutedtext")
    says(c, 0.35, 0.4, "measured in 1960, traced by us", pos="right")
