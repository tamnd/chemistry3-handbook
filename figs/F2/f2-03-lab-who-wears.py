"""F2, Chapter 3, fig:eha-lab-who-wears. The data lab: nine shares with their standard uncertainties, from data/F2/lab-habits-2016."""

import csv
from pathlib import Path

from _f2_03 import GLOVE, GOOD, STEEL

from chb.figlib import FULL, figure

FILE = Path(__file__).resolve().parents[2] / "data/F2/lab-habits-2016/extract/shares.csv"
with FILE.open(encoding="utf-8") as _f:
    ROWS = list(csv.DictReader(_f))
HABITS = [("coat_percent", "lab coat"), ("eye_protection_percent", "eye protection"), ("risk_form_percent", "form on the risks")]
LOOK = {"university": GLOVE, "state": STEEL, "industry": GOOD}


def u(p, n):
    return 100 * (p / 100 * (1 - p / 100) / n) ** 0.5


assert [round(u(int(r[k]), int(r["answers"])), 1) for k, _ in HABITS for r in ROWS] == [1.5, 3.8, 3.1, 1.5, 3.7, 3.4, 1.2, 4.3, 4.5]


@figure("f2-03-lab-who-wears", size=(FULL * 0.9, 2.7), kind="graph", aspect="auto",
        alt="Nine points on a scale from 0 to 100 percent, each with a bar to both sides. Lab coat: university 66, state 73, industry 87. Eye protection: 61, 76 and 83. "
            "Form on the risks: 18, 51 and 43. The bars of the university are about 1.5 wide, the others 3 to 4.5.")
def shares(c):
    c.number_line(0, 100, 20, arrows="", over=2)
    y = 10.2
    for k, words in HABITS:
        c.text((-3, y), words, pos="left", gap=2)
        for r in ROWS:
            p, n, colour = int(r[k]), int(r["answers"]), LOOK[r["group"]]
            c.segment((0, y), (100, y), color="light", width=0.5)
            c.segment((p - u(p, n), y), (p + u(p, n), y), color=colour, width=1.8)
            for end in (-1, 1):
                c.segment((p + end * u(p, n), y - 0.2), (p + end * u(p, n), y + 0.2), color=colour, width=1.2)
            c.point((p, y), color=colour, r=2.6)
            left = k != "risk_form_percent"
            c.text((p + (-1 if left else 1) * (u(p, n) + 1), y), r["group"], pos="left" if left else "right", gap=2, color=colour)
            y -= 1.0
        y -= 0.6
    c.text((50, -0.9), "of 100 who answered", pos="below", gap=3)
