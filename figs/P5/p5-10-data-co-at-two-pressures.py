"""P5, Chapter 10, fig:wid-data-tubes. The table of the data lab: one line in four tubes, through a blunt machine."""

import csv
import os

from _p5_10 import FULL, GREY, ROOT, W, figure, page, say, says, table

H = 3.5
with open(os.path.join(ROOT, "four-tubes", "extract", "blunt.csv"), encoding="utf-8") as f:
    ROWS = list(csv.reader(f))
assert len(ROWS) == 22


@figure("p5-10-data-co-at-two-pressures", size=(FULL, H), kind="drawing",
        alt="The absorbance of the tubes A, B, C and D in thousandths at 21 places from 1.0 below to 1.0 above the middle of the line, in steps of 0.1. In the middle: 19.3, 14.6, 29.0 and 143.3. At 0.1 from the middle: 12.6, 11.1, 22.0 and 93.3. At 0.2: 3.7, 5.4, 10.6 and 30.1. At 0.3: 0.6, 2.1, 4.3 and 6.9. At 0.4: 0.1, 1.0, 2.0 and 2.2. At 0.5: 0.1, 0.6, 1.1 and 1.2. The two sides are equal.")
def draw(c):
    page(c, FULL, H)
    head = [["place,", "cm⁻¹"], "A", "B", "C", "D"]
    for x, part in ((0.15, ROWS[1:12]), (6.95, ROWS[12:])):
        rows = [head] + [[r[0].replace("-", "−"), *r[1:]] for r in part]
        table(c, x, H * 2.54 - 0.15, (1.5, 1.1, 1.1, 1.1, 1.3), rows, h=[0.95] + [0.58] * (len(rows) - 1), align="rrrrr")
    say(c, 0.2, 0.3, "absorbance in thousandths", pos="right", color=GREY)
    says(c, W - 0.2, 0.3, "computed")
