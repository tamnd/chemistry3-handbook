"""M3, Chapter 2, Paper lab. The pattern and the net."""

# names
import csv
from pathlib import Path

from _m3 import page, rect, says, words
from _micro import cells, grains

from chb.figlib import FULL, figure
# end

H = 2.85


@figure("m3-02-lab-pattern-to-count", size=(FULL, H), kind="drawing",
        alt="On the left a square pattern of sixty patches, light and dark. On the right an empty square of the same size with ten rows of ten small crosses.")
def draw(c):
    page(c, FULL, H)
    S = 6.2
    with open(Path(__file__).parents[2] / "data/M3/grains-model/extract/starts.csv", encoding="utf-8") as f:
        lines = list(csv.DictReader(f))
    seeds = [(float(r["x"]), float(r["y"])) for r in lines]
    grains(c, cells(seeds, 20.0, 20.0), 0.35, 0.65, S / 20, fill=lambda i: "#8B95A3" if lines[i]["dark"] == "1" else "#F3F4F6", width=0.8)
    rect(c, 6.9, 0.65, 6.9 + S, 0.65 + S, width=1.4)
    for i in range(10):
        for j in range(10):
            x, y = 6.9 + S / 20 * (1 + 2 * i), 0.65 + S / 20 * (1 + 2 * j)
            c.segment((x - 0.07, y), (x + 0.07, y), width=1.0)
            c.segment((x, y - 0.07), (x, y + 0.07), width=1.0)
    says(c, 13.35, 0.27, "invented by a program")
