"""E1, Chapter 4, fig:sun-limits. The highest percent of eight filters in a product in the European Union, text of 1 May 2026."""

import csv

from _e1_04 import OCR, TEAL, page, say
from _e1_05 import bars, ruler

from chb.figlib import FULL, figure

with open("data/E1/uv-filters/extract/limits.csv", encoding="utf-8") as g:
    ROWS = [(r["filter"], float(r["limit_percent"])) for r in csv.DictReader(g)]
ROWS.sort(key=lambda r: r[1])
GRAINS = ("titanium dioxide", "zinc oxide")


@figure("e1-04-limits-in-the-law", size=(FULL, 2.6), kind="graph",
        alt="Lying bars with the highest percent that the law of the European Union allows. Avobenzone 5, octisalate 5, homosalate 7.34, octinoxate, octocrylene and bemotrizinol 10, titanium dioxide and zinc oxide 25.")
def limits(c):
    page(c, FULL, 2.6)
    ruler(c, 4.0, 0.33, (0, 5, 10, 15, 20, 25), 0.75, 5.85, "")
    say(c, 0.3, 6.2, "at most this many grams in 100 g of the product", pos="right")
    bars(c, [(n, v, TEAL if n in GRAINS else OCR, rf"{v:g}\%") for n, v in ROWS], 4.0, 5.5, 0.33, step=0.61, high=0.4)
    say(c, 0.3, 0.3, "EU, text of 1 May 2026", "mutedtext", "right")
