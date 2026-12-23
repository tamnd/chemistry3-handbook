"""E1, Chapter 5, fig:tea-spread. Caffeine of one espresso in 13 chains and groups of shops (Wierzejska and Gielecinska 2024)."""

import csv
import pathlib

from _e1_05 import CAFFEINE, page, say

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = sorted((r for r in csv.DictReader(pathlib.Path("data/E1/caffeine-of-cups/extract/outlets.csv").open()) if r["drink"] == "espresso"), key=lambda r: float(r["mean_mg"]))
assert len(ROWS) == 13 and min(float(r["low_mg"]) for r in ROWS) == 32.5 and max(float(r["high_mg"]) for r in ROWS) == 153.0


@figure("e1-05-one-coffee-is-no-number", size=(FULL, 2.2), kind="graph",
        alt="Thirteen upright lines, one for each chain or group of shops, for the caffeine of one espresso in milligrams. The means go from 48 to 143, and the single samples from 33 to 153.")
def spread(c):
    page(c, FULL, 2.2)
    f = ph.Frame(c, (0, 14), (0, 160), box=(1.2, 0.95, 13.1, 4.75))
    f.axes("", "", xticks=(), yticks=(0, 40, 80, 120, 160))
    say(c, 1.4, 5.25, "mg of caffeine in one espresso", pos="right")
    for k, r in enumerate(ROWS):
        low, mean, high = (float(r[n]) for n in ("low_mg", "mean_mg", "high_mg"))
        c.segment(f(k + 1, low), f(k + 1, high), color=CAFFEINE, width=1.6)
        for v in (low, high):
            c.segment((f(k + 1, v)[0] - 0.12, f(k + 1, v)[1]), (f(k + 1, v)[0] + 0.12, f(k + 1, v)[1]), color=CAFFEINE, width=1.2)
        c.circle(f(k + 1, mean), 0.1, color=CAFFEINE, width=0.8, fill=CAFFEINE)
    say(c, 7.15, 0.5, "13 chains and groups of shops, from the lowest to the highest mean", "mutedtext")
