"""E1, Chapter 5, fig:tea-servings. Caffeine in seven servings, from the page of the European Food Safety Authority."""

import csv
import pathlib

from _e1_05 import COFFEE, TEA, bars, page, ruler, say

from chb.figlib import FULL, figure

ROWS = list(csv.DictReader(pathlib.Path("data/E1/caffeine-of-cups/extract/servings.csv").open()))
SHADE = {"espresso": COFFEE, "filter coffee": COFFEE, "black tea": TEA, "cola": "#7F1D1D", "energy drink": "#1D4ED8"}
assert len(ROWS) == 7 and max(float(r["caffeine_mg"]) for r in ROWS) == 90


@figure("e1-05-mg-per-serving", size=(FULL, 2.4), kind="graph",
        alt="Lying bars for the caffeine in seven servings: espresso 60 mL 80 mg, filter coffee 200 mL 90 mg, black tea 220 mL 50 mg, cola 355 mL 40 mg, energy drink 250 mL 80 mg, "
            "plain chocolate 50 g 25 mg, milk chocolate 50 g 10 mg.")
def servings(c):
    page(c, FULL, 2.4)
    ruler(c, 5.0, 0.078, range(0, 101, 20), 0.75, 5.55, "mg")
    items = [(f"{r['serving']}, {r['amount']} {r['unit']}", float(r["caffeine_mg"]), SHADE.get(r["serving"], "#6B4226"), f"{float(r['caffeine_mg']):.0f}") for r in ROWS]
    bars(c, items, 5.0, 5.15, 0.078, step=0.68, high=0.42)
    say(c, 5.0, 5.85, "caffeine in one serving", "mutedtext", "right")
