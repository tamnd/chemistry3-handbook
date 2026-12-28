"""M1, How to use this book, fig:m1-three-marks. Measured, computed and simulated, side by side."""

import csv
from pathlib import Path

from _m1_00 import GREY, ONE, STRUT, TWO, page
from _m1_05 import cut, num, sheet

from chb.figlib import FULL, figure

DATA = Path(__file__).resolve().parents[2] / "data" / "M1" / "staudinger-1953" / "extract"
ROWS = [row for path in sorted(DATA.glob("*.csv")) for row in csv.DictReader(path.open(encoding="utf-8")) if "viscosity_number_times_100" in row]
EIGHT = [(float(row["units"]), float(row["viscosity_number_times_100"])) for row in ROWS]
assert len(EIGHT) == 8
LENGTHS = cut(sheet())[0]


def frame(c, x, y, w, h, below, title, where):
    c.segment((x, y), (x + w, y), color="ink", width=0.9)
    c.segment((x, y), (x, y + h), color="ink", width=0.9)
    c.text((x + w / 2, y - 0.38), STRUT + below, gap=0)
    c.text((x + w / 2, y + h + 0.72), STRUT + rf"\textbf{{{title}}}", gap=0)
    c.text((x + w / 2, y + h + 0.24), STRUT + where, color="mutedtext", gap=0)


@figure("m1-00-three-marks", size=(FULL, 1.95), kind="graph",
        alt="Three small graphs. Measured: eight full dots rise in a nearly straight line, the thickening of a solution against the length of the chains. Computed: a smooth line that falls from left to right, the share of the chains of each length. "
            "Simulated: open rings that scatter around a falling course, the same share from 1000 digits.")
def marks(c):
    page(c, FULL, 1.95)
    y, w, h = 0.75, 3.75, 2.75
    xs = (0.3, 4.85, 9.4)
    frame(c, xs[0], y, w, h, "units in a chain", "measured", "Staudinger, eight samples")
    for n, v in EIGHT:
        c.point((xs[0] + w * n / 820, y + h * v / 56), color=ONE, r=2.6)
    top = 0.13
    frame(c, xs[1], y, w, h, "units in a chain", "computed", "the law of Flory")
    c.path([(xs[1] + w * (n - 1) / 30, y + h * num(0.9, n) / top) for n in range(1, 31)], color=ONE, width=1.6)
    frame(c, xs[2], y, w, h, "units in a chain", "simulated", f"{len(LENGTHS)} chains from digits")
    for n in range(1, 31):
        v = LENGTHS.count(n) / len(LENGTHS)
        assert v < top, (n, v)
        c.circle((xs[2] + w * (n - 1) / 30, y + h * v / top), 0.075, fill="white", color=TWO, width=1.2)
    c.segment((xs[0] - 0.2, y), (xs[0] - 0.19, y), color=GREY, width=0.1)
