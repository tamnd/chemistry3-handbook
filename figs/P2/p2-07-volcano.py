"""P2, Chapter 7, fig:cat-volcano. Formic acid on twelve metals: the heat of the salt, and the temperature for one fixed rate.

Measured by Rootsaert and Sachtler in 1960 and read from their graph by the authors of suvarna2025."""

import csv

from _p2_07 import MARK, PEROXIDE, RED

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

with open("data/P2/formic-acid-volcano/extract/volcano.csv", encoding="utf-8") as f:
    METALS = {r["metal"]: (float(r["formate_kJ_per_mol"]), float(r["temperature_K"])) for r in csv.DictReader(f)}
assert min(METALS, key=lambda m: METALS[m][1]) == "Pt" and len(METALS) == 12
SIDE = {"Pd": "right", "Rh": "right", "Co": "left", "Ir": "right", "Pt": "left", "Au": "right"}


@figure("p2-07-volcano", size=(WIDE, 3.0), aspect="auto", kind="graph",
        alt="Twelve metals in a graph with the temperature growing downward. Gold and silver are low at the left, platinum and iridium "
            "at the top near 320 kilojoule per mole, and ruthenium, copper, nickel, cobalt, iron and tungsten go down to the "
            "right. Two straight lines through the two sides make the shape of a mountain.")
def volcano(c):
    lo, hi = 330, 550
    pl.plot_frame(c, 240, 460, 0, hi - lo, x=r"\text{heat of the salt}", y="", xunit="kJ/mol", xticks=(250, 300, 350, 400, 450),
                  yticks=(0, 50, 100, 150, 200), yticklabels=("550", "500", "450", "400", "350"))
    for names, colour in ((("Au", "Ag", "Pt"), PEROXIDE), (("Ir", "Ru", "Cu", "Ni", "Co", "Fe", "W"), RED)):
        xs, ys = zip(*(METALS[m] for m in names), strict=True)
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        s = sum((x - mx) * (y - my) for x, y in zip(xs, ys, strict=True)) / sum((x - mx) ** 2 for x in xs)
        ends = (255, 327) if colour == PEROXIDE else (320, 452)
        c.segment(*((x, hi - my - s * (x - mx)) for x in ends), color=colour, width=1.0, dash="dashed")
    for m, (x, t) in METALS.items():
        c.point((x, hi - t), color=MARK, r=2.3)
        c.text((x, hi - t), m, pos=SIDE.get(m, "above right"), gap=4)
    c.text((240, hi - lo), "temperature for the same rate, K", pos="above right", gap=5)
    for x, words, colour in ((272, ("held too", "weakly"), PEROXIDE), (410, ("held too", "strongly"), RED)):
        for y, word in zip((152, 138), words, strict=True):
            c.text((x, y), word, pos="center", gap=0, color=colour)
