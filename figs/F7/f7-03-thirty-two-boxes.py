"""F7, Chapter 3, fig:fbd-thirty-two. The 32 crystal classes with four marks, from the table of the program."""

import csv
from pathlib import Path

from _f7 import group
from _f7_03 import page

from chb.figlib import FULL, figure

HERE = Path(__file__).resolve().parents[2] / "data/F7/crystal-classes/extract/classes.csv"
MARKS = [("centre", "centre", "#86198F"), ("only_turns", "only turns", "#1D4ED8"), ("direction", "direction", "#BE123C"), ("voltage", "voltage", "#0D9488")]


@figure("f7-03-thirty-two-boxes", size=(FULL, 3.6), kind="drawing",
        alt="A table of the 32 crystal classes in two halves with four columns for marks. A centre: Ci, C2h, D2h, C4h, D4h, S6, D3d, C6h, D6h, Th, Oh. Only turns: C1, C2, D2, C4, D4, C3, D3, C6, D6, T, O. A direction at rest: C1, C2, Cs, C2v, C4, C4v, C3, C3v, C6, C6v. A voltage from a push: all classes without a centre except O.")
def classes(c):
    page(c, FULL, 3.6)
    rows = list(csv.DictReader(HERE.open()))
    assert len(rows) == 32 and [r["class"] for r in rows if r["centre"] == "no" and r["voltage"] == "no"] == ["O"]
    h = 0.515
    for half in range(2):
        x = 0.25 + 6.75 * half
        for j, (_, words, color) in enumerate(MARKS):
            c.text((x + 1.95 + 1.33 * j, 8.8), words, size="footnotesize", tick=True, color=color)
        c.segment((x, 8.48), (x + 6.45, 8.48), color="muted", width=0.9)
        for k, r in enumerate(rows[16 * half:16 * half + 16]):
            y = 8.2 - h * k
            c.label((x + 0.15, y), group(r["class"]), pos="right", gap=0)
            for j, (key, _, color) in enumerate(MARKS):
                at = (x + 1.95 + 1.33 * j, y)
                if r[key] == "yes":
                    c.circle(at, 0.13, color=None, fill=color)
                else:
                    c.circle(at, 0.035, color=None, fill="muted")
            if k % 4 == 3 and k < 15:
                c.segment((x, y - h / 2), (x + 6.45, y - h / 2), color="light", width=0.7)
