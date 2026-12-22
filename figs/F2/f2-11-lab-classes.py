"""F2, Chapter 11, fig:air-lab-classes. The 108 entries of data/F2/ghs-registry as squares: the flame, and the codes for air and water."""

import csv
import pathlib

from _f2_11 import HOT, NITROGEN, STEEL, tint

from chb.figlib import FULL, figure

HERE = pathlib.Path(__file__).resolve().parents[2]
ROWS = [r for r in csv.DictReader((HERE / "data/F2/ghs-registry/extract/registry.csv").open(encoding="utf-8")) if r["entry"] != "none"]
FAMILY = {"H250", "H251", "H252", "H260", "H261"}


def group(row):
    codes = set(row["statements"].split())
    if codes & FAMILY:
        assert "GHS02" in row["pictograms"]
        return 0
    if "EUH014" in codes:
        assert "GHS02" not in row["pictograms"]
        return 1
    return 2 if "GHS02" in row["pictograms"] else 3


COUNT = [sum(group(r) == g for r in ROWS) for g in range(4)]
assert COUNT == [5, 2, 31, 70] and len(ROWS) == 108
LOOK = [(HOT, "a code for air or water"), (NITROGEN, "reacts violently with water, no flame"), (tint(HOT, 0.7), "a flame, but no such code"), (tint(STEEL, 0.75), "neither")]


@figure("f2-11-lab-classes", size=(FULL, 1.75), kind="graph",
        alt="One hundred and eight squares, one for each entry. 5 are dark orange: a flame and a code for air or water. 31 are pale orange: a flame, but no such code. 2 are blue: they react violently with water and have no flame. 70 are grey: neither.")
def squares(c):
    c.view(0, 13.4, 0, 4.42)
    order = [0] * COUNT[0] + [2] * COUNT[2] + [1] * COUNT[1] + [3] * COUNT[3]
    for k, g in enumerate(order):
        x, y = 0.2 + 0.34 * (k // 9), 3.55 - 0.42 * (k % 9)
        c.polygon([(x, y), (x + 0.27, y), (x + 0.27, y + 0.34), (x, y + 0.34)], fill=LOOK[g][0], color=None)
    for j, g in enumerate((0, 2, 1, 3)):
        y = 3.3 - 0.95 * j
        c.polygon([(4.9, y), (5.17, y), (5.17, y + 0.34), (4.9, y + 0.34)], fill=LOOK[g][0], color=None)
        c.text((6.0, y + 0.17), rf"\strut {COUNT[g]}", pos="left", gap=0)
        c.text((6.25, y + 0.17), r"\strut " + LOOK[g][1], pos="right", gap=0)
