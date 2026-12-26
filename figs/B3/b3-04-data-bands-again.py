"""B3, Chapter 4, fig:rpl-data-bands. Seven shares read from the paper of 1958, data/B3/bands-of-1958/extract/bands.csv, beside the computed curves of _b3_04."""

import csv
from pathlib import Path

from _b3 import cross, page
from _b3_01 import plot, words
from _b3_04 import half, heavy
from chb.figlib import FULL, figure

HEAVY, MIDDLE = "#B45309", "#1E3A8A"
ROWS = list(csv.DictReader((Path(__file__).resolve().parents[2] / "data" / "B3" / "bands-of-1958" / "extract" / "bands.csv").open(encoding="utf-8")))


@figure("b3-04-data-bands-again", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="A falling curve for the heavy band from 0 to 1 generation and another one for the middle band from 1 to 5. Two circles and two crosses lie on the first curve. Five pairs lie near the second one, the first two a little below and the last three a little above it.")
def data_bands(c):
    page(c, FULL, 2.95)
    at = plot(c, 1.4, 1.3, 11.8, 5.3, (0, 5), (0, 100), range(6), range(0, 101, 25), "generations", "percent of the DNA")
    for f, a, b, ink in ((heavy, 0, 1, HEAVY), (half, 1, 5, MIDDLE)):
        c.path([at(a + (b - a) * k / 60, 100 * f(a + (b - a) * k / 60)) for k in range(61)], color=ink, width=2.0)
    seen = []
    for r in ROWS:
        g, share, high = float(r["generations"]), float(r["share_b_percent"]), float(r["heights_percent"])
        ink = HEAVY if r["band_b"] == "heavy" else MIDDLE
        c.circle(at(g, share), 0.13, color=ink, width=1.6)
        cross(c, *at(g, high), 0.1, ink, 1.5)
        seen.append((g, share, high))
    if seen != [(0.3, 62, 59), (0.7, 25, 25), (1.5, 65, 63), (1.9, 48, 48), (2.5, 40, 41), (3.0, 28, 27), (4.1, 14, 15)]:
        raise ValueError(f"the table of the page has other numbers: {seen}")
    words(c, *at(0.12, 8), "heavy band", "right", HEAVY)
    words(c, *at(1.35, 88), "band in the middle", "right", MIDDLE)
    x, y = at(3.55, 88)
    c.circle((x, y), 0.13, color="ink", width=1.6)
    words(c, x + 0.3, y, "by the bells", "right")
    cross(c, x, y - 0.55, 0.1, "#111827", 1.5)
    words(c, x + 0.3, y - 0.55, "by the heights", "right")
