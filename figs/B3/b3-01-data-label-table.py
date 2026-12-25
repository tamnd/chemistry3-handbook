"""B3, Chapter 1, fig:tfp-data-label-table. The six invented counts of data/B3/two-labels, and what decay has taken from them."""

import csv
from pathlib import Path

from _b3 import PHOSPHORUS, SULFUR, note, page, tint
from _b3_01 import plot, words
from chb.figlib import FULL, figure

ROWS = list(csv.DictReader((Path(__file__).resolve().parents[2] / "data" / "B3" / "two-labels" / "extract" / "counts.csv").open(encoding="utf-8")))
HALF = {"sulfur-35": 87.37, "phosphorus-32": 14.27}


@figure("b3-01-data-label-table", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Six bars. Sulfur: 39,960 in all, 23,880 in the water and 7150 with the cells, with short pale parts on top. Phosphorus: 39,990 in all, 1520 in the water and 4530 with the cells, with a long pale part on top that brings the cells to 34,840.")
def data_label_table(c):
    page(c, FULL, 3.0)
    at = plot(c, 1.6, 1.35, 11.6, 5.35, (0, 6.4), (0, 45000), [], [0, 10000, 20000, 30000, 40000], ylabel="counts in a minute", ywords=["0", "10,000", "20,000", "30,000", "40,000"])
    for k, r in enumerate(ROWS):
        ink = SULFUR if r["label"] == "sulfur-35" else PHOSPHORUS
        n, day = int(r["counts_per_minute"]), int(r["day"])
        old = round(n * 2 ** (day / HALF[r["label"]]), -1)
        x = k + 0.2 + (0.4 if k > 2 else 0)
        (a, y0), (b, y1), y2 = at(x, 0), at(x + 0.7, n), at(0, old)[1]
        if day:
            c.path([(a, y1), (b, y1), (b, y2), (a, y2)], closed=True, fill=tint(ink, 0.85), color=ink, width=0.8, dash="dashed")
        c.polygon([(a, y0), (b, y0), (b, y1), (a, y1)], fill=ink, color=ink, width=1.0)
        m = (a + b) / 2
        show = f"{n:,}" if n >= 10000 else str(n)
        inside = y1 - y0 > 0.6
        words(c, m, y1 - 0.25 if inside else y1 + 0.24, show, colour="white" if inside else "ink", size="footnotesize")
        if day:
            words(c, m, y2 + 0.24, f"{old:,.0f}" if old >= 10000 else f"{old:.0f}", colour="mutedtext", size="footnotesize")
        words(c, m, 1.08, {"all": "all", "water": "water", "cells": "cells"}[r["glass"]])
        words(c, m, 0.68, f"day {day}", colour="mutedtext")
    words(c, at(1.55, 0)[0], 0.22, "\\textsuperscript{35}S", colour="#8A5A00")
    words(c, at(4.95, 0)[0], 0.22, "\\textsuperscript{32}P", colour=PHOSPHORUS)
    note(c, 13.4, 7.2)
